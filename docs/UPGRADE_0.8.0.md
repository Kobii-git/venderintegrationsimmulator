# Release 0.8.0 — Simpler setup and reviewed log formats

## Operator changes

The empty dashboard separates creating a simulation, generating a sample,
building a lab and uploading a file. The desktop navigation stays in one
sidebar. On phones use **Menu**. Selecting a scenario shows a count, and
the first selection in a new simulation suggests its transport. The
connection step now uses the Azure editor for a DCE or Function App relay.
The review screen omits credentials. Saving a configuration sends no events.
The explicit test record button does send a record.

New guided simulations default to **Vendor payload**. To include diagnostics
where supported, expand **Sample values & advanced options** and change
**Fidelity mode**. Existing saved settings and API defaults remain unchanged.
Use **Generate raw log** to see compatibility notes and available field
references, or **Log Lab** to choose collector formats. Expand **Uploaded log
replay** to use a file.

## Before upgrading

Back up the full data volume, including its key, and pause any planned sends.
There is no database schema change. Follow the [installation instructions](INSTALLATION.md)
with image `ghcr.io/kobii-git/venderintegrationsimmulator:0.8.0`. Verify the
version in the sidebar and preview a new sample for each active integration
before restarting scheduled delivery. To roll back, use the previous image
with the matching backup. Do not remove the data volume.

Previously recorded and uploaded bytes are unchanged. Newly generated events
use updated templates, including CloudTrail 1.11, Windows event versions,
FortiGate nanosecond timestamps, Sophos event categories, CEF actions,
and Okta event hook entries. Check any rules relying on old fields or units.
The [vendor review](VENDOR_LOG_REVIEW.md) details all 33 products, the synthetic
formats and the remaining tenant checks. No live vendor or Sentinel parser
acceptance is implied.

## Deployment and security

The Docker command disables Uvicorn request access logs and uses Uvicorn's
default forwarded-header trust settings. If using a reverse proxy, configure
`FORWARDED_ALLOW_IPS` inside the container for the actual trusted proxy
addresses only. Check externally generated pagination links and ensure proxy
logs omit sensitive request values. The browser policy disallows embedding
the console in frames. Keep the service on loopback or behind a protected
gateway. There is no built-in user authentication. See [Security](SECURITY.md).

## Verification

Local checks cover 418 backend tests, 50 component tests, 25 Chromium
workflows, 24 relay tests, locked dependencies, 90 articles, 220 method pairs,
protocol delivery, migrations, rollback and standalone volume reuse.
The [release workflow](https://github.com/Kobii-git/venderintegrationsimmulator/actions/workflows/verify.yml)
records the separate publication and native image checks.
