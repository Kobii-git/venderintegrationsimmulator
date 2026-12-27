# Vendor log review for 0.8.0

Reviewed on 27 December 2026. The simulator produces synthetic records. It does
not reproduce every field, tenant option, device version or connector. Use the
profile name and field references displayed in **Generate raw log** to identify
what you are testing. The version in an individual product profile describes its
format baseline. It is independent of the application release.

## What was checked

The installed manifests contain **167 scenarios in 37 modules**. Of these,
161 are vendor scenarios across 33 products. The other six cover HTTP, Syslog,
a mock pull API and uploaded records. Only manifest entries are active.

- The raw API produced non-empty samples for every scenario, with JSON and XML
  parsed where applicable. The catalog tests compare 186 format-specific
  examples with deterministic renders for 32 profiles. These snapshots detect
  changes to our renderer. They are generated locally and carry no vendor certification.
- The Compose receiver captured **160 push scenarios** using the public send
  endpoint. They comprised 90 TCP Syslog records, 61 HTTP bodies and nine
  compressed Cloudflare Logpush deliveries. The uploaded-record placeholder
  used HTTP. No tenant or real Azure endpoint was used. Tests check transport
  framing and selected format properties, including the contents of the Okta
  hook. They do not exercise every possible combination of format and transport.
- Seven pull-only scenarios belong to the mock pull API and Sophos Central.
  Separate workflow tests exercise polling, authentication and pagination.
  The remaining polling-capable products can also send push events.
- References below cover documented fields, formats or collection workflows.
  Where a reference describes configuration only, the corresponding row
  explicitly limits the conclusion. The review does not establish a match
  to every vendor's latest firmware or a live Sentinel parser.

## Findings by product

