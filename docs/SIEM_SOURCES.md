# 30 additional SIEM sources in 0.9.0

Reviewed 27 December 2026. The 30 additions supply 90 scenarios. Each product
link opens the bundled guide with a wire sample, collection notes, a Sentinel
query and field references. The original 33 products are documented in the
[earlier review](VENDOR_LOG_REVIEW.md).

## How the list was selected

I compared the existing manifests with the [Microsoft Sentinel table and
connector index](https://learn.microsoft.com/en-us/azure/sentinel/sentinel-tables-connectors-reference)
(S), [Google Security Operations parser list](https://docs.cloud.google.com/chronicle/docs/ingestion/parser-list/supported-default-parsers)
(G) and [Elastic integration catalog](https://www.elastic.co/docs/reference/integrations)
(E). I prioritized products represented across multiple catalogs, with additional
weight for endpoint protection, AWS and business applications. I also checked
[AV-Comparatives enterprise test participation](https://av-comparatives.org/business-security-test-august-november-2026/),
[Okta's workplace application research](https://www.okta.com/sites/default/files/2024-04/Okta-2024_Businesses_at_Work.pdf)
and [SIEM source categories in the UserEvidence survey](https://www.sumologic.com/wp-content/uploads/guides-UserEvidence-Report-2026_compressed.pdf#page=15).
The survey supports including identity, cloud audit, applications and infrastructure.
The catalogs provide no comparable global install counts. This is a practical
shortlist for the simulator. Its order does not indicate market share.

The letters below indicate a product family or related collection route found
in that index. For example, the Microsoft catalog includes GKE audit data,
Zoom reports and Trellix endpoint events. These can use a different event feed
from the sample here. The Windows antivirus selection uses the Windows event
channel. An omitted letter means a match was not established in that index.
No connector installation or live parser certification is implied.

## Endpoint protection and EDR

| Product and guide | Catalogs | Default | Three scenarios |
|---|---|---|---|
| [Bitdefender GravityZone](../guides/bitdefender-gravityzone/native.md) | GE | JSON | Malware quarantined, Phishing page blocked, Suspicious behavior blocked |
| [Trend Micro Vision One (TrendAI)](../guides/trend-vision-one/native.md) | SGE | JSON | Ransomware behavior, Suspicious account use, Suspicious outbound connection |
| [ESET PROTECT](../guides/eset-protect/native.md) | SGE | JSON | Antivirus detection cleaned, Firewall rule denied traffic, HIPS application blocked |
| [Kaspersky Security Center](../guides/kaspersky-ksc/native.md) | G | JSON | Antivirus detection, Object quarantined, Object deleted |
| [Trellix ePO (McAfee Endpoint Security)](../guides/trellix-epo/native.md) | SGE | JSON | Infected file detected, Infected file cleaned, Infected file deleted |
| [Symantec Endpoint Protection](../guides/symantec-endpoint/native.md) | GE | CSV | Test file quarantined, Reputation risk deleted, Risk left unresolved |
| [Cisco Secure Endpoint (AMP)](../guides/cisco-secure-endpoint/native.md) | SGE | JSON | Threat Detected, Threat Quarantined, Malicious Activity Detection |
| [Palo Alto Cortex XDR](../guides/cortex-xdr/native.md) | SGE | JSON | Malware prevented, Unusual account activity, Suspicious script detected |
| [Carbon Black Cloud](../guides/carbon-black-cloud/native.md) | SGE | JSON | Untrusted file blocked, Unusual process observed, Application denied by policy |
| [Microsoft Defender Antivirus](../guides/windows-defender-av/native.md) | Windows events | XML | Threat detected, Threat quarantined, Configuration changed |
| [Jamf Protect](../guides/jamf-protect/native.md) | SGE | JSON | Login hook changed, Launch agent changed, Untrusted download observed |

## AWS

| Product and guide | Catalogs | Default | Three scenarios |
|---|---|---|---|
| [Amazon GuardDuty](../guides/aws-guardduty/native.md) | SGE | JSON | Repeated SSH attempts against EC2, Exposed EC2 port probed, Cryptocurrency domain lookup |
| [AWS Security Hub CSPM](../guides/aws-security-hub/native.md) | SGE | JSON | S3 public access check failed, EC2 public IP check failed, Root MFA check passed |
| [AWS VPC Flow Logs](../guides/aws-vpc-flow/native.md) | SGE | NATIVE | Accepted TCP flow, Rejected TCP flow, No traffic in interval |
| [AWS WAF](../guides/aws-waf/native.md) | SGE | JSON | Default action allowed request, Rule blocked request, Browser challenge required |
| [Amazon Inspector](../guides/aws-inspector/native.md) | GE | JSON | EC2 package finding opened, Lambda dependency finding suppressed, EC2 package finding closed |
| [Amazon Route 53 Resolver](../guides/aws-route53-resolver/native.md) | SGE | JSON | DNS query answered, Domain not found, DNS Firewall block |

## Cloud and Kubernetes

| Product and guide | Catalogs | Default | Three scenarios |
|---|---|---|---|
| [Google Cloud Audit Logs](../guides/gcp-audit/native.md) | SGE | JSON | Project IAM policy updated, Service account created, Storage object access denied |
| [Google Security Command Center](../guides/gcp-security-command-center/native.md) | SGE | JSON | Public storage bucket, Open firewall rule, Unrestricted SSH rule |
| [Microsoft Defender for Cloud](../guides/defender-cloud/native.md) | SGE | JSON | Antivirus test alert, Suspicious screensaver process, Test alert dismissed |
| [Kubernetes Audit](../guides/kubernetes-audit/native.md) | SGE | JSON | Pod created, Secret read denied, Role binding created |

## Identity, email and business apps

| Product and guide | Catalogs | Default | Three scenarios |
|---|---|---|---|
| [Google Workspace](../guides/google-workspace/native.md) | SGE | JSON | Successful sign-in, Failed sign-in, Suspicious sign-in |
| [Cisco Duo MFA](../guides/cisco-duo/native.md) | SGE | JSON | Push approved, Push denied, Fraud reported |
| [GitHub Enterprise Audit Log](../guides/github-audit/native.md) | SGE | JSON | Organization member added, Repository created, Repository deleted |
| [Slack Audit Logs](../guides/slack-audit/native.md) | SGE | JSON | User signed in, File downloaded, Public file link created |
| [Salesforce Login History](../guides/salesforce/native.md) | SGE | JSON | Browser sign-in succeeded, Invalid password, Login IP restricted |
| [Atlassian Jira Cloud](../guides/jira-cloud/native.md) | SGE | JSON | User created, Group membership changed, Project deleted |
| [Box Enterprise Events](../guides/box-events/native.md) | SGE | JSON | Login successful, Login failed, File downloaded |
| [Proofpoint TAP](../guides/proofpoint-tap/native.md) | SGE | JSON | Phishing message blocked, Phishing message delivered, Link click blocked |
| [Zoom Meetings](../guides/zoom/native.md) | SGE | JSON | Meeting started, Participant joined, Meeting ended |

## How to use the new sources

1. Open **Generate raw log** and search for a product or an event. Try
   **EDR**, **AWS**, **quarantined** or **GuardDuty**. A preview sends nothing.
2. Select the scenario and compare the synthetic fields with a sanitized
   record from the intended tenant. Check timestamps, nested arrays, result
   codes and the wrapper. For example, GravityZone uses a JSON-RPC batch,
   GuardDuty uses an EventBridge event and Security Hub uses an ASFF finding.
3. In **Log Lab**, select one or more event families. For endpoints select
   **cef** on a Syslog collector for a simulator mapping or **default** for the
   profile's original format. Use a separate target for each output format.
4. For Sentinel custom ingestion select **default** with an Azure Logs Ingestion
   or Function App collector. Follow the [table and DCR setup](SENTINEL_SMOKE_TEST.md).
   Verify the parsed fields in the destination before evaluating detection rules.

These sources generate synthetic outbound events. They do not connect to
customer accounts, perform the actions described in the record, emulate
vendor polling APIs, or register native connectors. Identifiers, alert names,
scores, file hashes, package data and event details are illustrative. CEF and
CommonSecurityLog are optional simulator projections for all 11 endpoint additions.
The Kaspersky and Trellix examples are field projections. The Symantec CSV
sample omits trailing columns. Amazon Inspector uses fictional package data and
ISO UTC timestamps. Bitdefender, Zoom and other webhook forms omit live service
enrollment and signature exchange.

## Local verification

The release exercises all 257 installed scenarios, including the six demo and
upload cases. A local receiver captured 96 default Syslog messages, 145 HTTP
bodies and nine compressed Cloudflare requests. Seven more scenarios exercise
pull-only sources. An additional 60 saved-simulation deliveries exercised
alternate CEF output, including all 33 new endpoint cases. The renderer has
312 fixed-format examples. Field assertions test all 90 additions independently
of those snapshots. A separate browser workflow covers endpoint preview,
AWS search, collector format changes and navigation from a guide.
