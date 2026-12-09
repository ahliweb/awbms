# Supply-chain controls

This page records the supply-chain controls that are **enforced today** in CI,
the policy for exceptions, and the controls that are **deliberately deferred**.
It implements the staged baseline requested in issue #7 (P1, item 6) and is
enforced by `.github/workflows/verification.yml`, `deny.toml` and
`.github/dependabot.yml`. It does not claim that any current dependency is
compromised; it makes the dependency graph reviewable and keeps it that way.

## Enforced today

| Control | Where | What it blocks |
|---|---|---|
| Locked dependency graph | `cargo ... --locked` on every cargo step; `git diff --exit-code -- Cargo.lock` after the tests | Lockfile drift; silent resolution changes |
| Exact version pins | `[workspace.dependencies]` uses `=X.Y.Z` | Unreviewed semver-compatible upgrades |
| `cargo deny check` | `supply-chain` job, policy in `deny.toml` | See the next table |
| RustSec scan | `cargo audit --deny warnings` in the same job | Known advisories, including unsound, unmaintained and yanked |
| Scheduled re-check | `schedule` trigger in the workflow (weekly, Monday 03:17 UTC) | Advisories published after merge, with no code change |
| Update proposals | `.github/dependabot.yml` (`cargo`, `github-actions`, weekly) | Stale dependencies; the PRs are reviewed, never auto-merged |
| Pinned CI actions | Every `uses:` is a full commit SHA with a version comment; workflow `permissions: contents: read` | Mutable-tag takeover of a CI action |
| Pinned tool versions | `taiki-e/install-action` (SHA-pinned) installs `cargo-deny@0.22.0` and `cargo-audit@0.23.0` | Unpinned scanner drift |
| `#![forbid(unsafe_code)]` | Crate root and `[workspace.lints.rust]` | Unsafe code in workspace crates, unless an ADR approves a narrow exception |

### `deny.toml` policy

| Section | Setting | Rationale |
|---|---|---|
| advisories | `yanked = "deny"`, no ignores | Every advisory is a failure until fixed or excepted below |
| licenses | allow-list of `MIT`, `Apache-2.0`, `Apache-2.0 WITH LLVM-exception`, `BSD-3-Clause`, `ISC`, `Unicode-3.0`, `Zlib`, `CDLA-Permissive-2.0` | Derived from the real graph with `cargo deny list` on 2026-11-23. Copyleft alternatives of dual-licensed crates are not allowed. |
| bans | `wildcards = "deny"`, `multiple-versions = "warn"` | Duplicate versions (mostly the RustCrypto 0.10 and 0.11 generations pulled in by `sqlx`) are visible but not yet blocking |
| sources | only the crates.io index; no git or alternate registries | No dependency from an unreviewed location |

Adding a licence to the allow-list is a policy change: it needs the same
record as an exception (below) unless the licence is permissive and the PR
description says so.

## Exception policy

An exception is any of: an `advisories.ignore` entry, a `licenses.exceptions`
entry, a `bans.skip` or `bans.deny` carve-out, an `allow-git` or extra
registry, or a `cargo audit` ignore.

Each exception must be recorded **in the same pull request** that adds it, in
the table below, and mirrored in the `reason` string of the `deny.toml` entry.
A pull request that adds an exception without a row here must not be merged.

| Field | Requirement |
|---|---|
| Owner | A named maintainer accountable for removing it |
| Rationale | Why it cannot be fixed now, and why it does not affect AWBMS (reachability, not just "not used") |
| Expiry | A calendar date, at most 90 days out. The weekly run surfaces an expired exception; renewing it needs a new row and fresh rationale |
| Compensating control | What limits the exposure meanwhile (feature not compiled, input not reachable, network egress blocked, and so on) |
| Removal condition | The upstream fix or replacement that lets the exception be deleted |

Current exceptions: **none.**

| ID or crate | Owner | Rationale | Expiry | Compensating control | Removal condition |
|---|---|---|---|---|---|
| (none) | | | | | |

### Fix before excepting

The first run of `cargo deny` on this baseline found two real advisories in
transitive and direct dependencies. Both had upstream fixes, so they were fixed
rather than excepted:

