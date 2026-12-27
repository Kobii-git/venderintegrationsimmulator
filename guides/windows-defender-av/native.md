# Microsoft Defender Antivirus collection and testing

Reviewed 2026-12-27 · Windows Defender Operational

## Architecture and connection methods

The default sample is a XML record. Send it to an HTTPS receiver that accepts POST with application/xml or use the Azure Monitor data collection rule (DCR) path below for Microsoft Sentinel. Synthetic event. CEF is a simulator mapping. Compare the selected fields with a tenant sample.

- **Threat detected** (`threat-detected`) uses the outcome `detected`.
- **Threat quarantined** (`threat-remediated`) uses the outcome `quarantined`.
- **Configuration changed** (`configuration-changed`) uses the outcome `changed`.

## Prerequisites and licensing

For real telemetry, confirm that your subscription includes the event families above, the relevant export is enabled and the collector can read it. Restrict the initial scope to one test tenant, group or device. Check clock synchronization and the retention window. The local simulator needs only a receiver you control and permission to send synthetic events there.

## Production deployment

1. Collect the Microsoft-Windows-Windows Defender/Operational channel with Windows Event Forwarding or an Azure Monitor Agent data collection rule. Filter on event IDs 1116, 1117 and 5007. Keep provider and channel in each event.
2. Capture a sanitized record from the test scope. Check the shape around `EventID` and preserve timestamp units, arrays and casing. Compare it with the sample below.
3. Configure the collector to forward the extracted record to an HTTPS receiver that accepts POST with application/xml. Keep the original event for comparison and use a dedicated test index.
4. Confirm one downstream row per expected event. Check the source identity, time and outcome before expanding the collection scope. Review duplicates after a collector restart.

## Authentication and required identifiers

Use a scoped service identity for vendor collection. Keep its credentials on the collector. Use separate test credentials for the receiver if it requires authentication. For Azure, record the tenant ID, client ID, DCR immutable ID, ingestion endpoint and stream. Keep secret values out of screenshots and exports.

## Simulator testing

1. Open **Generate raw log**, select **Microsoft Defender Antivirus** and **Threat detected**, and choose **Vendor payload**. Compare the generated sample with the example below. Times and event identifiers can change on each run.
2. Create a simulation with this product and only the first scenario. Choose HTTP webhook, configure an HTTPS receiver that accepts POST with application/xml, select a manual schedule and save. A receiver inside Docker must be reachable from the simulator container.
3. Review the wire preview and send once. Inspect the captured POST body separately from the response code, headers and any receiver wrapper. For CEF, choose that mapping in Log Lab. Check the vendor, class ID, action and severity at the receiver. Repeat for the other two scenarios and compare the identifying fields in the captured records.

## Azure production deployment

1. Create the custom table `SimulatorEvents_CL` in the lab workspace with TimeGenerated as datetime and SourceProfile, Computer and RawData as strings.
2. Create a direct DCR in the workspace region. Route records through the Custom-SimulatorEvents stream to SimulatorEvents_CL using the default envelope.
3. Grant the sender the Monitoring Metrics Publisher role on this DCR. Confirm the stream spelling and the immutable ID in the deployment output.
4. Check ingestion using a test record before enabling regular delivery. Keep native vendor tables and this custom table separate when comparing parser results.

## Azure simulator testing

1. Open **Log Lab**, select **Microsoft Defender Antivirus** and add one event family. Choose **Azure Logs Ingestion** under collectors.
2. Enter the Azure identifiers and receiver credentials. Select **default** for the payload format to wrap the sample in RawData.
3. Save and send one event. Check delivery history for acceptance, then run the query below in the intended workspace. A successful send alone cannot confirm table ingestion.

## Sample payload and expected output

For **Threat detected**, check `EventID` and confirm the collector represents the outcome as **detected**. The fixture uses a fixed clock.

```xml
<Event xmlns="http://schemas.microsoft.com/win/2004/08/events/event"><System><Provider Name="Microsoft-Windows-Windows Defender" /><EventID>1116</EventID><Version>0</Version><Level>3</Level><TimeCreated SystemTime="2026-10-04T12:00:00Z" /><EventRecordID>93810</EventRecordID><Channel>Microsoft-Windows-Windows Defender/Operational</Channel><Computer>sim-device-01</Computer></System><EventData><Data Name="Product Name">Microsoft Defender Antivirus</Data><Data Name="Product Version">4.18.0.0</Data><Data Name="Detection ID">11111111-2222-4333-8444-555555555555</Data><Data Name="Detection Time">2026-10-04T12:00:00Z</Data><Data Name="Threat ID">2147519003</Data><Data Name="Threat Name">Virus:DOS/EICAR_Test_File</Data><Data Name="Severity Name">Severe</Data><Data Name="Path">file:_C:\Users\labuser\Downloads\lab-sample.txt</Data><Data Name="Detection User">LAB\labuser</Data><Data Name="Source Name">Real-Time Protection</Data></EventData></Event>
```

## Tables and KQL verification

```kusto
SimulatorEvents_CL
| where TimeGenerated > ago(30m) and SourceProfile == "windows-defender-av"
| extend Observed = tostring(parse_xml(RawData).Event.System.EventID)
| project TimeGenerated, Computer, Observed, RawData
| order by TimeGenerated desc
| take 20
```

## Troubleshooting

If the query is empty, check the workspace, table, stream, time range and delivery history. For a blank Observed column inspect RawData directly for an extra wrapper or a different format. The query assumes the default payload. Network delivery, parsing and rule matches are separate checks.

## Maintenance, credential rotation and rollback

Pause scheduled sends before changing a mapping. Back up the collector configuration and checkpoint. Test a replacement credential with one event, retire the old credential and resume at the saved position. Restore the previous mapping if row counts or field types change unexpectedly.

## Official references

- [Microsoft Defender Antivirus reference 1](https://learn.microsoft.com/en-us/defender-endpoint/troubleshoot-microsoft-defender-antivirus)
- [Azure Monitor Logs Ingestion API](https://learn.microsoft.com/en-us/azure/azure-monitor/logs/tutorial-logs-ingestion-portal)
