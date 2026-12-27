"""Source-specific wire records for the SIEM expansion. No live vendor calls."""

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class Event:
    id: str
    name: str
    action: str
    severity: int
    record: dict[str, Any]
    signature: str = ""
    native: tuple[str, ...] = ()
    csv: tuple[str, ...] = ()


@dataclass(frozen=True)
class Source:
    id: str
    name: str
    vendor: str
    product: str
    schema: str
    formats: tuple[str, ...]
    references: tuple[str, ...]
    setup: str
    inspect: str
    events: list[Event]


HOST = "{{ hostname }}"
IP = "{{ device_ip }}"
SRC = "{{ src }}"
DST = "{{ dst }}"
USER = "{{ user }}"
MAIL = USER + "@example.test"
CID = "{{ correlation_id }}"
HEX = "{{ correlation_id | replace('-', '') }}"
UTC = "{{ generated_at_iso[:19] }}Z"
MS = "{{ generated_at_epoch_ms }}"
SEC = "{{ generated_at_epoch_s }}"
DAY = "{{ generated_at_iso[:10] | replace('-', '') }}"
FILE = r"C:\Users" + "\\" + USER + r"\Downloads\lab-sample.txt"
HASH = "a1b2c3d4" * 8
DEVICE = "71b496cf-6e84-48f4-af24-bc3c62b4e72e"
EDR = ("json", "cef")
JSON = ("json",)


def gravityzone(module, **detail):
    endpoint = dict(
        module=module,
        companyId="6043111aaf00000000000001",
        computer_id="6043111aaf00000000000002",
        computer_name=HOST,
        computer_fqdn=HOST + ".example.test",
        computer_ip=IP,
        product_installed="BEST",
    )
    return {
        "jsonrpc": "2.0",
        "method": "addEvents",
        "id": MS,
        "params": {"events": [{**endpoint, **detail}]},
    }


def vision(model, score, severity, indicator, value):
    return dict(
        schemaVersion="1.0",
        id="WB-1-" + DAY + "-" + "{{ correlation_id[:8] }}",
        alertProvider="SAE",
        model=model,
        score=score,
        severity=severity,
        investigationStatus="New",
        createdDateTime=UTC,
        updatedDateTime=UTC,
        impactScope={
            "accountCount": 0,
            "endpointCount": 1,
            "entities": [
                {
                    "entityType": "host",
                    "entityId": DEVICE,
                    "entityValue": {"guid": DEVICE, "name": HOST, "ips": [IP]},
                }
            ],
        },
        indicators=[
            {"id": 1, "type": indicator, "value": value, "relatedEntities": [DEVICE]}
        ],
    )


def eset(kind, **fields):
    return dict(
        event_type=kind,
        source_uuid=DEVICE,
        hostname=HOST,
        ipv4=IP,
        occured="{{ generated_at_eset }}",
        detection_uuid=CID,
        severity="Warning",
        **fields,
    )


def ksc(code):
    processing = code != "GNRL_EV_VIRUS_FOUND"
    params = {"c_er_par2": FILE, "c_er_par6": CID}
    if not processing:
        params.update(c_er_par1=HASH, c_er_par5="Lab.Test.File", c_er_par7=USER)
    return dict(event_type=code, host_name=HOST, host_ip=IP, rise_time=UTC, **params)


def trellix(number, action):
    return {
        "EPOEvents.AutoID": MS,
        "EPOEvents.AnalyzerName": "Trellix Endpoint Security",
        "EPOEvents.AnalyzerDetectionMethod": "On-Access Scan",
        "EPOEvents.DetectedUTC": UTC,
        "EPOEvents.ReceivedUTC": UTC,
        "EPOEvents.TargetHostName": HOST,
        "EPOEvents.TargetUserName": USER,
        "EPOEvents.TargetFileName": FILE,
        "EPOEvents.ThreatName": "Lab-Test-File",
        "EPOEvents.ThreatEventID": number,
        "EPOEvents.ThreatActionTaken": action,
        "EPOEvents.ThreatHandled": number != 1024,
        "EPOEvents.ThreatSeverity": 1 if number == 1024 else 2,
    }


def sep(risk, action):
    return (
        "Security risk found",
        "IP Address: " + IP,
        "Computer name: " + HOST,
        "Source: Auto-Protect scan",
        "Risk name: " + risk,
        "Occurrences: 1",
        FILE,
        "",
        "Actual action: " + action,
        "Requested action: " + action,
        "Secondary action: Left alone",
        "Event time: {{ generated_at_sysmon[:19] }}",
        "User: " + USER,
        "Domain: LAB",
    )


def cisco(event_id, name):
    return dict(
        id=MS,
        timestamp=SEC,
        date=UTC,
        event_type_id=event_id,
        event_type=name,
        connector_guid=DEVICE,
        detection_id=HEX,
        computer=dict(
            connector_guid=DEVICE,
            hostname=HOST,
            external_ip=SRC,
            network_addresses=[{"ip": IP}],
        ),
        file={
            "identity": {"sha256": HASH},
            "file_name": "lab-sample.txt",
            "file_path": FILE,
        },
        threat_name="Lab.Test.File",
    )


def cortex(name, category, action, severity):
    return dict(
        alert_id="{{ generated_at_epoch_ms | string }}",
        external_id=CID,
        detection_timestamp=MS,
        endpoint_id=DEVICE,
        host_name=HOST,
        host_ip=[IP],
        user_name="LAB\\" + USER,
        name=name,
        category=category,
        action=action,
        severity=severity,
        source="XDR Agent",
        action_file_name="lab-sample.txt",
        action_file_sha256=HASH,
    )


def carbon(reason, policy, sev):
    return dict(
        id=CID,
        type="CB_ANALYTICS",
        org_key="ABCD1234",
        severity=sev,
        detection_timestamp=UTC,
        create_time=UTC,
        last_update_time=UTC,
        device_name=HOST,
        device_id=10701,
        device_os="WINDOWS",
        device_internal_ip=IP,
        device_username=USER,
        threat_id=HEX,
        reason=reason,
        policy_applied=policy,
        process_name=FILE,
        process_sha256=HASH,
    )


def defender(number):
    data = {
        "Product Name": "Microsoft Defender Antivirus",
        "Product Version": "4.18.0.0",
    }
    if number == 5007:
        data.update(
            {"Old Value": "Lab policy revision 1", "New Value": "Lab policy revision 2"}
        )
    else:
        data.update(
            {
                "Detection ID": CID,
                "Detection Time": UTC,
                "Threat ID": "2147519003",
                "Threat Name": "Virus:DOS/EICAR_Test_File",
                "Severity Name": "Severe",
                "Path": "file:_" + FILE,
                "Detection User": "LAB\\" + USER,
                "Source Name": "Real-Time Protection",
            }
        )
        if number == 1117:
            data.update(
                {
                    "Action ID": "2",
                    "Action Name": "Quarantine",
                    "Error Code": "0x00000000",
                }
            )
    return dict(
        TimeGenerated=UTC,
        Computer=HOST,
        EventID=number,
        Version=0,
        Level=3 if number == 1116 else 4,
        EventRecordId="{{ random_int(10000, 99999) }}",
        Channel="Microsoft-Windows-Windows Defender/Operational",
        Provider="Microsoft-Windows-Windows Defender",
        EventData=data,
    )


