# Amazon Inspector collection and testing

Reviewed 2026-12-27 · Inspector2 EventBridge projection

## Architecture and connection methods

The default sample is a JSON record. Send it to an HTTPS receiver that accepts POST with application/json or use the Azure Monitor data collection rule (DCR) path below for Microsoft Sentinel. Fictional package findings with ISO UTC timestamps. Check EventBridge time format before parsing.

- **EC2 package finding opened** (`ec2-package`) uses the outcome `active`.
- **Lambda dependency finding suppressed** (`lambda-package`) uses the outcome `suppressed`.
- **EC2 package finding closed** (`package-fixed`) uses the outcome `closed`.

## Prerequisites and licensing

For real telemetry, confirm that your subscription includes the event families above, the relevant export is enabled and the collector can read it. Restrict the initial scope to one test tenant, group or device. Check clock synchronization and the retention window. The local simulator needs only a receiver you control and permission to send synthetic events there.

## Production deployment

1. Route aws.inspector2 events of type Inspector2 Finding in EventBridge. Keep finding status transitions and the resources array. The package and future-dated CVE identifiers here are fictional and timestamps are normalized to ISO UTC.
2. Capture a sanitized record from the test scope. Check the shape around `detail.status` and preserve timestamp units, arrays and casing. Compare it with the sample below.
3. Configure the collector to forward the extracted record to an HTTPS receiver that accepts POST with application/json. Keep the original event for comparison and use a dedicated test index.
4. Confirm one downstream row per expected event. Check the source identity, time and outcome before expanding the collection scope. Review duplicates after a collector restart.

## Authentication and required identifiers

Use a scoped service identity for vendor collection. Keep its credentials on the collector. Use separate test credentials for the receiver if it requires authentication. For Azure, record the tenant ID, client ID, DCR immutable ID, ingestion endpoint and stream. Keep secret values out of screenshots and exports.

## Simulator testing

1. Open **Generate raw log**, select **Amazon Inspector** and **EC2 package finding opened**, and choose **Vendor payload**. Compare the generated sample with the example below. Times and event identifiers can change on each run.
2. Create a simulation with this product and only the first scenario. Choose HTTP webhook, configure an HTTPS receiver that accepts POST with application/json, select a manual schedule and save. A receiver inside Docker must be reachable from the simulator container.
3. Review the wire preview and send once. Inspect the captured POST body separately from the response code, headers and any receiver wrapper. Repeat for the other two scenarios and compare the identifying fields in the captured records.

## Azure production deployment

1. Create the custom table `SimulatorEvents_CL` in the lab workspace with TimeGenerated as datetime and SourceProfile, Computer and RawData as strings.
2. Create a direct DCR in the workspace region. Route records through the Custom-SimulatorEvents stream to SimulatorEvents_CL using the default envelope.
3. Grant the sender the Monitoring Metrics Publisher role on this DCR. Confirm the stream spelling and the immutable ID in the deployment output.
4. Check ingestion using a test record before enabling regular delivery. Keep native vendor tables and this custom table separate when comparing parser results.

## Azure simulator testing

1. Open **Log Lab**, select **Amazon Inspector** and add one event family. Choose **Azure Logs Ingestion** under collectors.
2. Enter the Azure identifiers and receiver credentials. Select **default** for the payload format to wrap the sample in RawData.
3. Save and send one event. Check delivery history for acceptance, then run the query below in the intended workspace. A successful send alone cannot confirm table ingestion.

## Sample payload and expected output

For **EC2 package finding opened**, check `detail.status` and confirm the collector represents the outcome as **active**. The fixture uses a fixed clock.

```json
{
  "version": "0",
  "id": "11111111-2222-4333-8444-555555555555",
  "source": "aws.inspector2",
  "detail-type": "Inspector2 Finding",
  "account": "123456789012",
  "region": "us-east-1",
  "time": "2026-10-04T12:00:00Z",
  "resources": [
    "arn:aws:ec2:us-east-1:123456789012:instance/i-0123456789abcdef0"
  ],
  "detail": {
    "awsAccountId": "123456789012",
    "findingArn": "arn:aws:inspector2:us-east-1:123456789012:finding/11111111222243338444555555555555",
    "firstObservedAt": "2026-10-04T12:00:00Z",
    "lastObservedAt": "2026-10-04T12:00:00Z",
    "updatedAt": "2026-10-04T12:00:00Z",
    "title": "Lab package update for lab-agent",
    "description": "Lab package update for lab-agent",
    "type": "PACKAGE_VULNERABILITY",
    "severity": "HIGH",
    "status": "ACTIVE",
    "fixAvailable": "YES",
    "resources": [
      {
        "type": "AWS_EC2_INSTANCE",
        "id": "arn:aws:ec2:us-east-1:123456789012:instance/i-0123456789abcdef0",
        "region": "us-east-1",
        "partition": "aws"
      }
    ],
    "packageVulnerabilityDetails": {
      "vulnerabilityId": "CVE-2099-0001",
      "source": "NVD",
      "vulnerablePackages": [
        {
          "name": "lab-agent",
          "version": "1.0.0",
          "fixedInVersion": "1.0.1"
        }
      ]
    }
  }
}
```

## Tables and KQL verification

```kusto
SimulatorEvents_CL
| where TimeGenerated > ago(30m) and SourceProfile == "aws-inspector"
| extend Observed = tostring(parse_json(RawData).detail.status)
| project TimeGenerated, Computer, Observed, RawData
| order by TimeGenerated desc
| take 20
```

## Troubleshooting

If the query is empty, check the workspace, table, stream, time range and delivery history. For a blank Observed column inspect RawData directly for an extra wrapper or a different format. The query assumes the default payload. Network delivery, parsing and rule matches are separate checks.

## Maintenance, credential rotation and rollback

Pause scheduled sends before changing a mapping. Back up the collector configuration and checkpoint. Test a replacement credential with one event, retire the old credential and resume at the saved position. Restore the previous mapping if row counts or field types change unexpectedly.

## Official references

- [Amazon Inspector reference 1](https://docs.aws.amazon.com/inspector/latest/user/eventbridge-integration.html)
- [Azure Monitor Logs Ingestion API](https://learn.microsoft.com/en-us/azure/azure-monitor/logs/tutorial-logs-ingestion-portal)
