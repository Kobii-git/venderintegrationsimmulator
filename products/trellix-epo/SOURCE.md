# Trellix ePO (McAfee Endpoint Security)

ePO threat event projection · json, cef

Use an ePO threat events query for endpoint detections. Keep the dotted EPOEvents column names, numeric event ID and UTC detection time. Match the event ID list to the installed endpoint extension.

Scenarios include Infected file detected, Infected file cleaned, Infected file deleted. Check `EPOEvents.ThreatEventID` on the default wire sample.

Synthetic event. CEF is a simulator mapping. Compare the selected fields with a tenant sample.

- [Reference 1](https://support.trellix.com/s/article/KB54677?language=en_US)
- [Reference 2](https://www.elastic.co/docs/reference/integrations/trellix_epo_on_prem)
