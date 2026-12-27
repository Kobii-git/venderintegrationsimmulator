# Proofpoint TAP collection and testing

Reviewed 2026-12-27 · SIEM API v2

## Architecture and connection methods

The default sample is a JSON record. Send it to an HTTPS receiver that accepts POST with application/json or use the Azure Monitor data collection rule (DCR) path below for Microsoft Sentinel. Synthetic event for collector testing. The simulator sends the sample directly without a live service connection.

- **Phishing message blocked** (`message-blocked`) uses the outcome `blocked`.
- **Phishing message delivered** (`message-delivered`) uses the outcome `delivered`.
- **Link click blocked** (`click-blocked`) uses the outcome `blocked`.

## Prerequisites and licensing

For real telemetry, confirm that your subscription includes the event families above, the relevant export is enabled and the collector can read it. Restrict the initial scope to one test tenant, group or device. Check clock synchronization and the retention window. The local simulator needs only a receiver you control and permission to send synthetic events there.

## Production deployment

1. Collect the TAP SIEM all-events response for bounded intervals. Expand the four arrays separately and retain the array name to distinguish blocked from permitted activity. Match messages and clicks by GUID.
2. Capture a sanitized record from the test scope. Check the shape around `populated event array` and preserve timestamp units, arrays and casing. Compare it with the sample below.
3. Configure the collector to forward the extracted record to an HTTPS receiver that accepts POST with application/json. Keep the original event for comparison and use a dedicated test index.
4. Confirm one downstream row per expected event. Check the source identity, time and outcome before expanding the collection scope. Review duplicates after a collector restart.

## Authentication and required identifiers

Use a scoped service identity for vendor collection. Keep its credentials on the collector. Use separate test credentials for the receiver if it requires authentication. For Azure, record the tenant ID, client ID, DCR immutable ID, ingestion endpoint and stream. Keep secret values out of screenshots and exports.

## Simulator testing

1. Open **Generate raw log**, select **Proofpoint TAP** and **Phishing message blocked**, and choose **Vendor payload**. Compare the generated sample with the example below. Times and event identifiers can change on each run.
2. Create a simulation with this product and only the first scenario. Choose HTTP webhook, configure an HTTPS receiver that accepts POST with application/json, select a manual schedule and save. A receiver inside Docker must be reachable from the simulator container.
3. Review the wire preview and send once. Inspect the captured POST body separately from the response code, headers and any receiver wrapper. Repeat for the other two scenarios and compare the identifying fields in the captured records.

## Azure production deployment

1. Create the custom table `SimulatorEvents_CL` in the lab workspace with TimeGenerated as datetime and SourceProfile, Computer and RawData as strings.
2. Create a direct DCR in the workspace region. Route records through the Custom-SimulatorEvents stream to SimulatorEvents_CL using the default envelope.
3. Grant the sender the Monitoring Metrics Publisher role on this DCR. Confirm the stream spelling and the immutable ID in the deployment output.
4. Check ingestion using a test record before enabling regular delivery. Keep native vendor tables and this custom table separate when comparing parser results.

## Azure simulator testing

1. Open **Log Lab**, select **Proofpoint TAP** and add one event family. Choose **Azure Logs Ingestion** under collectors.
2. Enter the Azure identifiers and receiver credentials. Select **default** for the payload format to wrap the sample in RawData.
3. Save and send one event. Check delivery history for acceptance, then run the query below in the intended workspace. A successful send alone cannot confirm table ingestion.

## Sample payload and expected output

For **Phishing message blocked**, check `populated event array` and confirm the collector represents the outcome as **blocked**. The fixture uses a fixed clock.

```json
{
  "messagesBlocked": [
    {
      "GUID": "11111111-2222-4333-8444-555555555555",
      "messageID": "11111111222243338444555555555555@example.test",
      "sender": "sender@example.test",
      "senderIP": "198.51.100.20",
      "messageTime": "2026-10-04T12:00:00Z",
      "recipient": [
        "labuser@example.test"
      ],
      "subject": "Lab notification",
      "threatsInfoMap": [
        {
          "classification": "PHISH",
          "threatID": "a1b2c3d4a1b2c3d4a1b2c3d4a1b2c3d4a1b2c3d4a1b2c3d4a1b2c3d4a1b2c3d4",
          "threatStatus": "active",
          "threatTime": "2026-10-04T12:00:00Z",
          "threatType": "url",
          "threat": "https://mail.example.test/lab"
        }
      ]
    }
  ],
  "messagesDelivered": [],
  "clicksBlocked": [],
  "clicksPermitted": []
}
```

## Tables and KQL verification

```kusto
SimulatorEvents_CL
| where TimeGenerated > ago(30m) and SourceProfile == "proofpoint-tap"
| extend Observed = tostring(case(array_length(parse_json(RawData).messagesBlocked) > 0, "messagesBlocked", array_length(parse_json(RawData).messagesDelivered) > 0, "messagesDelivered", array_length(parse_json(RawData).clicksBlocked) > 0, "clicksBlocked", "other"))
| project TimeGenerated, Computer, Observed, RawData
| order by TimeGenerated desc
| take 20
```

## Troubleshooting

If the query is empty, check the workspace, table, stream, time range and delivery history. For a blank Observed column inspect RawData directly for an extra wrapper or a different format. The query assumes the default payload. Network delivery, parsing and rule matches are separate checks.

## Maintenance, credential rotation and rollback

Pause scheduled sends before changing a mapping. Back up the collector configuration and checkpoint. Test a replacement credential with one event, retire the old credential and resume at the saved position. Restore the previous mapping if row counts or field types change unexpectedly.

## Official references

- [Proofpoint TAP reference 1](https://help.proofpoint.com/Threat_Insight_Dashboard/API_Documentation/SIEM_API)
- [Azure Monitor Logs Ingestion API](https://learn.microsoft.com/en-us/azure/azure-monitor/logs/tutorial-logs-ingestion-portal)