def jamf(rule, filename, level):
    return {
        "input": {
            "eventType": "GPFSEvent",
            "host": {
                "hostname": HOST,
                "ips": [IP],
                "provisioningUDID": DEVICE,
                "serial": "LAB0000001",
            },
            "match": {
                "uuid": CID,
                "name": rule,
                "severity": level,
                "event": {"timestamp": SEC, "path": filename},
                "actions": [{"name": "Report", "parameters": {}}],
            },
            "related": {
                "users": [{"uid": 501, "name": USER}],
                "files": [{"path": filename, "sha256hex": HASH}],
            },
        }
    }


ENDPOINTS = [
    Source(
        "bitdefender-gravityzone",
        "Bitdefender GravityZone",
        "Bitdefender",
        "GravityZone",
        "Event Push JSON-RPC 2.0",
        EDR,
        (
            "https://www.bitdefender.com/business/support/en/77209-135325-push-event-json-rpc-messages.html",
        ),
        "Configure the GravityZone Event Push service for JSON-RPC. Subscribe to antimalware, antiphishing and Advanced Threat Control notifications. Retain the events array when accepting a batch.",
        "params.events[0].module",
        [
            Event(
                "malware-quarantined",
                "Malware quarantined",
                "quarantined",
                8,
                gravityzone(
                    "av",
                    timestamp=UTC,
                    user={"name": USER, "id": "S-1-5-21-100-200-300-1001"},
                    malware_type="file",
                    malware_name="Lab.Test.File",
                    hash=HASH,
                    final_status="quarantined",
                    file_path=FILE,
                    scanEngineType=3,
                ),
                "av",
            ),
            Event(
                "phishing-blocked",
                "Phishing page blocked",
                "blocked",
                6,
                gravityzone(
                    "aph",
                    aph_type="phishing",
                    url="https://signin.example.test/",
                    status="aph_blocked",
                    last_blocked=UTC,
                    count=1,
                ),
                "aph",
            ),
            Event(
                "behavior-blocked",
                "Suspicious behavior blocked",
                "blocked",
                8,
                gravityzone(
                    "avc",
                    exploit_type="AVC Blocked Exploit",
                    exploit_path=FILE,
                    status="avc_blocked",
                    last_blocked=UTC,
                    count=1,
                ),
                "avc",
            ),
        ],
    ),
    Source(
        "trend-vision-one",
        "Trend Micro Vision One (TrendAI)",
        "Trend Micro",
        "Vision One",
        "Workbench alerts v3.0",
        EDR,
        (
            "https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-workbench-alerts",
            "https://www.elastic.co/docs/reference/integrations/trend_micro_vision_one",
        ),
        "Enable read access to Workbench alerts for the Vision One collector. Read the alerts collection and track the update time and alert ID. Compare the model, affected entities and indicators separately from Deep Security syslog.",
        "model",
        [
            Event(
                "ransomware",
                "Ransomware behavior",
                "detected",
                9,
                vision(
                    "Possible ransomware activity", 92, "critical", "file_sha256", HASH
                ),
            ),
            Event(
                "suspicious-login",
                "Suspicious account use",
                "detected",
                6,
                vision("Suspicious user sign-in", 61, "medium", "user_account", USER),
            ),
            Event(
                "network-connection",
                "Suspicious outbound connection",
                "detected",
                8,
                vision("Suspicious network connection", 81, "high", "ip", DST),
            ),
        ],
    ),
    Source(
        "eset-protect",
        "ESET PROTECT",
        "ESET",
        "PROTECT",
        "PROTECT JSON export",
        EDR,
        (
            "https://help.eset.com/protect_cloud/en-US/events-exported-to-json-format.html",
        ),
        "Select JSON for Syslog export in ESET PROTECT. Enable antivirus, firewall and HIPS detections. Preserve the exported spelling of occured and use the console time zone for that field.",
        "event_type",
        [
            Event(
                "threat-cleaned",
                "Antivirus detection cleaned",
                "cleaned",
                6,
                eset(
                    "Threat_Event",
                    threat_name="Lab.Test.File",
                    threat_type="Test file",
                    object_type="File",
                    object_uri="file:///C:/Users/" + USER + "/Downloads/lab-sample.txt",
                    username=USER,
                    scanner_id="Real-time file system protection",
                    action_taken="Cleaned by deleting",
                    threat_handled="true",
                ),
            ),
            Event(
                "firewall-deny",
                "Firewall rule denied traffic",
                "blocked",
                5,
                eset(
                    "FirewallAggregated_Event",
                    event="Communication denied by rule",
                    source_address=SRC,
                    target_address=IP,
                    source_port="{{ spt }}",
                    target_port="{{ dpt }}",
                    protocol="TCP",
                    rule_name="Lab restricted access",
                    aggregate_count="1",
                    action="Blocked",
                    inbound="true",
                    handled="true",
                ),
            ),
            Event(
                "hips-block",
                "HIPS application blocked",
                "blocked",
                7,
                eset(
                    "HIPSAggregated_Event",
                    application=FILE,
                    operation="File write",
                    rule_name="Lab protected files",
                    action="Blocked",
                    handled="true",
                    aggregate_count="1",
                ),
            ),
        ],
    ),
    Source(
        "kaspersky-ksc",
        "Kaspersky Security Center",
        "Kaspersky",
        "Security Center",
        "KSC 16.3 event projection",
        EDR,
        ("https://support.kaspersky.com/help/KSC/16.3/KSCAPI/a00519.html",),
        "Select endpoint threat events in Security Center. Map the event identifier and c_er_par fields from the KSC event export. Correlate processing results by the source UID. This JSON projection omits the proprietary management envelope.",
        "event_type",
        [
            Event(sid, title, action, level, ksc(code), code)
            for sid, title, action, level, code in [
                (
                    "virus-found",
                    "Antivirus detection",
                    "detected",
                    8,
                    "GNRL_EV_VIRUS_FOUND",
                ),
                (
                    "object-quarantined",
                    "Object quarantined",
                    "quarantined",
                    6,
                    "GNRL_EV_OBJECT_QUARANTINED",
                ),
                (
                    "object-deleted",
                    "Object deleted",
                    "deleted",
                    5,
                    "GNRL_EV_OBJECT_DELETED",
                ),
            ]
        ],
    ),
    Source(
        "trellix-epo",
        "Trellix ePO (McAfee Endpoint Security)",
        "Trellix",
        "Endpoint Security",
        "ePO threat event projection",
        EDR,
        (
            "https://support.trellix.com/s/article/KB54677?language=en_US",
            "https://www.elastic.co/docs/reference/integrations/trellix_epo_on_prem",
        ),
        "Use an ePO threat events query for endpoint detections. Keep the dotted EPOEvents column names, numeric event ID and UTC detection time. Match the event ID list to the installed endpoint extension.",
        "EPOEvents.ThreatEventID",
        [
            Event(sid, title, action, level, trellix(code, action), str(code))
            for sid, title, action, level, code in [
                ("infected-file-found", "Infected file detected", "detected", 9, 1024),
                ("infected-file-cleaned", "Infected file cleaned", "cleaned", 6, 1025),
                ("infected-file-deleted", "Infected file deleted", "deleted", 6, 1027),
            ]
        ],
    ),
    Source(
        "symantec-endpoint",
        "Symantec Endpoint Protection",
        "Symantec",
        "Endpoint Protection",
        "SEPM risk log excerpt",
        ("csv", "cef"),
        (
            "https://knowledge.broadcom.com/external/article/155775/exporting-a-log-report-in-sepm-in-csv-fo.html",
            "https://www.elastic.co/docs/reference/integrations/symantec_endpoint",
        ),
        "Enable external logging for risk events in Endpoint Protection Manager. Select a test group and compare the comma-separated Agent Risk Log values. This sample ends at the domain and omits optional trailing fields and the Syslog header.",
        "ninth field (Actual action)",
        [
            Event(sid, title, action, sev, {}, csv=sep(risk, actual))
            for sid, title, action, sev, risk, actual in [
                (
                    "risk-quarantined",
                    "Test file quarantined",
                    "quarantined",
                    6,
                    "Lab.Test.File",
                    "Quarantined",
                ),
                (
                    "risk-deleted",
                    "Reputation risk deleted",
                    "deleted",
                    6,
                    "WS.Reputation.1",
                    "Deleted",
                ),
                (
                    "risk-unresolved",
                    "Risk left unresolved",
                    "failed",
                    9,
                    "Lab.Unresolved",
                    "All actions failed",
                ),
            ]
        ],
    ),
    Source(
        "cisco-secure-endpoint",
        "Cisco Secure Endpoint (AMP)",
        "Cisco",
        "Secure Endpoint",
        "Secure Endpoint Events API v1",
        EDR,
        (
            "https://developer.cisco.com/docs/secure-endpoint/?api_host=api.amp.cisco.com&api_version=v1",
            "https://ciscosecurity-amp-00-integration-workflows.readthedocs-hosted.com/en/latest/amp/ingest_events.html",
        ),
        "Select the Secure Endpoint events feed for the test group. Unpack each data item before mapping the event type ID. Keep the connector GUID distinct from the event and detection identifiers.",
        "event_type",
        [
            Event(sid, title, action, level, cisco(code, title), str(code))
            for sid, title, action, level, code in [
                ("threat-detected", "Threat Detected", "detected", 8, 1090519054),
                (
                    "threat-quarantined",
                    "Threat Quarantined",
                    "quarantined",
                    6,
                    553648143,
                ),
                (
                    "activity-detected",
                    "Malicious Activity Detection",
                    "detected",
                    8,
                    1090519105,
                ),
            ]
        ],
    ),
    Source(
        "cortex-xdr",
        "Palo Alto Cortex XDR",
        "Palo Alto Networks",
        "Cortex XDR",
        "XDR alerts projection",
        EDR,
        ("https://www.elastic.co/docs/reference/integrations/panw_cortex_xdr",),
        "Configure an alerts reader for the tenant region. Extract the alerts array from the XDR API response. Retain detection time in milliseconds and the host IP array. Reconcile the action separately from alert severity.",
        "name",
        [
            Event(
                "malware-prevented",
                "Malware prevented",
                "prevented",
                8,
                cortex("Malware prevention", "Malware", "PREVENTED", "high"),
            ),
            Event(
                "account-activity",
                "Unusual account activity",
                "detected",
                6,
                cortex(
                    "Unusual account activity", "User Activity", "DETECTED", "medium"
                ),
            ),
            Event(
                "script-activity",
                "Suspicious script detected",
                "detected",
                8,
                cortex("Suspicious script", "Execution", "DETECTED", "high"),
            ),
        ],
    ),
    Source(
        "carbon-black-cloud",
        "Carbon Black Cloud",
        "Carbon Black",
        "Cloud",
        "Alerts API v7",
        EDR,
        (
            "https://developer.carbonblack.com/reference/carbon-black-cloud/platform/latest/alerts-api/",
        ),
        "Read the Carbon Black Cloud Alerts v7 search results for the organization key. Filter to CB_ANALYTICS and retain the alert ID, device ID and detection timestamp. Policy application describes a separate outcome from the numeric severity.",
        "reason",
        [
            Event(
                "file-block",
                "Untrusted file blocked",
                "blocked",
                8,
                carbon("Untrusted file was blocked", "APPLIED", 8),
            ),
            Event(
                "unusual-process",
                "Unusual process observed",
                "observed",
                5,
                carbon("Unusual process observed", "NOT_APPLIED", 5),
            ),
            Event(
                "application-denied",
                "Application denied by policy",
                "denied",
                6,
                carbon("Application launch denied by policy", "APPLIED", 6),
            ),
        ],
    ),
    Source(
        "windows-defender-av",
        "Microsoft Defender Antivirus",
        "Microsoft",
        "Defender Antivirus",
        "Windows Defender Operational",
        ("xml", "json", "cef"),
        (
            "https://learn.microsoft.com/en-us/defender-endpoint/troubleshoot-microsoft-defender-antivirus",
        ),
        "Collect the Microsoft-Windows-Windows Defender/Operational channel with Windows Event Forwarding or an Azure Monitor Agent data collection rule. Filter on event IDs 1116, 1117 and 5007. Keep provider and channel in each event.",
        "EventID",
        [
            Event(sid, name, action, level, defender(eid), str(eid))
            for sid, name, action, level, eid in [
                ("threat-detected", "Threat detected", "detected", 8, 1116),
                ("threat-remediated", "Threat quarantined", "quarantined", 6, 1117),
                ("configuration-changed", "Configuration changed", "changed", 3, 5007),
            ]
        ],
    ),
    Source(
        "jamf-protect",
        "Jamf Protect",
        "Jamf",
        "Protect",
        "macOS Protect alert projection",
        EDR,
        (
            "https://learn.jamf.com/r/en-US/jamf-protect-documentation/Analytics",
            "https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/jamf-protect",
        ),
        "Enable Protect analytic reporting for a test Mac plan. Select alerts in the data forwarding configuration. Check the alert version, nested match, host and related arrays before mapping custom analytic names.",
        "input.match.name",
        [
            Event(
                "login-hook",
                "Login hook changed",
                "reported",
                7,
                jamf(
                    "LoginHook", "/Library/Preferences/com.apple.loginwindow.plist", 2
                ),
            ),
            Event(
                "launch-agent",
                "Launch agent changed",
                "reported",
                5,
                jamf("LabLaunchAgent", "/Library/LaunchAgents/test.example.plist", 1),
            ),
            Event(
                "download",
                "Untrusted download observed",
                "reported",
                6,
                jamf("LabDownload", "/Users/" + USER + "/Downloads/lab.zip", 2),
            ),
        ],
    ),
]


