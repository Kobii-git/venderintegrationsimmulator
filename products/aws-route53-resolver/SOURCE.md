# Amazon Route 53 Resolver

Resolver query logs 1.100000 · json

Associate a Resolver query logging configuration with the lab VPC. Collect query records in the same region and keep DNS Firewall fields when populated. Repeated lookups can be served from cache without another record.

Scenarios include DNS query answered, Domain not found, DNS Firewall block. Check `query_name` on the default wire sample.

Synthetic event for collector testing. The simulator sends the sample directly without a live service connection.

- [Reference 1](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver-query-logs-example-json.html)
