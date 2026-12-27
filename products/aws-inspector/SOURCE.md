# Amazon Inspector

Inspector2 EventBridge projection · json

Route aws.inspector2 events of type Inspector2 Finding in EventBridge. Keep finding status transitions and the resources array. The package and future-dated CVE identifiers here are fictional and timestamps are normalized to ISO UTC.

Scenarios include EC2 package finding opened, Lambda dependency finding suppressed, EC2 package finding closed. Check `detail.status` on the default wire sample.

Fictional package findings with ISO UTC timestamps. Check EventBridge time format before parsing.

- [Reference 1](https://docs.aws.amazon.com/inspector/latest/user/eventbridge-integration.html)
