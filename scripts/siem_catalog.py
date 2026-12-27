"""Generate the SIEM module manifests, source templates and catalog entries."""

import json
from pathlib import Path

import yaml

from siem_sources import APPS, AWS, CLOUD, ENDPOINTS, Source, Event

GROUPS = {
    "Endpoint protection and EDR": ENDPOINTS,
    "AWS": AWS,
    "Cloud and Kubernetes": CLOUD,
    "Identity, email and business apps": APPS,
}


def delivery_note(source: Source) -> str:
    if source.id == "symantec-endpoint":
        return "Abbreviated CSV. JSON and CEF are simulator mappings. Compare the column order with your export."
    if source.id == "aws-vpc-flow":
        return "Space-separated v2 records. JSON is a simulator mapping. Custom AWS field orders differ."
    if source.id == "aws-inspector":
        return "Fictional package findings with ISO UTC timestamps. Check EventBridge time format before parsing."
    if source.id == "kaspersky-ksc":
        return "Simulator JSON and CEF projections of KSC event fields. Verify your export mapping."
    if "cef" in source.formats:
        return "Synthetic event. CEF is a simulator mapping. Compare the selected fields with a tenant sample."
    return "Synthetic event for collector testing. The simulator sends the sample directly without a live service connection."


def body_for(source: Source, event: Event, fields: dict) -> dict:
    logical = {
        "vendor": source.vendor,
        "product": source.product,
        "version": source.schema,
        "name": event.name,
        "family": event.id,
        "signature": event.signature or event.id,
        "action": event.action,
        "severity": event.severity,
        "default_format": source.formats[0],
        "time": "{{ generated_at_iso }}",
        **{key: "{{ " + key + " }}" for key in fields},
    }
    if "cef" in source.formats:
        logical["cef_extensions"] = {
            "externalId": "{{ correlation_id }}",
            "rt": "{{ generated_at_epoch_ms }}",
        }
    result = {"_source_event": logical, "record": event.record}
    if event.csv:
        result["csv"] = list(event.csv)
        result["record"] = {
            "time": "{{ generated_at_iso }}",
            "host": "{{ hostname }}",
            "ip": "{{ device_ip }}",
            "user": "{{ user }}",
            "risk": event.csv[4].removeprefix("Risk name: "),
            "action": event.action,
            "file": event.csv[6],
        }
    if event.native:
        result["native"] = " ".join(event.native)
        names = "version account-id interface-id srcaddr dstaddr srcport dstport protocol packets bytes start end action log-status"
        result["record"] = dict(zip(names.split(), event.native, strict=True))
    return result


def write_profiles(root: Path, fields: dict) -> list[dict]:
    catalog = []
    for category, profiles in GROUPS.items():
        for source in profiles:
            path = root / source.id
            (path / "scenarios").mkdir(exist_ok=True, parents=True)
            note = delivery_note(source)
            formats = list(source.formats)
            refs = list(source.references)
            families = [event.id for event in source.events]
            labels = ", ".join(event.name for event in source.events)
            catalog.append(
                dict(
                    id=source.id,
                    name=source.name,
                    formats=formats,
                    schema_version=source.schema,
                    families=families,
                    references=refs,
                    compatibility=note,
                )
            )
            transports = ["http_webhook", "syslog"]
            if formats[0] in ("native", "csv"):
                transports.reverse()
            manifest = dict(
                id=source.id,
                display_name=source.name,
                version="1.0.0",
                description=f"{category}. {labels}.",
                supported_modes=["push_webhook"],
                supported_transports=transports
                + ["azure_logs_ingestion", "azure_function_app"],
                supported_auth_methods=["none", "basic", "bearer", "api_key_header"],
                formats=formats,
                field_references=refs,
                schema_version=source.schema,
                compatibility=note,
                scenarios=[],
            )
            for event in source.events:
                filename = "scenarios/" + event.id + ".json"
                body = body_for(source, event, fields)
                template = {"content_type": "application/json", "body": body}
                (path / filename).write_text(
                    json.dumps(template, indent=2, ensure_ascii=False) + "\n"
                )
                content = json.dumps(
                    {k: v for k, v in body.items() if k != "_source_event"}
                )
                props = {}
                for name, default in fields.items():
                    prop = dict(default=default)
                    if isinstance(default, int):
                        prop.update(type="integer", minimum=1, maximum=65535)
                    else:
                        prop.update(
                            type="string",
                            minLength=1,
                            maxLength=256,
                            pattern=r"^[^\r\n]*$",
                        )
                    if "{{ " + name + " " not in content:
                        prop["hidden"] = True
                    props[name] = prop
                manifest["scenarios"].append(
                    dict(
                        id=event.id,
                        display_name=event.name,
                        description=f"{event.name} · {source.schema}. Inspect {source.inspect}.",
                        default_transport=transports[0],
                        template=filename,
                        config_schema=dict(
                            type="object", additionalProperties=False, properties=props
                        ),
                        supported_modes=["push_webhook"],
                    )
                )
            (path / "manifest.yaml").write_text(
                yaml.safe_dump(manifest, sort_keys=False, allow_unicode=True)
            )
            (path / "SOURCE.md").write_text(
                f"# {source.name}\n\n{source.schema} · {', '.join(formats)}\n\n{source.setup}\n\n"
                f"Scenarios include {labels}. Check `{source.inspect}` on the default wire sample.\n\n{note}\n\n"
                + "\n".join(
                    f"- [Reference {i}]({url})" for i, url in enumerate(refs, 1)
                )
                + "\n"
            )
    return catalog
