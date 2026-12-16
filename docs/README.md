# AWBMS documentation

Every document in this repository, what it is for, and how far it can be
trusted.

## Index

### Architecture

| Document | Status | Purpose |
|---|---|---|
| [AWBMS Rust Architecture Validation](architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md) | Approved 2026-11-23; §11.3 and §15 revised by ADR-0017; §21.1 and §21.2 aligned to ADR-0018 | The binding architecture decisions and their registers. Start at §0. |
| [Architecture index](architecture/README.md) | Current | Navigation and reading order for the above. |
| [Master Blueprint](architecture/AWBMS-MASTER-BLUEPRINT.md) | Stage 1 signed off; §12 and §13 revised by ADR-0017 | Stage 1 formalisation of the validated architecture. |
| [Stage 1 gate register](architecture/AWBMS-STAGE-1-GATES.md) | Authoritative status | Per-gate status, backed by [`gates.json`](architecture/gates.json). |
| [Pre-production evidence specification](architecture/AWBMS-PRE-PRODUCTION-EVIDENCE.md) | Specification only | CI invariant gates and `VG-05`/`VG-09`/`VG-12` evidence shape. |

### Product (Stage 2)

| Document | Status | Purpose |
|---|---|---|
| [AWBMS Stage 2 PRD](product/AWBMS-PRD.md) | Accepted 2026-11-23 (ADR-0009); `REQ-014`, `REQ-020`, `REQ-022`, `REQ-036` revised and `REQ-086` added by ADR-0017 (86 requirements) | Capabilities, `REQ-` requirements with MoSCoW and acceptance scenarios, service tiers, SLO, RTO/RPO, capacity, migration success criteria |
| [AWBMS user research](product/AWBMS-USER-RESEARCH.md) | Accepted input — desk research, no interviews | Personas `P-01`…`P-08`, jobs-to-be-done, usage evidence, untested assumptions `UA-` and validation plan |
| [AWBMS step 4 consumer interface validation](product/AWBMS-STEP-4-CONSUMER-INTERFACE-VALIDATION.md) | DRAFT / PROPOSED · v0.1.2 · 2026-12-08 | `#101`: per-slice `PD-03` proposals (decided in ADR-0013) `[R]` for `CAP-01`…`CAP-16`, real consumers and interfaces `[C]`, privacy and security needs on the interface, validation protocol and owner decision groups; no consumer validation performed, nothing decided |
| [AWBMS revision proposals 2026-12-08](product/AWBMS-REVISION-PROPOSALS-2026-12-08.md) | `RVP-01`…`RVP-10` and `RVP-12` option 1 decided in ADR-0017 (applied except threat-model items); `RVP-11`…`RVP-13` deferred to the #63 review; `RVP-14`…`RVP-16` decided in ADR-0019 and applied · v0.2.1 · 2026-12-08 | `#106`, `#107`: sixteen proposed revisions `RVP-01`…`RVP-16` of the PRD (`REQ-014`, `REQ-020`, `REQ-022`, `REQ-036`, `REQ-045`, `REQ-047`, `REQ-056`, a new `REQ-086` for `content_author`), the Master Blueprint §12 and §13, the architecture validation §11.3 and §15, and the threat model (`PRQ-09`, `PRQ-13`, `TB-03`), each with the current text, the proposed text, the reason and the impact; the decisions are recorded in ADR-0017 |

### Data (Stage 2, step 5)

