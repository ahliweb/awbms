# AWBMS — AhliWeb Backend Management System

A Rust-native backend platform, currently at the **architecture specification**
stage.

| | |
|---|---|
| Version | see [`VERSION`](VERSION) · [`CHANGELOG.md`](CHANGELOG.md) |
| Stage | Stage 1 (Master Blueprint) signed off 2026-11-23 · Stage 2 [PRD](docs/product/AWBMS-PRD.md) accepted 2026-11-23 (ADR-0009) · step 3 [threat model](docs/security/AWBMS-THREAT-MODEL.md) + [privacy analysis](docs/security/AWBMS-PRIVACY-ANALYSIS.md) drafted, awaiting human review · implementation waits for gate 9 |
| Repository state | Approved Blueprint, frozen AWCMS inventory (`VG-01` PASS), and a Rust verification spike |
| Production status | **NOT PRODUCTION READY** — no production deployment exists; see [`SECURITY.md`](SECURITY.md) |

## What this repository is right now

**There is no AWBMS application yet.** No module, no HTTP surface, no
`migrations/`. Nothing here has been benchmarked or deployed.

What exists is Stage 1 groundwork:

- the [architecture validation](docs/architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md) —
  a decision record for a Rust backend (Axum, Tokio, PostgreSQL with SQLx, a
  modular monolith with FORCE RLS tenant isolation) plus the registers tracking
  which decisions are verified, assumed, or open;
- the [Master Blueprint](docs/architecture/AWBMS-MASTER-BLUEPRINT.md) and
  [Stage 1 gates](docs/architecture/AWBMS-STAGE-1-GATES.md);
- a **frozen AWCMS inventory** under `contracts/legacy/awcms/frozen/`, pinned to
  source commits with SHA-256 manifests (`VG-01` — PASS);
- a **Rust verification spike** in `crates/verification` proving Axum, Tokio,
  SQLx and FORCE RLS compose as assumed (`VG-03`, `VG-04` — both PASS).

Five of sixteen gates pass; eleven are open. **No gate covering
AWBMS behaviour has passed** — parity, performance and rollback are all open.
Read §0 before §1.

## Layout

```text
awbms/
├── VERSION                     # single source of truth for vX.Y.Z
├── CHANGELOG.md                # generated from changesets
├── CONTRIBUTING.md
├── .changeset/                 # pending change records
├── scripts/
│   ├── changeset-new.sh        # author a changeset
│   ├── version-bump.sh         # consume changesets, cut a release
│   ├── check-docs.sh           # the executable documentation gate
│   ├── check-workflow-permissions.sh # least-privilege check of the workflows
│   ├── contracts-extract-examples.py # generate the contract mock fixture
│   └── traceability-matrix.py  # generate the gate 9 traceability matrix
├── docs/
│   ├── adr/                    # architecture decision records
│   ├── architecture/           # the validation and its registers
│   ├── security/               # security documentation (mostly pending)
│   └── versioning/             # version model and changeset guide
└── .claude/skills/             # Claude Code skills for working in this repo
```

The Cargo workspace layout that this repository will eventually adopt is
proposed in [§9 of the
validation](docs/architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md#9-proposed-cargo-workspace).
Only `crates/verification` exists so far; the module and app layout is still proposed.

## Start here

| If you want to | Read |
|---|---|
| Understand the architecture | [the validation](docs/architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md), §0 first |
| Know what is decided vs. assumed | its Appendices A–E |
| Know what blocks the Blueprint | its Appendix D, and §49.1 |
| Make a change | [`CONTRIBUTING.md`](CONTRIBUTING.md) |
| Cut a release | [`docs/versioning/VERSIONING.md`](docs/versioning/VERSIONING.md) |
| See every document | [`docs/README.md`](docs/README.md) |


## Research notes (not approved product scope)

- [Fuchsia/Zircon interoperability and Rust portability, 2026-11-23](docs/research/fuchsia-zircon-awbms-portability-readiness-2026-11-23.md) — an external device/edge option; no evidence AWBMS runs on Fuchsia or Zircon.
- [Blockchain business and crypto-asset readiness, 2026-11-23](docs/research/blockchain-crypto-business-backend-readiness-2026-11-23.md) — off-chain backend and external-chain integration research; no blockchain node, crypto wallet, signing, or licensed exchange is implemented.
- Follow-on research for issues #33–#38 (Fuchsia SDK portability and spike plan; blockchain regulation, RPC finality, anchoring and custody boundary) is indexed in [`docs/README.md`](docs/README.md#research-non-binding).

These research records do not alter the existing architecture decisions, Stage 1 gates, PostgreSQL/Linux target, or the prohibition on product code before Gate 9.

## Checks

```bash
scripts/check-docs.sh
```

Verifies version consistency, that every register identifier resolves, that
every internal link resolves, that the repository remains independent of AWCMS
(`VG-15`), and that pending changesets are well-formed. CI runs it on every
push and pull request.

## Relationship to AWCMS

AWBMS is a **new platform**, not a translation of
[AWCMS](https://github.com/ahliweb/awcms). It inherits AWCMS's proven security
and behavioural invariants as *requirements*, and implements them with
Rust-native mechanisms.

This repository has no source or runtime dependency on AWCMS, and must not
acquire one. Compatibility is asserted only through frozen, provenance-stamped
fixtures under `contracts/legacy/awcms/`, each stamped with the AWCMS commit it
was taken from. That directory now exists and is populated; `VG-01` passed on 2026-11-23
(an inventory baseline, not parity).

## Licence

AWBMS is released under the [MIT License](LICENSE). Copyright (c) 2026 AhliWeb.
