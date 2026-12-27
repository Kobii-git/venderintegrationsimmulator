# Google Cloud Audit Logs

Cloud Logging LogEntry · json

Route Admin Activity and required Data Access logs through a Cloud Logging sink. Decode Pub/Sub data before extracting the LogEntry. Verify the principal, caller IP, service and permission result in protoPayload.

Scenarios include Project IAM policy updated, Service account created, Storage object access denied. Check `protoPayload.methodName` on the default wire sample.

Synthetic event for collector testing. The simulator sends the sample directly without a live service connection.

- [Reference 1](https://docs.cloud.google.com/iam/docs/audit-logging/examples-service-accounts?hl=en)
