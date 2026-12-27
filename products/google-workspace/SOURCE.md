# Google Workspace

Reports API login activity v1 · json

Use the Admin SDK Reports API with audit read access. Select the login application for the domain, follow page tokens and expand the events array. Match the actor email and uniqueQualifier to the event time.

Scenarios include Successful sign-in, Failed sign-in, Suspicious sign-in. Check `events[0].name` on the default wire sample.

Synthetic event for collector testing. The simulator sends the sample directly without a live service connection.

- [Reference 1](https://developers.google.com/workspace/admin/reports/v1/appendix/activity/login)
- [Reference 2](https://developers.google.com/workspace/admin/reports/reference/rest/v1/activities)
