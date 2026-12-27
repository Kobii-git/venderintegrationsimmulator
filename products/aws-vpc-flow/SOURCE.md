# AWS VPC Flow Logs

VPC Flow Logs v2 · native

Create a flow log on the VPC or interface with the default version 2 field order and ALL traffic. Forward records from CloudWatch Logs or S3. Strip any transport header before splitting the fourteen space-separated fields.

Scenarios include Accepted TCP flow, Rejected TCP flow, No traffic in interval. Check `field 13 (action)` on the default wire sample.

Space-separated v2 records. JSON is a simulator mapping. Custom AWS field orders differ.

- [Reference 1](https://docs.aws.amazon.com/vpc/latest/userguide/flow-log-records.html)
