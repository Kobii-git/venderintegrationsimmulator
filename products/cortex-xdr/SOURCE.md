# Palo Alto Cortex XDR

XDR alerts projection · json, cef

Configure an alerts reader for the tenant region. Extract the alerts array from the XDR API response. Retain detection time in milliseconds and the host IP array. Reconcile the action separately from alert severity.

Scenarios include Malware prevented, Unusual account activity, Suspicious script detected. Check `name` on the default wire sample.

Synthetic event. CEF is a simulator mapping. Compare the selected fields with a tenant sample.

- [Reference 1](https://www.elastic.co/docs/reference/integrations/panw_cortex_xdr)