ACCOUNT = "123456789012"
REGION = "us-east-1"
INSTANCE = "i-0123456789abcdef0"
VPC = "vpc-0123456789abcdef0"
INSTANCE_ARN = f"arn:aws:ec2:{REGION}:{ACCOUNT}:instance/{INSTANCE}"


def bridge(source, label, detail, resources):
    return {
        "version": "0",
        "id": CID,
        "source": "aws." + source,
        "detail-type": label,
        "account": ACCOUNT,
        "region": REGION,
        "time": UTC,
        "resources": resources,
        "detail": detail,
    }


def guardduty(kind, title, severity, action_type, **action):
    detector = "b" * 32
    arn = f"arn:aws:guardduty:{REGION}:{ACCOUNT}:detector/{detector}/finding/{HEX}"
    instance = {
        "instanceId": INSTANCE,
        "instanceType": "t3.small",
        "instanceState": "running",
        "availabilityZone": REGION + "a",
        "tags": [{"key": "Name", "value": HOST}],
        "networkInterfaces": [
            {
                "privateIpAddress": IP,
                "networkInterfaceId": "eni-0123456789abcdef0",
                "vpcId": VPC,
            }
        ],
    }
    return bridge(
        "guardduty",
        "GuardDuty Finding",
        dict(
            schemaVersion="2.0",
            accountId=ACCOUNT,
            region=REGION,
            partition="aws",
            id=HEX,
            arn=arn,
            type=kind,
            title=title,
            description=title + " on " + HOST,
            severity=severity,
            createdAt=UTC,
            updatedAt=UTC,
            resource={"resourceType": "Instance", "instanceDetails": instance},
            service={
                "serviceName": "guardduty",
                "detectorId": detector,
                "resourceRole": "ACTOR" if action_type == "DNS_REQUEST" else "TARGET",
                "action": {"actionType": action_type, **action},
                "count": 1,
                "archived": False,
                "eventFirstSeen": UTC,
                "eventLastSeen": UTC,
            },
        ),
        [arn],
    )