| Document | Status | Purpose |
|---|---|---|
| [AWBMS ERD and data dictionary](data/AWBMS-ERD-DATA-DICTIONARY.md) | Accepted as the step 5 output by [ADR-0020](adr/0020-accept-step-5-to-8-artifacts.md), revised under [ADR-0021](adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) · v0.5.1 · 2026-12-10 (directions decided in ADR-0014; corrections `F-01`…`F-12`, `F-15` and the host-resolution mechanism per ADR-0015; step 7 findings `X-01`…`X-22` and the objects of ADR-0016 applied; step 8 findings `F8-02`…`F8-05` and `F8-08` applied per ADR-0018; ADR-0021 points 1, 2, 3, 4 and 6 and the re-review findings `RR-07`, `RR-08`, `RR-09`, `RR-19` and `RR-22` applied in `#134`) | `#104`: 78 proposed tables (`TBL-001`…`TBL-078`, ten global) with Mermaid ERDs, composite tenant keys, column dictionary, data classification, retention classes, RLS shape, cross-table rules (ownership, append-only audit, credential isolation, idempotency, roles), traceability and four owner decision groups; decides nothing, no executable DDL |



### Specifications (Stage 2, step 7)

| Document | Status | Purpose |
|---|---|---|
| [AWBMS domain and verification algorithm specification](specs/AWBMS-ALGORITHM-SPECIFICATION.md) | Accepted as the step 7 output by [ADR-0020](adr/0020-accept-step-5-to-8-artifacts.md), revised under [ADR-0021](adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) · v0.3.1 · 2026-12-10 (directions decided in ADR-0016; `X-01`…`X-22` applied to the ERD and the matrix; step 8 findings `F8-02`, `F8-10`…`F8-13` applied per ADR-0018; ADR-0021 and the re-review findings applied in `#134`, see §13) | `#106`: 22 testable algorithms `ALG-01`…`ALG-22` (request pipeline, admission control, tenant resolution, authorisation, audit and outbox, sign-in and sessions, machine credentials, role grants and separation of duties, operator and import grants, idempotency, outbox and jobs, retention and legal hold, restore gate, subject requests, newsletter, custom domains, provider callbacks, tenant lifecycle), parameters, proposed answers to `F-13`, `F-14` and `F-16`, four owner decision groups and findings on earlier drafts; decides nothing, no code |
| [AWBMS step 8 contracts: OpenAPI, AsyncAPI, mock and consumer obligations](specs/AWBMS-CONTRACTS-STEP-8.md) | Accepted as the step 8 output by [ADR-0020](adr/0020-accept-step-5-to-8-artifacts.md), revised under [ADR-0021](adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) · v0.2.1 · 2026-12-10 (directions decided in ADR-0018; findings `F8-01`…`F8-14` applied or proposed, see §13; ADR-0021 and the contract findings of the re-review applied in `#134`, see §16; mock headers, body-less responses and mock limits in `#135`, see §8) | `#107`: coverage per capability and wave (`complete` and `outline`), mapping of the algorithm outcomes to HTTP status and the stable `ApiError` taxonomy, idempotency, limits and tenant carriers, compatibility policy for the 15 consumer paths, consumer obligations of ADR-0013 group B, mock and `SC-2` plan, operator command line (`REQ-083`), events, findings `F8-01`…`F8-14` and four owner decision groups; decides nothing, no code |
| [AWBMS traceability matrix](specs/AWBMS-TRACEABILITY-MATRIX.md) | GENERATED · input to gate 9 (`#124`); decides nothing · regenerate with `python3 -I scripts/traceability-matrix.py` | `#125`: one row per `REQ-` (capability, tables, permission keys, operations, events, threats, algorithms, test cases), the gate 9 queries as counted lists, and reverse indexes; `scripts/check-docs.sh` fails when it is out of sync with its sources |
| [AWBMS test strategy and anonymised test data plan](specs/AWBMS-TEST-STRATEGY.md) | DRAFT / PROPOSED · v0.2.0 · 2026-12-10 (owner decisions B1, C1, D1, E1 accepted and A deferred by [ADR-0021](adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md)) | `#126`: nine closed test levels with where each runs today and the gates it serves, the `TST-` register (135 tests tracing every `REQ-`, every `ALG-nn.Vk` and every `AZV-nn`), anonymised test data plan (classes S, F, M, P, N), proposed Definition of Done for `#11`…`#24`, coverage, open items and owner decisions A to E; decides nothing |

