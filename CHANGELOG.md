# Changelog

All notable changes to AWBMS are recorded here.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Versioning follows the AWBMS `vX.Y.Z` model defined in
[`docs/versioning/VERSIONING.md`](docs/versioning/VERSIONING.md).

Entries are generated from changesets by `scripts/version-bump.sh --apply`.
Do not hand-edit a released section; add a changeset instead.

## [Unreleased]

## [0.6.0] — 2026-12-11

### Added

- **docs** — Add the step 4 consumer interface validation draft (#101): per-slice PD-03 proposals for CAP-01 to CAP-16, consumer interfaces, validation protocol and owner decision groups; no decision and no validation performed
- **adr** — Record ADR-0013: PD-03 decided at step 4, every v1 slice is contract-only with no AWBMS-owned screen (owner decision for issue 101)
- **docs** — Add the step 5 ERD and data dictionary draft (#104): 74 proposed tables, ERDs, classification, retention classes, RLS shape and owner decision groups; no decision and no executable DDL
- **adr** — Record ADR-0014: step 5 data model directions A1 B1 C1 D1 (owner decision for issue 104); correct OD-05 and OQP-13 references in the ERD draft
- **docs** — Add the step 6 RBAC, ABAC and RLS authorization matrix draft (#105)
- **adr** — Record ADR-0015: step 6 authorization decisions A1 B1 C1 D1 and supersede the ADR-0014 group C host-resolution mechanism (owner decision for issue 105)
- **docs** — Add the step 7 domain and verification algorithm specification draft (#106)
- **adr** — Record ADR-0016: step 7 algorithm decisions A1 B1 C-1a C-2a C-3a D1 (owner decision for issue 106)
- **adr** — Record ADR-0017 revisions of the PRD, Master Blueprint and architecture validation after steps 5 to 7
- **contracts** — Add the step 8 OpenAPI and AsyncAPI contract drafts for the AWBMS API and events
- **docs** — Add the step 8 contracts companion document with the outcome mapping, consumer obligations and operator command line
- **adr** — Record ADR-0018: step 8 contract decisions A2 B1 C1 D1, example-replay mock from a JSON fixture (owner decision for issue 107)
- **workspace** — Add the contract example-replay mock (ADR-0018 A2): fixture generator, documentation-gate sync check, and an in-process mock with tests for the 15 consumer paths
- **adr** — Record ADR-0020: the owner accepts the step 5 to 8 artifacts (ERD v0.4.0, authorization matrix v0.2.1, algorithm specification v0.2.0, contracts and mock) as the inputs to gate 9, revisable by ADR (#104, #105, #106, #107)
- **scripts** — Add the traceability matrix generator and the gate 9 query document with documentation gate check 12 (#125)
- **docs** — Add the test strategy and anonymised test data plan draft with the TST- register (#126)
- **docs** — Add the step 3 security and privacy re-review draft over the surface of steps 4 to 8 (#127)
- **adr** — Record ADR-0021: owner decisions on SC-2 finding U1, re-review findings RR-01, RR-02, RR-03, RR-06, RR-10, RR-15 and test strategy decisions B to E (A deferred to after #63)
- **contracts** — Replay declared response headers and body-less responses in the contract mock and state its limits (#135)
- **adr** — Record ADR-0022: school-domain modules are a post-v1 admission candidate opened after the gate 9 decision (#136), broker sessions end with their credential, three security template purposes and the single CK-07 exception

### Changed

- **docs** — Record SC-6 consumer commitment as performed in the step 4 consumer interface validation (issue 101)
- **docs** — ERD and data dictionary v0.2.0: apply step 6 corrections F-01 to F-12 and F-15 per ADR-0015 (host lookup split, operator grants table, SoD columns; 76 tables) (#104)
- **docs** — Align the step 6 authorization matrix with ERD v0.2.0 (TBL-075, TBL-076, 76-table coverage)
- **docs** — Apply step 7 findings X-01 to X-22 and ADR-0016 objects to the ERD (v0.3.0, TBL-077) and the authorization matrix (v0.2.0); add the PRD, Blueprint and threat-model revision proposals
- **architecture-validation** — Apply ADR-0017 to the Master Blueprint and architecture validation (two-transaction request flow, six roles, MC-B, event ordering)
- **docs** — Revise PRD REQ-014, REQ-020, REQ-022, REQ-036, add REQ-086, and record RVP decisions in ERD v0.3.1 and the proposals note
- **architecture-validation** — Align validation sections 21.1 and 21.2 with the contracts/awbms/ layout of ADR-0018 group B
- **docs** — Apply step 8 findings F8-02 to F8-05, F8-08, F8-10 to F8-13 to the ERD (v0.4.0), the algorithm specification (v0.2.0) and the authorization matrix (v0.2.1); add RVP-14 to RVP-16 and mark section 13 of the step 8 contracts document applied (v0.1.2)
- **adr** — Record ADR-0019 and revise PRD REQ-045 REQ-047 REQ-056 after step 8 (RVP-14 to RVP-16)
- **docs** — Add TST-123 to TST-135 and record the ADR-0021 test strategy decisions B to E in the test strategy v0.2.0 (#134)
- **docs** — Apply ADR-0021 and the re-review findings without a pending decision to the ERD v0.5.0 with TBL-078, the authorization matrix v0.3.0 with RB-61, the algorithm specification v0.3.0 and the contracts document v0.2.0 (#134)
- **contracts** — Apply ADR-0021 to the OpenAPI and AsyncAPI contracts at 0.2.0-draft: content envelope keeps unknown keys, broker-bound sessions, security-template key, anonymous body limit and the contract findings RR-11, RR-13 and RR-18 (#134)
- **docs** — Record a disposition for each finding RR-01 to RR-23 in the security and privacy re-review v0.2.0 (#134)

### Fixed

- **contracts** — Correct the approveMachineCredential example to a consistent write credential and refresh ERD references in the contract (F8-04)

### Security

- **dependencies** — Move the serde pin from the yanked 1.0.229 to 1.0.230 so the cargo-deny advisories check passes again (#129)

## [0.5.0] — 2026-12-08

### Added

- **docs** — Add the Stage 2 draft PRD (CAP-01…CAP-16, REQ- requirements with MoSCoW and acceptance scenarios, service tiers, proposed SLO, RTO/RPO and capacity, owner decisions PD-01…PD-22) and the user research input (personas P-01…P-08, jobs-to-be-done, usage evidence, untested assumptions). Refs #61
- **adr** — Add ADR-0009 accepting the Stage 2 PRD and every owner decision PD-01…PD-22 as proposed (recovery, async and error targets, capacity, identity and abuse limits, retention pending legal review, migration thresholds); assign OD-07 to the repository owner without closing it; mark the PRD and research accepted. Closes #61
- **docs** — Add the lifecycle step 3 drafts: the initial threat model (DFD with trust boundaries, STRIDE threats THR-001…THR-063, proposed requirements PRQ-01…PRQ-37) and the privacy analysis (personal-data inventory PDI-, classification, retention schedule from PD-11, DPIA risks DPR-01…DPR-24, proposed requirements PPRQ-01…PPRQ-21; flags that UU PDP may set 3 × 24 hour periods shorter than PD-12). Both await human security and legal review. Refs #63
- **docs** — Add Smart School CBT capacity and online payment research for VG-09
- **docs** — Add AI-assisted design and specification evidence research for contract and parity evidence (issue 23)
- **docs** — Add independent intelligence capability research and IP guardrails (issue 70)
- **docs** — Add native Rust rate limit parity and distributed admission research (issue 72)
- **docs** — Add agentic engineering loop research and pilot proposal (issue 80)
- **adr** — Record ADR-0011: rate-limit failure posture is decided per endpoint class (owner decision for issue 72)
- **adr** — Record ADR-0012: keep the VG-01 pin through Stage 2 and refresh to a release tag before VG-05 (owner decision for issue 89)
- **docs** — Add AWCMS backend modernization and Rust migration delta research (issue 89).
- **workspace** — Add isolated Rust RBAC/ABAC and PostgreSQL FORCE RLS authorization verification spike, synthetic fixture and documentation. No production code, dependency, approved scope or gate-status change. Refs #91
- **docs** — Add official Rust primary-source reference guide and contributor navigation (issue 93).

### Changed

- **adr** — Add ADR-0010 superseding PD-12 of ADR-0009: data-subject access, correction, stop after consent withdrawal and delay or restriction complete within 72 hours (UU PDP Arts. 30, 32, 40, 41; new REQ-085), erasure, portability and objection within 14 days (REQ-043), and a shorter legal period always wins; privacy analysis cites the articles and keeps counsel review open. Refs #63
- **governance** — Replace the AGENTS.md orchestrator section with the current mandatory execution guidelines EKS-1 to EKS-24 (issue 74)
- **docs** — Complete independent intelligence readiness research with repository audit and methodology (issue 70)
- **dependencies** — Bump Bun in the keamanan CI leg from 1.4.4 to 1.4.5
- **docs** — Add generated pinned AWCMS v10.12.0 baseline delta and per-class review to the #89 research note (v0.2.0)
- **docs** — Record the owner decision to keep the intelligence capability deferred and close issue 70
- **governance** — Align the AGENTS.md mandatory execution guidelines and the pelaksana subagents with template v1.11.0

### Fixed

- **scripts** — Skip `.claude/worktrees/` (git-ignored agent worktrees) in the check-docs link and VG-15 scans so local runs report only repository files
- **scripts** — Accept the docs and dependencies components in changeset-new.sh
- **dependencies** — Update pin-project-lite to 0.2.19 to replace yanked 0.2.17 in Cargo.lock
- **dependencies** — Update serde_json to 1.0.157 to fix RUSTSEC-2026-0649 and RUSTSEC-2026-0650 in Cargo.lock

### Security

- **ci** — Add gitleaks and OpenGrep (Rust) security leg without CodeQL (issue 73)
- **dependencies** — Bump the CI PostgreSQL service image from 18.6 to 18.7 (security release with index-corruption fixes)

## [0.4.0] — 2026-11-23

### Added

- **governance** — Add orchestrator-agent standard section and pelaksana agent definitions
- **adr** — Add ADR-0004 adopting product development flow v2.0.0
- **architecture-validation** — Add pre-production evidence specification for CI invariant gates and VG-05, VG-09, VG-12 evidence shapes (issue 7 P2.9, P2.10)
- **contracts** — Add VG-01 executable corpus checks, fixture-usage map and coverage evidence note
- **contracts** — Extend the VG-01 generator and checker with gate, route and fixture inventories, structured vectors and a migration SQL check
- **contracts** — Add VG-01 rate-limit and credential-format inventories: the generator emits rate-limits.json, credential-formats.json and the cited AWCMS implementation files (source/awcms-impl/) with source-line citations, check:rate-limits and check:credential-formats validate them (gated by pendingArtifacts until the next vg01-freeze run), and the C-07 finding is recorded from the code (confirmed)
- **scripts** — Add a read-only VG-01 legacy-baseline delta tool, its classification rules and a weekly workflow that report (never refresh) upstream movement from the frozen AWCMS and AWCMS-Astro SHAs, plus the 2026-11-23 evidence. Part of #7.
- **docs** — Add Fuchsia Rust SDK policy and locked-dependency portability matrix (issue #33) and a not-run FEMU HTTPS spike plan (issue #34); research only, no code, Cargo or gate changes.
- **governance** — Add root governance files: MIT LICENSE, SECURITY.md with private vulnerability reporting and a NOT PRODUCTION READY status, CODEOWNERS for high-risk paths, and a pull request template. The licence is recorded as MIT, matching Cargo.toml; the dependency licence allow-list remains open (OD-08).
- **adr** — Add ADR-0005 (MIT licence and dependency licence allow-list), closing OD-08; reconcile post-merge documentation: single gate-status source in the Blueprint, VG-01 register entry and contracts README, security index, architecture and docs indexes, and pin the docs workflow checkout
- **adr** — Add ADR-0006 accepting the Master Blueprint dispositions that close OD-01, OD-02, OD-04 and OD-09, and ADR-0007 keeping the VG-01 legacy baseline pinned for Stage 1; update Appendix D, §§ 4/23/37 open-decision notes, Appendix F and indexes
- **contracts** — Freeze the VG-01 gate inventory, route inventory, behaviour fixtures and cited AWCMS tests at the pinned baseline (vg01-freeze run 45102539207) and make them required by the corpus checks
- **contracts** — Freeze the VG-01 rate-limit dimensions, credential storage formats and cited AWCMS implementation files at the pinned baseline (vg01-freeze run 45106458867) and make them required by the corpus checks
- **adr** — Add ADR-0008 closing OD-03, OD-05 and OD-06, resolving AS-01–AS-08 and recording the owner's Stage 1 sign-off; mark the architecture validation and Master Blueprint approved for Stage 2 (not for implementation)
- **docs** — Add four non-binding blockchain research documents: Indonesian regulation evidence matrix with verified and unverified citations (#35), read-only EVM RPC finality and reorg spike specification (#36), hash anchoring versus permissioned ledger comparison (#37), and crypto custody, signing and ledger safety boundary (#38). Research only; no code, no legal conclusion, counsel review not performed.
- **architecture-validation** — Add evidence-based Fuchsia/Zircon and blockchain/crypto backend research notes

### Changed

- **architecture-validation** — Adopt product development flow v2.0.0 in the §50 lifecycle (UX/UI at step 4, slices 11.1 to 11.3)
- **governance** — Neutralise references to the owner's internal cross-portfolio standard in AGENTS.md and the agent definitions
- **dependencies** — Run `cargo update` within semver (54 crates, Rust toolchain 1.98.0 unchanged) and bump `actions/upload-artifact` to v7.0.2. PostgreSQL 18.6 was already pinned. The Bun 1.3.14 pin is intentionally kept: it belongs to the frozen VG-01 provenance (`contracts/legacy/awcms/frozen/provenance.json`), not to the AWBMS toolchain.
- **architecture-validation** — Document concept-only IDE/build diagnostic reference while preserving Rust backend Stage-1 verification and AWBMS independence. Issue #30.
- **architecture-validation** — Add machine-readable gate register `docs/architecture/gates.json` and a `check-docs.sh` section that fails on table/register drift, PASS gates without evidence or a recorded commit/run, and gates described as lacking automation while their executable check exists. Reconcile `VG-15` wording (PASS) and record the final-main run for `VG-03`/`VG-04`/`VG-15`. Issue #7.
- **ci** — Split VG-01 evidence generation (read-only token, attested artifact) from write publication (environment-gated, no install/build, pull request only) and add a workflow permission regression check. Issue #7, part 1.
- **versioning** — Add the docs and dependencies changeset components already used by pending changesets
- **architecture-validation** — Mark VG-01 PASS: all ten validation §2.2 inventory items are frozen at the pinned baseline and consumed by checks; confirm C-04 (with the migration-immutability exception), C-05 and C-07; fill the Appendix G source-evidence column; carry body fixtures and vector execution to VG-05

### Fixed

- **docs** — Neutralise the remaining reference to the owner's internal standard in ADR-0004

### Security

- **ci** — Add Rust quality gates (check, rustdoc with warnings denied, doc tests, workspace lints) and a supply-chain baseline (cargo-deny, cargo audit, Dependabot, exception policy). Bump tokio to 1.53.3 and url to 2.5.9 for RUSTSEC-2026-0386 and RUSTSEC-2026-0592. Issues #21 and #7.

## [0.3.0] — 2026-08-31

### Added

- **architecture-validation** — Add the Stage 1 Master Blueprint, gate register and invariant traceability
- **workspace** — Bootstrap the Cargo workspace and verification spike (VG-03, VG-04 PASS)
- **contracts** — Freeze the AWCMS source inventory under contracts/legacy/awcms (VG-01 partial)

### Changed

- **architecture-validation** — Confirm C-01, C-02 and C-03 against the frozen inventory; supersede C-06

### Fixed

- **architecture-validation** — Correct §0.1 and §3.1, which the Stage 1 merge falsified
- **scripts** — Exclude checksum-pinned legacy fixtures from documentation link checks

## [0.2.0] — 2026-08-31

### Added

- **versioning** — `vX.Y.Z` semantic version model with a `VERSION` file, `v`-prefixed git tags, and a documented bump policy for a specification-stage repository
- **versioning** — dependency-free changeset system in `.changeset/`, with `scripts/changeset-new.sh` to author entries and `scripts/version-bump.sh` to consume them into this changelog
- **scripts** — `scripts/check-docs.sh`, the executable documentation gate: version consistency, register-identifier resolution, internal anchor resolution, `VG-15` repository independence, and changeset well-formedness
- **ci** — GitHub Actions workflow running the documentation gate on every push and pull request
- **adr** — ADR directory, template, and `ADR-0001`–`ADR-0003` recording the ADR practice, the versioning model, and the ratification of the Rust stack
- **governance** — `README.md`, `CONTRIBUTING.md`, `docs/README.md`, `docs/architecture/README.md`, and `docs/security/README.md`
- **skills** — three Claude Code skills: `awbms-docs-governance`, `awbms-versioning`, and `awbms-architecture-review`
- **architecture-validation** — Appendices A–G populated as real register tables (external claims, assumptions, decisions, open decisions, verification gates, approval, invariant traceability), replacing prose descriptions of what the registers should contain

### Fixed

- **architecture-validation** — `AD-03` (Tokio) and `AD-05` (PostgreSQL) were referenced in §1 but absent from the decision register
- **architecture-validation** — `AS-01` was cited in §41 with no assumption register to define it
- **architecture-validation** — §0.3 listed `MUST` twice and omitted `SHOULD`, `SHOULD NOT` and `MAY` from the RFC 2119 keyword set
- **architecture-validation** — §0.4 reported 3 verified facts and cited two sections; there are 4, and §23 was missing from the list
- **architecture-validation** — §0.2 scoped unlabelled prose to §4–§56, silently excluding §57 and §58
- **architecture-validation** — §2.2 omitted the rate-limit dimension inventory item that §32 requires `VG-01` to capture
- **architecture-validation** — identifier sequences `AD-`, `OD-` and `VG-` contained unexplained numbering gaps; every allocated identifier is now either defined or explicitly recorded as reserved
- **architecture-validation** — §0.1 and §3.1 asserted a single-file repository at a stale commit; both now describe the current tree and are re-derived by `scripts/check-docs.sh` rather than hand-maintained

### Changed

- **architecture-validation** — the standalone "Document version 1.1" field is retired in favour of a single repository-wide `Specification version`, mechanically kept equal to `VERSION`

## [0.1.0] — 2026-08-29

### Added

- **architecture-validation** — initial AWBMS Rust backend architecture validation, conditionally approving entry to Stage 1 (Master Blueprint)

[Unreleased]: https://github.com/ahliweb/awbms/compare/v0.2.0...HEAD
[0.2.0]: https://github.com/ahliweb/awbms/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/ahliweb/awbms/releases/tag/v0.1.0