def security_hub(control, title, status, level, kind, arn):
    return dict(
        SchemaVersion="2018-10-08",
        Id=f"arn:aws:securityhub:{REGION}:{ACCOUNT}:security-control/{control}/finding/{CID}",
        ProductArn=f"arn:aws:securityhub:{REGION}::product/aws/securityhub",
        GeneratorId="security-control/" + control,
        AwsAccountId=ACCOUNT,
        CreatedAt=UTC,
        UpdatedAt=UTC,
        Region=REGION,
        Severity={"Label": level},
        Types=["Software and Configuration Checks/Industry and Regulatory Standards"],
        Title=title,
        Description=title + " for the lab account.",
        RecordState="ACTIVE",
        Compliance={"Status": status, "SecurityControlId": control},
        Workflow={"Status": "RESOLVED" if status == "PASSED" else "NEW"},
        Resources=[{"Type": kind, "Id": arn, "Region": REGION, "Partition": "aws"}],
    )


def waf(action, rule, path):
    acl = f"arn:aws:wafv2:{REGION}:{ACCOUNT}:regional/webacl/Lab/{DEVICE}"
    return dict(
        timestamp=MS,
        formatVersion=1,
        webaclId=acl,
        action=action,
        terminatingRuleId=rule,
        terminatingRuleType="REGULAR",
        terminatingRuleMatchDetails=[],
        httpSourceName="ALB",
        httpSourceId=ACCOUNT + "-app/lab/0123456789abcdef",
        ruleGroupList=[],
        rateBasedRuleList=[],
        nonTerminatingMatchingRules=[],
        httpRequest={
            "clientIp": SRC,
            "country": "US",
            "headers": [{"name": "Host", "value": HOST + ".example.test"}],
            "uri": path,
            "args": "",
            "httpVersion": "HTTP/1.1",
            "httpMethod": "GET",
            "requestId": CID,
        },
    )


def inspector(resource_type, resource_id, status, severity, package):
    title = "Lab package update for " + package
    detail = dict(
        awsAccountId=ACCOUNT,
        findingArn=f"arn:aws:inspector2:{REGION}:{ACCOUNT}:finding/{HEX}",
        firstObservedAt=UTC,
        lastObservedAt=UTC,
        updatedAt=UTC,
        title=title,
        description=title,
        type="PACKAGE_VULNERABILITY",
        severity=severity,
        status=status,
        fixAvailable="YES",
        resources=[
            {
                "type": resource_type,
                "id": resource_id,
                "region": REGION,
                "partition": "aws",
            }
        ],
        packageVulnerabilityDetails={
            "vulnerabilityId": "CVE-2099-0001",
            "source": "NVD",
            "vulnerablePackages": [
                {"name": package, "version": "1.0.0", "fixedInVersion": "1.0.1"}
            ],
        },
    )
    return bridge("inspector2", "Inspector2 Finding", detail, [resource_id])


def resolver(name, rcode, blocked=False):
    record = dict(
        version="1.100000",
        account_id=ACCOUNT,
        region=REGION,
        vpc_id=VPC,
        query_timestamp=UTC,
        query_name=name,
        query_type="A",
        query_class="IN",
        rcode=rcode,
        transport="UDP",
        srcaddr=IP,
        srcport="{{ spt }}",
        srcids={"instance": INSTANCE},
        answers=[{"Rdata": DST, "Type": "A", "Class": "IN"}]
        if rcode == "NOERROR"
        else [],
    )
    if blocked:
        record.update(
            firewall_rule_group_id="rslvr-frg-0123456789abcdef0",
            firewall_rule_action="BLOCK",
            firewall_domain_list_id="rslvr-fdl-0123456789abcdef0",
        )
    return record


def vpc_flow(action, packets, size, seconds):
    traffic = (
        (SRC, DST, "{{ spt }}", "{{ dpt }}", "6", packets, size)
        if action != "-"
        else ("-",) * 7
    )
    return (
        "2",
        ACCOUNT,
        "eni-0123456789abcdef0",
        *traffic,
        "{{ generated_at_epoch_s - " + str(seconds) + " }}",
        SEC,
        action,
        "OK" if action != "-" else "NODATA",
    )