| Product and reference | Scenarios | Findings and limits |
|---|---:|---|
| [Aruba ClearPass](https://arubanetworking.hpe.com/techdocs/ClearPass/6.11/PolicyManager/Content/CPPM_UserGuide/Admin/SyslogExportFilters_main.htm) | 3 | Corrected the TACACS service label in CEF. Compare RADIUS, TACACS and policy fields with the configured export filter. |
| [AWS CloudTrail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-event-reference-record-contents.html) | 3 | Updated to eventVersion 1.11, UTC event time, readOnly, console MFA metadata and separate IAM and EC2 request/response examples. These are individual management events. AWS services can still emit older minor versions. |
| [Azure Activity](https://learn.microsoft.com/en-us/azure/azure-monitor/platform/activity-log-schema) | 3 | Matched role assignment resource IDs to the role operation. Administrative and policy examples use a subset of exported fields. REST and resource log representations differ. |
| [Check Point](https://sc1.checkpoint.com/documents/R82/WebAdminGuides/EN/CP_R82_LoggingAndMonitoring_AdminGuide/CP_R82_LoggingAndMonitoring_AdminGuide.pdf) | 4 | R81-style CEF mapping with synthetic rule and class values. Confirm field mappings for the deployed Log Exporter and blades. |
| [Cisco ASA](https://www.cisco.com/c/en/us/td/docs/security/asa/syslog/asa-syslog.html) | 5 | Connection, ACL, translation, VPN and AAA messages retain ASA identifiers. Text and optional fields vary by release. |
| [Cisco FTD](https://www.cisco.com/c/en/us/td/docs/security/firepower/Syslogs/fptd_syslog_guide/security-event-syslog-messages.html) | 4 | Connection and VPN use device messages. Intrusion and malware use abbreviated security event records. Validate configured fields and event priorities. |
| [Cisco IOS XE](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/17_xe/syslogs/17-5-x/b-system-message-guide-17-5-x.html) | 4 | Interface, ACL, login and configuration examples retain facility, severity and mnemonic. Controller and platform variants need samples. |
| [Cisco Umbrella](https://www.cisco.com/c/en/us/support/docs/security/umbrella/224937-guide-to-centralized-umbrella-log.pdf) | 3 | Separated DNS, proxy and firewall JSON fields and updated CSV timestamps. JSON is a simulator mapping. The public collection guide does not establish the tenant's exact S3 log version or CSV width. |
| [Cloudflare](https://developers.cloudflare.com/logs/logpush/logpush-job/datasets/) | 9 | Compared the dataset families and verified gzip NDJSON delivery. Actual field lists and timestamp options depend on the job and plan. |
| [CrowdStrike Falcon](https://www.crowdstrike.com/content/dam/crowdstrike/www/en-us/wp/2022/12/CrowdStrike-Falcon-Event-Streams-Add-on-Guide-v3.pdf) | 3 | Replaced a random timestamp string with numeric event time in milliseconds. Separated containment audit data from detection details. [Event example](https://www.elastic.co/blog/getting-started-adding-new-security-data-source-in-elastic-siem) supports the timestamp convention. Check the exact event name and CEF profile against your connector. |
| [Microsoft Defender XDR](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) | 4 | Corrected the [identity logon ReportId](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-identitylogonevents-table) type. The four records are projections of hunting tables. |
| [Microsoft Entra ID](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/signinlogs) | 3 | Sign-in and audit fields follow Azure Monitor projections. [Provisioning](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/aadprovisioninglogs) now uses ProvisioningAction, ProvisioningStatusInfo and string identity data. |
| [F5 BIG-IP](https://techdocs.f5.com/en-us/bigip-17-1-0/big-ip-asm-implementations/logging-application-security-events.html) | 3 | Aligned CommonSecurityLog actions to CEF. Validate the ASM logging profile, escaping and administration fields on a device. |
| [Fortinet FortiGate](https://docs.fortinet.com/document/fortigate/7.6.0/fortios-log-message-reference/357866/log-message-fields) | 12 | Replaced fixed or missing generated times with UTC date, time and nanosecond eventtime. Matched the generated CEF class IDs to native log IDs. Kept the 7.4 baseline. Log IDs and optional fields need firmware-specific confirmation. |
| [Infoblox NIOS](https://docs.infoblox.com/download/attachments/15433773/Infoblox_NIOS_9.0.x_Documentation.pdf) | 3 | BIND and DHCP text covers query, lease and response policy. Prefix and category selection depend on appliance configuration. |
| [Juniper SRX](https://apps.juniper.net/syslog-explorer/?msg=RT_FLOW_SESSION_CREATE&rel=25.4R1&sw=Junos+OS) | 5 | Session and deny examples use RT_FLOW text alongside VPN and commit messages. They omit optional structured data. Select a matching syslog format before testing. |
| [Linux and OpenSSH](https://man.openbsd.org/sshd.8) | 6 | Conventional authentication, sudo, kernel and systemd text. Daemon names, PAM details and journal metadata vary by distribution and OpenSSH build. |
| [Microsoft 365](https://learn.microsoft.com/en-us/office/office-365-management-api/office-365-management-activity-api-schema) | 3 | Added UserKey to the common audit fields. Reviewed Exchange, SharePoint and Teams record types. Workload-specific details remain abbreviated. |
| [Mimecast](https://developer.services.mimecast.com/siem-tutorial-cg) | 9 | Reviewed mail flow and protection families. Tests cover API 2.0 authentication, batch ordering, checkpoint and compressed download behavior. Check licensed log types against the tenant. |
| [NetScaler](https://docs.netscaler.com/us/en/citrix-adc/current-release/application-firewall/policies/auditing-policies.html) | 4 | Matched the CEF WAF action to the blocked request. Access, authentication and command text are illustrative. Confirm audit policy and format. |
| [Okta System Log](https://developer.okta.com/docs/api/openapi/okta-management/management/tags/systemlog) | 11 | Corrected targets by event family. The five generated [hook](https://developer.okta.com/docs/concepts/event-hooks/) scenarios now place the event directly in data.events, without internal routing metadata. Check production hook eligibility and subscriptions separately. |
| [Palo Alto Networks](https://docs.paloaltonetworks.com/ngfw/administration/monitoring/use-syslog-for-monitoring/syslog-field-descriptions/traffic-log-fields) | 5 | Updated CSV timestamps and aligned threat and URL actions with CEF. The PAN-OS 11.1 examples omit trailing columns. Check the collector's expected field count and custom format. |
| [SentinelOne](https://www.elastic.co/docs/reference/integrations/sentinel_one) | 3 | Public connector guidance supports the event families. The full Management API schema for this tenant was unavailable. Treat the shared threat, alert and activity objects as illustrative. |
| [SonicWall](https://www.sonicwall.com/support/technical-documentation/docs/sonicos8-log-events/Content/Introduction/traffic-report-syslogs.htm) | 4 | Retained SonicOS 7-style key/value examples. Check event numbers and the selected export format against the installed build before using SonicOS 8 rules. |
| [Sophos Central](https://developer.sophos.com/siem-api-schemas/) | 9 | Matched the four generated SIEM event types, groups and uppercase severity values to the event schema. The five polling examples exercise discovery and cursor behavior. |
| [Sophos Firewall](https://docs.sophos.com/nsg/sophos-firewall/22.0/syslog/index.html) | 5 | Corrected IDP signature, web filtering and authentication IDs and classifications. The 19.5 baseline uses legacy fields. Newer standard and device-specific output differ. |
| [Trend Micro](https://help.deepsecurity.trendmicro.com/20_0/on-premise/event-syslog-message-formats.html) | 3 | Aligned CommonSecurityLog actions with CEF for integrity, malware and IPS. Compare rule IDs and custom extensions with Deep Security configuration. |
| [UpGuard](https://help.upguard.com/en/articles/4205928-how-to-integrate-upguard-with-other-services-using-webhooks) | 5 | The score threshold example has a documented type. Vendor score, data leak, identity breach and vulnerability variations need tenant examples. Custom webhook templates can change the entire body. |
| [VMware ESXi](https://knowledge.broadcom.com/external/article/323605/after-upgrading-the-esxi-hosts-to-the-vs.html) | 3 | Hostd-style logins, tasks and VM events use short text. Confirm the host build, forwarding prefix and service log with a host sample. |
| [WatchGuard](https://www.watchguard.com/help/docs/help-center/en-US/Content/en-US/Fireware/logging/read_log-msg.html) | 5 | Updated allow and deny samples to the shared 3000-0148 ID used from Fireware 12.10.3, with separate return codes. Proxy, VPN and authentication examples remain abbreviated. |
| [Windows Security](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4769) | 7 | Set [4624](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4624) and updated 4769 to version 2. Added ticket metadata and corrected [4740](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4740) caller representation. Patch levels and audit policy matter. |
| [Windows Sysmon](https://github.com/microsoft/SysmonCommon/blob/main/manifest.xml) | 4 | Matched event versions for IDs 1, 3, 11 and 22 and changed UtcTime formatting. Confirm the installed manifest and enabled rules. |
| [Zscaler](https://help.zscaler.com/zia/nss-feed-output-format) | 4 | Aligned CEF and CSV actions. The administrator, DNS, firewall and web feed templates are configurable. Obtain a sample for each configured feed. |

## Acceptance in a deployment

Compare a sanitized native sample with **Generate raw log**, then inspect the
saved collector's wire preview. Check field names and types, event time and units,
IDs, action, CSV order and quoting, and transport framing. Use an isolated
collector and the [Sentinel smoke test](SENTINEL_SMOKE_TEST.md) to confirm the
destination table, row count, parsed fields and ingestion delay. Record the
firmware or API version, export settings and parser build alongside the outcome.
An HTTP success or a successful socket write is only a transport result.
