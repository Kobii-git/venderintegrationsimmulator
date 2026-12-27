#!/usr/bin/env bash
set -euo pipefail

trivy_version=0.77.0
case "$(uname -m)" in
  x86_64)
    platform=Linux-64bit
    sha256=c9504e6ff8184b91e8e7266c84ad8538f76347f1e5488e07cb083855883cd9a6
    ;;
  aarch64)
    platform=Linux-ARM64
    sha256=fd74c0251b136a68532f1cdbe38c3a52c2da1b4f11b0b81f643babfbc36ca595
    ;;
  *)
    printf 'Unsupported Trivy runner architecture: %s\n' "$(uname -m)" >&2
    exit 1
    ;;
esac

install_dir=$(mktemp -d "${RUNNER_TEMP:?}/trivy.XXXXXXXX")
archive="trivy_${trivy_version}_${platform}.tar.gz"
(
  cd "$install_dir"
  curl --fail --silent --show-error --location --retry 3 \
    --output "$archive" "https://github.com/aquasecurity/trivy/releases/download/v${trivy_version}/${archive}"
  printf '%s  %s\n' "$sha256" "$archive" | sha256sum --check
  tar -xzf "$archive" trivy
  rm "$archive"
)
printf '%s\n' "$install_dir" >> "${GITHUB_PATH:?}"
