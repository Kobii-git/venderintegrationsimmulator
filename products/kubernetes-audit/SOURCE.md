# Kubernetes Audit

audit.k8s.io/v1 · json

Use an API server audit policy or the managed cluster audit category. Capture Metadata at ResponseComplete and retain the audit ID. Extract individual events from any EventList wrapper. Request and response bodies are deliberately omitted.

Scenarios include Pod created, Secret read denied, Role binding created. Check `objectRef.resource` on the default wire sample.

Synthetic event for collector testing. The simulator sends the sample directly without a live service connection.

- [Reference 1](https://kubernetes.io/docs/reference/config-api/apiserver-audit.v1/)
