# AWBMS Test Strategy and Anonymised Test Data Plan

| Field | Value |
|---|---|
| Document version | v0.2.0 |
| Date | 2026-12-10 |
| Status | **DRAFT / PROPOSED — input to gate 9; awaits owner approval of the document; subject to revision after #63 review.** v0.2.0 records [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) (owner, 2026-12-10): owner decisions B1, C1, D1 and E1 of [section 9](#9-owner-decisions-required) are accepted and decision A is deferred until the `#63` review ends; the register gains `TST-123`…`TST-135` for the changes of the alignment change `#134` ([section 12](#12-changes-in-v020)). This document decides nothing beyond those ADR points. Where it relies on an accepted decision it cites the ADR; every other statement is a proposal `[R]`, an assumption `[A]`, an open item `[O]` or a fact `[F]` checked at `63c018a` (`main`). The `TST-` register is a plan, not evidence: no test in it has been run as written |
| Tracker | [#126](https://github.com/ahliweb/awbms/issues/126) |
| Lifecycle stage | Input to gate 9, Cross-Spec Review / Definition of Ready ([ADR-0004](../adr/0004-adopt-product-development-flow-v2.md), [validation §50](../architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md#50-mandatory-engineering-lifecycle) step 9); answers the rule of [PRD §12](../product/AWBMS-PRD.md#12-traceability) that every `Must` requirement reaches at least one `TST-` before gate 9 |
| Inputs | [AWBMS PRD](../product/AWBMS-PRD.md) (`REQ-001`…`REQ-086`, `CAP-`, `MET-`, `PD-`); [step 7 algorithm specification](AWBMS-ALGORITHM-SPECIFICATION.md) v0.3.0 (`ALG-nn.Vk`, `SA-nn`); [step 6 authorization matrix](../security/AWBMS-AUTHORIZATION-MATRIX.md) v0.3.0 (`AZV-01`…`AZV-53`); [step 8 contracts](AWBMS-CONTRACTS-STEP-8.md) v0.2.0 and `contracts/awbms/` (`0.2.0-draft`); [step 5 ERD](../data/AWBMS-ERD-DATA-DICTIONARY.md) v0.5.0; [architecture validation](../architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md) §23.1, §28, §46, §47, Appendix E (`VG-01`…`VG-16`); [Stage 1 gate register](../architecture/AWBMS-STAGE-1-GATES.md) and `gates.json`; [pre-production evidence specification](../architecture/AWBMS-PRE-PRODUCTION-EVIDENCE.md); [privacy analysis](../security/AWBMS-PRIVACY-ANALYSIS.md) and [threat model](../security/AWBMS-THREAT-MODEL.md) (both drafts awaiting review `#63`); the workflows under `.github/workflows/`; `crates/verification/`; ADR-0004, ADR-0009 to ADR-0019 and [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) |
| Decides | **Nothing.** No ADR, requirement, gate, register row, ERD table, matrix cell or contract is changed. Points where another document needs correction are in [section 10](#10-findings-on-other-documents); this document does not edit them |
| Implementation | **Blocked until gate 9.** This document contains no test code, no workflow change and no tool selection. Gate 9 remains a human decision |

## Contents

1. [Purpose, scope and limits](#1-purpose-scope-and-limits)
2. [Conventions](#2-conventions)
3. [Test levels](#3-test-levels)
4. [Register of tests](#4-register-of-tests)
5. [Anonymised test data plan](#5-anonymised-test-data-plan)
6. [Proposed Definition of Done for issues 11 to 24](#6-proposed-definition-of-done-for-issues-11-to-24)
7. [Coverage summary](#7-coverage-summary)
8. [Assumptions and open items](#8-assumptions-and-open-items)
9. [Owner decisions required](#9-owner-decisions-required)
10. [Findings on other documents](#10-findings-on-other-documents)
11. [Hand-off to gate 9](#11-hand-off-to-gate-9)
12. [Changes in v0.2.0](#12-changes-in-v020)

## 1. Purpose, scope and limits

**Purpose.** The gate 9 checklist asks whether a test strategy and an anonymised test data plan exist, and [PRD §12](../product/AWBMS-PRD.md#12-traceability) says a `Must` requirement with no test is a Definition-of-Ready defect. Neither existed. Steps 5 to 8 left verification obligations in four places: the acceptance scenarios of the PRD, the `ALG-nn.Vk` obligations of step 7, the `AZV-nn` vectors of step 6, and the examples and `operationId` values of step 8. This document collects them into one plan that a later step can turn into issues without re-reading five documents.

**What it contains.**

- A closed list of nine test levels, where each runs, and which gate it serves ([section 3](#3-test-levels)).
- A register of tests, `TST-001` onward, each tracing to one or more `REQ-` identifiers and naming the existing obligation it implements ([section 4](#4-register-of-tests)).
- The test data plan: data classes, rules, retention and who approves an exception ([section 5](#5-anonymised-test-data-plan)).
- A proposed Definition of Done for the open backlog issues `#11` to `#24` ([section 6](#6-proposed-definition-of-done-for-issues-11-to-24)).
- Coverage computed from the register and its sources ([section 7](#7-coverage-summary)), open items ([section 8](#8-assumptions-and-open-items)), owner decisions ([section 9](#9-owner-decisions-required)), findings on other documents ([section 10](#10-findings-on-other-documents)) and the hand-off to gate 9 ([section 11](#11-hand-off-to-gate-9)).

**Not in this document.**

- Test code, a CI workflow, a branch-protection change, a new dependency or a choice of test tool. Candidate tools that earlier documents name are marked `[O]` ([section 3.2](#32-tooling)).
- Any change of gate status. A planned test is not a passed gate (`[G]` names a gate and nothing more).
- Human-run activities that no machine test replaces: the consumer walkthroughs `SC-1`…`SC-6` of [ADR-0013](../adr/0013-pd-03-v1-slices-are-contract-only.md), user acceptance testing (lifecycle step 14), the Go/No-Go meeting (gate 15) and the legal review of retention periods. v1 has no AWBMS-owned screen (ADR-0013), so there is no interface test level.
- A mapping of every threat `THR-nnn` to a test. The register traces to requirements; threat coverage is shown as an approximation in [section 7.5](#75-threat-coverage-informational) and belongs to the generated traceability matrix (`#125`) and the security re-review (`#127`).
- Corrections to other documents. They are listed in [section 10](#10-findings-on-other-documents).

**Evidence limits.** `[F]` At `63c018a` the repository holds one Rust crate, `crates/verification`, with three test files (`rls.rs`, `authorization.rs`, `contract_mock.rs`) and one SQL fixture (`tests/fixtures/vg04_rls.sql`). They exercise a probe table pair, a Rust decision function and an example-replay mock. No domain module, route, worker, migration or limiter exists. `[F]` The matrix marks 8 of its 47 vectors as extending the spike (`AZV-01`, `AZV-02`, `AZV-03`, `AZV-07`, `AZV-08`, `AZV-10`, `AZV-13`, `AZV-21`), so those register rows are partly seeded by existing code. `[F]` The `contract` and `operational` rows for the independence check, the dependency audit and the example-replay mock are likewise partly seeded by existing checks ([section 3](#3-test-levels)); no other row has anything behind it yet. Every number marked `[A]` in the PRD ([§8](../product/AWBMS-PRD.md#8-capacity-assumptions)) stays an assumption wherever a test below repeats it.

## 2. Conventions

### 2.1 Claim labels

Labels are those of [validation §0.2](../architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md#02-claim-labels). `[F]` is a fact checked in this repository at `63c018a` or by a command named here. `[C]` is a recorded external claim; every statement about AWCMS or AWCMS-Astro is `[C]` and rests on the frozen corpus at the pin of [ADR-0012](../adr/0012-keep-vg-01-pin-and-refresh-to-release-tag-before-vg-05.md) (`v10.1.0`). `[R]` is a recommendation, `[A]` an assumption, `[O]` an open question or an unmade choice, and `[G]` names a gate. Existing GitHub Actions workflows are named with their file; a workflow, job or tool that does not exist is written as a proposal.

### 2.2 Grammar of the register

The register of [section 4](#4-register-of-tests) is an interface to the traceability script of issue `#125`, so its row grammar is fixed. A row is:

```text
| `TST-nnn` | `REQ-nnn`, `REQ-nnn` | level | what is verified | source | owner | data class |
```

| Cell | Rule |
|---|---|
| `TST-nnn` | Three digits, allocated in order from `001` with no gap and no duplicate. `[R]` After approval a number is never reused or renumbered; a change is an amendment recorded in a changeset |
| `REQ-nnn` list | Only `REQ-` identifiers of the PRD, in backticks, separated by a comma and a space |
| level | One of the nine levels of [section 3](#3-test-levels) |
| what is verified | One short statement of the behaviour and its boundary. It repeats no identifier of the second cell |
| source | The existing obligation the test implements, never a new behaviour. `PRD scenario` means the acceptance scenario and the requirement text of each requirement in the second cell. Otherwise: `ALG-nn.Vk` (step 7), `AZV-nn` (step 6), `SA-nn` (step 7 assumption with a validation obligation), `VG-nn`, or an `operationId` of the OpenAPI file in backticks |
| owner | `[R]` The gate `VG-nn` that the requirement or its decision cites, and the open backlog issues `#11`…`#24` whose title covers the work. Naming an issue says where the test belongs; it does not start the issue. `unassigned [O]` means no gate and no issue title fits |
| data class | One of `S`, `F`, `M`, `P`, `N` ([section 5.1](#51-data-classes)) |

### 2.3 Reading a register row

`[R]` A test is satisfied only when every obligation in its source cell is demonstrated by an automated test, or by a recorded rehearsal for the `operational` and `migration` levels, that passes in the environment of its level on the commit under review. A test that could not run is reported as not run, never as passed (the rule of [pre-production evidence §2](../architecture/AWBMS-PRE-PRODUCTION-EVIDENCE.md#2-how-a-gate-counts-as-in-place)). One test may serve several requirements; the requirement is covered when all tests that name it are satisfied. Where a row has no `ALG-`, `AZV-` or `operationId` in its source, it rests on the PRD scenario alone and is only as strong as that scenario.

## 3. Test levels

`[R]` The nine levels below are a closed list. A test sits at the lowest level that still crosses the boundary it must prove: a behaviour of one function is `unit` even if a database could also show it. Adding a level is an amendment of this document.

| Level | What it proves | Where it runs | Environment | Gates |
|---|---|---|---|---|
| `unit` | A pure function, state machine or property holds, on a fake clock and a seeded random source, with no I/O ([algorithm specification §4.2](AWBMS-ALGORITHM-SPECIFICATION.md#42-clock-randomness-and-the-test-seam) `[R]`) | `[F]` `cargo test --workspace --all-targets --locked` in the job `VG-03 / VG-04 Rust + PostgreSQL verification` of `verification.yml`, on every pull request and every push to `main`; today one policy test exists in `crates/verification/tests/authorization.rs`. `[R]` property, model-check and fuzz tools are `[O]` | Toolchain only | `VG-07`, `VG-11`, `VG-14` |
| `integration-db` | Behaviour of real PostgreSQL under the real database roles (policies, grants, constraints, locks, atomicity), and of the service driven in process with the object store and mail provider replaced by in-memory or filesystem adapters (`AD-17`) | `[F]` the same job: service container `postgres:18.7`, `tests/fixtures/vg04_rls.sql` applied by the admin URL, tests connect as a non-superuser role (`AWBMS_TEST_DATABASE_URL`); existing tests `rls.rs` and `authorization.rs`. Everything beyond the probe tables is `[R]` | Disposable PostgreSQL; the roles of the ERD §3; isolation per test is `[O]` | `VG-04` (PASS), `VG-06`, `VG-07`, `VG-10`, `VG-11`, `VG-14`, `VG-05` |
| `contract` | Static and conformance checks of the implemented surface against reviewed specifications: contract files, route table, policy bindings, module manifests, repository invariants, and the example-replay mock | `[F]` `check-docs.sh` (job `Documentation gate` of `docs.yml`) fails when `contracts/awbms/mock/examples.json` differs from the OpenAPI examples; `contract_mock.rs` and `tools/vg15_independence.rs` run in the Rust job. `[R]` Route-set equality, module DAG, route-to-policy check and contract diff are not built; no OpenAPI or AsyncAPI validator is installed (`A8-01` of the step 8 contracts) and its choice is `[O]` | Checkout only | `VG-02`, `VG-07`, `VG-08`, `VG-15`, `VG-05` |
| `security-negative` | Adversarial behaviour at the request boundary: forged input, cross-tenant requests, neutral responses, canary leakage, callbacks, abuse limits; the expected result is a refusal or an identical neutral response | `[R]` per pull request in the Rust job, driving the router in process as `contract_mock.rs` already does (`[F]` its README says no network port is needed). The static secret and SAST leg `keamanan.yml` (`[F]` gitleaks, OpenGrep) is not part of this level | As `integration-db`; a hostile-client harness is `[O]` | `VG-05`, `VG-06`, `VG-07`, `VG-14` |
| `parity` | Behavioural equality of AWBMS and the frozen legacy corpus on the 13 consumed and 2 committed consumer paths, with the normalisation allow-list and approved-deviation register of [pre-production evidence §4.1](../architecture/AWBMS-PRE-PRODUCTION-EVIDENCE.md#41-vg-05--semantic-parity-and-security-corpus) | `[F]` Nothing runs AWBMS against the corpus. `vg01-baseline-delta.yml` (weekly report of upstream movement) and `vg01-freeze.yml` (manual regeneration) concern the corpus, not AWBMS. `[R]` A harness under `tests/parity/` (the path of Appendix E) on a CI server | Frozen corpus under `contracts/legacy/awcms/`; a running AWBMS | `VG-05`, `VG-01` (input) |
| `performance` | Latency, throughput, resource use and regression thresholds on identical infrastructure, dataset and workload ([validation §23.1](../architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md#231-required-benchmark-corpus)) | `[F]` None exists and no benchmark has been designed. `[R]` On a CI server or a dedicated host ([section 3.1](#31-placement-and-run-time)) | Seeded synthetic dataset, environment manifest, load generator `[O]` | `VG-09`; its correctness precondition is `VG-05`, `VG-06`, `VG-07`, `VG-11` |
| `resilience` | Behaviour under injected faults: killed worker, forced transaction failure, provider or object-store delay, cache eviction, counter-store failure, restore with the erasure ledger | `[F]` None exists. `[R]` Per pull request where run time allows (fake clock and fault points), otherwise scheduled on a CI server | Fault points and a clock seam `[O]` | `VG-11`, `VG-12`, `VG-14` |
| `migration` | Moving data and ownership from AWCMS: deterministic, resumable, reconciled; ledger immutable; importer least privilege; queue ownership transfer | `[F]` None exists: there is no importer, ledger or migration. `[R]` An isolated environment under production controls wherever class `M` data is used | Frozen snapshot; importer logins | `VG-10`, `VG-12`, `VG-05` |
| `operational` | Process, release and environment checks that are not a per-commit automated test: dependency audit, SBOM, availability probe, alert to runbook, restore and rollback rehearsal, shadow-read period, observation window | `[F]` The job `Supply chain (cargo-deny + RustSec)` of `verification.yml` (`cargo deny --locked check`, `cargo audit --deny warnings`, weekly schedule) and the job `keamanan / sast-rahasia-dependensi` of `keamanan.yml`. The rest is `[R]` | Production-like or production environments | `VG-12`, `VG-13`, `VG-05`, `VG-02` |

### 3.1 Placement and run time

`[F]` `AGENTS.md` allows CI on the work machine only below 60 seconds and 5 vCPU per command, through the `ci-lokal` wrapper, and says a full Cargo test run usually exceeds that and runs on the GitHub CI. `[R]` The levels `performance`, `migration`, `operational` and the large `resilience` rows (10,000 jobs, a 30-minute load run, a restore rehearsal) therefore run on GitHub Actions or on a dedicated environment, never on the work machine. `[O]` No workflow of this repository runs them today; where they run, and who pays for the environment, is open ([section 8](#8-assumptions-and-open-items), `TO-02`). Per [AGENTS.md](../../AGENTS.md), a pull request that needs CI the local limit forbids waits for a CI server.

### 3.2 Tooling

`[O]` No test tool is selected here. [Validation §46 and §47](../architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md#46-testing-strategy) name `proptest`, `loom` and `cargo-fuzz`, and [§28](../architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md#28-maintainability-and-code-quality-gates) lists `cargo nextest`; they are prose recommendations, not `AD-` decisions, and each adds supply-chain surface (`AD-22`, `VG-13`). Still undecided, with no candidate named anywhere: the load generator, the OpenAPI and AsyncAPI validator, the fault-injection mechanism and the per-test database isolation. [Pre-production evidence §2](../architecture/AWBMS-PRE-PRODUCTION-EVIDENCE.md#2-how-a-gate-counts-as-in-place) prefers an in-repository Rust checker for repository-specific logic and requires a recorded decision before a non-Rust tool is adopted. Owner decision C in [section 9](#9-owner-decisions-required) concerns when to decide.

### 3.3 What counts as in place

`[R]` For the static gates of the `contract` level the six conditions of [pre-production evidence §2](../architecture/AWBMS-PRE-PRODUCTION-EVIDENCE.md#2-how-a-gate-counts-as-in-place) apply unchanged: required in CI on every pull request that can affect the surface, fail closed, a seeded-violation fixture that the gate is shown to reject, landed in the same change as the surface it guards, recorded as an evidence record, and exceptions as entries with owner, expiry and compensating control. This document adds nothing to them.

## 4. Register of tests

`[R]` One row is one verification family: the smallest set of obligations that one owner can implement and one run can report. `135` rows cover `86` of the `86` requirements of the PRD. The notation is in [section 2.2](#22-grammar-of-the-register). Operation identifiers are those of `contracts/awbms/openapi/awbms-api.openapi.yaml`; most operations of waves 2 and 3 are still `outline` in the contract, so a row that cites one inherits that status.

| TST | REQ | Level | What is verified | Source | Owner | Data class |
|---|---|---|---|---|---|---|
| `TST-001` | `REQ-001` | integration-db | Application role sees only own-tenant rows on every tenant-scoped table; a missing, empty, malformed or session-level tenant context gives zero rows and no write; a direct query without the application predicate returns 0 rows of another tenant | PRD scenario, `AZV-01`, `AZV-02`, `AZV-03`, `AZV-07` | `VG-06`, #12, #22 | `S` |
| `TST-002` | `REQ-001`, `REQ-071` | integration-db | Composite foreign keys refuse a child that names another tenant's or a missing parent with one error class and no existence signal; exactly the five tables on the allow-list lack row security and a new global table is flagged | `AZV-04`, `AZV-12`, `ALG-20.V4` | `VG-06`, #12, #22 | `S` |
| `TST-003` | `REQ-001`, `REQ-021` | integration-db | Database roles carry the declared flags; the application role cannot assume the owner, run DDL, alter policies or truncate; the owner has no policy bypass; no privilege is granted to PUBLIC | `AZV-08`, `AZV-09`, `AZV-10`, `AZV-11` | `VG-06`, #12, #22 | `S` |
| `TST-004` | `REQ-001` | integration-db | A permission lookup against the access-control tables works through the tier-2 read, and a permission-based SELECT policy added to them in a throwaway migration fails with a recursion error | `AZV-05` | `VG-06`, #12, #22 | `S` |
| `TST-005` | `REQ-001`, `REQ-022` | security-negative | A session of one tenant requesting another tenant's resource gets the stable denial envelope with no payload, and one audit row names the actor's tenant, the target tenant and no token | PRD scenario, `AZV-38` | `VG-06`, #12, #22 | `S` |
| `TST-006` | `REQ-002` | operational | The production deployment inventory lists exactly one application deployment per environment and every dedicated deployment cites a recorded decision | PRD scenario | unassigned `[O]` | `N` |
| `TST-007` | `REQ-003` | integration-db | Provisioning creates tenant, initial administrator and module set within 300 s and only the enabled modules respond; a duplicate tenant key leaves no partial tenant; a provisioning grant with a null tenant works only while the tenant is provisioning | PRD scenario, `ALG-21.V2`, `AZV-42` | `VG-06`, #12, #22 | `S` |
| `TST-008` | `REQ-004` | integration-db | Suspension denies three sessions and one credential within 60 s and the application role on the next statement while the worker proceeds; reactivation restores the same data and revoked sessions stay revoked; lookup of a deactivated host returns nothing within the declared bound | PRD scenario, `ALG-21.V1`, `ALG-03.V4`, `AZV-06` | `VG-06`, #12, #22 | `S` |
| `TST-009` | `REQ-001`, `REQ-004` | integration-db | During offboarding the application role is denied and the export job reads; the export of one tenant holds no row of another tenant and no secret column | `ALG-21.V3`, `ALG-21.V4` | `VG-06`, #12, #22, `VG-14` | `S` |
| `TST-010` | `REQ-005` | integration-db | The raw session token is returned once; a dump of the session store cannot authenticate; the password-hash column reads as zero rows to the human mode and only the matching row to the authenticating mode; the worker cannot select secret columns but can delete a due row | PRD scenario, `ALG-07.V6`, `AZV-26`, `AZV-27` | `VG-05`, #13, #14 | `S` |
| `TST-011` | `REQ-009` | integration-db | Four failures from address A and one from B lock the account on the fifth; the correct password is refused for 15 minutes with the stable error and a sixth failure does not extend the lock; 20 concurrent failures keep the counter consistent; the lock expires exactly at its end time | PRD scenario, `ALG-06.V1`, `ALG-06.V3`, `ALG-06.V7` | `VG-05`, #13, #14 | `S` |
| `TST-012` | `REQ-005`, `REQ-009` | security-negative | An unknown login and a wrong password give the same outcome and the same number of hash operations; sign-in against an existing and a non-existing tenant and account is admitted and refused identically | `ALG-06.V2`, `ALG-02.V4` | `VG-05`, #13, #14 | `S` |
| `TST-013` | `REQ-008` | integration-db | A used time-based code and a used recovery code are refused; a privileged operation 11 minutes after authentication returns the step-up challenge with no effect, succeeds after step-up and the old token is then refused | PRD scenario, `ALG-06.V4`, `ALG-07.V5` | `VG-05`, #13, #14 | `S` |
| `TST-014` | `REQ-010` | integration-db | A user whose password is hashed in the AWCMS format signs in, the hash is rewritten once to current parameters, and a plaintext or unrecognised hash format is refused | PRD scenario, `ALG-06.V5` | `VG-05`, #13, #14 | `F` |
| `TST-015` | `REQ-005` | security-negative | A password-reset link is built from the tenant's configured domain even when the request Host header is hostile | `ALG-06.V6` | `VG-05`, #13, #14 | `S` |
| `TST-016` | `REQ-006` | integration-db | A session revoked at T0 is denied at T0 plus 5 s while a request already in flight at T0 completes; logout, administrator revocation, password reset and membership removal each end the session within 5 s | PRD scenario, `ALG-07.V1` | `VG-05`, #13, #14 | `S` |
| `TST-017` | `REQ-007` | unit | With a fake clock a session idle for 31 minutes is denied and a session of age 12 h 1 min is denied regardless of activity | PRD scenario, `ALG-07.V2` | `VG-05`, #13, #14 | `S` |
| `TST-018` | `REQ-005`, `REQ-006` | integration-db | A session authenticated before a password change is denied by its epoch even when its revocation statement was skipped; two concurrent rotations leave exactly one valid token | `ALG-07.V4`, `ALG-07.V7` | `VG-05`, #13, #14 | `S` |
| `TST-019` | `REQ-006`, `REQ-030` | resilience | After a full cache eviction a revoked session is still denied and permissions equal their earlier values; a revoked, an expired and a future-dated assignment are denied or effective on the next statement with no cache | PRD scenario, `ALG-07.V3`, `ALG-04.V3`, `AZV-16` | `VG-05`, #13, #14 | `S` |
| `TST-020` | `REQ-011` | security-negative | An AWCMS session token captured before the identity cutover is refused with 401 and the user is prompted to sign in again; no legacy session namespace is accepted | PRD scenario | `VG-05`, #13, #14 | `F` |
| `TST-021` | `REQ-012` | integration-db | A credential for one tenant with read scope and 90-day expiry is denied on day 91; revoked on day 10 it is denied within 5 s; the secret is not retrievable after issuance | PRD scenario, `ALG-09.V1` | `VG-05`, #13, #14 | `S` |
| `TST-022` | `REQ-012`, `REQ-018` | integration-db | A write credential is unusable until a different principal approves it; scoping a credential or role to a privileged or platform-scope key fails at the database trigger and in the application | `ALG-09.V4`, `ALG-09.V5`, `AZV-19` | `VG-07`, #13, #22 | `S` |
| `TST-023` | `REQ-013` | security-negative | A legacy-format machine credential is accepted on a build-time read before the sunset date and rejected after it; it is rejected on an anonymous browser path and on a write path at any date | PRD scenario, `ALG-09.V3` | `VG-05`, #13, #14 | `F` |
| `TST-024` | `REQ-014` | security-negative | A credential bound to tenant A that asserts tenant B, or a credential presented with the host of tenant B, gets a denial with no content and one audit row under tenant B that does not name the credential's own tenant; asserting tenant A proceeds | PRD scenario, `ALG-01.V5`, `ALG-09.V2`, `AZV-28` | `VG-06`, #12, #22 | `S` |
| `TST-025` | `REQ-005`, `REQ-012` | security-negative | A forged client-address header without the broker credential is bucketed by the TCP peer; the broker credential outside its address range is refused; it cannot be scoped to another key or read content | `ALG-08.V1`, `ALG-08.V2`, `ALG-08.V3`, `AZV-47` | `VG-05`, #13, #14 | `S` |
| `TST-026` | `REQ-015` | integration-db | A user reads and updates their own profile (a 120-character display name succeeds) and is denied another user's profile without the permission | PRD scenario, `getOwnProfile`, `getProfile` | `VG-07`, #13, #22 | `S` |
| `TST-027` | `REQ-051` | contract | The two committed future paths, machine-credential management and session inspection, have contract entries with synthetic examples and the contract check passes | PRD scenario, `accessListMachineCredentials`, `introspectAuthSession` | `VG-08`, #23 | `S` |
| `TST-028` | `REQ-016` | contract | A static check lists every route and fails when one reaches a repository without the central authorize decision; a seeded route without a policy binding fails the build | PRD scenario, `ALG-01.V3`, `ALG-04.V5` | `VG-07`, #13, #22 | `N` |
| `TST-029` | `REQ-016`, `REQ-017` | integration-db | For each seeded role template, permission key and actor class the decision equals the matrix cell; a generated probe over every table, command and actor letter shows zero deviations; a principal with no role reads no content and cannot insert | `ALG-04.V1`, `AZV-13`, `AZV-14` | `VG-07`, #13, #22 | `S` |
| `TST-030` | `REQ-016` | unit | Property tests of the attribute-rule evaluator: adding a deny rule never turns Deny into Allow, adding an allow rule never turns Allow into Deny when a match exists, and an invalid rule shape is always Invalid | `ALG-04.V2` | `VG-07`, #13, #22 | `S` |
| `TST-031` | `REQ-016` | integration-db | A deny row beats an allow from another role so publication is denied; a forced failure of the decision-log insert still returns a denial | `ALG-04.V4`, `AZV-15` | `VG-07`, #13, #22 | `S` |
| `TST-032` | `REQ-017` | integration-db | A grantor lacking key K can neither assign a role that carries K nor add K to a role; a grant succeeds exactly when its keys are within the grantor's effective keys; an administrator can grant only within their own tenant | PRD scenario, `ALG-10.V2`, `ALG-10.V3`, `AZV-18` | `VG-07`, #13, #22 | `S` |
| `TST-033` | `REQ-017`, `REQ-018` | integration-db | A system role cannot be edited or deleted and a custom role with a live assignment cannot be deleted; a role named admin carries only assigned permissions; a tenant administrator cannot edit or disable a seeded rule or combine audit export with role management | PRD scenario, `ALG-10.V4`, `AZV-20`, `AZV-44` | `VG-07`, #13, #22 | `S` |
| `TST-034` | `REQ-018` | integration-db | One principal that requests and approves the same privileged grant is refused and audited; a second principal can reject it, after which approval is refused; the last holder of the approval permission cannot be revoked; requester, target and verifier cannot execute or reject | PRD scenario, `ALG-10.V1`, `ALG-10.V5`, `ALG-10.V6`, `AZV-43` | `VG-07`, #13, #22 | `S` |
| `TST-035` | `REQ-019` | integration-db | A module disabled for the tenant denies its routes (for example the newsletter subscribe path called anonymously) and enabling it makes the same call succeed | PRD scenario, `AZV-17`, `setModuleEnabled` | `VG-07`, #24 | `S` |
| `TST-036` | `REQ-020` | integration-db | A failure forced after the audit write leaves neither the change nor the audit row, and failure injection between every pair of pipeline steps leaves no partial effect; on success both exist with one correlation identifier | PRD scenario, `ALG-05.V1`, `ALG-01.V1` | `VG-06`, #19, `VG-11` | `S` |
| `TST-037` | `REQ-020`, `REQ-033` | integration-db | Two concurrent transactions on one aggregate produce events whose order equals commit order | `ALG-05.V3` | `VG-11`, #19, #22 | `S` |
| `TST-038` | `REQ-020`, `REQ-027` | security-negative | An audit or outbox payload that carries a canary secret or address is rejected by schema validation; a restricted setting is hidden without its key and the payload column of the outbox table is refused to the application role | `ALG-05.V2`, `AZV-24` | `VG-06`, #19 | `S` |
| `TST-039` | `REQ-021` | integration-db | The application role, a tenant administrator and the worker cannot update or delete an audit row and a mismatched actor kind is refused; the refused attempt is itself audited | PRD scenario, `ALG-05.V4`, `AZV-31` | `VG-06`, #19 | `S` |
| `TST-040` | `REQ-022` | security-negative | A denial of an identified actor writes one record with actor, target tenant and no token; 10,000 failed sign-ins with unknown tokens in one minute move the failure counter and limiter metrics and grow the audit store only by the account locks that result | PRD scenario | `VG-06`, #19 | `S` |
| `TST-041` | `REQ-023` | integration-db | Changing the retention of operational logs leaves audit retention unchanged and a reader of operational logs cannot read audit records | PRD scenario | `VG-06`, #19 | `S` |
| `TST-042` | `REQ-024` | performance | With 1,000,000 synthetic audit rows in one tenant, a search by actor over 7 days returns at p95 of at most 500 ms and no row of another tenant | PRD scenario, `searchAuditEvents` | `VG-09` | `S` |
| `TST-043` | `REQ-025` | contract | Module admission rejects a dependency cycle with the cycle named, a duplicate route and a module that omits a required declaration, on seeded violation fixtures | PRD scenario | `VG-02`, #24, #11 | `S` |
| `TST-044` | `REQ-026` | integration-db | Disabling a module for a tenant denies its routes within 60 s and writes one audit record | PRD scenario, `setModuleEnabled` | `VG-02`, #24 | `S` |
| `TST-045` | `REQ-027` | security-negative | A canary password, token and address pushed through sign-in, subscribe and job paths appear in no log, trace or metric output, and a canary client address never appears in the exported counter table | PRD scenario, `ALG-02.V6` | `VG-02`, #18 | `S` |
| `TST-046` | `REQ-028` | security-negative | An anonymous 17 KiB POST is refused before processing with the stable error and a 16 KiB body is processed; a body one byte over the limit is refused before parsing and a streamed body without a length is cut at the limit | PRD scenario, `ALG-01.V2` | `VG-09`, #18 | `S` |
| `TST-047` | `REQ-028` | unit | Start-up refuses each invalid limiter or limit configuration: absent, non-numeric or out of range | `ALG-02.V5` | `VG-09`, #18 | `N` |
| `TST-048` | `REQ-029` | resilience | With the database pool exhausted 200 requests arrive and the excess receive the retryable overload response within 1 s; with a fake clock past the deadline the transaction step never begins and the response is OVERLOADED | PRD scenario, `ALG-01.V4` | `VG-09`, #18 | `S` |
| `TST-049` | `REQ-029`, `REQ-064`, `REQ-066` | resilience | Per endpoint class, a counter-store restart, partition, pool exhaustion, slow response and replica restart each yield the failure posture decided in ADR-0011 | `ALG-02.V1` | `VG-09`, #18 | `S` |
| `TST-050` | `REQ-064`, `REQ-066` | integration-db | 50 parallel requests against a limit of 5 admit exactly 5 and the stored count equals 5; requests at the window edges follow the fixed-window rule; the counter table reads as zero rows without its lookup key and accepts no update other than the count | `ALG-02.V2`, `ALG-02.V3`, `AZV-46` | `VG-09`, #18, `VG-11` | `S` |
| `TST-051` | `REQ-031` | operational | The dependency audit leg fails on a known vulnerability, licence or source violation; a new critical advisory is triaged within 24 h and remediated or risk-accepted within 72 h; a release without an SBOM fails the release gate | PRD scenario, `VG-13` | `VG-13` | `N` |
| `TST-052` | `REQ-032` | contract | The independence check finds no submodule, path dependency or git dependency on AWCMS and rejects a seeded violation | PRD scenario, `VG-15` | `VG-15` | `N` |
| `TST-053` | `REQ-033` | integration-db | A publish whose transaction rolls back after the event write leaves no event; on commit the change and exactly one event exist | PRD scenario, `ALG-13.V1` | `VG-11`, #19, #22 | `S` |
| `TST-054` | `REQ-034` | integration-db | 1,000 committed events are each delivered at least once with p95 dispatch lag of at most 30 s and duplicates carry the same event identifier | PRD scenario, `ALG-13.V2` | `VG-11`, #19, #22 | `S` |
| `TST-055` | `REQ-034` | integration-db | A duplicate delivery produces one effect at the consumer; with tenants A and B pending, a claim in A's context touches only A and the worker reads only the permitted tenant columns | `ALG-13.V3`, `ALG-13.V5`, `AZV-37` | `VG-11`, #19, #22 | `S` |
| `TST-056` | `REQ-034`, `REQ-036` | unit | For any interleaving of two dispatchers over one batch the at-most-one-claim invariant holds, by model check or loom-style test | `ALG-13.V6` | `VG-11` | `S` |
| `TST-057` | `REQ-035` | integration-db | A consumer or job that always fails, or a handler that panics, is dead-lettered after 8 attempts and is visible to operators; replay creates one audit record | PRD scenario, `ALG-13.V4`, `ALG-14.V3`, `listDeadLetters` | `VG-11`, #22 | `S` |
| `TST-058` | `REQ-036` | resilience | With 4 workers and 10,000 jobs and one worker killed mid-run, every job completes once in effect and none is claimed by two workers at once; a lost lease cannot commit | PRD scenario, `ALG-14.V1`, `ALG-14.V2` | `VG-11`, #22 | `S` |
| `TST-059` | `REQ-037` | resilience | With the provider delayed 30 s a request returns within the write target, transaction time stays below 100 ms and no provider call occurs while a transaction is open | PRD scenario, `ALG-14.V5` | `VG-05`, #22 | `S` |
| `TST-060` | `REQ-038` | integration-db | The same key and body sent twice with a simulated timeout between yield one resource, one event sequence and identical responses; 50 parallel sends yield one effect | PRD scenario, `ALG-12.V1`, `ALG-12.V2` | `VG-11`, #19, #22 | `S` |
| `TST-061` | `REQ-038`, `REQ-039` | integration-db | The same key with a different body gives a key-reused conflict and no effect and is reusable after 24 h on a fake clock; another principal replaying the key gets no replay and no data; a credential-issue replay never returns the secret | PRD scenario, `ALG-12.V3`, `ALG-12.V4`, `ALG-12.V5`, `AZV-29` | `VG-11`, #19, #22 | `S` |
| `TST-062` | `REQ-038` | unit | The request fingerprint is invariant under key order and whitespace and sensitive to every value | `ALG-12.V6` | `VG-11` | `S` |
| `TST-063` | `REQ-082` | migration | At queue ownership transfer the old owner stops claiming and drains before the new owner's first claim; no job is processed by both owners and the evidence record exists | PRD scenario, `ALG-14.V4` | `VG-12`, `VG-11` | `S` |
| `TST-064` | `REQ-040` | contract | Admission of a data-owning module with no lifecycle descriptor fails and names the missing descriptors; the coverage check reports every data-owning module | PRD scenario, `getRetentionOverview` | `VG-14`, #24 | `S` |
| `TST-065` | `REQ-041` | integration-db | Analytics events older than 90 days and their identifier-bearing aggregates are gone after the purge and the run is recorded; a recompute cannot move a date earlier than 24 hours ahead | PRD scenario, `ALG-15.V2`, `ALG-15.V5`, `listLifecycleRuns` | `VG-14` | `S` |
| `TST-066` | `REQ-042` | integration-db | An ordinary purge after the retention end leaves data under a legal hold (by row or through its parent) and audits the hold, and removes it after release; of 10,000 due rows exactly the held row remains and the elapsed time is recorded | PRD scenario, `ALG-15.V1`, `ALG-15.V3`, `AZV-32`, `AZV-35` | `VG-14`, `VG-09` | `S` |
| `TST-067` | `REQ-042` | security-negative | A content editor with no lifecycle permission cannot delete a held term; the placer of a hold cannot release it and another principal can; a row created for a held subject before the refresh is not lost to a non-lifecycle delete | `ALG-15.V4`, `AZV-33`, `AZV-34` | `VG-14` | `S` |
| `TST-068` | `REQ-041`, `REQ-042` | resilience | Killing the purge worker mid-batch and restarting loses no row and counts none twice | `ALG-15.V6` | `VG-14` | `S` |
| `TST-069` | `REQ-043` | integration-db | An erasure request leaves no identifiable row within 14 days, held data excluded; a portability export holds only the declared categories for the tenant | PRD scenario, `ALG-17.V2` | `VG-14` | `S` |
| `TST-070` | `REQ-085` | integration-db | By T0 plus 72 h the verified requester receives only the declared categories and the processing record, including a case verified at T0 plus 71 h 59 m; a consent withdrawal stops its purposes by then; an unverifiable requester receives nothing and the refusal is recorded | PRD scenario, `ALG-17.V1`, `getSubjectRequest` | `VG-14` | `S` |
| `TST-071` | `REQ-043`, `REQ-085` | security-negative | A subject request for an address that holds data and for one that holds none produce the same intake response; the verifier cannot execute the request | `ALG-17.V3`, `ALG-17.V4`, `submitSubjectRequest` | `VG-14` | `S` |
| `TST-072` | `REQ-043`, `REQ-085` | unit | With a fake clock the deadline alerts fire at 50 percent and 90 percent of the period and the breach record at the due time | `ALG-17.V5` | `VG-14` | `S` |
| `TST-073` | `REQ-044` | resilience | A restore to a point before an erasure erases the data again before the first request is served; a session revoked after the restore point is revoked again; killing the gate midway converges; an unreachable external ledger fails readiness | PRD scenario, `ALG-16.V1`, `ALG-16.V2`, `ALG-16.V3`, `ALG-16.V4` | `VG-14`, `VG-12` | `S` |
| `TST-074` | `REQ-045` | security-negative | Search from an unregistered origin returns no tenant data and no existence signal and from the registered origin only that tenant's results; the host of tenant A with the origin of tenant B resolves to nothing | PRD scenario, `ALG-03.V2`, `siteSearchQuery` | `VG-05`, `VG-06`, #12 | `S` |
| `TST-075` | `REQ-045` | integration-db | A verified host resolves and a pending, failed, deactivated or unknown host gives byte-identical responses with an equal query count; only the four permitted columns of the lookup are readable | `ALG-03.V1`, `AZV-36` | `VG-05`, `VG-06` | `S` |
| `TST-076` | `REQ-045` | unit | Host normalisation is idempotent and maps a trailing-dot, mixed-case, explicit-port and IDNA form of one name to the same name | `ALG-03.V3` | `VG-05` | `S` |
| `TST-077` | `REQ-045`, `REQ-062` | security-negative | A beacon from a registered origin whose body names another tenant gets the neutral acknowledgement and no event exists for either tenant | PRD scenario, `analyticsCollect` | `VG-05` | `S` |
| `TST-078` | `REQ-046` | integration-db | A custom domain stays inactive until proof of control and an unverified domain resolves to no tenant; a host that points at loopback, a metadata address or a rebinding name is refused; only the tenant that proves control becomes verified; losing the proof deactivates it after three retries | PRD scenario, `ALG-19.V1`, `ALG-19.V2`, `ALG-19.V3`, `ALG-19.V4`, `registerTenantDomain` | `VG-06`, #12 | `S` |
| `TST-079` | `REQ-047` | parity | Replay of the frozen fixture for each of the 13 consumed paths shows 0 unexplained differences; the anonymous classes reject a credential-based call shape and the build-time classes reject anonymous calls | PRD scenario, `VG-05`, `blogListPosts`, `siteSearchSuggest`, `newsletterUnsubscribe` | `VG-05`, #23 | `F` |
| `TST-080` | `REQ-047`, `REQ-049` | contract | The example-replay mock serves each of the 15 consumer paths with a success example and every named example is selectable; an unknown route and an unknown example name answer the error envelope | PRD scenario, `blogListMenus`, `mediaPublicOrigin`, `siteProfileComposedRead` | `VG-08`, #23 | `S` |
| `TST-081` | `REQ-048` | contract | Removing a field such as the post slug from the response fails the consumer-fixture comparison in CI unless the old shape is retained under a compatibility window | PRD scenario, `blogListPosts` | `VG-08`, #23 | `F` |
| `TST-082` | `REQ-049` | contract | A forced validation failure on any route returns a body that matches the error-envelope schema and exposes no internal detail | PRD scenario | `VG-08`, #16, #23 | `S` |
| `TST-083` | `REQ-050` | contract | A handler without a contract entry fails the route-set check and a planned entry is allowed; operationId values are unique and every route is specified | PRD scenario, `VG-08` | `VG-08`, #23 | `N` |
| `TST-084` | `REQ-052` | integration-db | A request for media identifiers m1, m2 and m3 where m3 does not exist returns m1 and m2 and reports m3 as unresolved with its identifier | PRD scenario, `mediaResolveObjects` | `VG-05`, #17 | `S` |
| `TST-085` | `REQ-053` | resilience | With the object store down, registering photo.jpg with its SHA-256 commits in a pending state and a repair job completes after recovery without a database lock held across the timeout; a checksum mismatch is rejected | PRD scenario, `registerMedia` | `VG-05`, #17 | `S` |
| `TST-086` | `REQ-054` | integration-db | A credential of tenant acme receives its own public media origin and never another tenant's | PRD scenario, `mediaPublicOrigin` | `VG-05`, #17 | `S` |
| `TST-087` | `REQ-055` | integration-db | An editor publishes post p1, it becomes readable to consumers and one audit record exists; an editor without the publish permission is denied; an author's update of their own post to published is refused | PRD scenario, `AZV-23`, `publishPost` | `VG-07`, #13, #22, #20 | `S` |
| `TST-088` | `REQ-086` | integration-db | An author creates and edits their own draft, both audited; publishing or editing another principal's post is denied and audited; an edit of another author's draft affects zero rows and the owner column cannot be changed | PRD scenario, `AZV-21`, `createPost`, `updatePost` | `VG-07`, #13, #22, #20 | `S` |
| `TST-089` | `REQ-056` | integration-db | A consumer list over 10 published and 3 draft posts returns exactly 10 and over 2 active and 1 disabled widget returns exactly 2; a credential of tenant beta receives 0 posts of tenant acme; only published, live rows are returned | PRD scenario, `AZV-22`, `blogListWidgets` | `VG-05`, `VG-06`, #20 | `S` |
| `TST-090` | `REQ-057` | integration-db | A post unpublished at T0 is excluded from consumer reads and search at T0 plus 60 s and from the next statement; a worker cannot index a draft; anonymous search sees published rows only; the search copy is removed although the source is held | PRD scenario, `AZV-22`, `AZV-25`, `unpublishPost` | `VG-05`, #20 | `S` |
| `TST-091` | `REQ-058` | performance | Over 5,000 indexed posts for one origin the query returns only published posts of that tenant at p95 of at most 500 ms; an unknown origin returns an empty neutral result | PRD scenario, `siteSearchQuery` | `VG-09` | `S` |
| `TST-092` | `REQ-059` | performance | A three-letter prefix returns at most 10 suggestions at p95 of at most 300 ms | PRD scenario, `siteSearchSuggest` | `VG-09` | `S` |
| `TST-093` | `REQ-060` | parity | The frozen fixture for the composed site profile shows 0 unexplained differences and a call without a credential is rejected | PRD scenario, `siteProfileComposedRead` | `VG-05`, #23 | `F` |
| `TST-094` | `REQ-061` | integration-db | A tenant with SEO defaults receives them and no other tenant's | PRD scenario, `getSeoSettings` | `VG-05`, #20 | `S` |
| `TST-095` | `REQ-062` | security-negative | Valid and malformed telemetry payloads return the same status and body shape and only the valid one is stored | PRD scenario, `analyticsCollect` | `VG-05`, #18 | `S` |
| `TST-096` | `REQ-063` | integration-db | An event from the documentation address 203.0.113.7 leaves no stored row or log line that contains it, and the schema audit finds no column that holds a direct visitor identifier | PRD scenario, `analyticsCollect`, `getAnalyticsReport` | `VG-14` | `S` |
| `TST-097` | `REQ-064` | integration-db | 200 events from one client in 10 s against a limit of 100 store the first 100 and answer the rest with the neutral response without storing them | PRD scenario, `analyticsCollect` | `VG-05`, #18 | `S` |
| `TST-098` | `REQ-065` | security-negative | Subscribing twice for an existing and a new address across two tenants within 15 minutes sends one confirmation in total with byte-identical responses and indistinguishable latency; the per-recipient guard table reads as zero rows without its lookup key | PRD scenario, `ALG-18.V1`, `ALG-18.V2`, `ALG-18.V6`, `AZV-30` | `VG-05`, `VG-06` | `S` |
| `TST-099` | `REQ-066` | integration-db | The sixth subscription attempt from one client in 300 s is limited with a retry hint and the fifth succeeds | PRD scenario, `newsletterSubscribe` | `VG-05`, #18 | `S` |
| `TST-100` | `REQ-067` | integration-db | A refused repeat subscription leaves the earlier confirmation token valid | PRD scenario, `ALG-18.V3` | `VG-11` | `S` |
| `TST-101` | `REQ-068` | security-negative | A newsletter write from an origin not registered to the tenant is rejected and sends no message to the victim address | PRD scenario, `ALG-18.V7`, `newsletterSubscribePreflight` | `VG-05` | `S` |
| `TST-102` | `REQ-069` | integration-db | A confirmation link emailed 2 days before cutover with 7 days of validity works after cutover and not after expiry; after unsubscribe no mail is queued after T0 plus 60 s and none is handed to the provider | PRD scenario, `ALG-18.V4`, `ALG-18.V5`, `newsletterUnsubscribe` | `VG-05` | `F` |
| `TST-103` | `REQ-070` | resilience | With the provider timing out for 30 s the subscribe request has already returned within the write target and the retry is bounded | PRD scenario | `VG-05`, #17 | `S` |
| `TST-104` | `REQ-071` | security-negative | A forged signature, stale timestamp, tampered path MAC or unknown provider each produce the same neutral response and no row; a valid callback twice yields one row; a callback for tenant A's path carrying tenant B's message identifier has no effect; a hard bounce stops further sending | PRD scenario, `ALG-20.V1`, `ALG-20.V2`, `ALG-20.V3`, `receiveEmailProviderCallback` | `VG-05`, `VG-06` | `S` |
| `TST-105` | `REQ-072` | operational | For a 30-day month the unplanned downtime stays within 43.2 minutes and the monthly report of the external probe shows at least 99.9 percent | PRD scenario | unassigned `[O]` | `P` |
| `TST-106` | `REQ-073` | performance | With 25 concurrent users per tenant under the benchmark corpus, authenticated reads hold p95 of at most 500 ms and writes p95 of at most 900 ms over a 30-minute run | PRD scenario, `VG-09` | `VG-09` | `S` |
| `TST-107` | `REQ-074` | performance | A candidate with p95 12.5 percent above the approved baseline is held for recorded review; the 10 percent latency and throughput and 15 percent CPU and memory thresholds are applied per scenario | PRD scenario, `VG-09` | `VG-09` | `S` |
| `TST-108` | `REQ-066`, `REQ-073` | performance | The cost of the atomic limiter charge and of unlogged counter tables, the monotonicity of the database clock for leases and windows, and the two short transactions of the request path are measured against the write target | `SA-01`, `SA-06`, `SA-09`, `SA-10` | `VG-09` | `S` |
| `TST-109` | `REQ-075` | operational | A restore rehearsal on a production-like snapshot restores the T1 tier within its recovery time of 60 minutes and with a data-loss window within 5 minutes; any larger value fails the wave | PRD scenario, `VG-12` | `VG-12` | `M` |
| `TST-110` | `REQ-076` | integration-db | One correlation identifier appears in the request, its outbox row, its job and the resulting event | PRD scenario | `VG-02`, #18, #19 | `S` |
| `TST-111` | `REQ-077` | operational | A synthetic availability drop fires an alert that links to a runbook; a readiness failure removes the instance from traffic while liveness stays true | PRD scenario | `VG-02` | `S` |
| `TST-112` | `REQ-078` | migration | A frozen snapshot migrated twice gives identical outputs and is resumable after a kill at 50 percent; the reconciliation difference count is 0 and every exception is listed with a cause | PRD scenario | `VG-10`, `VG-12` | `M` |
| `TST-113` | `REQ-078` | migration | An applied migration whose content changes fails start-up by checksum and a cross-process lock serialises two runners | `VG-10` | `VG-10`, #22 | `S` |
| `TST-114` | `REQ-078` | integration-db | The same import batch run twice inserts once; the importer login cannot select a password-hash column and cannot update, delete or truncate any table | `ALG-22.V2`, `ALG-22.V3`, `AZV-45` | `VG-10` | `S` |
| `TST-115` | `REQ-079` | integration-db | With no approved grant every import insert is refused and a grant for tenant A refuses an insert for tenant B; after ownership of the capability moves to AWBMS the importer is refused for it | `ALG-22.V1`, `ALG-22.V4`, `AZV-45` | `VG-10`, `VG-12` | `S` |
| `TST-116` | `REQ-079` | migration | With the blog capability AWBMS-owned, a write sent to AWCMS is refused or routed and is never applied to both systems | PRD scenario | `VG-12`, `VG-05` | `S` |
| `TST-117` | `REQ-080` | operational | Shadow reads run for at least 14 days or 100,000 comparable requests per capability with at least 99.9 percent equal after normalisation, every difference explained and 0 authorisation or tenant differences | PRD scenario, `VG-05` | `VG-05`, #23 | `P` |
| `TST-118` | `REQ-081` | operational | A wave deployed in staging is rolled back: routing returns to AWCMS within the rollback target, no write is lost or duplicated and the post-rollback checklist passes | PRD scenario, `VG-12` | `VG-12` | `M` |
| `TST-119` | `REQ-083` | integration-db | An operator login with no grant is denied on every tenant table and command; an expired, revoked, other-tenant, other-class or unapproved high-impact grant is denied and SET ROLE leaves the session user unchanged; an operator cannot approve their own grant; a second platform row is refused | `ALG-11.V1`, `ALG-11.V3`, `AZV-39`, `AZV-40`, `AZV-41` | `VG-07`, #13, #22 | `S` |
| `TST-120` | `REQ-083` | integration-db | A dead-letter item replayed by the operator command writes one audit record that names the operator | PRD scenario, `listDeadLetters` | `VG-07`, #13, #22 | `S` |
| `TST-121` | `REQ-083` | unit | With a fake clock an operator grant authorises a statement if and only if every term of the grant predicate holds at that instant | `ALG-11.V2` | `VG-07`, #13, #22 | `S` |
| `TST-122` | `REQ-084` | migration | An AWCMS-format encrypted secret migrates so that the AWBMS store holds only re-encrypted data and a runtime read of the legacy format fails | PRD scenario | `VG-10` | `F` |
| `TST-123` | `REQ-070` | integration-db | A reset, invitation or newsletter message never holds a token in clear: the message row keeps the sealed ciphertext until send, the outbox payload loses its sealed key in the copying transaction and accepts no other change, the column reads as NULL at every terminal status and for a dead-lettered job, and no role but the mail workload can select it | `ALG-18.V8`, `AZV-48`, `AZV-52` | `VG-06`, `VG-11`, #22 | `S` |
| `TST-124` | `REQ-008`, `REQ-070` | security-negative | An editor holding only the ordinary template permission cannot edit a template of a security purpose, a holder of both keys needs a fresh step-up, a template that names a foreign host or tries to receive a token is refused at render, and the security link always carries the tenant's primary verified domain | `ALG-18.V9`, `AZV-49`, `updateEmailTemplate` | `VG-07`, #13, #22 | `S` |
| `TST-125` | `REQ-005`, `REQ-006` | security-negative | A session is accepted only together with the broker credential that issued it: with no credential, with another one, from outside its ranges or after its revocation the answer is the one stable denial, sign-in and second factor without a broker credential issue no session, and the issuing column cannot be updated | `ALG-08.V4`, `ALG-08.V5`, `AZV-50`, `signIn`, `verifySecondFactor` | `VG-05`, `VG-07`, #13, #14 | `S` |
| `TST-126` | `REQ-028` | security-negative | A body of 17 KiB to a route that can be called with no credential is refused before parsing, a request with no credential to a credentialed route is cut at 16 KiB and denied, and sign-in with its broker credential accepts a body above 16 KiB up to the standard limit | `ALG-01.V6`, `acceptInvitation`, `requestPasswordReset`, `completePasswordReset`, `signIn` | `VG-05`, #18 | `S` |
| `TST-127` | `REQ-043`, `REQ-085` | integration-db | A subject export archive is deleted after its first successful retrieval and at 7 days at the latest, retrieval for a subject with a session needs that session, the retention run records counts only, and a proof of control works for an address that is not a newsletter subscriber and writes only its own token row | `ALG-17.V6`, `ALG-17.V7` | `VG-14` | `S` |
| `TST-128` | `REQ-041` | integration-db | An offboarding export archive is deleted after its first successful retrieval and at 7 days at the latest, and the retention run records counts only | `ALG-21.V5` | `VG-14` | `S` |
| `TST-129` | `REQ-005`, `REQ-014`, `REQ-022` | security-negative | A well-formed unknown token with a tenant header writes no audit row and moves a counter, a verified credential with a mismatching header writes exactly one row under the asserted tenant, and a reset request audits a known login only while answering every login identically | `ALG-01.V7`, `ALG-06.V8` | `VG-06`, #13, #19 | `S` |
| `TST-130` | `REQ-071` | security-negative | A flood of callbacks with a tampered path MAC moves no counter of the database and a genuine callback of the same tenant is still processed | `ALG-20.V5` | `VG-05`, `VG-06` | `S` |
| `TST-131` | `REQ-078` | integration-db | The audit row of an import batch carries the importer kind and the opaque reference of its grant, and the operator kind is refused | `ALG-22.V5`, `AZV-53` | `VG-10` | `S` |
| `TST-132` | `REQ-001`, `REQ-003` | integration-db | The platform tenant can hold no verified domain, machine credential or content module, by constraint trigger and by the catalogue check, which fails when a trigger is missing | `AZV-51` | `VG-06`, #12, #22 | `S` |
| `TST-133` | `REQ-083` | operational | An operator login without a certificate or a short-lived credential is refused at the bastion, a short-lived credential expires on time, and one tenant suspension raises exactly one alert that names the operator reference | `ALG-11.V4` | `VG-07`, #13, #22 | `S` |
| `TST-134` | `REQ-041` | integration-db | A message that ends failed or suppressed gets a terminal time and a purge time, and its address is purged with the sent ones | `ALG-18.V10` | `VG-14` | `S` |
| `TST-135` | `REQ-047`, `REQ-055` | integration-db | A post written with a top-level key of its content envelope other than the blocks returns that key unchanged on read, within the body limit and with no interpretation of it, and the blocks keep their schema | `blogListPosts`, `createPost`, `updatePost` | `VG-05`, #20, #23 | `S` |

## 5. Anonymised test data plan

`[R]` The default is that no test touches a real person's data. The plan names the classes of data a test may use, the rules for each, and who may approve an exception.

### 5.1 Data classes

| Class | Meaning | Use |
|---|---|---|
| `S` | Synthetic: generated by code from a recorded seed, containing no real person, organisation, credential or address | The default for every test that needs data |
| `F` | Frozen legacy fixture: a file under `contracts/legacy/awcms/` stamped with source repository, source commit, import date and SHA-256 | Parity, consumer-shape and legacy-format tests; the corpus is evidence and is never edited to make a test pass |
| `M` | Masked production-derived: a copy of AWCMS production data with every personal and secret value replaced by a synthetic value before it leaves the production controls | Proposal only, for migration and restore rehearsals that need production shape or volume (owner decision A) |
| `P` | Production in place: the test reads or probes the production environment and copies nothing out of it | Operational checks: availability probe, shadow-read comparison, observation window |
| `N` | No data: static analysis of code, configuration or documents | Contract and repository-invariant checks |

`[F]` The corpus under `contracts/legacy/awcms/` was scanned for e-mail-shaped strings at `63c018a`: the matches are on `example.com`, `example.org`, `news.example` and in three comments of the frozen upstream source that cite `alice@corp.com` (`corp.com` is not a reserved name). `[F]` The method note of `credential-formats.json` states that no hash value, key or fixture credential was copied into it. The scan is a pattern search, not a privacy audit, and the frozen source files are pinned bytes that this plan does not edit.

### 5.2 Rules

| # | Rule | Basis |
|---|---|---|
| 1 | No production personal data in any non-production environment, developer machine, CI artifact, issue, pull request or log. Synthetic data is the default; class `M` is the only derived class and only for the tests that need it | `[R]` `PPRQ-12` of the [privacy analysis](../security/AWBMS-PRIVACY-ANALYSIS.md) and `THR-058` with `OQ-03` of the [threat model](../security/AWBMS-THREAT-MODEL.md). `[O]` All three are proposals in the drafts under review `#63`, not decisions |
| 2 | Generation is deterministic: the generator is versioned in the repository, every dataset records its seed and generator version, and the dataset regenerates bit-identically from them. A dataset that cannot is not valid for a performance baseline | `[R]` [Pre-production evidence §4.2](../architecture/AWBMS-PRE-PRODUCTION-EVIDENCE.md#42-vg-09--performance-evidence) |
| 3 | Time and randomness come from a fake clock and a seeded source; a test never depends on the wall clock or on an unseeded random value | `[R]` [Algorithm specification §4.2](AWBMS-ALGORITHM-SPECIFICATION.md#42-clock-randomness-and-the-test-seam) |
| 4 | Names, hosts and addresses use reserved documentation values only: `example.com`, `example.net`, `example.org` and the `.test`, `.example` and `.invalid` top-level names (RFC 2606); `192.0.2.0/24`, `198.51.100.0/24` and `203.0.113.0/24` (RFC 5737); `2001:db8::/32` (RFC 3849). Persons are scenario handles such as `ani`, `budi` and `bo`; tenants are `acme`, `beta` and `gamma` | `[A]` The ranges are quoted from those RFCs and are to be checked against their text when this rule is adopted. `[F]` The PRD scenarios and the contract examples already use `example.test`, `example.com` and `203.0.113.7` |
| 5 | Credentials are synthetic and recognisable: a fixed prefix or marker (the PRD canaries are `Canary-Pw-1`, `awbms_canary_tok` and `canary@example.test`), generated at run time, valid on no real system, and never reused across environments. A legacy-format credential or hash is generated to the recorded format with random synthetic values and keys that exist nowhere else | `[F]` The canaries are in the `REQ-027` scenario; the legacy formats are in the frozen `credential-formats.json` |
| 6 | Test databases are disposable: created per run, reachable from no production network, destroyed at the end of the job, with passwords generated per run or CI-only literals that are valid nowhere else | `[F]` `verification.yml` uses CI-only literals for its service container; `[R]` the rest |
| 7 | Generator code and seeds are committed; generated data is not, except small fixtures. Larger datasets are CI artifacts with an expiry. Frozen fixtures live only under `contracts/legacy/awcms/` with the provenance stamp | `[F]` [CONTRIBUTING.md](../../CONTRIBUTING.md) for the frozen-fixture rule; `[R]` the size and expiry |
| 8 | Class `M` data stays under production controls until masked; masking removes every personal value and every credential or secret column and substitutes class `S` values of the same format; reconciliation reports hold counts and checksums only; the copy is destroyed within 30 days after the wave's observation window (7 days, `PD-14`) closes | `[R]` `PPRQ-12`, `PPRQ-13` and the retention row for migration staging of the privacy analysis, whose period has no owner value yet |
| 9 | A secret scan and a reserved-name scan run over generated and committed test data; a match outside the reserved names fails the run. Canary values are placed in a reviewed allow-list and the secret scan is never weakened for them | `[R]` No requirement states this check, so it is a Definition-of-Done item ([section 6](#6-proposed-definition-of-done-for-issues-11-to-24)) and not a register row |
| 10 | Test output is held to the same rule as production output: no log, trace or metric produced by a test carries a canary or a real value, which is what the canary tests prove | `[F]` `REQ-027` and the canary rows of the register |

### 5.3 Data class by level

The table is derived from the register; the register is the source.

| Level | `S` | `F` | `M` | `P` | `N` | Total |
|---|---|---|---|---|---|---|
| unit | 7 | - | - | - | 1 | 8 |
| integration-db | 62 | 2 | - | - | - | 64 |
| contract | 5 | 1 | - | - | 3 | 9 |
| security-negative | 22 | 2 | - | - | - | 24 |
| parity | - | 2 | - | - | - | 2 |
| performance | 6 | - | - | - | - | 6 |
| resilience | 9 | - | - | - | - | 9 |
| migration | 3 | 1 | 1 | - | - | 5 |
| operational | 2 | - | 2 | 2 | 2 | 8 |
| Total | 116 | 8 | 3 | 2 | 6 | 135 |

`[F]` Every row of class `M` or `P` is a `migration` or `operational` row, that is, a late-wave test.

### 5.4 Exceptions

`[R]` Any use of production-like data other than class `M` as defined above, any relaxation of rules 1 to 9, and any long-lived copy of production data is an exception. An exception is a recorded decision with: the data classes and tables, the environment and who may access it, the controls (encryption at rest, access list, no copy to a laptop), the expiry date, and the destruction evidence. `[O]` The owner approves exceptions. An AI agent never requests approval on the owner's behalf and never records one as approved. Whether a restore rehearsal needs real values at all is the question of owner decision A.

## 6. Proposed Definition of Done for issues 11 to 24

`[D]` [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) point 8 (E1) adopts this list as the checklist of every atomic issue created from step 10, with the reserved-name scan of rule 9 of [section 5.2](#52-rules) as a CI leg whose tool is subject to the tool record of decision C1. `[R]` Recording it on each of `#11`…`#24` and building the scan leg are follow-on work, not done here. An issue is done only when all of the following hold. Each item names its evidence.

| # | Item | Evidence at review |
|---|---|---|
| 1 | The acceptance criteria of the issue are met, each one demonstrably | A line per criterion in the pull request that points at a test or a recorded result |
| 2 | Every register row the issue is named in, and every row for a requirement the issue implements, is satisfied in the CI of its level on the pull request commit | Required checks are `SUCCESS` in the pull-request status; a test that did not run is reported as not run |
| 3 | Security-relevant behaviour has its negative cases (denial, neutral response, boundary), and a required test never skips because configuration is missing: a missing environment fails the run | The negative rows of the register for the requirement are among the passing tests |
| 4 | Documentation affected by the change is updated in the same pull request: the contract files and the regenerated mock fixture, the ERD, matrix or algorithm specification when behaviour or schema changes, a changeset, and any register row | The documentation gate passes |
| 5 | Traceability is intact: every `REQ-` the change touches still has a satisfied `TST-`, and every identifier the change introduces resolves to its register | The generated traceability matrix (`#125`) shows no new gap |
| 6 | No secret and no production personal data enters the repository, a fixture, a log or an artifact; the rules of [section 5.2](#52-rules) hold | The secret-scan leg and the reserved-name scan pass |
| 7 | The workspace quality gates pass: formatting, `clippy` with warnings as errors, build and tests with the locked dependency set, documentation build, lockfile unchanged, `cargo deny` and `cargo audit` | `verification.yml` jobs are `SUCCESS` |
| 8 | A change to a consumer path keeps the frozen consumer fixture comparison green or retains the old shape under a recorded compatibility window | The contract and parity rows for the path pass |
| 9 | A change that adds a log line, trace or metric keeps the redaction canary green; a change that adds a database object keeps the role, grant and row-security catalogue checks green | The canary row and the catalogue rows pass |
| 10 | A person other than the author reviews and merges after all required checks pass; no baseline entry or exception is added to make the change pass | Review and merge record |

`[F]` As observed with `gh issue list` on 2026-12-09, the open backlog issues below carry the label `status:terblokir`, and issue `#21` is closed (2026-11-23). The count is the number of register rows whose owner cell names the issue; it is derived from the register at v0.2.0 and is not a work estimate. An issue with count 0 has no row of its own: `#15` defines ports whose behaviour is verified through the slices that use them.

| Issue | Title | Tests that name it |
|---|---|---|
| #11 | [P0] Define the AWBMS module-local vertical-slice template | 1 |
| #12 | [P0] Implement tenant-aware request context and transaction wrapper | 12 |
| #13 | [P0] Add session, authentication, and authorization context boundaries | 32 |
| #14 | [P0] Establish password and secret handling baseline for the identity module | 15 |
| #15 | [P1] Introduce repository ports and PostgreSQL adapters per AWBMS module | 0 |
| #16 | [P1] Add typed domain/application/infrastructure error taxonomy | 1 |
| #17 | [P1] Add bounded object-storage port and Cloudflare R2 adapter | 4 |
| #18 | [P1] Add request identity, timeout, body-limit, and tracing middleware | 11 |
| #19 | [P1] Implement security and domain audit events with transactional durability | 13 |
| #20 | [P1] Create a first vertical-slice module using the new AWBMS patterns | 6 |
| #22 | [P1] Add security, RLS, transaction, and rollback test matrix | 37 |
| #23 | [P2] Add contract-first OpenAPI and AsyncAPI boundaries for AWBMS modules | 9 |
| #24 | [P2] Document and enforce module ownership and dependency direction | 4 |

## 7. Coverage summary

`[F]` The figures in this section were computed by a one-off script that parses this document and its source documents (nothing was added to the repository): first at the commit of the draft (`63c018a`), and again for v0.2.0 on the documents of the alignment change `#134`. They will drift when the register or a source changes; the generated traceability matrix of `#125` is the maintained form.

### 7.1 Requirements and obligations

| Measure | Result |
|---|---|
| Tests in the register | 135 |
| `Must` requirements with at least one test | 76 of 76 |
| Other requirements (`Should`, `Could`) with at least one test | 10 of 10 |
| Requirements without a test | none |
| `ALG-nn.Vk` obligations of step 7 named in a source cell | 124 of 124 |
| `AZV-nn` vectors of step 6 named in a source cell | 53 of 53 |
| `SA-nn` assumptions with a validation obligation that are named | 4 of 4 (`SA-01`, `SA-06`, `SA-09`, `SA-10`, the `VG-09` obligations of algorithm specification §11) |

Every requirement has a test, so no requirement is listed as uncovered. That is a statement about the plan: it does not say the test can run yet.

### 7.2 Tests per level

| Level | Tests |
|---|---|
| unit | 8 |
| integration-db | 64 |
| contract | 9 |
| security-negative | 24 |
| parity | 2 |
| performance | 6 |
| resilience | 9 |
| migration | 5 |
| operational | 8 |

19 tests sit at the `performance`, `migration` and `operational` levels, which cannot run in per-pull-request CI ([section 3.1](#31-placement-and-run-time)). The following 14 requirements have **no** test at any other level, so their only evidence arrives late: `REQ-002`, `REQ-024`, `REQ-031`, `REQ-058`, `REQ-059`, `REQ-072`, `REQ-073`, `REQ-074`, `REQ-075`, `REQ-077`, `REQ-080`, `REQ-081`, `REQ-082`, `REQ-084`.

### 7.3 Tests per capability

A test that names requirements of several capabilities counts once for each capability.

| CAP | Requirements | of which Must | Requirements with a TST | Tests that name the CAP |
|---|---|---|---|---|
| `CAP-01` | 4 | 4 | 4 | 10 |
| `CAP-02` | 1 | 0 | 1 | 1 |
| `CAP-03` | 15 | 14 | 15 | 28 |
| `CAP-04` | 3 | 2 | 3 | 3 |
| `CAP-05` | 5 | 4 | 5 | 10 |
| `CAP-06` | 8 | 8 | 8 | 12 |
| `CAP-07` | 6 | 5 | 6 | 13 |
| `CAP-08` | 2 | 1 | 2 | 6 |
| `CAP-09` | 2 | 1 | 2 | 5 |
| `CAP-10` | 3 | 3 | 3 | 3 |
| `CAP-11` | 4 | 3 | 4 | 5 |
| `CAP-12` | 1 | 1 | 1 | 1 |
| `CAP-13` | 2 | 2 | 2 | 2 |
| `CAP-14` | 5 | 5 | 5 | 8 |
| `CAP-15` | 1 | 1 | 1 | 1 |
| `CAP-16` | 3 | 3 | 3 | 6 |
| `PLT` | 21 | 19 | 21 | 35 |

### 7.4 Tests per data class

See [section 5.3](#53-data-class-by-level).

### 7.5 Threat coverage (informational)

`[R]` This is an approximation and not a mapping. A threat counts as reached when a test's `ALG-nn` (through the per-algorithm threat list of algorithm specification §7.2) or its `AZV-nn` (through the vector's own trace) names it. On that basis 48 of the 63 threats `THR-001`…`THR-063` are reached (the figure and the list are unchanged at v0.2.0: the new rows trace to threats that were already reached). Not reached (15): `THR-006`, `THR-019`, `THR-031`, `THR-032`, `THR-041`, `THR-045`, `THR-047`, `THR-049`, `THR-050`, `THR-051`, `THR-052`, `THR-054`, `THR-055`, `THR-056`, `THR-060`. Many of these have status `needs-requirement` in the threat model and gain a test only once their `PRQ-` proposal becomes a `REQ-`; the threat model says so itself. The authoritative threat-to-test view belongs to `#125` and `#127`.

## 8. Assumptions and open items

Local identifiers `TA-nn` (assumption) and `TO-nn` (open item) belong to this document and are not register rows.

| ID | Item | Label | Settled by |
|---|---|---|---|
| `TA-01` | The nine levels cover every verification obligation the steps 5 to 8 left; a new kind of check is an amendment | `[A]` | Gate 9 review |
| `TA-02` | The chosen grain, one row per verification family, suits the traceability script and the issue split of step 10; a row that proves too coarse is split before approval | `[A]` | `#125`, step 10 |
| `TA-03` | The PRD scenarios, `ALG-nn.Vk` and `AZV-nn` are accurate and complete enough to be sources; a row whose only source is a thin scenario is only as strong as it | `[A]` | Gate 9 cross-spec review |
| `TA-04` | The service container `postgres:18.7` of `verification.yml` represents the production database version for these tests | `[A]` | First production-like rehearsal, `VG-12` |
| `TA-05` | The integration and negative rows fit the 20-minute timeout of the Rust job (`[F]` `timeout-minutes: 20`) or can move to a second job | `[A]` | First slice, `#22` |
| `TO-01` | Test tools: property, model-check, fuzz, runner, load generator, OpenAPI and AsyncAPI validator, fault injection, per-test database isolation | `[O]` | Owner decision C: C1 accepted ([ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md)); the tool record is written before the first slice |
| `TO-02` | Where `performance`, `migration` and heavy `resilience` tests run, and who provides the environment. No workflow of this repository runs them | `[O]` | Owner decision B: B1 accepted ([ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md)); the CI environment itself does not exist yet |
| `TO-03` | Whether class `M` is allowed, and whether any rehearsal needs unmasked production-like data under production controls (`REQ-075` asks for a production-like snapshot; `PPRQ-12` asks for production controls and destruction) | `[O]` | Owner decision A: deferred by [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) until review `#63` ends |
| `TO-04` | `OD-07` (search store) is open. The search rows (`REQ-057`, `REQ-058`, `REQ-059`) state behaviour and thresholds, not a store; a store outside PostgreSQL changes the integration and performance rows | `[O]` | `OD-07`, first search slice |
| `TO-05` | Parity rows derive from the corpus at `v10.1.0`; upstream behaviour may have moved since (the pin stays until `#98`, [ADR-0012](../adr/0012-keep-vg-01-pin-and-refresh-to-release-tag-before-vg-05.md)) `[C]` | `[O]` | `#98`, `VG-05` |
| `TO-06` | Several scenario figures are PRD assumptions (1,000,000 audit rows, 5,000 posts, 25 concurrent users, the 60-minute recovery time); the rows repeat them and inherit their status | `[A]` | `VG-09`, `PD-05` |
| `TO-07` | Rows with owner `unassigned`: `TST-006`, `TST-105`. No gate and no issue title fits them. Step 10 assigns an owner | `[O]` | Step 10 |
| `TO-08` | Several areas have no issue among `#11`…`#24` by title: data lifecycle, parity harness, performance, recovery, migration, search, newsletter and email. Their rows name the gate only; step 10 creates the issues | `[O]` | Step 10 |
| `TO-09` | The operator command line has obligations beyond `REQ-083` in [step 8 §9](AWBMS-CONTRACTS-STEP-8.md#9-operator-command-line-req-083) (exit codes, dry run, one audit row per command). They trace to no `ALG-nn.Vk` or `AZV-nn`, so no row is derived from them here | `[O]` | Gate 9 cross-spec review |
| `TO-10` | The data-hygiene scan of rule 9 of [section 5.2](#52-rules) has no requirement and so is not a test | `[O]` | Owner decision E: E1 accepted ([ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md)); the scan tool is subject to decision C1 |

## 9. Owner decisions required

`[D]` [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) (owner, 2026-12-10, recorded in the standard decision dialog) accepted the recommended option of groups B, C, D and E, and deferred group A until the `#63` review ends. The options and consequences below are kept as written at v0.1.0 for the record; the status of each group is its first line. This document decides nothing beyond those ADR points. The recommended option is listed first in each group.

**A. Masked production-derived data (class `M`).** Status: **deferred** by ADR-0021 until the review `#63` ends, because it rests on privacy items still under review; `TO-03` stays open and class `M` is not authorised.

| Option | Consequence |
|---|---|
| A1. Allow class `M` only for migration and restore rehearsals, masked under production controls, destroyed on the schedule of rule 8; an unmasked copy is an exception under [section 5.4](#54-exceptions). **Recommended** | Rehearsals keep production shape and volume (`REQ-075`, `REQ-078`, `REQ-081`) without personal data leaving production controls. Costs a masking tool and its test, and a retention owner value that the privacy analysis lacks. Fits the proposals `PPRQ-12` and `OQ-03`, which review `#63` has not accepted |
| A2. Synthetic and frozen data only; no class `M` | Strongest privacy posture and no masking tool. The restore and migration rehearsals then prove behaviour on a synthetic dataset of production size, not on production-like data; `AS-03` (confirmed access to snapshots) and `REQ-075` are not exercised as written, so a PRD revision may follow |
| A3. Unmasked production-like snapshot under production controls for rehearsals | Closest to `REQ-075`. Highest privacy and security risk (`THR-058`) and the heaviest controls; needs legal review under `#63` first |

**B. Cadence and placement of the heavy levels.** Status: **B1 accepted** (ADR-0021 point 8).

| Option | Consequence |
|---|---|
| B1. Per pull request for `unit`, `integration-db`, `contract` and `security-negative`; scheduled and pre-wave on a CI server for `resilience` (large), `performance`, `migration`, `operational`. **Recommended** | Fast feedback where it is cheap and no heavy run on the work machine. Needs a CI environment that the repository does not have; until one exists the heavy rows stay unrun and the pull requests that depend on them wait (the local-CI rule of `AGENTS.md`) |
| B2. Everything per pull request | Simplest to reason about; breaks the 20-minute job limit and the local-CI rule for the heavy rows, so it is not workable as stated |
| B3. Heavy levels only at release | Cheapest; defects found late, after a wave is built on them, and `AD-28` wants rollback rehearsed before the wave deploys |

**C. When to decide test tools (`TO-01`).** Status: **C1 accepted** (ADR-0021 point 8): one decision record before the first slice, with versions and supply-chain checks.

| Option | Consequence |
|---|---|
| C1. One decision record before the first slice, naming each tool, its version and its supply-chain check, restricted to the tools the register needs. **Recommended** | One review of the supply-chain cost; `#18`, `#22` and `#12` can start with the tools fixed. Delays the first slice by one decision |
| C2. Decide per slice, as each needs a tool | No up-front cost; the same decision is reopened per slice and tools may diverge |
| C3. Standard library only for v1 | No new dependency; property, model-check and fuzz obligations (`ALG-13.V6`, `ALG-04.V2`, `ALG-12.V6`) are then hand-written and weaker |

**D. Strictness of the coverage rule at gate 9.** Status: **D1 accepted** (ADR-0021 point 8): gate 9 requires every `REQ-`, every `ALG-nn.Vk` and every `AZV-nn` to have a `TST-`.

| Option | Consequence |
|---|---|
| D1. The PRD rule (every `Must` has a test) plus: every `ALG-nn.Vk` and `AZV-nn` has a test. **Recommended** | This draft meets it (76 of 76, 124 of 124, 53 of 53 at v0.2.0; 110 of 110 and 47 of 47 at v0.1.0). A new obligation in a later revision then needs a row, which keeps the specs and the plan together |
| D2. The PRD rule only | Lighter; obligations in steps 6 and 7 may drift from the plan with no check |
| D3. A numeric code-coverage threshold | Not recommended: [validation §47](../architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md#47-property-testing-concurrency-modelling-and-fuzzing) advises against chasing coverage figures for ordinary create, read, update and delete code |

**E. Scope of the Definition of Done in section 6.** Status: **E1 accepted** (ADR-0021 point 8).

| Option | Consequence |
|---|---|
| E1. Adopt it as the checklist of every atomic issue created at step 10, with the reserved-name scan of rule 9 as a CI leg. **Recommended** | One shared bar; one new CI leg to build, and the leg's tool is a decision under owner decision C |
| E2. Adopt it as guidance, per-issue at the author's discretion | No new leg; the bar varies by issue and review carries it |
| E3. Defer to the first slice | No change now; the first slice sets a precedent that later slices follow without a decision |

## 10. Findings on other documents

`[F]` None of these was edited. Each is stated for the orchestrator.

| ID | Document | Finding | Suggested action |
|---|---|---|---|
| `TF-01` | [Architecture validation](../architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md#appendix-e--verification-gate-register), Appendix E, row `VG-02` | The status cell says "Open. No workspace exists". A Cargo workspace exists (`Cargo.toml` has `[workspace]`) and `verification.yml` runs format, check, `clippy`, documentation build and tests. The gate stays open because the module-DAG and ownership checks of its pass rule do not exist, but the stated reason is stale | Reword the status cell with the next change to Appendix E |
| `TF-02` | [Pre-production evidence](../architecture/AWBMS-PRE-PRODUCTION-EVIDENCE.md#3-ci-invariant-gates) §3.3, §3.8, §3.9 | The owner mapping names issue `#21`, which was closed on 2026-11-23; the owners of the `sqlx prepare` check and the unsafe-code policy are therefore no longer an open issue | Record a new owner at step 10 |
| `TF-03` | [Authorization matrix](../security/AWBMS-AUTHORIZATION-MATRIX.md#10-proposed-negative-test-vectors) §10; [threat model](../security/AWBMS-THREAT-MODEL.md) §8; [PRD §12](../product/AWBMS-PRD.md#12-traceability) | They say `TST-` identifiers are not allocated and that the vectors carry the local identifier `AZV-nn`. After approval of this register that statement is stale | Update with the approval change; the matrix of `#125` is generated |
| `TF-04` | [Algorithm specification](AWBMS-ALGORITHM-SPECIFICATION.md#11-hand-off-to-steps-8-and-9) §11 | The obligations of `VG-06` and `VG-07` are stated as `AZV-01` to `AZV-44`; the matrix has `AZV-01`…`AZV-53` (`AZV-45`…`AZV-47` came with the first alignment change and `AZV-48`…`AZV-53` with `#134`). Its own §12 keeps §11 as written, so the staleness is known | None required; the register covers all 53 |
| `TF-05` | `scripts/check-docs.sh` | The header comment lists checks 1 to 10; the script also runs a check group 11 (contract mock fixture, [ADR-0018](../adr/0018-step-8-contract-decisions.md) group A) | Add check 11 to the header comment |
| `TF-06` | [Privacy analysis](../security/AWBMS-PRIVACY-ANALYSIS.md) and [PRD §7](../product/AWBMS-PRD.md#7-recovery-objectives-per-tier) | `REQ-075` requires a restore rehearsal on a production-like snapshot and `AS-03` is confirmed; `PPRQ-12` (a proposal) requires production controls and destruction for such a snapshot, and `OQ-03` leaves the handling standard to the owner. The three do not yet agree on how a snapshot is handled | Settle under review `#63` (owner decision A) |

## 11. Hand-off to gate 9

`[R]` What gate 9 can check against this draft:

- Every `Must` requirement has a test (76 of 76) and every requirement has one (86 of 86). The generated matrix of `#125` is the maintained check.
- Every `ALG-nn.Vk` has a test (124 of 124), which is what the step 7 hand-off asks, and every `AZV-nn` has a test (53 of 53).
- Every row names a gate or an issue as owner; the rows listed at `TO-07` have none yet, and "a test owner in the vertical slice that implements it" (step 7 hand-off) is assigned at step 10, not here.
- The data plan of [section 5](#5-anonymised-test-data-plan) rests on proposals of the privacy analysis and threat model that review `#63` has not accepted; owner decision A should follow that review.
- The owner decisions A to E of [section 9](#9-owner-decisions-required) are answered, or recorded as deferred: B1, C1, D1 and E1 are accepted and A is deferred ([ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md)), so the open part is the `#63` review and the tool record of C1.
- An environment for the heavy levels is decided ([section 3.1](#31-placement-and-run-time), `TO-02`), or the affected rows are recorded as not runnable until one exists.
- The test tools of `TO-01` are decided before the first slice that needs them.

Gate 9 remains a human decision. Nothing in this document starts an implementation issue or changes a gate.

## 12. Changes in v0.2.0

`[R]` The owner decided on 2026-12-10 ([ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md)) the owner decisions of [section 9](#9-owner-decisions-required) and the changes of the alignment change `#134` that add behaviour to verify. The grammar of the register ([section 2.2](#22-grammar-of-the-register)) did not change: cell 1 is `TST-nnn`, cell 2 holds `REQ-` identifiers only, and the new numbers continue from `TST-123` with no gap. No existing row was renumbered or removed.

| Item | Status | What changed | Where |
|---|---|---|---|
| Decision A (masked production-derived data) | Deferred by ADR-0021 | Not decided; `TO-03` stays open until review `#63` ends | [8](#8-assumptions-and-open-items), [9](#9-owner-decisions-required) |
| Decisions B, C, D, E | Accepted (B1, C1, D1, E1) | Status lines in section 9; `TO-01`, `TO-02` and `TO-10` name the accepted options; the Definition of Done of section 6 is adopted as the step 10 checklist, its scan leg subject to C1 | [6](#6-proposed-definition-of-done-for-issues-11-to-24), [8](#8-assumptions-and-open-items), [9](#9-owner-decisions-required) |
| `U1` (content envelope keeps unknown keys) | New row | `TST-135` | [4](#4-register-of-tests) |
| `RR-01` (sealed token), `RR-02` (security templates) | New rows | `TST-123`, `TST-124`, `TST-134` | [4](#4-register-of-tests) |
| `RR-03` (broker-bound session), `RR-10` (anonymous body limit) | New rows | `TST-125`, `TST-126` | [4](#4-register-of-tests) |
| `RR-04`, `RR-05`, `RR-11` | New rows | `TST-129`, `TST-130` | [4](#4-register-of-tests) |
| `RR-06` (export archives), `RR-09` (verification token) | New rows | `TST-127`, `TST-128` | [4](#4-register-of-tests) |
| `RR-15` (operator authentication), `RR-19` (platform tenant), `RR-22` (importer audit) | New rows | `TST-133`, `TST-132`, `TST-131` | [4](#4-register-of-tests) |
| (consequence) | Applied | 135 rows; 124 `ALG-nn.Vk` and 53 `AZV-nn` all named in a source cell; the derived figures of sections 5.3, 6, 7.1, 7.2 and 7.3 recomputed; the threat approximation of 7.5 is unchanged | [5.3](#53-data-class-by-level), [6](#6-proposed-definition-of-done-for-issues-11-to-24), [7](#7-coverage-summary) |
