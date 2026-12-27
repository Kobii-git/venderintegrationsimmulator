# Release 0.9.3

The Log Lab benchmark receivers bind to loopback by default, cap capture
sizes, and reject XML document type declarations. Split-host benchmarks can
select their receiver interface with `--collector-bind`. The manual acceptance
workflow declares read-only repository contents access. There is no database
migration.

Pause sends and [back up the data volume](INSTALLATION.md#back-up-the-data-volume).
Restart with `ghcr.io/kobii-git/venderintegrationsimmulator:0.9.3` and the
existing volume, encryption key, ports and restart policy. Check
`/api/v1/ready` for version `0.9.3`, then preview a saved scenario. To roll
back, redeploy the retained `0.9.2` image using the
[rollback steps](INSTALLATION.md#roll-back-to-a-previous-image).
