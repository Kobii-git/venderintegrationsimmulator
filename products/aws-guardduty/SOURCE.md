# Amazon GuardDuty

EventBridge finding 2.0 · json

Route aws.guardduty events with detail type GuardDuty Finding from the detector region through EventBridge. Keep the outer event ID separate from detail.id. Group repeat occurrences by finding ID and account.

Scenarios include Repeated SSH attempts against EC2, Exposed EC2 port probed, Cryptocurrency domain lookup. Check `detail.type` on the default wire sample.

Synthetic event for collector testing. The simulator sends the sample directly without a live service connection.

- [Reference 1](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_findings_eventbridge.html)
- [Reference 2](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_Finding.html)
- [Reference 3](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_finding-types-ec2.html)
