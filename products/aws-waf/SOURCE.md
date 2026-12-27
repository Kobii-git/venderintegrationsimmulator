# AWS WAF

WAF v2 log format 1 · json

Enable logging for a regional web ACL to CloudWatch Logs, S3 or Firehose. Preserve the terminating rule ID and action. Inspect redaction settings before comparing any request headers.

Scenarios include Default action allowed request, Rule blocked request, Browser challenge required. Check `action` on the default wire sample.

Synthetic event for collector testing. The simulator sends the sample directly without a live service connection.

- [Reference 1](https://docs.aws.amazon.com/waf/latest/developerguide/logging-examples.html)