AWS = [
    Source(
        "aws-guardduty",
        "Amazon GuardDuty",
        "Amazon",
        "GuardDuty",
        "EventBridge finding 2.0",
        JSON,
        (
            "https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_findings_eventbridge.html",
            "https://docs.aws.amazon.com/guardduty/latest/APIReference/API_Finding.html",
            "https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_finding-types-ec2.html",
        ),
        "Route aws.guardduty events with detail type GuardDuty Finding from the detector region through EventBridge. Keep the outer event ID separate from detail.id. Group repeat occurrences by finding ID and account.",
        "detail.type",
        [
            Event(
                "ssh-brute-force",
                "Repeated SSH attempts against EC2",
                "detected",
                6,
                guardduty(
                    "UnauthorizedAccess:EC2/SSHBruteForce",
                    "Repeated SSH attempts against a lab instance",
                    5.0,
                    "NETWORK_CONNECTION",
                    networkConnectionAction={
                        "connectionDirection": "INBOUND",
                        "remoteIpDetails": {"ipAddressV4": SRC},
                        "localPortDetails": {"port": 22, "portName": "SSH"},
                        "protocol": "TCP",
                        "blocked": False,
                    },
                ),
            ),
            Event(
                "port-probe",
                "Exposed EC2 port probed",
                "detected",
                3,
                guardduty(
                    "Recon:EC2/PortProbeUnprotectedPort",
                    "Unusual inbound traffic to an exposed port",
                    2.0,
                    "PORT_PROBE",
                    portProbeAction={
                        "blocked": False,
                        "portProbeDetails": [
                            {
                                "remoteIpDetails": {"ipAddressV4": SRC},
                                "localPortDetails": {"port": 443, "portName": "HTTPS"},
                            }
                        ],
                    },
                ),
            ),
            Event(
                "crypto-dns",
                "Cryptocurrency domain lookup",
                "detected",
                8,
                guardduty(
                    "CryptoCurrency:EC2/BitcoinTool.B!DNS",
                    "Instance queried a cryptocurrency domain",
                    8.0,
                    "DNS_REQUEST",
                    dnsRequestAction={
                        "domain": "pool.example.test",
                        "protocol": "UDP",
                        "blocked": False,
                    },
                ),
            ),
        ],
    ),
    Source(
        "aws-security-hub",
        "AWS Security Hub CSPM",
        "Amazon",
        "Security Hub",
        "ASFF 2018-10-08",
        JSON,
        (
            "https://docs.aws.amazon.com/securityhub/latest/userguide/asff-required-attributes.html",
        ),
        "Enable the required Security Hub CSPM standards and collect ASFF findings in the aggregation region. Unwrap the findings array before delivery. Select ASFF for this comparison because OCSF uses a different schema.",
        "Compliance.SecurityControlId",
        [
            Event(
                "s3-public-access",
                "S3 public access check failed",
                "failed",
                8,
                security_hub(
                    "S3.2",
                    "S3 bucket permits public read access",
                    "FAILED",
                    "CRITICAL",
                    "AwsS3Bucket",
                    "arn:aws:s3:::lab-example-test",
                ),
            ),
            Event(
                "ec2-public-ip",
                "EC2 public IP check failed",
                "failed",
                6,
                security_hub(
                    "EC2.9",
                    "EC2 instance has a public IP",
                    "FAILED",
                    "MEDIUM",
                    "AwsEc2Instance",
                    INSTANCE_ARN,
                ),
            ),
            Event(
                "account-mfa",
                "Root MFA check passed",
                "passed",
                2,
                security_hub(
                    "IAM.9",
                    "Root user MFA is enabled",
                    "PASSED",
                    "INFORMATIONAL",
                    "AwsAccount",
                    "AWS::::Account:" + ACCOUNT,
                ),
            ),
        ],
    ),
    Source(
        "aws-vpc-flow",
        "AWS VPC Flow Logs",
        "Amazon",
        "VPC",
        "VPC Flow Logs v2",
        ("native",),
        ("https://docs.aws.amazon.com/vpc/latest/userguide/flow-log-records.html",),
        "Create a flow log on the VPC or interface with the default version 2 field order and ALL traffic. Forward records from CloudWatch Logs or S3. Strip any transport header before splitting the fourteen space-separated fields.",
        "field 13 (action)",
        [
            Event(
                "accept",
                "Accepted TCP flow",
                "accepted",
                2,
                {},
                native=vpc_flow("ACCEPT", "8", "4096", 30),
            ),
            Event(
                "reject",
                "Rejected TCP flow",
                "rejected",
                5,
                {},
                native=vpc_flow("REJECT", "1", "60", 1),
            ),
            Event(
                "no-data",
                "No traffic in interval",
                "no-data",
                1,
                {},
                native=vpc_flow("-", "-", "-", 60),
            ),
        ],
    ),
    Source(
        "aws-waf",
        "AWS WAF",
        "Amazon",
        "WAF",
        "WAF v2 log format 1",
        JSON,
        (
            "https://docs.aws.amazon.com/waf/latest/developerguide/logging-examples.html",
        ),
        "Enable logging for a regional web ACL to CloudWatch Logs, S3 or Firehose. Preserve the terminating rule ID and action. Inspect redaction settings before comparing any request headers.",
        "action",
        [
            Event(
                "allow",
                "Default action allowed request",
                "allowed",
                2,
                waf("ALLOW", "Default_Action", "/home"),
            ),
            Event(
                "block",
                "Rule blocked request",
                "blocked",
                6,
                waf("BLOCK", "LabBlockedSource", "/account"),
            ),
            Event(
                "challenge",
                "Browser challenge required",
                "challenged",
                4,
                {
                    **waf("CHALLENGE", "LabChallenge", "/login"),
                    "challengeResponse": {
                        "responseCode": 202,
                        "failureReason": "TOKEN_MISSING",
                    },
                },
            ),
        ],
    ),
    Source(
        "aws-inspector",
        "Amazon Inspector",
        "Amazon",
        "Inspector",
        "Inspector2 EventBridge projection",
        JSON,
        (
            "https://docs.aws.amazon.com/inspector/latest/user/eventbridge-integration.html",
        ),
        "Route aws.inspector2 events of type Inspector2 Finding in EventBridge. Keep finding status transitions and the resources array. The package and future-dated CVE identifiers here are fictional and timestamps are normalized to ISO UTC.",
        "detail.status",
        [
            Event(
                "ec2-package",
                "EC2 package finding opened",
                "active",
                8,
                inspector(
                    "AWS_EC2_INSTANCE", INSTANCE_ARN, "ACTIVE", "HIGH", "lab-agent"
                ),
            ),
            Event(
                "lambda-package",
                "Lambda dependency finding suppressed",
                "suppressed",
                4,
                inspector(
                    "AWS_LAMBDA_FUNCTION",
                    f"arn:aws:lambda:{REGION}:{ACCOUNT}:function:lab",
                    "SUPPRESSED",
                    "MEDIUM",
                    "lab-runtime",
                ),
            ),
            Event(
                "package-fixed",
                "EC2 package finding closed",
                "closed",
                2,
                inspector(
                    "AWS_EC2_INSTANCE", INSTANCE_ARN, "CLOSED", "HIGH", "lab-agent"
                ),
            ),
        ],
    ),
    Source(
        "aws-route53-resolver",
        "Amazon Route 53 Resolver",
        "Amazon",
        "Route 53 Resolver",
        "Resolver query logs 1.100000",
        JSON,
        (
            "https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver-query-logs-example-json.html",
        ),
        "Associate a Resolver query logging configuration with the lab VPC. Collect query records in the same region and keep DNS Firewall fields when populated. Repeated lookups can be served from cache without another record.",
        "query_name",
        [
            Event(
                "resolved",
                "DNS query answered",
                "resolved",
                2,
                resolver("portal.example.test.", "NOERROR"),
            ),
            Event(
                "nxdomain",
                "Domain not found",
                "nxdomain",
                3,
                resolver("missing.example.test.", "NXDOMAIN"),
            ),
            Event(
                "firewall-block",
                "DNS Firewall block",
                "blocked",
                6,
                resolver("blocked.example.test.", "NXDOMAIN", True),
            ),
        ],
    ),
]


