# Bitdefender GravityZone

Event Push JSON-RPC 2.0 · json, cef

Configure the GravityZone Event Push service for JSON-RPC. Subscribe to antimalware, antiphishing and Advanced Threat Control notifications. Retain the events array when accepting a batch.

Scenarios include Malware quarantined, Phishing page blocked, Suspicious behavior blocked. Check `params.events[0].module` on the default wire sample.

Synthetic event. CEF is a simulator mapping. Compare the selected fields with a tenant sample.

- [Reference 1](https://www.bitdefender.com/business/support/en/77209-135325-push-event-json-rpc-messages.html)