### Contracts (Stage 2, step 8)

| File | Status | Purpose |
|---|---|---|
| [`contracts/awbms/openapi/awbms-api.openapi.yaml`](../contracts/awbms/openapi/awbms-api.openapi.yaml) | Accepted as part of the step 8 output by [ADR-0020](adr/0020-accept-step-5-to-8-artifacts.md), revised under [ADR-0021](adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) · 0.2.0-draft · 2026-12-10 | `#107`: OpenAPI 3.1 contract of the AWBMS HTTP API; the 15 AWCMS-Astro consumer paths and wave 1 are complete with synthetic examples, wave 2 and the rest of wave 3 are outline; permission, admission class, idempotency, trace and consumer obligations on every operation |
| [`contracts/awbms/asyncapi/awbms-events.asyncapi.yaml`](../contracts/awbms/asyncapi/awbms-events.asyncapi.yaml) | Accepted as part of the step 8 output by [ADR-0020](adr/0020-accept-step-5-to-8-artifacts.md), revised under [ADR-0021](adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) · 0.2.0-draft · 2026-12-10 | `#107`: AsyncAPI 3.0 contract of the transactional-outbox events (envelope, privacy class, producers and consumers, at-least-once and deduplication semantics) |

### Research (non-binding)

| Document | Status | Purpose |
|---|---|---|
| [Fuchsia/Zircon portability readiness](research/fuchsia-zircon-awbms-portability-readiness-2026-11-23.md) | Research only · 2026-11-23 | Rust target/SDK support, Linux/API ownership, trust boundaries and isolated PoC gates; not an accepted ADR |
| [Blockchain & crypto business backend readiness](research/blockchain-crypto-business-backend-readiness-2026-11-23.md) | Research only · 2026-11-23 | Read-only chain integration, provenance, custody/legal classification, OJK/BI limits and deferred operating roles |
| [AI-assisted design and specification evidence](research/ai-assisted-design-evidence-2026-11-28.md) | Research only · proposed · 2026-11-28 | `#23`: evidence review and proposed contract/parity evidence pilot; references checked at takeover, four marked not verified |
| [Fuchsia Rust SDK and dependency portability](research/fuchsia-rust-sdk-dependency-portability-2026-11-23.md) | Research only · 2026-11-23 | `#33`: per-crate Fuchsia disposition; rustc Tier 2 vs end-developer policy; NO-GO for native Rust today |
| [Fuchsia FEMU/HTTPS spike plan](research/fuchsia-femu-https-spike-plan-2026-11-23.md) | Plan only · not executed | `#34`: isolated spike plan, blocked on `#33` and owner authorisation |
| [Blockchain business models vs Indonesian regulation](research/blockchain-business-models-indonesia-regulation-2026-11-23.md) | Research only · counsel review required | `#35`: activity classification matrix with a citation verification log |
| [Chain RPC indexer finality and reorg spec](research/chain-rpc-indexer-finality-reorg-spec-2026-11-23.md) | Spec only · not executed | `#36`: read-only EVM indexer states, cursor, reorg and fail-closed matrix |
| [Independent intelligence capability research and IP guardrails](research/independent-intelligence-reference-2026-11-28.md) | Research only · proposed · v1.4.1 · 2026-12-08 | `#70`: repository audit at a pinned commit, workload hypotheses and benchmark methodology, per-tag licence register, recommendation register and traceability; original bounded capabilities from open standards; unverifiable references marked; capability deferred and issue closed by owner decision 2026-12-08 |
| [Native rate limit parity and distributed admission](research/native-rate-limit-parity-2026-11-29.md) | Research only · proposed · v0.1.1 · 2026-12-08 | `#72`: native inventory (no limiter exists), AWCMS limiter behaviour at a pinned commit, reuse/extend/defer parity matrix, admission and failure model, planned synthetic tests; nothing executed |
| [AI output quality and external concept adoption](research/ai-quality-adoption-2026-12-16.md) | Research only · proposed · v1.0.1 · 2026-12-16 | #147: evidence-first quality checks and licence boundaries of external concept sources; adopts nothing, imports nothing, changes no gate |
| [Agentic engineering loop and Rust readiness evidence](research/agentic-engineering-loop-2026-12-02.md) | Research only · proposed · 2026-12-02 | `#80`: mapping of a grilling-to-retrospective loop onto the existing lifecycle, claim-labelled evidence review, unexecuted pilot proposal; reference status verified 2026-12-02, ISO editions not verified |
| [AWCMS backend modernization and Rust migration delta](research/awcms-rust-backend-delta-2026-12-08.md) | Research only · proposed · v0.2.1 · 2026-12-08 | #89: pinned source observations, generated pinned delta against AWCMS v10.12.0 and AWCMS-Astro v0.7.2 (class counts, migration, descriptor and OpenAPI delta, per-class review), capability disposition, proposed refresh decision and parity/cutover evidence plan; owner keep-pin versus refresh decision pending; no gate or scope change |
| [Hash anchoring vs permissioned ledger](research/hash-anchoring-vs-permissioned-ledger-2026-11-23.md) | Research only · 2026-11-23 | `#37`: signed audit/anchoring vs Fabric/EVM, business trigger and no-go |
| [Crypto custody, signing and ledger safety boundary](research/crypto-custody-signing-ledger-safety-boundary-2026-11-23.md) | Research only · 2026-11-23 | `#38`: reasons not to launch custody; three-model reconciliation invariants |
| [Smart School CBT capacity and online payment readiness](research/smart-school-cbt-capacity-online-payment-2026-11-28.md) | Research only · proposed · 2026-11-28 | `#67`: 10k concurrent CBT workload, proposed VG-09 evidence and online-only provider guard; no scope or gate approval |
| [Portable CI and DevSecOps roadmap](ci-cd-hybrid-roadmap.md) | Plan only · proposed · v1.3.0 · 2026-12-12 | `#141`: verified current CI state (shared entrypoint `scripts/ci.sh` now exists), gaps (no release SBOM or signing, no Ansible), and scoped DevSecOps and operator-side Ansible plan; changes no workflow, host or secret |