PROJECT = "siem-lab"


def gcp_audit(log, api, method, resource, code=0):
    return {
        "logName": f"projects/{PROJECT}/logs/cloudaudit.googleapis.com%2F" + log,
        "insertId": HEX,
        "timestamp": UTC,
        "severity": "ERROR" if code else "NOTICE",
        "resource": {"type": "project", "labels": {"project_id": PROJECT}},
        "protoPayload": {
            "@type": "type.googleapis.com/google.cloud.audit.AuditLog",
            "authenticationInfo": {"principalEmail": MAIL},
            "requestMetadata": {"callerIp": SRC},
            "serviceName": api + ".googleapis.com",
            "methodName": method,
            "resourceName": resource,
            "status": {"code": code},
        },
    }


def scc(category, provider, path, level):
    return dict(
        name="organizations/123456789/sources/123/locations/global/findings/" + HEX,
        resourceName="//" + provider + ".googleapis.com/" + path,
        state="ACTIVE",
        category=category,
        findingClass="MISCONFIGURATION",
        severity=level,
        eventTime=UTC,
        createTime=UTC,
        sourceProperties={"projectId": PROJECT},
    )


def azure_alert(code, name, intent, severity, status):
    path = "/subscriptions/00000000-0000-4000-8000-000000000001"
    return dict(
        id=path + "/providers/Microsoft.Security/locations/eastus/alerts/" + CID,
        type="Microsoft.Security/Locations/alerts",
        name=CID,
        properties={
            "alertType": code,
            "alertDisplayName": name,
            "severity": severity,
            "status": status,
            "systemAlertId": CID,
            "intent": intent,
            "compromisedEntity": HOST,
            "timeGeneratedUtc": UTC,
            "startTimeUtc": UTC,
            "endTimeUtc": UTC,
            "resourceIdentifiers": [
                {
                    "type": "AzureResource",
                    "azureResourceId": path
                    + "/resourceGroups/lab/providers/Microsoft.Compute/virtualMachines/"
                    + HOST,
                }
            ],
            "entities": [
                {"type": "host", "hostName": HOST},
                {"type": "ip", "address": IP},
            ],
        },
    )


def kube(verb, resource, name, response, reason):
    group = "rbac.authorization.k8s.io" if resource == "rolebindings" else ""
    base = ("/apis/" + group if group else "/api") + "/v1/namespaces/lab/" + resource
    return dict(
        kind="Event",
        apiVersion="audit.k8s.io/v1",
        level="Metadata",
        auditID=CID,
        stage="ResponseComplete",
        requestURI=base if verb == "create" else base + "/" + name,
        verb=verb,
        user={"username": USER, "groups": ["system:authenticated"]},
        sourceIPs=[SRC],
        objectRef={
            "resource": resource,
            "name": name,
            "namespace": "lab",
            "apiGroup": group,
            "apiVersion": "v1",
        },
        responseStatus={"code": response, "reason": reason},
        requestReceivedTimestamp=UTC,
        stageTimestamp=UTC,
    )


CLOUD = [
    Source(
        "gcp-audit",
        "Google Cloud Audit Logs",
        "Google",
        "Cloud Audit Logs",
        "Cloud Logging LogEntry",
        JSON,
        (
            "https://docs.cloud.google.com/iam/docs/audit-logging/examples-service-accounts?hl=en",
        ),
        "Route Admin Activity and required Data Access logs through a Cloud Logging sink. Decode Pub/Sub data before extracting the LogEntry. Verify the principal, caller IP, service and permission result in protoPayload.",
        "protoPayload.methodName",
        [
            Event(
                "iam-policy",
                "Project IAM policy updated",
                "updated",
                6,
                gcp_audit(
                    "activity",
                    "cloudresourcemanager",
                    "SetIamPolicy",
                    "projects/" + PROJECT,
                ),
            ),
            Event(
                "service-account",
                "Service account created",
                "created",
                5,
                gcp_audit(
                    "activity",
                    "iam",
                    "google.iam.admin.v1.CreateServiceAccount",
                    "projects/" + PROJECT,
                ),
            ),
            Event(
                "object-denied",
                "Storage object access denied",
                "denied",
                5,
                gcp_audit(
                    "data_access",
                    "storage",
                    "storage.objects.get",
                    "projects/_/buckets/lab/objects/report.txt",
                    7,
                ),
            ),
        ],
    ),
    Source(
        "gcp-security-command-center",
        "Google Security Command Center",
        "Google",
        "Security Command Center",
        "SCC v2 finding",
        JSON,
        (
            "https://docs.cloud.google.com/security-command-center/docs/reference/rest/v2/folders.sources.locations.findings",
        ),
        "Select active Security Command Center findings for the correct organization and location. Read the finding object in a continuous export or list response. Treat the full finding name as the identifier across sources.",
        "category",
        [
            Event(
                "public-bucket",
                "Public storage bucket",
                "active",
                8,
                scc("PUBLIC_BUCKET", "storage", "lab-bucket", "HIGH"),
            ),
            Event(
                "open-firewall",
                "Open firewall rule",
                "active",
                7,
                scc(
                    "OPEN_FIREWALL",
                    "compute",
                    "projects/siem-lab/global/firewalls/lab",
                    "HIGH",
                ),
            ),
            Event(
                "open-ssh",
                "Unrestricted SSH rule",
                "active",
                6,
                scc(
                    "OPEN_SSH",
                    "compute",
                    "projects/siem-lab/global/firewalls/lab-ssh",
                    "MEDIUM",
                ),
            ),
        ],
    ),
    Source(
        "defender-cloud",
        "Microsoft Defender for Cloud",
        "Microsoft",
        "Defender for Cloud",
        "Security alerts API 2022-01-01",
        JSON,
        (
            "https://learn.microsoft.com/en-us/rest/api/defenderforcloud/alerts/list?view=rest-defenderforcloud-2022-01-01",
        ),
        "Use the Defender for Cloud alerts list for the subscription. Process each resource from value and track the system alert ID and status across updates. Keep the Azure resource identifier for entity resolution.",
        "properties.status",
        [
            Event(
                "test-alert",
                "Antivirus test alert",
                "active",
                3,
                azure_alert(
                    "VM_EICAR", "Antivirus test alert", "Execution", "Low", "Active"
                ),
            ),
            Event(
                "suspicious-process",
                "Suspicious screensaver process",
                "active",
                7,
                azure_alert(
                    "VM_SuspiciousScreenSaver",
                    "Suspicious screensaver process",
                    "Execution",
                    "High",
                    "Active",
                ),
            ),
            Event(
                "alert-dismissed",
                "Test alert dismissed",
                "dismissed",
                1,
                azure_alert(
                    "VM_EICAR", "Antivirus test alert", "Execution", "Low", "Dismissed"
                ),
            ),
        ],
    ),
    Source(
        "kubernetes-audit",
        "Kubernetes Audit",
        "Kubernetes",
        "API server",
        "audit.k8s.io/v1",
        JSON,
        ("https://kubernetes.io/docs/reference/config-api/apiserver-audit.v1/",),
        "Use an API server audit policy or the managed cluster audit category. Capture Metadata at ResponseComplete and retain the audit ID. Extract individual events from any EventList wrapper. Request and response bodies are deliberately omitted.",
        "objectRef.resource",
        [
            Event(
                "pod-create",
                "Pod created",
                "created",
                3,
                kube("create", "pods", "lab-worker", 201, "Created"),
            ),
            Event(
                "secret-denied",
                "Secret read denied",
                "denied",
                6,
                kube("get", "secrets", "lab-example", 403, "Forbidden"),
            ),
            Event(
                "role-binding",
                "Role binding created",
                "created",
                6,
                kube("create", "rolebindings", "lab-reader", 201, "Created"),
            ),
        ],
    ),
]


