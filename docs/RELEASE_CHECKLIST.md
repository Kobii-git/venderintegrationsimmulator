# 0.9.3 release gates

1. Open a pull request against `main` with a new application version and
   matching package, deployment, test and documentation references.
2. Wait for the required simulator checks, CodeQL analyses and Trivy scans to
   pass. For this release, verify the benchmark receivers accept ordinary lab
   events and reject DTDs and oversized messages. A solo maintainer can merge
   with zero approving reviews.
3. Merge the PR. On `main`, GitHub Actions reruns validation, builds and scans
   both native images, and publishes the version, commit and `latest` tags to
   GHCR. Merges without a version bump run CI without publishing a release.
4. Compare the three public manifest digests and verify startup, UI, API and
   persistence on the pulled image. Tag the verified commit as `vX.Y.Z`
   and push the tag. External Sentinel and vendor parser acceptance follows the
   [operator smoke test](SENTINEL_SMOKE_TEST.md).

# 0.9.1 release gates

- Verify the README quick start, first-run walkthroughs, documentation links and
  ten screenshots using a fresh Docker instance with synthetic examples.
- Run software, migration, browser and production-image checks for the release
  version. Confirm the [main workflow](https://github.com/Kobii-git/venderintegrationsimmulator/actions/workflows/verify.yml)
  passes on both Linux AMD64 and ARM64.
- Compare the public version, commit and latest manifest digests, then run
  standalone startup, UI, API and persistence checks on the pulled version.
- Publish the GitHub release with notes, the screenshot tour and the
  standalone Compose file. External Sentinel and vendor parser acceptance
  follow the [operator smoke test](SENTINEL_SMOKE_TEST.md).

# 0.9.0 release gates

- [x] [Source selection, field references and compatibility notes](SIEM_SOURCES.md).
- [x] All 90 new event families and their Azure custom-table envelopes.
- [x] Backend, relay, frontend, dependency and deployment guide checks.
- [x] All 26 browser workflows, 250 default deliveries and 60 alternate CEF deliveries.
- [x] Isolated upgrade, restart, rollback and standalone volume checks.

Confirm the [main build](https://github.com/Kobii-git/venderintegrationsimmulator/actions/workflows/verify.yml),
native AMD64 and ARM64 tests, registry digests and local pulled-image startup
before tagging v0.9.0. [Upgrade and rollback](UPGRADE_0.9.0.md). External
parser and live tenant acceptance are separate operator checks.

# 0.8.0 release gates

- [x] Desktop and mobile setup, log generation, labs, uploads and inspection.
- [x] Frontend lint, types, production build, 50 component tests and 25 Chromium workflows.
- [x] Backend lint, formatting, types, 418 tests and locked dependency checks.
- [x] Relay tests, packaging, guide checks and the [vendor review](VENDOR_LOG_REVIEW.md).
- [x] Production Docker protocols, all push scenarios, upgrade, rollback and standalone persistence.

Verify the [main workflow](https://github.com/Kobii-git/venderintegrationsimmulator/actions/workflows/verify.yml)
including the native builds, matching version, commit and latest image digests
and pulled-image startup before publishing the v0.8.0 tag. See
[upgrade notes](UPGRADE_0.8.0.md). Live tenant and parser checks are separate.

# 0.7.0 release gates

- [x] Modern deployment guides, event preview and inbound request exploration.
- [x] Frontend lint/types/build and 48 component tests.
- [x] 24 real-backend Chromium workflows without retries, including populated
      mobile layouts, keyboard evidence navigation, exact sends and redaction.
- [x] Backend Ruff/mypy, 414 tests, documentation gate and locked dependency audits.
- [x] Migration/rollback and Function App relay regression checks.

Required publishing gates: production Docker protocols/persistence and native
AMD64/ARM64 builds, followed by matching version/commit/latest public manifests
and pulled-image checks. Tag and publish v0.7.0 only after these gates pass.
The [verification workflow](https://github.com/Kobii-git/venderintegrationsimmulator/actions/workflows/verify.yml)
and [release](https://github.com/Kobii-git/venderintegrationsimmulator/releases/tag/v0.7.0)
record completion evidence. See [upgrade notes](UPGRADE_0.7.0.md).
External Sentinel/table/parser acceptance remains a separate environment check.

# 0.6.0 release gates

- [x] Modern console Log Lab, guided uploads, raw generation and monitoring.
- [x] Frontend lint/types/build and 32 component tests, including upload recovery.
- [x] 21 real-backend Chromium workflows without retries, including keyboard
      tabs, paused polling, stale response protection and narrow populated screens.
- [x] Backend Ruff/mypy, 414 tests, documentation gate and locked dependency audits.
- [x] Migration/rollback and Function App relay regression checks.
Required publishing gates: production Docker protocols/persistence and native
AMD64/ARM64 builds, followed by version/commit/latest manifest verification and
pulled-image checks. Tag and publish v0.6.0 only after these gates pass. The
[verification workflow](https://github.com/Kobii-git/venderintegrationsimmulator/actions/workflows/verify.yml)
and [release](https://github.com/Kobii-git/venderintegrationsimmulator/releases/tag/v0.6.0)
record completion evidence.

See [0.6.0 release notes](UPGRADE_0.6.0.md). External Sentinel/table/parser
acceptance remains a separate environment check.

# 0.5.0 release gates

- [x] Modern console navigation, dashboard and guided create/edit workflows.
- [x] Frontend lint/types/build, 24 component tests and locked dependency audit.
- [x] Backend Ruff/mypy, 414 tests, documentation gate and both lock audits.
- [x] 19 real-backend Chromium workflows without retries, including responsive
      navigation, push/Syslog/pull setup, signed URLs and keyboard cancellation.
- [ ] Migration/rollback, production Docker and native AMD64/ARM64 CI gates.
- [ ] Confirm version/commit/latest publication and matching pulled-image checks.
- [ ] Tag and publish v0.5.0 after the required release gates pass.

See [0.5.0 release notes](UPGRADE_0.5.0.md). External Sentinel/table/parser
acceptance remains a separate environment check. Local Docker rebuilds are
limited by a full Docker VM disk; clean CI provides the required container gates.

# 0.4.0 release gates

See [implementation evidence](IMPLEMENTATION_STATUS.md). Source checks, 271 backend tests, 12 frontend tests and seven local Chromium workflows passed. Production/development lock audits report no known vulnerabilities.

- [x] Build and run the production image and Linux amd64/arm64 variants.
- [ ] Run the 15-minute Linux 100-EPS/four-collector benchmark and retain its report.
- [ ] Run the configured Sentinel smoke test and inspect parsed fields.
- [ ] Validate advertised fixtures against installed vendor/Sentinel parser versions.
- [x] Initialize the owner-designated authoritative checkout for `Kobii-git/venderintegrationsimmulator` on `main`.
- [x] Build the local Linux ARM64 image and verify standalone startup, UI/API and persistence.
- [x] Confirm the `main` publication workflow and pulled AMD64/ARM64 image checks.
- [x] Publish the owner-requested source and Docker release after the applicable container gates pass.

On 6 October 2026, [the release workflow](https://github.com/Kobii-git/venderintegrationsimmulator/actions/runs/37515547469)
passed all source, migration, browser, production-image and native AMD64/ARM64 checks.
The public `ghcr.io/kobii-git/venderintegrationsimmulator:0.4.0` image also passed an
anonymous pull and standalone startup/UI/API/persistence checks on the local ARM64 Docker host.
The benchmark and external parser/Sentinel acceptance items above remain separate operator gates.

The older checklist below records prior release work; its checked entries are historical and do not prove 0.4.0 image acceptance.

# 0.3.0 Release Checklist

Run from a clean authoritative checkout with Docker 24+, Compose v2, Python 3.12, and Node 20. Do not
publish while any required gate remains open.

## Release prerequisites

- [ ] The validated 0.2.0 code is in authoritative Git history and its release is published.
- [ ] A retained 0.2.0 image and matching rollback database/key are available.
- [ ] The 0.3.0 changes are transferred to an authoritative checkout without initializing history in
  the unversioned implementation folder.

## Automated gates

- [x] `scripts/verify-backend.sh`: Ruff, formatting, strict mypy, 213 pytest cases, and both audits.
- [x] `scripts/verify-migrations.sh`: 10 clean, legacy, failure-atomicity, backup, and revision 009
  upgrade/downgrade coverage.
- [x] `scripts/verify-frontend.sh`: ESLint, TypeScript, 12 Vitest cases, audit, and production build.
- [x] Six real-backend Chromium workflows, including Sophos and Okta operator flows.
- [x] Clean production image plus HTTP/Syslog/protocol/restart/persistence/migration/canary workflows.
- [x] `scripts/verify-all.sh` passes in the unversioned implementation folder.
- [ ] Repeat `scripts/verify-all.sh` from a clean authoritative checkout.
- [ ] GitHub Actions is green on Python 3.12 and Node 20.

## Compatibility and security

- [x] Unchanged pre-0.3 product manifests load.
- [x] Existing configuration-version-3 simulations start without conversion.
- [x] Export/import round trips cover formats 1.0, 2.0, and 2.1.
- [x] Revision 009 upgrades and downgrades without corrupting existing event history.
- [x] Vendor-option schemas reject invalid and secret-like configuration.
- [x] Authorization, client secrets, issued tokens, cookies, and sensitive structured values are absent
  from logs, database evidence, APIs, exports, errors, and cURL.

## Sophos Central workflow

- [x] Token -> Who-am-I -> first SIEM page -> cursor continuation passes against the real backend.
- [x] Invalid client, scope, bearer, tenant header, cursor, limit, and `from_date` are vendor-shaped.
- [x] Excluded types and the 24-hour filter behave deterministically.
- [x] All five scenarios validate against the shipped event shapes.

## Okta workflow

- [x] SSWS and OAuth System Log authentication pass.
- [x] Raw arrays, filters, ordering, bounded and continuous pagination, empty pages, and Link headers
  match the documented simulator contract.
- [x] Event-hook verification success/malformed/timeout/4xx/5xx cases pass.
- [x] Hook envelope, duplicate/out-of-order behavior, timeout, redirects, and retry policy pass.
- [x] All six scenarios work in their declared pull and push modes.

## UI and documentation

- [x] Split form components preserve preview staleness and existing payload behavior.
- [x] Schema-driven vendor options, endpoint copy controls, and action execution pass component tests.
- [x] Installation, upgrade, security, architecture, vendor, export, and release documents match the
  verified artifact.
- [x] Application, API, frontend, Compose image, and health response report `0.3.0`.

## Rollback and publication

- [ ] Restore the pre-upgrade database and key, start the retained 0.2.0 image, and verify old data.
- [ ] Tag and publish 0.3.0 only after every applicable item above is checked.
