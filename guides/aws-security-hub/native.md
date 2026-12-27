# AWS Security Hub CSPM collection and testing

Reviewed 2026-12-27 · ASFF 2018-10-08

## Architecture and connection methods

The default sample is a JSON record. Send it to an HTTPS receiver that accepts POST with application/json or use the Azure Monitor data collection rule (DCR) path below for Microsoft Sentinel. Synthetic event for collector testing. The simulator sends the sample directly without a live service connection.

- **S3 public access check failed** (`s3-public-access`) uses the outcome `failed`.
- **EC2 public IP check failed** (`ec2-public-ip`) uses the outcome `failed`.
- **Root MFA check passed** (`account-mfa`) uses the outcome `passed`.

## Prerequisites and licensing

For real telemetry, confirm that your subscription includes the event families above, the relevant export is enabled and the collector can read it. Restrict the initial scope to one test tenant, group or device. Check clock synchronization and the retention window. The local simulator needs only a receiver you control and permission to send synthetic events there.

## Production deployment

1. Enable the required Security Hub CSPM standards and collect ASFF findings in the aggregation region. Unwrap the findings array before delivery. Select ASFF for this comparison because OCSF uses a different schema.
2. Capture a sanitized record from the test scope. Check the shape around `Compliance.SecurityControlId` and preserve timestamp units, arrays and casing. Compare it with the sample below.
3. Configure the collector to forward the extracted record to an HTTPS receiver that accepts POST with application/json. Keep the original event for comparison and use a dedicated test index.
4. Confirm one downstream row per expected event. Check the source identity, time and outcome before expanding the collection scope. Review duplicates after a collector restart.

## Authentication and required identifiers

Use a scoped service identity for vendor collection. Keep its credentials on the collector. Use separate test credentials for the receiver if it requires authentication. For Azure, record the tenant ID, client ID, DCR immutable ID, ingestion endpoint and stream. Keep secret values out of screenshots and exports.

## Simulator testing

1. Open **Generate raw log**, select **AWS Security Hub CSPM** and **S3 public access check failed**, and choose **Vendor payload**. Compare the generated sample with the example below. Times and event identifiers can change on each run.
2. Create a simulation with this product and only the first scenario. Choose HTTP webhook, configure an HTTPS receiver that accepts POST with application/json, select a manual schedule and save. A receiver inside Docker must be reachable from the simulator container.
3. Review the wire preview and send once. Inspect the captured POST body separately from the response code, headers and any receiver wrapper. Repeat for the other two scenarios and compare the identifying fields in the captured records.

## Azure production deployment

1. Create the custom table `SimulatorEvents_CL` in the lab workspace with TimeGenerated as datetime and SourceProfile, Computer and RawData as strings.
2. Create a direct DCR in the workspace region. Route records through the Custom-SimulatorEvents stream to SimulatorEvents_CL using the default envelope.
3. Grant the sender the Monitoring Metrics Publisher role on this DCR. Confirm the stream spelling and the immutable ID in the deployment output.
4. Check ingestion using a test record before enabling regular delivery. Keep native vendor tables and this custom table separate when comparing parser results.

## Azure simulator testing

1. Open **Log Lab**, select **AWS Security Hub CSPM** and add one event family. Choose **Azure Logs Ingestion** under collectors.
2. Enter the Azure identifiers and receiver credentials. Select **default** for the payload format to wrap the sample in RawData.
3. Save and send one event. Check delivery history for acceptance, then run the query below in the intended workspace. A successful send alone cannot confirm table ingestion.

## Sample payload and expected output

For **S3 public access check failed**, check `Compliance.SecurityControlId` and confirm the collector represents the outcome as **failed**. The fixture uses a fixed clock.

```json
{
  "SchemaVersion": "2018-10-08",
  "Id": "arn:aws:securityhub:us-east-1:123456789012:security-control/S3.2/finding/11111111-2222-4333-8444-555555555555",
  "ProductArn": "arn:aws:securityhub:us-east-1::product/aws/securityhub",
  "GeneratorId": "security-control/S3.2",
  "AwsAccountId": "123456789012",
  "CreatedAt": "2026-10-04T12:00:00Z",
  "UpdatedAt": "2026-10-04T12:00:00Z",
  "Region": "us-east-1",
  "Severity": {
    "Label": "CRITICAL"
  },
  "Types": [
    "Software and Configuration Checks/Industry and Regulatory Standards"
  ],
  "Title": "S3 bucket permits public read access",
  "Description": "S3 bucket permits public read access for the lab account.",
  "RecordState": "ACTIVE",
  "Compliance": {
    "Status": "FAILED",
    "SecurityControlId": "S3.2"
  },
  "Workflow": {
    "Status": "NEW"
  },
  "Resources": [
    {
      "Type": "AwsS3Bucket",
      "Id": "arn:aws:s3:::lab-example-test",
      "Region": "us-east-1",
      "Partition": "aws"
    }
  ]
}
```

## Tables and KQL verification

```kusto
SimulatorEvents_CL
| where TimeGenerated > ago(30m) and SourceProfile == "aws-security-hub"
| extend Observed = tostring(parse_json(RawData).Compliance.SecurityControlId)
| project TimeGenerated, Computer, Observed, RawData
| order by TimeGenerated desc
| take 20
```

## Troubleshooting

If the query is empty, check the workspace, table, stream, time range and delivery history. For a blank Observed column inspect RawData directly for an extra wrapper or a different format. The query assumes the default payload. Network delivery, parsing and rule matches are separate checks.

## Maintenance, credential rotation and rollback

Pause scheduled sends before changing a mapping. Back up the collector configuration and checkpoint. Test a replacement credential with one event, retire the old credential and resume at the saved position. Restore the previous mapping if row counts or field types change unexpectedly.

## Official references

- [AWS Security Hub CSPM reference 1](https://docs.aws.amazon.com/securityhub/latest/userguide/asff-required-attributes.html)
- [Azure Monitor Logs Ingestion API](https://learn.microsoft.com/en-us/azure/azure-monitor/logs/tutorial-logs-ingestion-portal)
