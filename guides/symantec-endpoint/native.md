# Symantec Endpoint Protection collection and testing

Reviewed 2026-12-27 · SEPM risk log excerpt

## Architecture and connection methods

The default sample is a CSV record. Send it to a TCP Syslog listener with newline framing and raw messages or use the Azure Monitor data collection rule (DCR) path below for Microsoft Sentinel. Abbreviated CSV. JSON and CEF are simulator mappings. Compare the column order with your export.

- **Test file quarantined** (`risk-quarantined`) uses the outcome `quarantined`.
- **Reputation risk deleted** (`risk-deleted`) uses the outcome `deleted`.
- **Risk left unresolved** (`risk-unresolved`) uses the outcome `failed`.

## Prerequisites and licensing

For real telemetry, confirm that your subscription includes the event families above, the relevant export is enabled and the collector can read it. Restrict the initial scope to one test tenant, group or device. Check clock synchronization and the retention window. The local simulator needs only a receiver you control and permission to send synthetic events there.

## Production deployment

1. Enable external logging for risk events in Endpoint Protection Manager. Select a test group and compare the comma-separated Agent Risk Log values. This sample ends at the domain and omits optional trailing fields and the Syslog header.
2. Capture a sanitized record from the test scope. Check the shape around `ninth field (Actual action)` and preserve timestamp units, arrays and casing. Compare it with the sample below.
3. Configure the collector to forward the extracted record to a TCP Syslog listener with newline framing and raw messages. Keep the original event for comparison and use a dedicated test index.
4. Confirm one downstream row per expected event. Check the source identity, time and outcome before expanding the collection scope. Review duplicates after a collector restart.

## Authentication and required identifiers

Use a scoped service identity for vendor collection. Keep its credentials on the collector. Use separate test credentials for the receiver if it requires authentication. For Azure, record the tenant ID, client ID, DCR immutable ID, ingestion endpoint and stream. Keep secret values out of screenshots and exports.

## Simulator testing

1. Open **Generate raw log**, select **Symantec Endpoint Protection** and **Test file quarantined**, and choose **Vendor payload**. Compare the generated sample with the example below. Times and event identifiers can change on each run.
2. Create a simulation with this product and only the first scenario. Choose TCP, configure a TCP Syslog listener with newline framing and raw messages, select a manual schedule and save. A receiver inside Docker must be reachable from the simulator container.
3. Review the wire preview and send once. Inspect the listener capture for a complete line and the expected field count. For CEF, choose that mapping in Log Lab. Check the vendor, class ID, action and severity at the receiver. Repeat for the other two scenarios and compare the identifying fields in the captured records.

## Azure production deployment

1. Create the custom table `SimulatorEvents_CL` in the lab workspace with TimeGenerated as datetime and SourceProfile, Computer and RawData as strings.
2. Create a direct DCR in the workspace region. Route records through the Custom-SimulatorEvents stream to SimulatorEvents_CL using the default envelope.
3. Grant the sender the Monitoring Metrics Publisher role on this DCR. Confirm the stream spelling and the immutable ID in the deployment output.
4. Check ingestion using a test record before enabling regular delivery. Keep native vendor tables and this custom table separate when comparing parser results.

## Azure simulator testing

1. Open **Log Lab**, select **Symantec Endpoint Protection** and add one event family. Choose **Azure Logs Ingestion** under collectors.
2. Enter the Azure identifiers and receiver credentials. Select **default** for the payload format to wrap the sample in RawData.
3. Save and send one event. Check delivery history for acceptance, then run the query below in the intended workspace. A successful send alone cannot confirm table ingestion.

## Sample payload and expected output

For **Test file quarantined**, check `ninth field (Actual action)` and confirm the collector represents the outcome as **quarantined**. The fixture uses a fixed clock.

```csv
Security risk found,IP Address: 192.0.2.10,Computer name: sim-device-01,Source: Auto-Protect scan,Risk name: Lab.Test.File,Occurrences: 1,C:\Users\labuser\Downloads\lab-sample.txt,,Actual action: Quarantined,Requested action: Quarantined,Secondary action: Left alone,Event time: 2026-10-04 12:00:00,User: labuser,Domain: LAB
```

## Tables and KQL verification

```kusto
SimulatorEvents_CL
| where TimeGenerated > ago(30m) and SourceProfile == "symantec-endpoint"
| extend Observed = tostring(parse_csv(RawData)[8])
| project TimeGenerated, Computer, Observed, RawData
| order by TimeGenerated desc
| take 20
```

## Troubleshooting

If the query is empty, check the workspace, table, stream, time range and delivery history. For a blank Observed column inspect RawData directly for an extra wrapper or a different format. The query assumes the default payload. Network delivery, parsing and rule matches are separate checks.

## Maintenance, credential rotation and rollback

Pause scheduled sends before changing a mapping. Back up the collector configuration and checkpoint. Test a replacement credential with one event, retire the old credential and resume at the saved position. Restore the previous mapping if row counts or field types change unexpectedly.

## Official references

- [Symantec Endpoint Protection reference 1](https://knowledge.broadcom.com/external/article/155775/exporting-a-log-report-in-sepm-in-csv-fo.html)
- [Symantec Endpoint Protection reference 2](https://www.elastic.co/docs/reference/integrations/symantec_endpoint)
- [Azure Monitor Logs Ingestion API](https://learn.microsoft.com/en-us/azure/azure-monitor/logs/tutorial-logs-ingestion-portal)