### Decisions

| Document | Status |
|---|---|
| [ADR index](adr/README.md) | Current |
| [ADR-0001 — Record architecture decisions](adr/0001-record-architecture-decisions.md) | Accepted |
| [ADR-0002 — Semantic versioning with `vX.Y.Z` and changesets](adr/0002-semantic-versioning-and-changesets.md) | Accepted |
| [ADR-0003 — Documentation correctness is an executable gate](adr/0003-executable-documentation-gate.md) | Accepted |
| [ADR-0004 — Adopt product development flow v2.0.0](adr/0004-adopt-product-development-flow-v2.md) | Accepted |
| [ADR-0005 — License AWBMS under MIT and enforce a dependency licence allow-list](adr/0005-licence-mit-and-dependency-licence-allow-list.md) | Accepted |
| [ADR-0006 — Accept the Master Blueprint dispositions of OD-01, OD-02, OD-04 and OD-09](adr/0006-accept-blueprint-dispositions-od-01-02-04-09.md) | Accepted |
| [ADR-0007 — Keep the VG-01 legacy baseline pinned for Stage 1](adr/0007-keep-vg-01-legacy-baseline-pinned-for-stage-1.md) | Accepted; revisit outcome in ADR-0012 |
| [ADR-0008 — Close OD-03, OD-05 and OD-06, resolve the assumption register, and sign off Stage 1](adr/0008-close-od-03-05-06-resolve-assumptions-sign-off-stage-1.md) | Accepted |
| [ADR-0009 — Accept the Stage 2 PRD and its owner decisions PD-01 to PD-22](adr/0009-accept-stage-2-prd-owner-decisions-pd-01-22.md) | Accepted; `PD-12` superseded by ADR-0010 |
| [ADR-0010 — Data-subject request deadlines follow UU PDP](adr/0010-data-subject-request-deadlines-follow-uu-pdp.md) | Accepted |
| [ADR-0011 — Rate-limit failure posture is decided per endpoint class](adr/0011-rate-limit-failure-posture-per-endpoint-class.md) | Accepted |
| [ADR-0012 — Keep the VG-01 pin through Stage 2 and refresh to a release tag before VG-05](adr/0012-keep-vg-01-pin-and-refresh-to-release-tag-before-vg-05.md) | Accepted |
| [ADR-0013 — PD-03: v1 slices are contract-only, with no AWBMS-owned screen](adr/0013-pd-03-v1-slices-are-contract-only.md) | Accepted |
| [ADR-0014 — Step 5 data model decisions](adr/0014-step-5-data-model-decisions.md) | Accepted; group C mechanism superseded by ADR-0015 |
| [ADR-0015 — Step 6 authorization decisions](adr/0015-step-6-authorization-decisions.md) | Accepted |
| [ADR-0016 — Step 7 algorithm decisions](adr/0016-step-7-algorithm-decisions.md) | Accepted |
| [ADR-0017 — Revise the PRD, Master Blueprint and architecture validation after steps 5 to 7](adr/0017-revisions-after-steps-5-to-7.md) | Accepted |
| [ADR-0018 — Step 8 contract decisions](adr/0018-step-8-contract-decisions.md) | Accepted |
| [ADR-0019 — PRD revisions after step 8](adr/0019-prd-revisions-after-step-8.md) | Accepted |
| [ADR-0020 — Accept the step 5 to 8 artifacts as the specification inputs to gate 9](adr/0020-accept-step-5-to-8-artifacts.md) | Accepted |
| [ADR-0021 — Decisions on the SC-2, re-review and test strategy findings](adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) | Accepted |
| [ADR-0022 — School-domain admission as a post-v1 candidate, and the ADR-0021 open items](adr/0022-school-domain-admission-path-and-adr-0021-open-items.md) | Accepted |
| [ADR template](adr/TEMPLATE.md) | — |

