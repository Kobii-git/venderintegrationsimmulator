#!/usr/bin/env python3
"""Rebuild the expansion guides from reviewed profiles and exact wire fixtures."""

import hashlib
import json
from pathlib import Path

from siem_catalog import GROUPS, delivery_note

ROOT = Path(__file__).resolve().parents[1]
GUIDES = ROOT / "guides"
REVIEW = "2026-12-27"
DCR = "https://learn.microsoft.com/en-us/azure/azure-monitor/logs/tutorial-logs-ingestion-portal"
SUPPORT = "generic synthetic delivery"


def query_field(source):
    if source.id == "aws-vpc-flow":
        return 'split(RawData, " ")[12]'
    if source.id == "symantec-endpoint":
        return "parse_csv(RawData)[8]"
    if source.id == "windows-defender-av":
        return "parse_xml(RawData).Event.System.EventID"
    if source.id == "proofpoint-tap":
        return 'case(array_length(parse_json(RawData).messagesBlocked) > 0, "messagesBlocked", array_length(parse_json(RawData).messagesDelivered) > 0, "messagesDelivered", array_length(parse_json(RawData).clicksBlocked) > 0, "clicksBlocked", "other")'
    if source.id == "trellix-epo":
        return 'parse_json(RawData)["EPOEvents.ThreatEventID"]'
    return "parse_json(RawData)." + source.inspect