def workspace(action, kind):
    return {
        "kind": "admin#reports#activity",
        "id": {
            "time": UTC,
            "uniqueQualifier": "{{ generated_at_epoch_ms | string }}",
            "applicationName": "login",
            "customerId": "C00000001",
        },
        "actor": {"email": MAIL, "profileId": "100000000000000000001"},
        "ipAddress": SRC,
        "events": [{"type": kind, "name": action}],
    }


def duo(result, reason):
    return dict(
        txid=CID,
        timestamp=SEC,
        isotimestamp=UTC,
        event_type="authentication",
        factor="duo_push",
        application={"key": "DI000000000000000000", "name": "Lab SSO"},
        user={"key": "DU000000000000000000", "name": USER},
        access_device={"ip": SRC, "hostname": HOST, "os": "Windows"},
        auth_device={"ip": IP, "name": "Lab phone"},
        reason=reason,
        result=result,
    )


def github(action, operation, **fields):
    return {
        "@timestamp": MS,
        "created_at": MS,
        "_document_id": CID,
        "action": action,
        "operation_type": operation,
        "actor": USER,
        "actor_id": 10101,
        "actor_ip": SRC,
        "org": "lab-example",
        "org_id": 1001,
        **fields,
    }


def slack(action, entity):
    user = {"type": "user", "user": {"id": "U01234567", "name": USER, "email": MAIL}}
    return dict(
        id=CID,
        date_create=SEC,
        action=action,
        actor=user,
        entity=entity or user,
        context={
            "location": {"type": "workspace", "id": "T00012345", "name": "Lab"},
            "ip_address": SRC,
            "ua": "Simulator/1.0",
        },
        details={},
    )


def salesforce(status, kind, app):
    return {
        "Id": "0Ya0000{{ correlation_id[:8] }}",
        "UserId": "005000000000001",
        "LoginTime": UTC,
        "LoginType": kind,
        "SourceIp": SRC,
        "Status": status,
        "Application": app,
        "LoginUrl": "lab.example.test",
        "Browser": "Chrome",
        "Platform": "Windows 11",
    }


def jira(summary, kind, name, category):
    return dict(
        id=MS,
        authorAccountId="5ab000000000000000000001",
        category=category,
        created="{{ generated_at_iso[:19] }}.000+0000",
        remoteAddress=SRC,
        summary=summary,
        objectItem={"id": "10001", "name": name, "typeName": kind},
        associatedItems=[],
        changedValues=[],
    )


def box(action, source):
    actor = {"type": "user", "id": "11111111", "name": USER, "login": MAIL}
    return dict(
        type="event",
        event_id=CID,
        event_type=action,
        created_at=UTC,
        recorded_at=UTC,
        created_by=actor,
        ip_address=SRC,
        source=source or actor,
        additional_details={},
    )


def proofpoint(kind):
    common = dict(
        GUID=CID,
        messageID=HEX + "@example.test",
        sender="sender@example.test",
        senderIP=SRC,
    )
    threat = dict(
        classification="PHISH", threatID=HASH, threatStatus="active", threatTime=UTC
    )
    url = "https://mail.example.test/lab"
    if kind.startswith("clicks"):
        data = dict(
            **common,
            **threat,
            id=CID,
            clickIP=IP,
            clickTime=UTC,
            recipient=MAIL,
            url=url,
        )
    else:
        data = dict(
            **common,
            messageTime=UTC,
            recipient=[MAIL],
            subject="Lab notification",
            threatsInfoMap=[dict(**threat, threatType="url", threat=url)],
        )
    return {
        key: [data] if key == kind else []
        for key in (
            "messagesBlocked",
            "messagesDelivered",
            "clicksBlocked",
            "clicksPermitted",
        )
    }


def zoom(event, **extra):
    meeting = dict(
        id="91234567890",
        uuid=CID,
        host_id="LabHost00001",
        type=2,
        topic="Lab review",
        start_time=UTC,
        timezone="UTC",
        **extra,
    )
    return dict(
        event=event,
        event_ts=MS,
        payload={"account_id": "LabAccount001", "object": meeting},
    )


