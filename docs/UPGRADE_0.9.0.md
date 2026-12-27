# Release 0.9.0 — 30 new SIEM sources

## What changed

The [source list](SIEM_SOURCES.md) covers 11 endpoint security products, six
AWS services, four additional cloud and Kubernetes sources, and nine identity,
email and business applications. The simulator now includes 63 vendor products
and 257 scenarios across 67 modules. The new sources support outbound HTTP,
Syslog and Azure collector testing. Existing pull APIs remain available.

Use **Find a source** when creating a simulation or a lab. **Generate raw log**
also accepts aliases such as EDR and event terms such as quarantined. The
new modules each have a deployment guide, three scenarios and fixed examples.
Switching lab sources clears the previous scenario filters and restores
**default** when the previous format cannot be used with the new source.

Try **Bitdefender GravityZone** for an antivirus quarantine notification,
**Trend Micro Vision One** for a Workbench alert or **Amazon GuardDuty** for
an EventBridge finding. Deep Security and CloudTrail remain separate options.
Compare the [supported profiles](VENDOR_LOG_REVIEW.md) and new field references
with actual export settings before relying on parsing.

## Upgrade and rollback

Follow the [installation guide](INSTALLATION.md). Pause sends and back up the
whole data volume, including its encryption key, before replacing the image.
Use `ghcr.io/kobii-git/venderintegrationsimmulator:0.9.0` with the same volume,
environment, ports and restart policy. This update introduces no database
migration. Confirm the ready endpoint reports 0.9.0 and preview a saved scenario.

For rollback, pause sends and restore the 0.8.0 image and matching backup.
An older catalog cannot resolve simulations saved with the new product IDs.
Keep the newer volume if you may need to recover those simulations later.

## Verification

The local test suite covers 449 backend tests, 51 frontend tests, 26 browser
workflows, 24 relay tests, 120 guide articles and 280 method pairs. Local
transport, recreation and rollback checks are separate from live vendor and
Sentinel parser acceptance. See the [release workflow](https://github.com/Kobii-git/venderintegrationsimmulator/actions/workflows/verify.yml)
for the published multi-platform build.
