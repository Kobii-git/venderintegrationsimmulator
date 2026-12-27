# Kaspersky Security Center collection and testing

Reviewed 2026-12-27 · KSC 16.3 event projection

## Architecture and connection methods

The default sample is a JSON record. Send it to an HTTPS receiver that accepts POST with application/json or use the Azure Monitor data collection rule (DCR) path below for Microsoft Sentinel. Simulator JSON and CEF projections of KSC event fields. Verify your export mapping.

- **Antivirus detection** (`virus-found`) uses the outcome `detected`.
- **Object quarantined** (`object-quarantined`) uses the outcome `quarantined`.
- **Object deleted** (`object-deleted`) uses the outcome `deleted`.

## Prerequisites and licensing

For real telemetry, confirm that your subscription includes the event families above, the relevant export is enabled and the collector can read it. Restrict the initial scope to one test tenant, group or device. Check clock synchronization and the retention window. The local simulator needs only a receiver you control and permission to send synthetic events there.

## Production deployment

1. Select endpoint threat events in Security Center. Map the event identifier and c_er_par fields from the KSC event export. Correlate processing results by the source UID. This JSON projection omits the proprietary management envelope.
2. Capture a sanitized record from the test scope. Check the shape around `event_type` and preserve timestamp units, arrays and casing. Compare it with the sample below.
3. Configure the collector to forward the extracted record to an HTTPS receiver that accepts POST with application/json. Keep the original event for comparison and use a dedicated test index.
4. Confirm one downstream row per expected event. Check the source identity, time and outcome before expanding the collection scope. Review duplicates after a collector restart.

## Authentication and required identifiers

Use a scoped service identity for vendor collection. Keep its credentials on the collector. Use separate test credentials for the receiver if it requires authentication. For Azure, record the tenant ID, client ID, DCR immutable ID, ingestion endpoint and stream. Keep secret values out of screenshots and exports.

## Simulator testing

1. Open **Generate raw log**, select **Kaspersky Security Center** and **Antivirus detection**, and choose **Vendor payload**. Compare the generated sample with the example below. Times and event identifiers can change on each run.
2. Create a simulation with this product and only the first scenario. Choose HTTP webhook, configure an HTTPS receiver that accepts POST with application/json, select a manual schedule and save. A receiver inside Docker must be reachable from the simulator container.
3. Review the wire preview and send once. Inspect the captured POST body separately from the response code, headers and any receiver wrapper. For CEF, choose that mapping in Log Lab. Check the vendor, class ID, action and severity at the receiver. Repeat for the other two scenarios and compare the identifying fields in the captured records.

## Azure production deployment

1. Create the custom table `SimulatorEvents_CL` in the lab workspace with TimeGenerated as datetime and SourceProfile, Computer and RawData as strings.
2. Create a direct DCR in the workspace region. Route records through the Custom-SimulatorEvents stream to SimulatorEvents_CL using the default envelope.
3. Grant the sender the Monitoring Metrics Publisher role on this DCR. Confirm the stream spelling and the immutable ID in the deployment output.
4. Check ingestion using a test record before enabling regular delivery. Keep native vendor tables and this custom table separate when comparing parser results.

## Azure simulator testing

1. Open **Log Lab**, select **Kaspersky Security Center** and add one event family. Choose **Azure Logs Ingestion** under collectors.
2. Enter the Azure identifiers and receiver credentials. Select **default** for the payload format to wrap the sample in RawData.
3. Save and send one event. Check delivery history for acceptance, then run the query below in the intended workspace. A successful send alone cannot confirm table ingestion.

## Sample payload and expected output

For **Antivirus detection**, check `event_type` and confirm the collector represents the outcome as **detected**. The fixture uses a fixed clock.

```json
{
  "event_type": "GNRL_EV_VIRUS_FOUND",
  "host_name": "sim-device-01",
  "host_ip": "192.0.2.10",
  "rise_time": "2026-10-04T12:00:00Z",
  "c_er_par2": "C:\\Users\\labuser\\Downloads\\lab-sample.txt",
  "c_er_par6": "11111111-2222-4333-8444-555555555555",
  "c_er_par1": "a1b2c3d4a1b2c3d4a1b2c3d4a1b2c3d4a1b2c3d4a1b2c3d4a1b2c3d4a1b2c3d4",
  "c_er_par5": "Lab.Test.File",
  "c_er_par7": "labuser"
}
```

## Tables and KQL verification

```kusto
SimulatorEvents_CL
| where TimeGenerated > ago(30m) and SourceProfile == "kaspersky-ksc"
| extend Observed = tostring(parse_json(RawData).event_type)
| project TimeGenerated, Computer, Observed, RawData
| order by TimeGenerated desc
| take 20
```

## Troubleshooting

If the query is empty, check the workspace, table, stream, time range and delivery history. For a blank Observed column inspect RawData directly for an extra wrapper or a different format. The query assumes the default payload. Network delivery, parsing and rule matches are separate checks.

## Maintenance, credential rotation and rollback

Pause scheduled sends before changing a mapping. Back up the collector configuration and checkpoint. Test a replacement credential with one event, retire the old credential and resume at the saved position. Restore the previous mapping if row counts or field types change unexpectedly.

## Official references

- [Kaspersky Security Center reference 1](https://support.kaspersky.com/help/KSC/16.3/KSCAPI/a00519.html)
- [Azure Monitor Logs Ingestion API](https://learn.microsoft.com/en-us/azure/azure-monitor/logs/tutorial-logs-ingestion-portal)