SLACK_FILE = {
    "type": "file",
    "file": {"id": "F01234567", "name": "lab-report.pdf", "title": "Lab report"},
}
APPS = [
    Source(
        "google-workspace",
        "Google Workspace",
        "Google",
        "Workspace",
        "Reports API login activity v1",
        JSON,
        (
            "https://developers.google.com/workspace/admin/reports/v1/appendix/activity/login",
            "https://developers.google.com/workspace/admin/reports/reference/rest/v1/activities",
        ),
        "Use the Admin SDK Reports API with audit read access. Select the login application for the domain, follow page tokens and expand the events array. Match the actor email and uniqueQualifier to the event time.",
        "events[0].name",
        [
            Event(
                "login-success",
                "Successful sign-in",
                "success",
                2,
                workspace("login_success", "login"),
            ),
            Event(
                "login-failure",
                "Failed sign-in",
                "failure",
                5,
                workspace("login_failure", "login"),
            ),
            Event(
                "suspicious-login",
                "Suspicious sign-in",
                "suspicious",
                8,
                workspace("suspicious_login", "account_warning"),
            ),
        ],
    ),
    Source(
        "cisco-duo",
        "Cisco Duo MFA",
        "Cisco",
        "Duo",
        "Admin API authentication logs v2",
        JSON,
        ("https://duo.com/docs/adminapi",),
        "Use a Duo Admin API integration permitted to read logs. Read the authentication log collection for a bounded interval. Track the transaction ID and distinguish the access device from the device receiving the push.",
        "reason",
        [
            Event(
                "push-approved",
                "Push approved",
                "success",
                2,
                duo("success", "user_approved"),
            ),
            Event(
                "push-denied",
                "Push denied",
                "failure",
                6,
                duo("failure", "user_mistake"),
            ),
            Event(
                "fraud-reported",
                "Fraud reported",
                "fraud",
                9,
                duo("fraud", "user_marked_fraud"),
            ),
        ],
    ),
    Source(
        "github-audit",
        "GitHub Enterprise Audit Log",
        "GitHub",
        "Enterprise",
        "Organization audit event",
        JSON,
        (
            "https://docs.github.com/en/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/audit-log-events-for-your-organization",
        ),
        "Use an organization audit log reader or an enterprise audit stream. Select organization and repository actions. Retain the document ID and epoch milliseconds. Actor IP availability depends on the organization policy.",
        "action",
        [
            Event(
                "member-added",
                "Organization member added",
                "added",
                5,
                github("org.add_member", "create", user="new-lab-member", user_id=201),
            ),
            Event(
                "repo-created",
                "Repository created",
                "created",
                3,
                github(
                    "repo.create",
                    "create",
                    repo="lab-example/demo",
                    repo_id=1002,
                    public=False,
                ),
            ),
            Event(
                "repo-deleted",
                "Repository deleted",
                "deleted",
                7,
                github("repo.destroy", "remove", repo="lab-example/demo", repo_id=1002),
            ),
        ],
    ),
    Source(
        "slack-audit",
        "Slack Audit Logs",
        "Slack",
        "Enterprise",
        "Audit Logs API v1",
        JSON,
        (
            "https://docs.slack.dev/admins/audit-logs-api/",
            "https://docs.slack.dev/reference/audit-logs-api/methods-actions-reference/",
        ),
        "Use an enterprise app authorized to read audit logs. Process each entries item and follow the cursor. Map the actor independently of the entity. File actions and user actions have different entity shapes.",
        "action",
        [
            Event("login", "User signed in", "login", 2, slack("user_login", None)),
            Event(
                "file-downloaded",
                "File downloaded",
                "downloaded",
                4,
                slack("file_downloaded", SLACK_FILE),
            ),
            Event(
                "public-link",
                "Public file link created",
                "shared",
                6,
                slack("file_public_link_created", SLACK_FILE),
            ),
        ],
    ),
    Source(
        "salesforce",
        "Salesforce Login History",
        "Salesforce",
        "Salesforce",
        "LoginHistory object",
        JSON,
        (
            "https://developer.salesforce.com/docs/platform/object-reference/references/standard-objects/object-loginhistory.html",
        ),
        "Read the LoginHistory object with an authorized Salesforce integration. Select LoginTime, SourceIp, Application, LoginType, UserId and Status. Page by time and record ID. Check status strings for the selected login method.",
        "Status",
        [
            Event(
                "login-success",
                "Browser sign-in succeeded",
                "success",
                2,
                salesforce("Success", "Application", "Browser"),
            ),
            Event(
                "invalid-password",
                "Invalid password",
                "failure",
                5,
                salesforce("Invalid Password", "Application", "Browser"),
            ),
            Event(
                "login-restricted",
                "Login IP restricted",
                "denied",
                7,
                salesforce("Restricted IP", "Remote Access 2.0", "Lab integration"),
            ),
        ],
    ),
    Source(
        "jira-cloud",
        "Atlassian Jira Cloud",
        "Atlassian",
        "Jira Cloud",
        "REST API v3 audit records",
        JSON,
        (
            "https://developer.atlassian.com/cloud/jira/platform/rest/v3/api-group-audit-records/",
        ),
        "Read the Jira Cloud auditing record endpoint with the required site administration permission. Iterate the records array using offset and limit. Identify the author separately from the object that changed.",
        "summary",
        [
            Event(
                "user-created",
                "User created",
                "created",
                4,
                jira("User created", "USER", USER, "user management"),
            ),
            Event(
                "group-updated",
                "Group membership changed",
                "updated",
                6,
                jira("User added to group", "GROUP", "lab-admins", "group management"),
            ),
            Event(
                "project-deleted",
                "Project deleted",
                "deleted",
                7,
                jira("Project deleted", "PROJECT", "Lab", "projects"),
            ),
        ],
    ),
    Source(
        "box-events",
        "Box Enterprise Events",
        "Box",
        "Enterprise",
        "Enterprise events API v2",
        JSON,
        ("https://developer.box.com/reference/events-resources",),
        "Select the Box enterprise events stream for an authorized administrator. Retain the next stream position and de-duplicate by event ID. Map the source as a user for a login and as a file for a download.",
        "event_type",
        [
            Event("login", "Login successful", "success", 2, box("LOGIN", None)),
            Event(
                "failed-login", "Login failed", "failure", 5, box("FAILED_LOGIN", None)
            ),
            Event(
                "download",
                "File downloaded",
                "downloaded",
                4,
                box(
                    "DOWNLOAD",
                    {"type": "file", "id": "572000001", "name": "lab-report.pdf"},
                ),
            ),
        ],
    ),
    Source(
        "proofpoint-tap",
        "Proofpoint TAP",
        "Proofpoint",
        "Targeted Attack Protection",
        "SIEM API v2",
        JSON,
        (
            "https://help.proofpoint.com/Threat_Insight_Dashboard/API_Documentation/SIEM_API",
        ),
        "Collect the TAP SIEM all-events response for bounded intervals. Expand the four arrays separately and retain the array name to distinguish blocked from permitted activity. Match messages and clicks by GUID.",
        "populated event array",
        [
            Event(
                "message-blocked",
                "Phishing message blocked",
                "blocked",
                6,
                proofpoint("messagesBlocked"),
            ),
            Event(
                "message-delivered",
                "Phishing message delivered",
                "delivered",
                8,
                proofpoint("messagesDelivered"),
            ),
            Event(
                "click-blocked",
                "Link click blocked",
                "blocked",
                7,
                proofpoint("clicksBlocked"),
            ),
        ],
    ),
    Source(
        "zoom",
        "Zoom Meetings",
        "Zoom",
        "Meetings",
        "Meeting webhooks",
        JSON,
        ("https://developers.zoom.us/docs/api/meetings/events/",),
        "Subscribe the Zoom app to meeting start, end and participant join notifications. Validate notification signatures at the production receiver. Use the meeting UUID to group records. A recurring meeting may reuse a numeric ID.",
        "event",
        [
            Event(
                "meeting-started",
                "Meeting started",
                "started",
                2,
                zoom("meeting.started"),
            ),
            Event(
                "participant-joined",
                "Participant joined",
                "joined",
                2,
                zoom(
                    "meeting.participant_joined",
                    participant={
                        "id": "LabUser001",
                        "user_id": "10001",
                        "user_name": USER,
                        "email": MAIL,
                        "join_time": UTC,
                    },
                ),
            ),
            Event(
                "meeting-ended",
                "Meeting ended",
                "ended",
                2,
                zoom("meeting.ended", end_time=UTC, duration=0),
            ),
        ],
    ),
]
