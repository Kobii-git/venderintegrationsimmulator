# AWS VPC Flow Logs collection and testing

Reviewed 2026-12-27 · VPC Flow Logs v2

## Architecture and connection methods

The default sample is a NATIVE record. Send it to a TCP Syslog listener with newline framing and raw messages or use the Azure Monitor data collection rule (DCR) path below for Microsoft Sentinel. Space-separated v2 records. JSON is a simulator mapping. Custom AWS field orders differ.

- **Accepted TCP flow** (`accept`) uses the outcome `accepted`.
- **Rejected TCP flow** (`reject`) uses the outcome `rejected`.
- **No traffic in interval** (`no-data`) uses the outcome `no-data`.

## Prerequisites and licensing

For real telemetry, confirm that your subscription includes the event families above, the relevant export is enabled and the collector can read it. Restrict the initial scope to one test tenant, group or device. Check clock synchronization and the retention window. The local simulator needs only a receiver you control and permission to send synthetic events there.

## Production deployment

1. Create a flow log on the VPC or interface with the default version 2 field order and ALL traffic. Forward records from CloudWatch Logs or S3. Strip any transport header before splitting the fourteen space-separated fields.
2. Capture a sanitized record from the test scope. Check the shape around `field 13 (action)` and preserve timestamp units, arrays and casing. Compare it with the sample below.
3. Configure the collector to forward the extracted record to a TCP Syslog listener with newline framing and raw messages. Keep the original event for comparison and use a dedicated test index.
4. Confirm one downstream row per expected event. Check the source identity, time and outcome before expanding the collection scope. Review duplicates after a collector restart.

## Authentication and required identifiers

Use a scoped service identity for vendor collection. Keep its credentials on the collector. Use separate test credentials for the receiver if it requires authentication. For Azure, record the tenant ID, client ID, DCR immutable ID, ingestion endpoint and stream. Keep secret values out of screenshots and exports.

## Simulator testing

1. Open **Generate raw log**, select **AWS VPC Flow Logs** and **Accepted TCP flow**, and choose **Vendor payload**. Compare the generated sample with the example below. Times and event identifiers can change on each run.
2. Create a simulation with this product and only the first scenario. Choose TCP, configure a TCP Syslog listener with newline framing and raw messages, select a manual schedule and save. A receiver inside Docker must be reachable from the simulator container.
3. Review the wire preview and send once. Inspect the listener capture for a complete line and the expected field count. Repeat for the other two scenarios and compare the identifying fields in the captured records.

## Azure production deployment

1. Create the custom table `SimulatorEvents_CL` in the lab workspace with TimeGenerated as datetime and SourceProfile, Computer and RawData as strings.
2. Create a direct DCR in the workspace region. Route records through the Custom-SimulatorEvents stream to SimulatorEvents_CL using the default envelope.
3. Grant the sender the Monitoring Metrics Publisher role on this DCR. Confirm the stream spelling and the immutable ID in the deployment output.
4. Check ingestion using a test record before enabling regular delivery. Keep native vendor tables and this custom table separate when comparing parser results.

## Azure simulator testing

1. Open **Log Lab**, select **AWS VPC Flow Logs** and add one event family. Choose **Azure Logs Ingestion** under collectors.
2. Enter the Azure identifiers and receiver credentials. Select **default** for the payload format to wrap the sample in RawData.
3. Save and send one event. Check delivery history for acceptance, then run the query below in the intended workspace. A successful send alone cannot confirm table ingestion.

## Sample payload and expected output

For **Accepted TCP flow**, check `field 13 (action)` and confirm the collector represents the outcome as **accepted**. The fixture uses a fixed clock.

```text
2 123456789012 eni-0123456789abcdef0 198.51.100.20 203.0.113.10 49152 443 6 8 4096 1791115170 1791115200 ACCEPT OK
```

## Tables and KQL verification

```kusto
SimulatorEvents_CL
| where TimeGenerated > ago(30m) and SourceProfile == "aws-vpc-flow"
| extend Observed = tostring(split(RawData, " ")[12])
| project TimeGenerated, Computer, Observed, RawData
| order by TimeGenerated desc
| take 20
```

## Troubleshooting

If the query is empty, check the workspace, table, stream, time range and delivery history. For a blank Observed column inspect RawData directly for an extra wrapper or a different format. The query assumes the default payload. Network delivery, parsing and rule matches are separate checks.

## Maintenance, credential rotation and rollback

Pause scheduled sends before changing a mapping. Back up the collector configuration and checkpoint. Test a replacement credential with one event, retire the old credential and resume at the saved position. Restore the previous mapping if row counts or field types change unexpectedly.

## Official references

- [AWS VPC Flow Logs reference 1](https://docs.aws.amazon.com/vpc/latest/userguide/flow-log-records.html)
- [Azure Monitor Logs Ingestion API](https://learn.microsoft.com/en-us/azure/azure-monitor/logs/tutorial-logs-ingestion-portal)
