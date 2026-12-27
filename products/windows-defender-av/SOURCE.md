# Microsoft Defender Antivirus

Windows Defender Operational · xml, json, cef

Collect the Microsoft-Windows-Windows Defender/Operational channel with Windows Event Forwarding or an Azure Monitor Agent data collection rule. Filter on event IDs 1116, 1117 and 5007. Keep provider and channel in each event.

Scenarios include Threat detected, Threat quarantined, Configuration changed. Check `EventID` on the default wire sample.

Synthetic event. CEF is a simulator mapping. Compare the selected fields with a tenant sample.

- [Reference 1](https://learn.microsoft.com/en-us/defender-endpoint/troubleshoot-microsoft-defender-antivirus)
