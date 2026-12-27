# GitHub Enterprise Audit Log

Organization audit event · json

Use an organization audit log reader or an enterprise audit stream. Select organization and repository actions. Retain the document ID and epoch milliseconds. Actor IP availability depends on the organization policy.

Scenarios include Organization member added, Repository created, Repository deleted. Check `action` on the default wire sample.

Synthetic event for collector testing. The simulator sends the sample directly without a live service connection.

- [Reference 1](https://docs.github.com/en/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/audit-log-events-for-your-organization)
