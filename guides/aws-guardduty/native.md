# Amazon GuardDuty collection and testing

Reviewed 2026-12-27 · EventBridge finding 2.0

## Architecture and connection methods

The default sample is a JSON record. Send it to an HTTPS receiver that accepts POST with application/json or use the Azure Monitor data collection rule (DCR) path below for Microsoft Sentinel. Synthetic event for collector testing. The simulator sends the sample directly without a live service connection.

- **Repeated SSH attempts against EC2** (`ssh-brute-force`) uses the outcome `detected`.
- **Exposed EC2 port probed** (`port-probe`) uses the outcome `detected`.
- **Cryptocurrency domain lookup** (`crypto-dns`) uses the outcome `detected`.

## Prerequisites and licensing

For real telemetry, confirm that your subscription includes the event families above, the relevant export is enabled and the collector can read it. Restrict the initial scope to one test tenant, group or device. Check clock synchronization and the retention window. The local simulator needs only a receiver you control and permission to send synthetic events there.

## Production deployment

1. Route aws.guardduty events with detail type GuardDuty Finding from the detector region through EventBridge. Keep the outer event ID separate from detail.id. Group repeat occurrences by finding ID and account.
2. Capture a sanitized record from the test scope. Check the shape around `detail.type` and preserve timestamp units, arrays and casing. Compare it with the sample below.
3. Configure the collector to forward the extracted record to an HTTPS receiver that accepts POST with application/json. Keep the original event for comparison and use a dedicated test index.
4. Confirm one downstream row per expected event. Check the source identity, time and outcome before expanding the collection scope. Review duplicates after a collector restart.

## Authentication and required identifiers

Use a scoped service identity for vendor collection. Keep its credentials on the collector. Use separate test credentials for the receiver if it requires authentication. For Azure, record the tenant ID, client ID, DCR immutable ID, ingestion endpoint and stream. Keep secret values out of screenshots and exports.

## Simulator testing

1. Open **Generate raw log**, select **Amazon GuardDuty** and **Repeated SSH attempts against EC2**, and choose **Vendor payload**. Compare the generated sample with the example below. Times and event identifiers can change on each run.
2. Create a simulation with this product and only the first scenario. Choose HTTP webhook, configure an HTTPS receiver that accepts POST with application/json, select a manual schedule and save. A receiver inside Docker must be reachable from the simulator container.
3. Review the wire preview and send once. Inspect the captured POST body separately from the response code, headers and any receiver wrapper. Repeat for the other two scenarios and compare the identifying fields in the captured records.

## Azure production deployment

1. Create the custom table `SimulatorEvents_CL` in the lab workspace with TimeGenerated as datetime and SourceProfile, Computer and RawData as strings.
2. Create a direct DCR in the workspace region. Route records through the Custom-SimulatorEvents stream to SimulatorEvents_CL using the default envelope.
3. Grant the sender the Monitoring Metrics Publisher role on this DCR. Confirm the stream spelling and the immutable ID in the deployment output.
4. Check ingestion using a test record before enabling regular delivery. Keep native vendor tables and this custom table separate when comparing parser results.

## Azure simulator testing

1. Open **Log Lab**, select **Amazon GuardDuty** and add one event family. Choose **Azure Logs Ingestion** under collectors.
2. Enter the Azure identifiers and receiver credentials. Select **default** for the payload format to wrap the sample in RawData.
3. Save and send one event. Check delivery history for acceptance, then run the query below in the intended workspace. A successful send alone cannot confirm table ingestion.

## Sample payload and expected output

For **Repeated SSH attempts against EC2**, check `detail.type` and confirm the collector represents the outcome as **detected**. The fixture uses a fixed clock.

```json
{
  "version": "0",
  "id": "11111111-2222-4333-8444-555555555555",
  "source": "aws.guardduty",
  "detail-type": "GuardDuty Finding",
  "account": "123456789012",
  "region": "us-east-1",
  "time": "2026-10-04T12:00:00Z",
  "resources": [
    "arn:aws:guardduty:us-east-1:123456789012:detector/bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb/finding/11111111222243338444555555555555"
  ],
  "detail": {
    "schemaVersion": "2.0",
    "accountId": "123456789012",
    "region": "us-east-1",
    "partition": "aws",
    "id": "11111111222243338444555555555555",
    "arn": "arn:aws:guardduty:us-east-1:123456789012:detector/bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb/finding/11111111222243338444555555555555",
    "type": "UnauthorizedAccess:EC2/SSHBruteForce",
    "title": "Repeated SSH attempts against a lab instance",
    "description": "Repeated SSH attempts against a lab instance on sim-device-01",
    "severity": 5.0,
    "createdAt": "2026-10-04T12:00:00Z",
    "updatedAt": "2026-10-04T12:00:00Z",
    "resource": {
      "resourceType": "Instance",
      "instanceDetails": {
        "instanceId": "i-0123456789abcdef0",
        "instanceType": "t3.small",
        "instanceState": "running",
        "availabilityZone": "us-east-1a",
        "tags": [
          {
            "key": "Name",
            "value": "sim-device-01"
          }
        ],
        "networkInterfaces": [
          {
            "privateIpAddress": "192.0.2.10",
            "networkInterfaceId": "eni-0123456789abcdef0",
            "vpcId": "vpc-0123456789abcdef0"
          }
        ]
      }
    },
    "service": {
      "serviceName": "guardduty",
      "detectorId": "bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb",
      "resourceRole": "TARGET",
      "action": {
        "actionType": "NETWORK_CONNECTION",
        "networkConnectionAction": {
          "connectionDirection": "INBOUND",
          "remoteIpDetails": {
            "ipAddressV4": "198.51.100.20"
          },
          "localPortDetails": {
            "port": 22,
            "portName": "SSH"
          },
          "protocol": "TCP",
          "blocked": false
        }
      },
      "count": 1,
      "archived": false,
      "eventFirstSeen": "2026-10-04T12:00:00Z",
      "eventLastSeen": "2026-10-04T12:00:00Z"
    }
  }
}
```

## Tables and KQL verification

```kusto
SimulatorEvents_CL
| where TimeGenerated > ago(30m) and SourceProfile == "aws-guardduty"
| extend Observed = tostring(parse_json(RawData).detail.type)
| project TimeGenerated, Computer, Observed, RawData
| order by TimeGenerated desc
| take 20
```

## Troubleshooting

If the query is empty, check the workspace, table, stream, time range and delivery history. For a blank Observed column inspect RawData directly for an extra wrapper or a different format. The query assumes the default payload. Network delivery, parsing and rule matches are separate checks.

## Maintenance, credential rotation and rollback

Pause scheduled sends before changing a mapping. Back up the collector configuration and checkpoint. Test a replacement credential with one event, retire the old credential and resume at the saved position. Restore the previous mapping if row counts or field types change unexpectedly.

## Official references

- [Amazon GuardDuty reference 1](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_findings_eventbridge.html)
- [Amazon GuardDuty reference 2](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_Finding.html)
- [Amazon GuardDuty reference 3](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_finding-types-ec2.html)
- [Azure Monitor Logs Ingestion API](https://learn.microsoft.com/en-us/azure/azure-monitor/logs/tutorial-logs-ingestion-portal)
