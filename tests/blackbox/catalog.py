"""Exercise installed profiles against only the disposable Compose receiver."""

import base64
import csv
import gzip
import json
import time
import urllib.request
from collections import Counter
from xml.etree import ElementTree

from workflow import request, wait_for_health

RECEIVER = "http://127.0.0.1:19000/captures"


def captures():
    with urllib.request.urlopen(RECEIVER, timeout=10) as response:
        return json.load(response)


def check_cef_collectors(cases, offset):
    """Exercise the saved Log Lab path when CEF is an alternative to the raw sample."""
    for product, scenario, _ in cases:
        status, saved = request(
            "POST",
            "/simulations",
            {
                "name": f"CEF check {product} {scenario}",
                "product_id": product,
                "scenario_ids": [scenario],
                "fidelity_mode": "vendor_accurate",
                "schedule": {"type": "manual"},
                "targets": [
                    {
                        "id": "cef",
                        "name": "CEF receiver",
                        "payload_format": "cef",
                        "destination": {
                            "transport_id": "syslog",
                            "host": "receiver",
                            "port": 9515,
                            "protocol": "tcp",
                            "format": "raw",
                            "tcp_framing": "newline",
                        },
                    }
                ],
            },
        )
        assert status == 201, (product, scenario, status, saved)
        path = "/simulations/" + saved["id"]
        try:
            status, result = request("POST", path + "/send", {})
            assert status == 200 and result["delivery_success"], (
                product,
                scenario,
                result,
            )
        finally:
            assert request("DELETE", path)[0] == 204
    deadline = time.monotonic() + 5
    while True:
        records = captures()["tcp"][offset:]
        if len(records) >= len(cases) or time.monotonic() >= deadline:
            break
        time.sleep(0.1)
    for (product, scenario, event), received in zip(cases, records, strict=True):
        line = base64.b64decode(received["bytes_base64"]).decode().strip()
        assert line.startswith(
            "CEF:0|" + event["vendor"] + "|" + event["product"] + "|"
        )
        assert f'|{event["signature"]}|' in line, (product, scenario)
        assert f' act={event["action"]} ' in line, (product, scenario)
    print("Additional CEF deliveries verified:", len(cases))


def main():
    wait_for_health()
    status, products = request("GET", "/products")
    assert status == 200 and products
    start = captures()
    expected = {"tcp": [], "http": []}
    alternate_cef = []
    counts = Counter()
    for product in products:
        pid = product["id"]
        status, scenarios = request("GET", f"/products/{pid}/scenarios")
        assert status == 200 and len(scenarios) == product["scenario_count"], pid
        for scenario in scenarios:
            path = f"/products/{pid}/scenarios/{scenario['id']}"
            status, preview = request("POST", path + "/raw", {})
            assert status == 200 and preview["raw_log"].strip(), path
            if "push_webhook" not in (
                scenario["supported_modes"] or product["supported_modes"]
            ):
                counts["pull only"] += 1
                continue
            transport = scenario["default_transport"]
            if transport == "syslog":
                destination = {
                    "transport_id": "syslog",
                    "protocol": "tcp",
                    "host": "receiver",
                    "port": 9515,
                    "format": "raw",
                    "tcp_framing": "newline",
                }
                stream = "tcp"
            else:
                transport = (
                    "cloudflare_logpush"
                    if transport == "cloudflare_logpush"
                    else "http_webhook"
                )
                destination = {
                    "transport_id": transport,
                    "url": "http://receiver:9000/catalog",
                }
                stream = "http"
            status, sent = request(
                "POST",
                path + "/send",
                {
                    "destination": destination,
                    "fidelity_mode": "vendor_accurate",
                },
            )
            assert status == 200 and sent["delivery"]["success"], (
                path,
                status,
                sent.get("error"),
            )
            expected[stream].append(
                (path, transport, preview["content_type"], sent["event"]["payload"])
            )
            counts[transport] += 1
            event = sent["event"]["payload"].get("_source_event")
            if (
                event
                and "cef" in product["formats"]
                and event["default_format"] != "cef"
            ):
                alternate_cef.append((pid, scenario["id"], event))

    received = captures()
    for stream, events in expected.items():
        records = received[stream][len(start.get(stream, [])) :]
        assert len(records) == len(events), (stream, len(records), len(events))
        for (path, transport, content_type, payload), record in zip(events, records):
            data = base64.b64decode(record["bytes_base64"])
            if transport == "cloudflare_logpush":
                data = gzip.decompress(data)
                assert data.endswith(b"\n"), path
            body = data.decode().rstrip("\r\n")
            assert (
                body and "_source_event" not in body and "_syslog_message" not in body
            ), path
            if content_type == "application/json":
                assert json.loads(body) == payload.get("record", payload), path
            elif content_type == "application/xml":
                event = ElementTree.fromstring(body)
                assert event.findtext("{*}System/{*}EventID") == str(
                    payload["record"]["EventID"]
                ), path
            elif "native" in payload or "_syslog_message" in payload:
                assert body == payload.get(
                    "native", payload.get("_syslog_message")
                ), path
            elif payload["_source_event"]["default_format"] == "cef":
                assert body.startswith(
                    "CEF:0|" + payload["_source_event"]["vendor"] + "|"
                ), path
            else:
                assert next(csv.reader([body])) == list(map(str, payload["csv"])), path
    print(
        "Catalog verification:",
        len(products),
        "modules,",
        sum(counts.values()),
        "scenarios,",
        dict(counts),
    )
    check_cef_collectors(alternate_cef, len(received["tcp"]))


if __name__ == "__main__":
    main()
