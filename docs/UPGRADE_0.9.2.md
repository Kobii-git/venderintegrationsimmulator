# Release 0.9.2

This maintenance release adds CodeQL for GitHub Actions, Python and
JavaScript/TypeScript, plus Trivy scans of the source and production images.
Releases now flow through pull requests and publish after validation on `main`.
There is no database migration.

Pause sends and [back up the data volume](INSTALLATION.md#back-up-the-data-volume).
Restart with `ghcr.io/kobii-git/venderintegrationsimmulator:0.9.2` and the
existing volume, encryption key, ports and restart policy. Check
`/api/v1/ready` for version `0.9.2`, then preview a saved scenario. To roll
back, redeploy the retained `0.9.1` image using the
[rollback steps](INSTALLATION.md#roll-back-to-a-previous-image).
