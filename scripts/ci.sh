#!/usr/bin/env bash
#
# ci.sh - canonical CI entrypoint for AWBMS.
#
# The same script runs locally and in GitHub Actions
# (.github/workflows/verification.yml), so a local run and a hosted run
# execute one path. The workflow keeps only what is runner-specific:
# checkout actions, the PostgreSQL service container, the Bun setup action,
# the cargo-deny/cargo-audit install action and artifact uploads.
#
# Usage: scripts/ci.sh <job>
#
#   toolchain     install and select the pinned Rust toolchain
#   verify        job vg03-vg04: Rust + PostgreSQL verification
#   supply-chain  job supply-chain: cargo-deny + cargo-audit (RustSec)
#   live-db       job vg01-live-awcms-db: live AWCMS PostgreSQL introspection
#   all           toolchain, verify, supply-chain, live-db
#
# Prerequisites (provided by the workflow in CI; provide them yourself locally):
#   verify        PostgreSQL reachable through ADMIN_DATABASE_URL and
#                 AWBMS_TEST_DATABASE_URL (synthetic fixture credentials only);
#                 pinned sources checked out at .legacy/awcms and
#                 .legacy/awcms-astro (refs pinned in verification.yml).
#   supply-chain  cargo-deny and cargo-audit at the pinned versions below.
#   live-db       bun, a PostgreSQL superuser URL in ADMIN_DATABASE_URL,
#                 OWNER_DATABASE_URL and TARGET_ADMIN_DATABASE_URL, and
#                 .legacy/awcms.
#
# Exit status: 0 when every selected step passes; non-zero on the first failure.
# A step that cannot run because a prerequisite is missing fails loudly; it is
# never skipped silently.

set -euo pipefail

RUST_TOOLCHAIN="1.98.0"
# Keep in sync with the `tool:` input of the install action in verification.yml.
# A mismatch fails the supply-chain job (fail loud, not drift).
CARGO_DENY_VERSION="0.22.0"
CARGO_AUDIT_VERSION="0.23.0"

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

# Evidence directories. The workflow uploads these paths as artifacts.
VG01_OUT_A="/tmp/vg01-a"
VG01_OUT_B="/tmp/vg01-b"
VG01_LIVE_OUT="/tmp/vg01-live"

log_group() {
  if [[ "${GITHUB_ACTIONS:-}" == "true" ]]; then
    echo "::group::$1"
  else
    echo "==> $1"
  fi
}

log_endgroup() {
  if [[ "${GITHUB_ACTIONS:-}" == "true" ]]; then
    echo "::endgroup::"
  fi
}

# step <title> <command...>: run a command in a named log group.
step() {
  local title="$1"
  shift
  log_group "$title"
  "$@"
  log_endgroup
}

require_env() {
  local name
  for name in "$@"; do
    if [[ -z "${!name:-}" ]]; then
      echo "ci.sh: required environment variable is not set: $name" >&2
      exit 2
    fi
  done
}

require_dir() {
  if [[ ! -d "$1" ]]; then
    echo "ci.sh: required directory is missing: $1 ($2)" >&2
    exit 2
  fi
}

require_cmd() {
  if ! command -v "$1" >/dev/null 2>&1; then
    echo "ci.sh: required command is not installed: $1" >&2
    exit 2
  fi
}

do_toolchain() {
  require_cmd rustup
  rustup toolchain install "$RUST_TOOLCHAIN" --profile minimal --component clippy,rustfmt
  rustup override set "$RUST_TOOLCHAIN"
  rustc --version
  cargo --version
}

do_vg15() {
  rustc --edition 2024 -D warnings --test tools/vg15_independence.rs -o /tmp/vg15-test
  /tmp/vg15-test
  rustc --edition 2024 -D warnings tools/vg15_independence.rs -o /tmp/vg15
  /tmp/vg15 .
}

do_vg01_generator() {
  rustc --edition 2024 -D warnings --test tools/vg01_inventory.rs -o /tmp/vg01-test
  /tmp/vg01-test
  rustc --edition 2024 -D warnings tools/vg01_inventory.rs -o /tmp/vg01
  /tmp/vg01 .legacy/awcms .legacy/awcms-astro "$VG01_OUT_A"
  /tmp/vg01 .legacy/awcms .legacy/awcms-astro "$VG01_OUT_B"
  diff -ru "$VG01_OUT_A" "$VG01_OUT_B"
  grep -F '"count": 24' "$VG01_OUT_A/modules.json"
  grep -F '"count": 148' "$VG01_OUT_A/migrations.json"
  grep -F '"status": "partial-static-source-evidence"' "$VG01_OUT_A/manifest.json"
  local artifact
  for artifact in gates routes behaviour-fixtures rate-limits credential-formats; do
    test -s "$VG01_OUT_A/$artifact.json"
  done
}

do_corpus_checker_tests() {
  rustc --edition 2024 -D warnings --test tools/vg01_check_corpus.rs -o /tmp/vg01-check-test
  /tmp/vg01-check-test
}

