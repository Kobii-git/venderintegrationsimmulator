# Slack Audit Logs

Audit Logs API v1 · json

Use an enterprise app authorized to read audit logs. Process each entries item and follow the cursor. Map the actor independently of the entity. File actions and user actions have different entity shapes.

Scenarios include User signed in, File downloaded, Public file link created. Check `action` on the default wire sample.

Synthetic event for collector testing. The simulator sends the sample directly without a live service connection.

- [Reference 1](https://docs.slack.dev/admins/audit-logs-api/)
- [Reference 2](https://docs.slack.dev/reference/audit-logs-api/methods-actions-reference/)
