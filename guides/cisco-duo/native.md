# Cisco Duo MFA collection and testing

Reviewed 2026-12-27 · Admin API authentication logs v2

## Architecture and connection methods

The default sample is a JSON record. Send it to an HTTPS receiver that accepts POST with application/json or use the Azure Monitor data collection rule (DCR) path below for Microsoft Sentinel. Synthetic event for collector testing. The simulator sends the sample directly without a live service connection.

- **Push approved** (`push-approved`) uses the outcome `success`.
- **Push denied** (`push-denied`) uses the outcome `failure`.
- **Fraud reported** (`fraud-reported`) uses the outcome `fraud`.

## Prerequisites and licensing

For real telemetry, confirm that your subscription includes the event families above, the relevant export is enabled and the collector can read it. Restrict the initial scope to one test tenant, group or device. Check clock synchronization and the retention window. The local simulator needs only a receiver you control and permission to send synthetic events there.

## Production deployment

1. Use a Duo Admin API integration permitted to read logs. Read the authentication log collection for a bounded interval. Track the transaction ID and distinguish the access device from the device receiving the push.
2. Capture a sanitized record from the test scope. Check the shape around `reason` and preserve timestamp units, arrays and casing. Compare it with the sample below.
3. Configure the collector to forward the extracted record to an HTTPS receiver that accepts POST with application/json. Keep the original event for comparison and use a dedicated test index.
4. Confirm one downstream row per expected event. Check the source identity, time and outcome before expanding the collection scope. Review duplicates after a collector restart.

## Authentication and required identifiers

Use a scoped service identity for vendor collection. Keep its credentials on the collector. Use separate test credentials for the receiver if it requires authentication. For Azure, record the tenant ID, client ID, DCR immutable ID, ingestion endpoint and stream. Keep secret values out of screenshots and exports.

## Simulator testing

1. Open **Generate raw log**, select **Cisco Duo MFA** and **Push approved**, and choose **Vendor payload**. Compare the generated sample with the example below. Times and event identifiers can change on each run.
2. Create a simulation with this product and only the first scenario. Choose HTTP webhook, configure an HTTPS receiver that accepts POST with application/json, select a manual schedule and save. A receiver inside Docker must be reachable from the simulator container.
3. Review the wire preview and send once. Inspect the captured POST body separately from the response code, headers and any receiver wrapper. Repeat for the other two scenarios and compare the identifying fields in the captured records.

## Azure production deployment

1. Create the custom table `SimulatorEvents_CL` in the lab workspace with TimeGenerated as datetime and SourceProfile, Computer and RawData as strings.
2. Create a direct DCR in the workspace region. Route records through the Custom-SimulatorEvents stream to SimulatorEvents_CL using the default envelope.
3. Grant the sender the Monitoring Metrics Publisher role on this DCR. Confirm the stream spelling and the immutable ID in the deployment output.
4. Check ingestion using a test record before enabling regular delivery. Keep native vendor tables and this custom table separate when comparing parser results.

## Azure simulator testing

1. Open **Log Lab**, select **Cisco Duo MFA** and add one event family. Choose **Azure Logs Ingestion** under collectors.
2. Enter the Azure identifiers and receiver credentials. Select **default** for the payload format to wrap the sample in RawData.
3. Save and send one event. Check delivery history for acceptance, then run the query below in the intended workspace. A successful send alone cannot confirm table ingestion.

## Sample payload and expected output

For **Push approved**, check `reason` and confirm the collector represents the outcome as **success**. The fixture uses a fixed clock.

```json
{
  "txid": "11111111-2222-4333-8444-555555555555",
  "timestamp": 1791115200,
  "isotimestamp": "2026-10-04T12:00:00Z",
  "event_type": "authentication",
  "factor": "duo_push",
  "application": {
    "key": "DI000000000000000000",
    "name": "Lab SSO"
  },
  "user": {
    "key": "DU000000000000000000",
    "name": "labuser"
  },
  "access_device": {
    "ip": "198.51.100.20",
    "hostname": "sim-device-01",
    "os": "Windows"
  },
  "auth_device": {
    "ip": "192.0.2.10",
    "name": "Lab phone"
  },
  "reason": "user_approved",
  "result": "success"
}
```

## Tables and KQL verification

```kusto
SimulatorEvents_CL
| where TimeGenerated > ago(30m) and SourceProfile == "cisco-duo"
| extend Observed = tostring(parse_json(RawData).reason)
| project TimeGenerated, Computer, Observed, RawData
| order by TimeGenerated desc
| take 20
```

## Troubleshooting

If the query is empty, check the workspace, table, stream, time range and delivery history. For a blank Observed column inspect RawData directly for an extra wrapper or a different format. The query assumes the default payload. Network delivery, parsing and rule matches are separate checks.

## Maintenance, credential rotation and rollback

Pause scheduled sends before changing a mapping. Back up the collector configuration and checkpoint. Test a replacement credential with one event, retire the old credential and resume at the saved position. Restore the previous mapping if row counts or field types change unexpectedly.

## Official references

- [Cisco Duo MFA reference 1](https://duo.com/docs/adminapi)
- [Azure Monitor Logs Ingestion API](https://learn.microsoft.com/en-us/azure/azure-monitor/logs/tutorial-logs-ingestion-portal)
