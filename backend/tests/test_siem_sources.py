"""Verify vendor fields independently of the generated snapshots."""

import csv
import json
from datetime import UTC, datetime
from xml.etree import ElementTree

from app.api.deps import get_product_registry
from app.domain.enums import FidelityMode
from app.formats.azure_ingestion import ingestion_record
from app.formats.source import render_source

# A wire discriminator for each family, in the order presented to operators.
EXPECTED = {
    "bitdefender-gravityzone": ("params.events.0.module", ["av", "aph", "avc"]),
    "trend-vision-one": ("severity", ["critical", "medium", "high"]),
    "eset-protect": (
        "event_type",
        ["Threat_Event", "FirewallAggregated_Event", "HIPSAggregated_Event"],
    ),
    "kaspersky-ksc": (
        "event_type",
        ["GNRL_EV_VIRUS_FOUND", "GNRL_EV_OBJECT_QUARANTINED", "GNRL_EV_OBJECT_DELETED"],
    ),
    "trellix-epo": ("EPOEvents.ThreatEventID", [1024, 1025, 1027]),
    "symantec-endpoint": ("csv", ["Quarantined", "Deleted", "All actions failed"]),
    "cisco-secure-endpoint": ("event_type_id", [1090519054, 553648143, 1090519105]),
    "cortex-xdr": ("category", ["Malware", "User Activity", "Execution"]),
    "carbon-black-cloud": ("severity", [8, 5, 6]),
    "windows-defender-av": ("xml", ["1116", "1117", "5007"]),
    "jamf-protect": ("input.match.name", ["LoginHook", "LabLaunchAgent", "LabDownload"]),
    "aws-guardduty": (
        "detail.type",
        [
            "UnauthorizedAccess:EC2/SSHBruteForce",
            "Recon:EC2/PortProbeUnprotectedPort",
            "CryptoCurrency:EC2/BitcoinTool.B!DNS",
        ],
    ),
    "aws-security-hub": ("Compliance.SecurityControlId", ["S3.2", "EC2.9", "IAM.9"]),
    "aws-vpc-flow": ("flow", ["ACCEPT OK", "REJECT OK", "- NODATA"]),
    "aws-waf": ("action", ["ALLOW", "BLOCK", "CHALLENGE"]),
    "aws-inspector": ("detail.status", ["ACTIVE", "SUPPRESSED", "CLOSED"]),
    "aws-route53-resolver": (
        "query_name",
        ["portal.example.test.", "missing.example.test.", "blocked.example.test."],
    ),
    "gcp-audit": (
        "protoPayload.methodName",
        ["SetIamPolicy", "google.iam.admin.v1.CreateServiceAccount", "storage.objects.get"],
    ),
    "gcp-security-command-center": ("category", ["PUBLIC_BUCKET", "OPEN_FIREWALL", "OPEN_SSH"]),
    "defender-cloud": ("properties.status", ["Active", "Active", "Dismissed"]),
    "kubernetes-audit": ("responseStatus.code", [201, 403, 201]),
    "google-workspace": ("events.0.name", ["login_success", "login_failure", "suspicious_login"]),
    "cisco-duo": ("result", ["success", "failure", "fraud"]),
    "github-audit": ("action", ["org.add_member", "repo.create", "repo.destroy"]),
    "slack-audit": ("action", ["user_login", "file_downloaded", "file_public_link_created"]),
    "salesforce": ("Status", ["Success", "Invalid Password", "Restricted IP"]),
    "jira-cloud": ("objectItem.typeName", ["USER", "GROUP", "PROJECT"]),
    "box-events": ("event_type", ["LOGIN", "FAILED_LOGIN", "DOWNLOAD"]),
    "proofpoint-tap": ("arrays", ["messagesBlocked", "messagesDelivered", "clicksBlocked"]),
    "zoom": ("event", ["meeting.started", "meeting.participant_joined", "meeting.ended"]),
}


def discriminator(body, field):
    if field == "xml":
        system = ElementTree.fromstring(body).find("{*}System")
        assert system.findtext("{*}Channel") == "Microsoft-Windows-Windows Defender/Operational"
        return system.findtext("{*}EventID")
    if field == "csv":
        return next(csv.reader([body]))[8].removeprefix("Actual action: ")
    if field == "flow":
        assert len(body.split()) == 14
        return " ".join(body.split()[-2:])
    if field == "arrays":
        populated = [name for name, items in body.items() if items]
        assert len(populated) == 1
        return populated[0]
    if field in body:
        return body[field]
    for part in field.split("."):
        body = body[int(part) if part.isdigit() else part]
    return body


def test_siem_wire_contracts_and_azure_envelopes(products_directory):
    registry = get_product_registry()
    assert len(EXPECTED) == 30
    for pid, (field, expected) in EXPECTED.items():
        manifest = registry.get_manifest(pid)
        assert manifest and {
            "http_webhook",
            "syslog",
            "azure_logs_ingestion",
            "azure_function_app",
        } <= set(manifest.supported_transports)
        for ref, value in zip(manifest.scenarios, expected, strict=True):
            scenario = registry.get_scenario(pid, ref.id)
            payload = registry.renderer.render_scenario(
                scenario,
                fidelity_mode=FidelityMode.VENDOR_ACCURATE,
                correlation_id="12345678-1234-4321-8000-123456789abc",
                overrides={"hostname": "lab-endpoint", "user": "sample"},
                render_time=datetime(2026, 10, 4, 12, tzinfo=UTC),
            )
            body, _ = render_source(payload, "default")
            assert discriminator(body, field) == value, (pid, ref.id)
            row = ingestion_record(payload, "default", pid)
            assert row["Computer"] == "lab-endpoint" and row["SourceProfile"] == pid
            assert "_source_event" not in row["RawData"] and "{{" not in row["RawData"]
            assert (
                json.loads(row["RawData"]) if isinstance(body, dict) else row["RawData"]
            ) == body
            assert render_source(payload, "json")[0]
            if "cef" in manifest.formats:
                common = ingestion_record(payload, "CommonSecurityLog", pid)
                assert common["DeviceAction"] == payload["_source_event"]["action"]
                assert "dvchost=lab-endpoint" in render_source(payload, "cef")[0]
            if pid == "aws-guardduty":
                assert (
                    body["source"] == "aws.guardduty" and body["detail-type"] == "GuardDuty Finding"
                )
                assert isinstance(body["detail"]["severity"], float)
                assert body["detail"]["service"]["action"]["actionType"] in {
                    "DNS_REQUEST",
                    "NETWORK_CONNECTION",
                    "PORT_PROBE",
                }
            if pid == "bitdefender-gravityzone":
                assert body["method"] == "addEvents" and body["jsonrpc"] == "2.0"
                assert body["params"]["events"][0]["computer_name"] == "lab-endpoint"
            if pid in ("aws-waf", "cisco-duo", "zoom", "slack-audit"):
                key = {
                    "aws-waf": "timestamp",
                    "cisco-duo": "timestamp",
                    "zoom": "event_ts",
                    "slack-audit": "date_create",
                }[pid]
                assert body[key] == (1791115200000 if pid in ("aws-waf", "zoom") else 1791115200)
