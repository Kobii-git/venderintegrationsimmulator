# Integration Simulator

A self-hosted test console for security engineers building webhook, Syslog, polling API and Azure Monitor integrations. Generate synthetic events, send them to a test collector and inspect what happened on both sides of the connection.

[Install](#quick-start) · [Screenshot tour](docs/SCREENSHOTS.md) · [Source catalog](guides/README.md) · [Releases](https://github.com/Kobii-git/venderintegrationsimmulator/releases)

[![Integration Simulator dashboard showing webhook, Syslog and polling simulations](docs/screenshots/01-dashboard.png)](docs/SCREENSHOTS.md#dashboard)

## Quick start

Start the published **0.9.3** image with Docker 24 or later.

```bash
docker run -d --name integration-simulator \
  --restart unless-stopped \
  -p 127.0.0.1:8080:8080 \
  -v integration-simulator-data:/data \
  ghcr.io/kobii-git/venderintegrationsimmulator:0.9.3
```

Open [http://localhost:8080](http://localhost:8080) on the Docker host. The public image supports Linux AMD64 and ARM64. It includes the web UI, backend, source catalog and SQLite setup. Docker creates the data volume on first run.

1. Open **Generate raw log** and search for **Bitdefender**.
2. Select **Bitdefender GravityZone** and the **Malware quarantined** scenario.
3. Click **Generate raw log**, then copy or download the sample. The generator works without a collector, credentials or a saved simulation.

To send a first event to a test receiver or poll a mock API, follow the [first-run walkthroughs](docs/QUICK_START.md). For Compose, upgrades, backups, source builds and local development, see [Installation and updates](docs/INSTALLATION.md).

## What you can do

The catalog provides **63 vendor products** and **257 scenarios across 67 modules**, including the demo and uploaded-log modules. The [guide index](guides/README.md) lists the supported sources, and the [SIEM source reference](docs/SIEM_SOURCES.md) covers the endpoint, cloud and application profiles added in 0.9.0.

| Function | What you can do |
| --- | --- |
| [Dashboard](docs/SCREENSHOTS.md#dashboard) | Find, filter and operate saved simulations. |
| [Guided setup](docs/SCREENSHOTS.md#guided-setup) | Pick source scenarios, configure a destination, and choose manual, finite or continuous sends. |
| [Raw log generator](docs/SCREENSHOTS.md#raw-log-generator) | Generate, customize, copy or download a vendor-shaped sample without sending it. Formats vary by source. |
| [Event preview](docs/SCREENSHOTS.md#event-preview) | Inspect or edit the generated JSON before sending that exact event. |
| [Delivery history and inspection](docs/SCREENSHOTS.md#delivery-inspection) | Inspect redacted requests and responses, search by correlation ID and replay events. |
| [Mock polling APIs](docs/SCREENSHOTS.md#mock-polling-api) | Exercise a collector against a synthetic API, including the Sophos Central and Okta workflows and optional OAuth2 client credentials. |
| [Inbound request history](docs/SCREENSHOTS.md#inbound-requests) | Inspect collector requests to the mock APIs, including response status and pagination evidence. |
| [Log Lab](docs/SCREENSHOTS.md#log-lab) | Configure simulated devices, independent collectors, event rates and uploaded-log replay. |
| [Azure log uploads](docs/SCREENSHOTS.md#azure-log-uploads) | Validate and preview a file, then send it through Azure Logs Ingestion or the optional Function App relay. |
| [Deployment guides](docs/SCREENSHOTS.md#deployment-guides) | Browse offline guides for vendor deployment and simulator testing, with source-specific samples. |

## Operator and developer docs

| Topic | Documentation |
| --- | --- |
| Installation and maintenance | [Install, update, back up and build](docs/INSTALLATION.md) · [Troubleshooting](docs/TROUBLESHOOTING.md) · [0.9.3 upgrade and rollback](docs/UPGRADE_0.9.3.md) |
| Collectors and delivery | [Transports](docs/TRANSPORTS.md) · [Inbound mock API](docs/INBOUND_MOCK_API.md) · [OAuth2](docs/OAUTH2_CLIENT_CREDENTIALS.md) · [Fault testing](docs/FAULT_TESTING.md) |
| Azure Monitor and Sentinel | [Log Lab](docs/LOG_LAB.md) · [Function App relay](azure/function-relay/README.md) · [Sentinel smoke test](docs/SENTINEL_SMOKE_TEST.md) |
| Extending the simulator | [Architecture](docs/ARCHITECTURE.md) · [Add a product](docs/ADDING_A_PRODUCT.md) · [Export and import](docs/EXPORT_IMPORT.md) · [Contributing](CONTRIBUTING.md) |

## Deployment boundary

Run the simulator on a trusted engineering host. The application has no built-in login or RBAC, and console operators can configure outbound destinations. The Docker quick start binds to loopback. Follow the [protected exposure guide](docs/PUBLIC_EXPOSURE.md) before connecting a remote collector.

Payloads are synthetic. Confirm field mappings and event acceptance against your own parser or Sentinel workspace. See the [security model](docs/SECURITY.md) and [verification status](docs/IMPLEMENTATION_STATUS.md).

## License

Proprietary, all rights reserved unless otherwise specified. See [LICENSE](LICENSE).