do_frozen_evidence() {
  if [[ -d contracts/legacy/awcms/frozen ]]; then
    bash tools/vg01_verify_frozen.sh contracts/legacy/awcms
  else
    echo "Frozen VG-01 corpus not committed yet; gate remains PARTIAL"
  fi
}

# The corpus checker must accept what the generator emits, otherwise the
# vg01-freeze workflow would fail only after a manual dispatch.
do_generated_inventories() {
  if [[ -d contracts/legacy/awcms/frozen ]]; then
    bash tools/vg01_check_generated.sh "$VG01_OUT_A"
  else
    echo "Frozen VG-01 corpus not committed yet; nothing to validate against"
  fi
}

do_frozen_migrations() {
  if [[ -f contracts/legacy/awcms/frozen/static/migrations.json ]]; then
    bash tools/vg01_verify_migrations.sh contracts/legacy/awcms/frozen/static/migrations.json .legacy/awcms
  else
    echo "Frozen migration list not committed yet; gate remains PARTIAL"
  fi
  bash tools/vg01_verify_migrations.sh "$VG01_OUT_A/migrations.json" .legacy/awcms
}

do_rustdoc() {
  RUSTDOCFLAGS="-D warnings" cargo doc --workspace --no-deps --locked
}

do_rls_fixture() {
  require_cmd psql
  psql "$ADMIN_DATABASE_URL" -f tests/fixtures/vg04_rls.sql
}

do_verify() {
  require_env ADMIN_DATABASE_URL AWBMS_TEST_DATABASE_URL
  require_dir .legacy/awcms "check out the pinned source from verification.yml"
  require_dir .legacy/awcms-astro "check out the pinned source from verification.yml"

  step "Verify VG-15 repository independence" do_vg15
  step "Verify deterministic VG-01 static inventory generator" do_vg01_generator
  step "Verify corpus checker unit tests" do_corpus_checker_tests
  step "Verify frozen VG-01 evidence when present" do_frozen_evidence
  step "Verify the generated structured inventories pass the corpus checker" do_generated_inventories
  step "Verify frozen migration SHA-256 against the pinned AWCMS SQL" do_frozen_migrations
  step "Verify committed dependency graph" bash -c 'cargo metadata --locked --format-version 1 --no-deps >/dev/null'
  step "Formatting" cargo fmt --all --check
  step "Check" cargo check --workspace --locked
  step "Clippy" cargo clippy --workspace --all-targets --locked -- -D warnings
  step "Rustdoc (warnings are errors)" do_rustdoc
  step "Prepare least-privilege RLS fixture" do_rls_fixture
  step "Unit and PostgreSQL integration tests" cargo test --workspace --all-targets --locked
  step "Documentation tests" cargo test --workspace --doc --locked
  step "Lockfile remains unchanged" git diff --exit-code -- Cargo.lock
}

check_tool_version() {
  local tool="$1" expected="$2" actual
  require_cmd "cargo-$tool"
  actual="$(cargo "$tool" --version | awk '{print $2}')"
  if [[ "$actual" != "$expected" ]]; then
    echo "ci.sh: cargo-$tool is $actual, expected the pinned $expected" >&2
    exit 2
  fi
}

do_supply_chain() {
  check_tool_version deny "$CARGO_DENY_VERSION"
  check_tool_version audit "$CARGO_AUDIT_VERSION"
  step "cargo deny (advisories, licenses, bans, sources)" cargo deny --locked check
  step "cargo audit (RustSec)" cargo audit --deny warnings
}

do_live_db() {
  require_env ADMIN_DATABASE_URL OWNER_DATABASE_URL TARGET_ADMIN_DATABASE_URL
  require_dir .legacy/awcms "check out the pinned source from verification.yml"
  require_cmd bun

  log_group "Install pinned AWCMS dependencies"
  (cd .legacy/awcms && bun install --frozen-lockfile)
  log_endgroup

  step "Run real AWCMS migrations and introspect live PostgreSQL" \
    bash tools/vg01_live_db.sh \
    .legacy/awcms \
    "$ADMIN_DATABASE_URL" \
    "$OWNER_DATABASE_URL" \
    "$TARGET_ADMIN_DATABASE_URL" \
    "$VG01_LIVE_OUT"
}

usage() {
  sed -n '2,/^set -euo/p' "${BASH_SOURCE[0]}" | sed '$d' | sed 's/^# \{0,1\}//'
}

main() {
  case "${1:-}" in
    toolchain) step "Install pinned Rust toolchain" do_toolchain ;;
    verify) do_verify ;;
    supply-chain) do_supply_chain ;;
    live-db) do_live_db ;;
    all)
      step "Install pinned Rust toolchain" do_toolchain
      do_verify
      do_supply_chain
      do_live_db
      ;;
    -h | --help | help) usage ;;
    *)
      usage >&2
      exit 2
      ;;
  esac
}

main "$@"
