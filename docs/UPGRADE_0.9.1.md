# Release 0.9.1

This release documents the public distribution of Integration Simulator. It adds an illustrated tour of the console, first-run walkthroughs for raw logs, webhooks and polling, and installation, backup and rollback instructions. The source catalog and runtime behavior match [0.9.0](UPGRADE_0.9.0.md).

## Upgrade

Pause sends and [back up the complete data volume](INSTALLATION.md#back-up-the-data-volume). Replace the running image with `ghcr.io/kobii-git/venderintegrationsimmulator:0.9.1`, using the previous volume, encryption key, ports and restart policy. Check `/api/v1/ready` for version `0.9.1`, then preview a saved scenario. There is no new database migration.

## Roll back

Follow the [installation guide](INSTALLATION.md#roll-back-to-a-previous-image) using the previous image and its matching backup. Keep the entire backup, including the generated key, with the version that created it.

## Verification

The [release workflow](https://github.com/Kobii-git/venderintegrationsimmulator/actions/workflows/verify.yml) covers the software, Docker and registry publishing checks. For live Sentinel table acceptance or a vendor parser, follow the [Sentinel smoke test](SENTINEL_SMOKE_TEST.md) or the relevant [deployment guide](../guides/README.md).
