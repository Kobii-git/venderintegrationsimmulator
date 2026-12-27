# Atlassian Jira Cloud

REST API v3 audit records · json

Read the Jira Cloud auditing record endpoint with the required site administration permission. Iterate the records array using offset and limit. Identify the author separately from the object that changed.

Scenarios include User created, Group membership changed, Project deleted. Check `summary` on the default wire sample.

Synthetic event for collector testing. The simulator sends the sample directly without a live service connection.

- [Reference 1](https://developer.atlassian.com/cloud/jira/platform/rest/v3/api-group-audit-records/)