def guide(source, category):
    pid = source.id
    fmt = source.formats[0]
    example = source.events[0]
    sample_path = f"{pid}/fixtures/{example.id}.{fmt}.txt"
    raw = (ROOT / "products" / sample_path).read_bytes()
    sample = raw.decode().rstrip("\n")
    sample_file = f"fixtures/{pid}.txt"
    (GUIDES / sample_file).write_bytes(raw)
    sha = hashlib.sha256(raw).hexdigest()
    text_mode = fmt in {"csv", "native"}
    method = "TCP" if text_mode else "HTTP webhook"
    receiver = (
        "a TCP Syslog listener with newline framing and raw messages"
        if text_mode
        else "an HTTPS receiver that accepts POST with "
        + ("application/xml" if fmt == "xml" else "application/json")
    )
    check = (
        "Inspect the listener capture for a complete line and the expected field count."
        if text_mode
        else "Inspect the captured POST body separately from the response code, headers and any receiver wrapper."
    )
    mapping = (
        "For CEF, choose that mapping in Log Lab. Check the vendor, class ID, action and severity at the receiver. "
        if "cef" in source.formats
        else ""
    )
    events = "\n".join(
        f"- **{item.name}** (`{item.id}`) uses the outcome `{item.action}`."
        for item in source.events
    )
    links = "\n".join(
        f"- [{source.name} reference {i}]({ref})"
        for i, ref in enumerate(source.references, 1)
    )
    azure = "Route records through the Custom-SimulatorEvents stream to SimulatorEvents_CL using the default envelope."
    article = f"""# {source.name} collection and testing

Reviewed {REVIEW} · {source.schema}

## Architecture and connection methods

The default sample is a {fmt.upper()} record. Send it to {receiver} or use the Azure Monitor data collection rule (DCR) path below for Microsoft Sentinel. {delivery_note(source)}

{events}

## Prerequisites and licensing

For real telemetry, confirm that your subscription includes the event families above, the relevant export is enabled and the collector can read it. Restrict the initial scope to one test tenant, group or device. Check clock synchronization and the retention window. The local simulator needs only a receiver you control and permission to send synthetic events there.

## Production deployment

1. {source.setup}
2. Capture a sanitized record from the test scope. Check the shape around `{source.inspect}` and preserve timestamp units, arrays and casing. Compare it with the sample below.
3. Configure the collector to forward the extracted record to {receiver}. Keep the original event for comparison and use a dedicated test index.
4. Confirm one downstream row per expected event. Check the source identity, time and outcome before expanding the collection scope. Review duplicates after a collector restart.

## Authentication and required identifiers

Use a scoped service identity for vendor collection. Keep its credentials on the collector. Use separate test credentials for the receiver if it requires authentication. For Azure, record the tenant ID, client ID, DCR immutable ID, ingestion endpoint and stream. Keep secret values out of screenshots and exports.

## Simulator testing

1. Open **Generate raw log**, select **{source.name}** and **{example.name}**, and choose **Vendor payload**. Compare the generated sample with the example below. Times and event identifiers can change on each run.
2. Create a simulation with this product and only the first scenario. Choose {method}, configure {receiver}, select a manual schedule and save. A receiver inside Docker must be reachable from the simulator container.
3. Review the wire preview and send once. {check} {mapping}Repeat for the other two scenarios and compare the identifying fields in the captured records.

## Azure production deployment

1. Create the custom table `SimulatorEvents_CL` in the lab workspace with TimeGenerated as datetime and SourceProfile, Computer and RawData as strings.
2. Create a direct DCR in the workspace region. {azure}
3. Grant the sender the Monitoring Metrics Publisher role on this DCR. Confirm the stream spelling and the immutable ID in the deployment output.
4. Check ingestion using a test record before enabling regular delivery. Keep native vendor tables and this custom table separate when comparing parser results.

## Azure simulator testing

1. Open **Log Lab**, select **{source.name}** and add one event family. Choose **Azure Logs Ingestion** under collectors.
2. Enter the Azure identifiers and receiver credentials. Select **default** for the payload format to wrap the sample in RawData.
3. Save and send one event. Check delivery history for acceptance, then run the query below in the intended workspace. A successful send alone cannot confirm table ingestion.

## Sample payload and expected output

For **{example.name}**, check `{source.inspect}` and confirm the collector represents the outcome as **{example.action}**. The fixture uses a fixed clock.

```{fmt if fmt!="native" else "text"}
{sample}
```

## Tables and KQL verification

```kusto
SimulatorEvents_CL
| where TimeGenerated > ago(30m) and SourceProfile == "{pid}"
| extend Observed = tostring({query_field(source)})
| project TimeGenerated, Computer, Observed, RawData
| order by TimeGenerated desc
| take 20
```

## Troubleshooting

If the query is empty, check the workspace, table, stream, time range and delivery history. For a blank Observed column inspect RawData directly for an extra wrapper or a different format. The query assumes the default payload. Network delivery, parsing and rule matches are separate checks.

## Maintenance, credential rotation and rollback

Pause scheduled sends before changing a mapping. Back up the collector configuration and checkpoint. Test a replacement credential with one event, retire the old credential and resume at the saved position. Restore the previous mapping if row counts or field types change unexpectedly.

## Official references

{links}
- [Azure Monitor Logs Ingestion API]({DCR})
"""
    path = GUIDES / pid / "native.md"
    path.parent.mkdir(exist_ok=True)
    path.write_text(article)
    methods = []
    for name, prefix, config in [
        (method, "", source.setup),
        ("Logs Ingestion API", "azure-", azure),
    ]:
        methods.append(
            dict(
                method=name,
                support=SUPPORT,
                documentation_status="complete",
                production_section=prefix + "production-deployment",
                simulator_section=prefix + "simulator-testing",
                configuration=config,
                sample_file=sample_file,
                sample_sha256=sha,
                references=[*source.references, DCR],
                production_verification=dict(
                    status="not_run",
                    notes="Licensed vendor and live SIEM parser acceptance require an operator test.",
                ),
                simulator_verification=dict(
                    status="local_contract_tests",
                    notes="Wire fixtures and local delivery checked. Live ingestion requires a separate workspace.",
                ),
            )
        )
    return dict(
        product_id=pid,
        product_name=source.name,
        method_id="native",
        title=source.name + " collection and testing",
        summary=f"{category} · {source.schema}. "
        + ", ".join(e.name for e in source.events)
        + ".",
        connection_methods=[method, "Logs Ingestion API"],
        destinations=["Microsoft Sentinel", "Generic receiver", "Splunk", "Elastic"],
        support=SUPPORT,
        reviewed_at=REVIEW,
        guide_version="1.1.0",
        file=f"{pid}/native.md",
        method_inventory=methods,
        documentation_status="complete",
    )


def main():
    index = GUIDES / "index.json"
    additions = [
        guide(s, category) for category, group in GROUPS.items() for s in group
    ]
    keys = {(m["product_id"], m["method_id"]) for m in additions}
    prior = [
        m
        for m in json.loads(index.read_text())
        if (m["product_id"], m["method_id"]) not in keys
    ]
    index.write_text(json.dumps(prior + additions, indent=2, ensure_ascii=False) + "\n")
    print(f"Updated {len(additions)} source guides")


if __name__ == "__main__":
    main()
