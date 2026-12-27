# AWS Security Hub CSPM

ASFF 2018-10-08 · json

Enable the required Security Hub CSPM standards and collect ASFF findings in the aggregation region. Unwrap the findings array before delivery. Select ASFF for this comparison because OCSF uses a different schema.

Scenarios include S3 public access check failed, EC2 public IP check failed, Root MFA check passed. Check `Compliance.SecurityControlId` on the default wire sample.

Synthetic event for collector testing. The simulator sends the sample directly without a live service connection.

- [Reference 1](https://docs.aws.amazon.com/securityhub/latest/userguide/asff-required-attributes.html)