- `RUSTSEC-2026-0592` in `url` 2.5.8: `Cargo.lock` moved to 2.5.9.
- `RUSTSEC-2026-0386` in `tokio` 1.53.1: the workspace pin moved to `=1.53.3`.
- 2026-12-09: `serde`, `serde_core` and `serde_derive` 1.0.229 were yanked from
  crates.io and `cargo deny` failed on `advisories` (yanked crate). The
  workspace pin moved to `=1.0.230`, published by the same maintainer, with the
  same dependency set (#129).

## Deferred

These items from issue #7 are intentionally not implemented yet because there
is nothing for them to act on. Each has a trigger.

| Control | Deferred because | Trigger to implement |
|---|---|---|
| SBOM generation (CycloneDX or SPDX) | No release artifact exists; the only crate is `publish = false` | The first tagged release that ships a binary or image |
| Container and artifact vulnerability scanning | No production image exists | The first image build in CI |
| Artifact provenance and signing | No release artifact exists | Same as SBOM |
| `cargo vet` | The graph (about 140 crates, dominated by `sqlx`, `tokio` and `axum`) will still change as the schema and module work lands, so audits would be redone | The runtime dependency set is stable after Stage-1, and a trusted audit source (for example, imported audits from other projects) is chosen |

## Secret and SAST leg (`keamanan.yml`)

`.github/workflows/keamanan.yml` runs one job, `keamanan / sast-rahasia-dependensi`,
on every pull request, every push to `main` and on demand. It follows the
internal cross-portfolio standard for the CI security leg (EKS-21, DL-098) and
implements issue #73. **CodeQL is not used** and must not be enabled in any
form (workflow, code-scanning default setup, or CLI).

| Check | How | Pin |
|---|---|---|
| Secrets | gitleaks over the commit range (PR: base..head; push: before..after; otherwise the tip commit), `--redact` so values never reach the log | gitleaks 8.30.1, sha256 `551f6fc8...470eb` verified before use |
| SAST | OpenGrep with copied rules and no registry or network access; fails only on a new `ERROR` outside the baseline | OpenGrep v2.1.0, sha256 of the `linux_x86` and `linux_aarch64` assets in `tools/ci/sast/opengrep-scan.ts` |
| Rules | `rust/` (10 rules) and `yaml/github-actions/` (9 rules) from opengrep-rules commit `f1d2b562b414783763fd02a6ed2736eaed622efa`, plus repo rules in `tools/ci/sast/rules/lokal/`; fixtures excluded, upstream `LICENSE` and `SUMBER.md` kept | Commit pinned in the script; resync with `sinkron-aturan` |
| Dependencies | **Not duplicated.** `cargo audit --deny warnings` and `cargo deny check` in `verification.yml` replace the standard's `bun audit` | See "Enforced today" |

The workflow has `permissions: contents: read`, no `paths` filter (a required
check that is never reported blocks merge forever), no SARIF upload, SHA-pinned
actions, `persist-credentials: false`, and passes event values through `env`.
The `yaml/github-actions` rules also scan the workflow files themselves. Bun
(pinned in the workflow) is only the runtime for the CI script; the repository
has no `package.json` and no npm dependency.

Local repo rules (`ERROR`, not duplicates of upstream):

| Rule | Forbids |
|---|---|
| `lokal.larang-sql-format` | Building sqlx query text with `format!()`; use bound parameters |
| `lokal.larang-allow-unsafe-code` | `allow(unsafe_code)` attributes that loosen the workspace `unsafe_code = "forbid"` lint; exceptions need an ADR |

### Baseline

`tools/ci/sast/baseline.json` was created at adoption (2026-11-29) and has
**no entries**: the first scan found no `ERROR`. The baseline can only shrink:
the tool never adds entries. Adding one is a hand edit with a non-empty
`alasan`, reviewed in the PR; an entry without a reason makes the tool exit 2.
`baseline --rapikan` removes stale entries. Do not suppress a finding inline
without the full rule id and a reason (`// nosemgrep: <rule-id> -- alasan: ...`).

### Run locally

```bash
bun test tools/ci/sast/
bun tools/ci/sast/opengrep-scan.ts            # scan; exit 0 pass, 1 new ERROR, 2 tool error (fails closed)
bun tools/ci/sast/opengrep-scan.ts sinkron-aturan   # resync rules from the pinned commit
```

On the owner's workstation run these through `ci-lokal --kunci <name> -- <command>`.
The first scan downloads the OpenGrep binary (about 160 MB) to
`~/.cache/opengrep/v2.1.0/`; the script verifies its sha256 every time. Bumping
the OpenGrep version or the rules commit is a reviewed PR that changes the pins
in the script and the workflow together.

### Making the check required

Adding `keamanan / sast-rahasia-dependensi` to the required checks of the
`main-baseline` ruleset is an **owner action** after this workflow has merged
and reported once. Agents do not change rulesets or branch protection.

## Operating notes

- The scheduled run executes only the `supply-chain` job. The Rust and
  PostgreSQL jobs are skipped on `schedule`.
- A scheduled failure means a new advisory (or a yanked crate) landed. Treat it
  like a failing PR check: fix by updating the dependency, or record an
  exception above.
- Dependabot PRs are ordinary PRs. They need the full CI run and a human
  review; do not enable auto-merge for them.
- The security-update alerts configured in repository settings are separate
  from this file and are not changed by it.