### Development references

| Document | Status | Purpose |
|---|---|---|
| [Official Rust reference guide](development/RUST-OFFICIAL-REFERENCES.md) | Reference guidance | Primary-source catalogue, version-matched documentation, toolchain review, contributor and AI agent workflow |

### Versioning

| Document | Purpose |
|---|---|
| [Versioning policy](versioning/VERSIONING.md) | The `vX.Y.Z` model, bump rules, release procedure |
| [Writing changesets](versioning/CHANGESETS.md) | When a changeset is required and how to write one |

### Security

| Document | Status |
|---|---|
| [Security documentation index](security/README.md) | Current — see its own gap list |
| [Initial threat model](security/AWBMS-THREAT-MODEL.md) | Draft — awaiting human security review |
| [Privacy analysis / DPIA](security/AWBMS-PRIVACY-ANALYSIS.md) | Draft — awaiting privacy/legal review |
| [Security and privacy re-review (second pass of step 3)](security/AWBMS-SECURITY-PRIVACY-REREVIEW.md) | Draft — AI-prepared, not a human review · v0.2.1 · 2026-12-10; findings `RR-01`…`RR-23` (`#127`), each with a disposition after `#134` |
| [Step 6 RBAC, ABAC and RLS authorization matrix](security/AWBMS-AUTHORIZATION-MATRIX.md) | Accepted as the step 6 output by [ADR-0020](adr/0020-accept-step-5-to-8-artifacts.md), revised under [ADR-0021](adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) · v0.3.1 · 2026-12-10 — directions decided in ADR-0015; aligned with ERD v0.5.0, ADR-0016 (six database roles, `OA-09`, `MC-B`), ADR-0018 (rejection of a role grant) and ADR-0021 (security-template key, sealed message variables, broker-bound session) |
| [Security policy and vulnerability reporting](../SECURITY.md) | Current — pre-release, NOT PRODUCTION READY |
| [Supply-chain policy](security/supply-chain.md) | Current — `cargo-deny`, `cargo audit`, Dependabot, exception policy |

