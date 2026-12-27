# Cisco Secure Endpoint (AMP)

Secure Endpoint Events API v1 · json, cef

Select the Secure Endpoint events feed for the test group. Unpack each data item before mapping the event type ID. Keep the connector GUID distinct from the event and detection identifiers.

Scenarios include Threat Detected, Threat Quarantined, Malicious Activity Detection. Check `event_type` on the default wire sample.

Synthetic event. CEF is a simulator mapping. Compare the selected fields with a tenant sample.

- [Reference 1](https://developer.cisco.com/docs/secure-endpoint/?api_host=api.amp.cisco.com&api_version=v1)
- [Reference 2](https://ciscosecurity-amp-00-integration-workflows.readthedocs-hosted.com/en/latest/amp/ingest_events.html)