## How to read a document here

Claims are labelled. The vocabulary is defined in [§0.2 of the
validation](architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md#02-claim-labels)
and used across all documents:

| Label | Trust it because | Do not trust it for |
|---|---|---|
| `[F]` | It was checked against this repository at a stated commit | Anything about AWCMS or the outside world |
| `[C]` | Someone recorded it | Anything, until its gate is discharged |
| `[A]` | The design depends on it | It has not been established |
| `[D]` | It is binding | It may still be wrong; check the gate |
| `[R]` | It is a sensible default | A team may override it with a recorded decision |
| `[O]` | It is deliberately unresolved | Do not resolve it in passing |
| `[G]` | It names the evidence that would settle the matter | A gate reference is not a passed gate |

The most important thing to understand about this documentation set: of sixteen
verification gates, **five pass and eleven are open.**

- `VG-03`, `VG-04` — the Rust stack composes as assumed. Real evidence, narrow scope.
- `VG-15`, `VG-16` — standing structural conditions checked on every commit. They
  say nothing about whether an architectural claim is true.
- `VG-01` — **PASS** (2026-11-23). The AWCMS inventory is frozen, consumed by checks,
  and confirms `C-01`–`C-05` and `C-07` ([record](architecture/evidence/VG-01-PASS-2026-11-23.md)). An inventory, not parity.

**No gate covering AWBMS behaviour has passed.** Parity, performance and rollback
are all open, and no AWBMS module exists to test.

## Known gaps

These are absences, recorded so that nobody mistakes them for oversights.

| Gap | Blocked on | Tracked as |
|---|---|---|
| No AWCMS parity corpus: request/response body fixtures and an executing authorization-vector harness | an AWBMS HTTP runtime (after gate 9) | `VG-05` |
| No reviewed threat model or privacy analysis (drafts await human review), no accepted ERD (draft, directions in ADR-0014), no accepted RBAC/ABAC/RLS matrix (draft, `#105`), algorithm specification or contracts | §50 steps 3 and 5–8 | `#63`, `#104`–`#107` |
| No AWBMS application module — the workspace holds only `crates/verification` | Blueprint sign-off, §51 step 10 | `VG-02` |
| No performance baseline for AWBMS or AWCMS (acceptance policy decided: no-regression, ADR-0006) | benchmark corpus, §23.1 | `VG-09`, `OD-06` |

Licensing is decided by [ADR-0005](adr/0005-licence-mit-and-dependency-licence-allow-list.md): AWBMS is MIT
([`LICENSE`](../LICENSE)), and dependencies are held to the allow-list in `deny.toml`, enforced in CI.

## Documents that do not exist yet

The [validation's §9](architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md#9-proposed-cargo-workspace)
proposes `docs/adr/`, `docs/architecture/` and `docs/security/`. The first two
now exist. `docs/security/` holds the supply-chain policy; the rest of it is a placeholder.

The [engineering lifecycle in
§50](architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md#50-mandatory-engineering-lifecycle)
lists eighteen stages (product development flow v2.0.0, [`ADR-0004`](adr/0004-adopt-product-development-flow-v2.md)). Stage 1 — the Master Blueprint — was signed off on 2026-11-23 ([ADR-0008](adr/0008-close-od-03-05-06-resolve-assumptions-sign-off-stage-1.md)); Stage 2 (PRD) is next. Its
required contents are in §49.2, and its entry conditions in §49.1.
