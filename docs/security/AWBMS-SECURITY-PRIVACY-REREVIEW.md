# AWBMS Security and Privacy Re-review (step 3, second pass)

| Field | Value |
|---|---|
| Document version | v0.2.1 |
| Date | 2026-12-10 |
| Status | **DRAFT / PROPOSED — AI-prepared second pass of step 3; not a human review.** It does not replace the human review of `#63` and changes nothing that is under review there. Human confirmation of every finding is pending. v0.2.0 records the disposition of each finding after the alignment change `#134` (column "Disposition" of section 7.1): six findings were decided by [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) (owner, 2026-12-10) and applied, eleven were applied as corrections, one is tracked in `#135`, and five stay open for counsel or for after `#63` v0.2.1: disposition of `RR-16` recorded after `#135` |
| Tracker | [#127](https://github.com/ahliweb/awbms/issues/127); review package of the first pass: [#63](https://github.com/ahliweb/awbms/issues/63) |
| Lifecycle stage | Step 3 — Threat model and privacy analysis ([ADR-0004](../adr/0004-adopt-product-development-flow-v2.md)), second pass over the surface that steps 4 to 8 added; input to gate 9 |
| Inputs | [Threat model](AWBMS-THREAT-MODEL.md) (initial draft, 2026-11-23); [privacy analysis](AWBMS-PRIVACY-ANALYSIS.md) (draft, 2026-11-23); [revision proposals](../product/AWBMS-REVISION-PROPOSALS-2026-12-08.md) v0.2.1; [step 4](../product/AWBMS-STEP-4-CONSUMER-INTERFACE-VALIDATION.md) v0.1.2; [ERD](../data/AWBMS-ERD-DATA-DICTIONARY.md) v0.4.0; [matrix](AWBMS-AUTHORIZATION-MATRIX.md) v0.2.1; [algorithms](../specs/AWBMS-ALGORITHM-SPECIFICATION.md) v0.2.0; [contracts document](../specs/AWBMS-CONTRACTS-STEP-8.md) v0.1.2; OpenAPI and AsyncAPI `0.1.0-draft`; ADR-0010, ADR-0011, ADR-0013 to ADR-0019; the [PRD](../product/AWBMS-PRD.md) |
| Decides | **Nothing by itself.** The dispositions marked "decided" are the decisions of [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md); those marked "applied" are corrections of documents other than the drafts under review, made in `#134`. No requirement, PRD row, gate, register row of the threat model or the privacy analysis, or draft under review is changed. No new `THR-`, `PRQ-`, `DPR-`, `PPRQ-` or `OQP-` identifier is allocated: those registers are frozen while `#63` runs. Proposed threats and risks are written without a number |
| Implementation | **Blocked until gate 9.** This document authorises no code |

## Contents

1. [Purpose, scope and limits](#1-purpose-scope-and-limits)
2. [Baseline](#2-baseline)
3. [Surface delta since step 3](#3-surface-delta-since-step-3)
4. [Coverage queries](#4-coverage-queries)
5. [STRIDE pass over the new elements](#5-stride-pass-over-the-new-elements)
6. [Privacy pass](#6-privacy-pass)
7. [Findings register](#7-findings-register)
8. [Relation to the #63 review package](#8-relation-to-the-63-review-package)
9. [Not covered, and hand-off to gate 9](#9-not-covered-and-hand-off-to-gate-9)
10. [Changes in v0.2.0](#10-changes-in-v020)

## 1. Purpose, scope and limits

**Why this exists.** The step 3 documents are titled "initial". They were written before the API, the data model, the authorization matrix and the algorithms had any shape. The gate 9 checklist asks for a second security and privacy pass once they do. On 2026-12-09 the owner chose to write that pass as a separate document, so that the drafts under review in `#63` do not move.

**What it is.** A second pass by an AI agent over what steps 4 to 8 added or changed. It is **not** a human review and does not discharge one. Findings are proposals:

- A finding that targets the **threat model or the privacy analysis** is applied only **after** the reviewers of `#63` state that their review is done. [ADR-0017](../adr/0017-revisions-after-steps-5-to-7.md) point 3 bars edits to those drafts while the review runs.
- A finding that targets **another document** (contract, ERD, matrix, algorithm specification, mock) can be corrected **before gate 9**, through the normal change process of that document.

**Labels** are those of [validation §0.2](../architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md#02-claim-labels):

- **[F]** is a fact checked in this repository at `63c018a`, by reading or by a query in [section 4](#4-coverage-queries).
- **[C]** is a claim about AWCMS. Every AWCMS statement here is `[C]`, from the frozen corpus at the pin `v10.1.0` of [ADR-0012](../adr/0012-keep-vg-01-pin-and-refresh-to-release-tag-before-vg-05.md).
- **[R]** is a proposal or a rating made here.
- **[O]** is an open question.
- **[G]** names a gate. It is not a passed gate.
- **[A]** is an assumption.

Ratings use the likelihood and impact matrix of [threat model §1](AWBMS-THREAT-MODEL.md#1-purpose-method-and-conventions) and are `[R]`.

**Limits.**

- No compliance claim is made against any standard or regulation.
- No legal conclusion is drawn. Legal points are routed to counsel through the existing `OQP-` questions or flagged as counsel items.
- Weaknesses are described at design level. There is no exploit code. Examples are synthetic.
- Everything here concerns specifications. No AWBMS runtime exists, so "covered" means "the specification covers it", never "an implementation does".

## 2. Baseline

`[F]` Read at `main` `63c018a` (`VERSION` 0.5.0). The column "last change" is the last commit that touched the file.

| Document | Version or date | Last change |
|---|---|---|
| Threat model | initial draft, 2026-11-23 | `fdd42db` |
| Privacy analysis | draft, 2026-11-23 | `264ba70` |
| Revision proposals (`RVP-11`…`RVP-13` open) | v0.2.1 | `7ab8d3f` |
| Step 4 consumer interface validation | v0.1.2 | `539fb91` |
| ERD and data dictionary | v0.4.0 | `9f7043c` |
| Authorization matrix | v0.2.1 | `9f7043c` |
| Algorithm specification | v0.2.0 | `9f7043c` |
| Step 8 contracts document | v0.1.2 | `9f7043c` |
| `contracts/awbms/openapi/awbms-api.openapi.yaml` | `0.1.0-draft` | `9f7043c` |
| `contracts/awbms/asyncapi/awbms-events.asyncapi.yaml` | `0.1.0-draft` | `b97d78e` |
| `contracts/awbms/mock/examples.json` | generated | `9f7043c` |
| PRD (revised by ADR-0017 and ADR-0019) | accepted 2026-11-23 | `7ab8d3f` |
| ADR-0010, ADR-0011, ADR-0013 to ADR-0019 | Accepted | — |
| `#63` review package, sections A to F | comments read 2026-12-09 | — |

The orchestrator is changing the header rows of the step 5 to 8 documents and adding an ADR for their approval in a parallel change. This pass cites those documents by name and anchor, and the versions above are the ones read. The findings, counts and ratings of sections 3 to 7 describe that baseline and are not rewritten. The dispositions of v0.2.0 refer to the documents after `#134`: ERD v0.5.0, matrix v0.3.0, algorithm specification v0.3.0, contracts document v0.2.0, OpenAPI and AsyncAPI `0.2.0-draft`.

## 3. Surface delta since step 3

Every row below is enumerated from the artefact named in it `[F]`. "Step 3" means what the threat model and privacy analysis describe.

### 3.1 Actor classes and credentials

| Item | Step 3 | Now | Source |
|---|---|---|---|
| Actor letters | Personas `EE-01`…`EE-04` | `H`, `M`, `A`, `X`, `W`, `O`, `IM` | matrix §2.3 |
| Human session | Browser-held session (`PRQ-09`) | Opaque `awbmss` token held by the consumer's server (broker); AWBMS sets no cookie | ADR-0016 A, `ALG-08` |
| Machine credentials | One class, legacy `awcmsm_` | `MC-R` read, `MC-W` write (approval, `SOD-02`), `MC-B` broker (`session.broker`, CIDR-bound) | matrix §3.3 |
| Legacy credential | `awcmsm_` accepted until sunset | Carries a 32-hex tenant locator `[C]`; build-time reads only | `ALG-09`, finding `F8-02` |
| One-time tokens | Reset, invitation, newsletter | Prefixes `awbmsr`, `awbmsi`, `awbmsn`, challenge `awbmsc`; plus `subject_verify` | specification §4.3, `TBL-070` |
| Provider callback | Signature only (`PRQ-25`) | Per-tenant MAC path segment, then signature | ADR-0016 C-1, `ALG-20` |
| Operators | Roles `awbms_operator` | Individual PostgreSQL logins, `session_user`, grants `OA-01`…`OA-09` | ADR-0015 B, matrix §3.5 |
| Importer | Not modelled | Per-wave individual login under `awbms_importer` | ADR-0016 C-2, `ALG-22` |

### 3.2 Database roles

Step 3 (`TB-03`) names four roles. The ERD (§3.2) and the matrix (§3.6) give **six**: `awbms_owner` (ADR-0014) and `awbms_importer` (ADR-0016) are new. They also add individual operator logins and per-wave importer logins. The threat-model wording is `RVP-13`, section F3 of `#63`, and is not repeated here.

### 3.3 Trust boundaries

| Boundary | What steps 4 to 8 changed | Covered by an existing `TB-` |
|---|---|---|
| `TB-01` Internet and edge | Anonymous pre-authentication routes, the callback path segment, presigned export links | Yes, extended |
| `TB-02` Edge and origin | `X-AWBMS-Client-Address` from a broker; trusted hop (`ALG-01` S04) | Yes |
| `TB-03` Role boundary | Six roles; a global unlogged `rate_counters` table written on the request path | Partly (`RVP-13`) |
| `TB-04` Tenant | Host lookup without a select fence on `TBL-051`; global `TBL-071`, `TBL-077`; reserved platform tenant | Partly |
| `TB-05` Providers | Callback MAC keys and provider secrets per tenant; external erasure-ledger store | Partly |
| `TB-06` Operator plane | Direct database logins from `awbmsctl`; second-person approval | Yes, extended |
| `TB-07` Coexistence | Importer channel with high-impact grant `OA-09` | Partly |
| `TB-08` Build | Published contract fixture and mock | No |

New boundaries that no `TB-` names `[R]`, proposed without a number:

- **Consumer server to AWBMS (broker channel).** The broker holds staff session tokens and asserts end-user addresses.
- **Importer channel.** The migration tool, which holds decrypted legacy secrets, writes through `awbms_importer`.
- **External erasure-ledger store** (ADR-0014 B), outside the restorable database.
- **Export delivery** through a presigned object-store URL sent by e-mail (`ALG-17`, `ALG-21`).

### 3.4 HTTP surface

`[F]` From the OpenAPI file (method in [section 4](#4-coverage-queries)):

| Measure | Count |
|---|---|
| Paths / operations | 91 / 118 |
| Methods | GET 50, POST 43, PUT 9, PATCH 6, DELETE 6, OPTIONS 4 |
| Actor class | `H` 93, `A` 13, `X` 5, `M` 7 |
| Public or pre-authentication (`A`, `X`) | 18 |
| Admission class | `EC-A` 97, `EC-S` 13, `EC-T` 5, `EC-R` 2, `EC-W` 1 |
| Body-limit class | `B-NONE` 64, `B-STD` 47, `B-ANON` 6, `B-WEBHOOK` 1 |
| Idempotency-required | 11 |
| Step-up / SoD declared | 21 / 9 |
| Status | complete 63, outline 55 |
| Operations that require `brokerCredential` | 0 (two pre-authentication routes accept it or no credential) |

### 3.5 Events

`[F]` 17 AsyncAPI channels: 14 of privacy class `I`, 3 of class `C` (the reset, invitation and newsletter-confirmation events, each with a sealed `tokenCiphertext`), none `R`. No payload carries an address or a name. The events are internal: the file declares no server.

### 3.6 Data model

`[F]` 77 tables: 67 tenant-scoped, 10 global (allow-list of ERD §3.8). Step 3 had no table model. 29 retention classes are defined (`RC-00`, `RC-01`, `RC-02`, `RC-04`…`RC-29`); `RC-03` is unused by design, because logs live outside PostgreSQL. 25 tables hold a column classified `R` or `S` ([query e](#query-e--personal-data-tables-retention-and-subject-rights-path)).

### 3.7 Algorithms

`ALG-01`…`ALG-22` all postdate step 3. Those that add surface rather than specify an existing one:

| Algorithm | New surface |
|---|---|
| `ALG-02` | Abuse counters in PostgreSQL; `EC-A` posture (ADR-0016 B) |
| `ALG-08` | Broker; asserted end-user address |
| `ALG-11` | Operator and import grants |
| `ALG-15`, `ALG-16` | Subject holds and expansion; external ledger; restore gate |
| `ALG-17` | Anonymous intake, proof of control, export link |
| `ALG-18` | Global send guard; sealed token handed to the e-mail worker |
| `ALG-19` | Outbound DNS and HTTPS fetch to tenant-named hosts |
| `ALG-20` | Callback path MAC |
| `ALG-21` | Offboarding export link |
| `ALG-22` | Importer |

### 3.8 Out-of-band paths and callbacks

| Path | Tenant known by | Source |
|---|---|---|
| Host lookup | Verified hostname, permissive `SELECT` on `TBL-051` | ADR-0015, `ALG-03` |
| Worker discovery | `(id, status)` of `tenants` | ERD §3.9 |
| Provider callback | MAC over the tenant locator | `ALG-20` |
| Offboarding export | Worker under the fence; link by e-mail | `ALG-21` |
| Subject export | Worker; single-use link to the verified address | `ALG-17` |
| Proof of control | Token mailed only if the address exists | `ALG-17` |
| Import | Per-wave login, `OA-09` grant | `ALG-22` |
| Operator command line | `session_user`, grant row | contracts §9 |

### 3.9 Operator command line (`REQ-083`)

`[F]` [Contracts §9](../specs/AWBMS-CONTRACTS-STEP-8.md#9-operator-command-line-req-083) defines 14 commands of `awbmsctl` (the name is a proposal). They connect to the database as the operator's own login, use coded reasons, idempotency keys for three commands and one audit row each. Seven platform-scope keys and two runtime keys are reachable only through it (contracts §3.3). No HTTP operation carries a high-impact key ([query b](#query-b--state-changing-operations)).

### 3.10 Consumer obligations

`[F]` `CO-01`…`CO-17`, referenced by 63 operations (counts per obligation: `CO-04` 22, `CO-10` and `CO-11` 11, `CO-02` and `CO-12` 10, `CO-08` and `CO-16` 8, `CO-07`, `CO-09` and `CO-17` 6, `CO-01` 5, `CO-05` 4, `CO-13` 3, `CO-03`, `CO-06`, `CO-14` and `CO-15` 1). AWBMS cannot test them in consumer code. The walkthroughs `SC-3` and `SC-4` that would evidence them are not performed (contracts §7).

## 4. Coverage queries

**Method `[F]`.**

- A one-off Python script (`python3 -I`, PyYAML 6.0.1) parses the OpenAPI and AsyncAPI files, follows `$ref`, and reads the Markdown registers of the ERD (§2.3, §5), the matrix (§5.1, §7, §8.4) and the threat model (§2.3) with regular expressions.
- It is kept outside the repository, in the agent's scratch directory. It is run again by the gate 9 reviewer or replaced by a checked script.
- Heuristics are stated per query. A heuristic hit is a candidate, judged by hand below.

### Query a — public and anonymous operations

Each operation of actor `A` or `X`, or with an empty security requirement, must have an admission class, a posture under [ADR-0011](../adr/0011-rate-limit-failure-posture-per-endpoint-class.md), and at least one `THR-`.

| Check | Result |
|---|---|
| Operations in scope | 18 (13 `A`, 5 `X`) |
| No admission class | 0 |
| Class outside the ADR-0011 table | 0 (10 `EC-S` fail closed, 5 `EC-T` drop, 2 `EC-R` fail open degraded, 1 `EC-W` fail closed) |
| Fail-closed class without a `503` response | 0 |
| No public marker | 0 |
| No `THR-` in the trace | 6: the four `OPTIONS` preflights, `acceptInvitation`, `completePasswordReset` (`RR-13`) |

### Query b — state-changing operations

Each `POST`, `PUT`, `PATCH` or `DELETE` must have a permission or a public marker, an audit operation and an idempotency rule. It must have step-up where the catalogue key is privileged (`^P`, matrix §5.1) and an SoD rule where matrix §7 names the key.

| Check | Result |
|---|---|
| Operations in scope | 64 |
| Neither permission nor public marker | **0** (52 with a permission, 4 of them `self`; 12 public) |
| Idempotency rule not declared | 0 (11 required) |
| `^P` key without step-up | 0 (20 such operations; plus `changePassword`) |
| No audit operation | 8, all public: telemetry, the three newsletter writes, the callback, `requestPasswordReset`, `submitSubjectRequest`, `verifySubjectRequestControl` (judged in `RR-11`) |
| Key in an SoD rule without `x-awbms-sod` | 4 heuristic hits, judged by hand: `placeLegalHold` (`SOD-03` applies at release); `replaceAbacPolicy`, `setModuleEnabled`, `requestAuditExport` (`SOD-08` is assignment-time). The real gap is the reverse: `createRole`, `updateRole` and `approveRoleGrant` change `TBL-020`/`TBL-021`, where `SOD-08` is enforced, and do not declare it (`RR-13`) |
| High-impact key on an HTTP operation | 0 |

No state-changing operation lacks authorization. **No finding of this pass is rated critical.**

### Query c — personal data in requests and responses

**Heuristic:** a request or response property named `email`, `login`, `displayName`, `contactEmail`, `contactPhone`, `editorialAddress`, `whatsappNumber`, `authorByline`, `query`, `referrer`, `path`, `attributes`, `preferences`, `lastLoginAt`, `lockedUntil` or `lastSeenAt`, or the header `X-AWBMS-Client-Address`.

**Checks:**

- a privacy requirement in the trace (`REQ-015`, `REQ-027`, `REQ-040`…`REQ-044`, `REQ-062`, `REQ-063`, `REQ-065`, `REQ-067`…`REQ-069`, `REQ-071`, `REQ-085`);
- a minimisation or masking obligation (`CO-01`, `CO-02`, `CO-08`, `CO-13`, `CO-14`, or a note that says "mask");
- any consumer obligation at all.

| Check | Result |
|---|---|
| Operations in scope | 22 |
| With a privacy requirement in the trace | 6 |
| With a minimisation or masking obligation | 8 |
| With any consumer obligation | 16 |
| With none | 6: `invitePrincipal`, `getPrincipal`, `unlockPrincipal`, `getOwnProfile`, `updateOwnProfile`, `listSessions` |

Judgement:

- Own-data reads (`getOwnProfile`) need no masking.
- `getTenant`, `updateTenantSettings` (the tenant's name) and the two search reads (the visitor's own query echoed) are heuristic false positives.
- The real gap is the staff-data reads: `getPrincipal` and `unlockPrincipal` return login, last sign-in and lock state to holders of `principal.read` with no `CO-08`, while `listPrincipals` carries one (`RR-23`).
- The privacy trace column is thin, but the contract trace has no `PDI-`/`DPR-` field by design. Gate 9 can accept the `REQ-` trace as the privacy trace.

### Query d — events

| Check | Result |
|---|---|
| Channels | 17 |
| Privacy class declared | 17 (`I` 14, `C` 3) |
| Payload field naming a person or address | 0 (subjects are opaque ids) |
| Sealed secrets | 3 (`tokenCiphertext`) |
| Retention of the outbox | `TBL-032` `RC-17` (dispatched) and `RC-18` (dead letter) |

The sealed token stays in `outbox_events.payload` for the `RC-17` period after dispatch. The e-mail worker then copies it **unsealed** into `email_messages.variables` (`ALG-18`, "Send"). That copy is `RR-01`.

### Query e — personal-data tables: retention and subject-rights path

This answers the gate 9 query "which PII tables have no retention and no data-subject rights path".

**Heuristic:**

- a table is personal when a column is classified `R` or `S` in the ERD;
- a subject-rights path is "stated" when the table's dictionary text names erasure, anonymisation, export or a subject;
- the per-table values of `data_category_registry` (`TBL-040`: `erasure_behaviour`, `export_behaviour`) are counted in every document.

| Check | Result |
|---|---|
| Tables | 77 (67 `T`, 10 `G`) |
| Personal (a column `R` or `S`) | 25 (18 with `R`, 7 with `S` only) |
| Personal with no retention class | **0** |
| Personal with `RC-00` (no ordinary purge) | 2: `TBL-017` (provider secret; no data subject), `TBL-071` (rows expire by `expires_at`; class mismatch, `RR-17`) |
| Personal with a subject-rights treatment stated in the ERD | 9 of 25 |
| Per-table `erasure_behaviour` / `export_behaviour` values anywhere | **0 of 77** (the words occur only as the column definition and in `ALG-17`/`ALG-21` prose) |

**Answer `[R]`.**

- **Retention.** Every personal table has a retention class. `TBL-071` and `TBL-076` (operator data, classified `I`) carry `RC-00` with no schedule row. `TBL-047` has a class whose trigger never fires for unsent messages (`RR-07`).
- **Subject-rights path.** The mechanism is generic: `ALG-17` plus the registry fed by module descriptors (`REQ-040`, `VG-14`). No table has a declared value yet, so per table the path is undeclared (`RR-08`).

**Explicit exceptions**, where no per-table path is needed or possible `[R]`:

| Table | Why |
|---|---|
| Credential tables `TBL-007`…`TBL-010`, `TBL-012`, `TBL-014`, `TBL-070` | Erased with their principal or subscriber; never exported (`ALG-17`, `ALG-21.I3`) |
| `TBL-038` idempotency keys | 24-hour expiry |
| `TBL-068` search query log | No subject key; raw text nulled after `RC-22` |
| `TBL-071`, `TBL-077` | Keyed hashes expiring within minutes |
| `TBL-017` | Provider configuration, no data subject |

**Remaining personal tables without a stated path:** `TBL-006` (export content), `TBL-011` (`last_seen_at`), `TBL-015` (invitee login and name), `TBL-047` (recipient address), `TBL-052` (file name; people depicted) and `TBL-069` (handled by `ALG-17`/`ALG-18`, not stated in the table).

**Outside the `R`/`S` heuristic:** pseudonymous references classified `I` (`TBL-029.actor_ref`, `TBL-030.principal_ref`, `TBL-076.db_login`/`operator_ref`, `author_principal_id` of `TBL-055`/`TBL-056`) and site-profile contacts that are `R` only when the owner is an individual (`TBL-072`) (`RR-23`).

### Query f — elements born after step 3

The query counts how often the threat model names each element. It searched for 25 tokens; the table groups them.

| Element | Hits | Nearest existing `THR-` |
|---|---|---|
| `awbms_owner` | 0 | `THR-020` |
| `awbms_importer`, `OA-09` | 0 | `THR-058`, `THR-059`, `THR-062` (partial) |
| `MC-B`, `session.broker`, `X-AWBMS-Client-Address` | 0 | `THR-003`, `THR-011`, `THR-017` (partial) |
| `rate_counters`, `EC-A` | 0 | `THR-009`, `THR-010` |
| `operator_access_grants`, `session_user`, `awbmsctl` | 0 | `THR-034`, `THR-063` (partial) |
| Callback MAC (`callback` has 8 generic hits) | 0 | `THR-042` |
| `X-AWBMS-Tenant-ID`, legacy alias `X-AWCMS-Tenant-ID` | 0 | `THR-017`, `THR-022`; the audit side is new (`RR-04`) |
| Contract mock and `examples.json` | 0 | none (`RR-16`) |
| Platform tenant | 0 | none (`RR-19`) |
| E-mail templates and message variables | 0 | `THR-035` (partial); new (`RR-01`, `RR-02`) |
| Export archives and links | 0 | `THR-048` (partial; `RR-06`) |
| External erasure-ledger store | 0 | `THR-057` (partial) |
| `recipient_send_guard` | 0 | `THR-044` |

The threat model has 8 boundaries (`TB-01`…`TB-08`). The four new boundaries of [section 3.3](#33-trust-boundaries) are uncovered (`RR-14`).

## 5. STRIDE pass over the new elements

Each cell is a threat and its state: "ok" means the cited specification covers it `[F]`, and an `RR-` cell points at the [findings register](#7-findings-register). The categories are those of the threat model.

| Element | S | T | R | I | D | E |
|---|---|---|---|---|---|---|
| Session broker (`MC-B`, consumer server) | Forged end-user address: ok, only from `MC-B` inside its CIDR (`ALG-08.I3`) | — | A broker-held session is attributed to the principal only (`RR-03`) | Token store on the consumer server, outside AWBMS sight (`CO-05`; `RR-03`) | Without `MC-B` all users share the broker's address bucket (`ALG-08`) | A stolen session token works from any network (`RR-03`) |
| Importer (`awbms_importer`, `OA-09`) | Per-wave login, `session_user`: ok | Insert-only, `ON CONFLICT DO NOTHING`: ok | Batch audit says `actor_kind = operator` (`RR-22`) | No `SELECT` of `S`: ok; the migration tool holds decrypted secrets (`THR-058`, `OQ-03` open) | — | Second-person approval, refused after cutover: ok |
| Provider callback (path MAC) | MAC then signature: ok (`ALG-20`) | Signature over raw bytes: ok | `TBL-050` row, no audit operation (by design) | The URL reveals the tenant locator to the provider: accepted `[R]` | Global `EC-W` bucket charged before the MAC (`RR-05`) | — |
| Abuse counters in PostgreSQL (`TBL-077`) | — | `UPDATE` of `count` only: ok | — | Keyed hash of addresses: ok; storage question `OQP-13` | Counter store as an availability lever: accepted (ADR-0011); an unlogged table resets on crash and is not on a standby `[A]` | — |
| Tenant carriers and the legacy alias header | Header is a cross-check only: ok | — | A mismatch is audited **before** the credential is verified (`RR-04`) | No credential tenant is named: ok | Audit flood into a named tenant (`RR-04`) | Legacy alias only with `awcmsm_`: ok |
| Legacy credential alias (`awcmsm_` with locator) | Accepted on build-time reads until sunset: ok (`THR-015`) | — | — | No checksum, so no cheap garbage screen `[C]` | — | Write and anonymous routes refuse it: ok |
| Operator plane (`awbmsctl`, grants, platform tenant) | Login authentication strength undefined (`RR-15`) | Grant test per statement: ok | One audit row per command; `SELECT` not auditable (`THR-063` residual) | `OA-08` support-read: pairing is a tool property `[A]` | Suspend and reactivate need no approval, so a stolen login can suspend tenants (`RR-15`) | Platform tenant not fenced from tenant features (`RR-19`) |
| External erasure-ledger store | — | Append-only with retention lock `[A]` | — | Keyed subject hashes; key placement decides reversibility (`PRQ-33`) | Unavailable store stalls erasures while the clock runs (`ALG-15.F3`; `RR-21`) | — |
| Export archives (subject, offboarding) | Bearer link in e-mail (`RR-06`) | Checksum in the manifest: ok | Counts-only audit: ok | Reusable presigned URL for 7 days; no retention row (`RR-06`) | — | — |
| E-mail templates and message log | — | Template edits reach security mail (`RR-02`) | `email.template.updated` audited: ok | Raw tokens in `variables`, readable with `message.read` (`RR-01`) | — | Token theft gives takeover across SoD (`RR-01`, `RR-02`) |
| Contract mock and published fixture | Mock ignores credentials (`RR-16`) | Fixture sync checked against the OpenAPI file: ok | — | Synthetic data only: ok `[F]` | — | — |

`[F]` for the mock row: example hosts are only `example.test` and its subdomains, addresses are documentation ranges (`198.51.100.0`, `203.0.113.7`), and tokens are zero-filled placeholders that fail the token grammar of specification §4.3. The mock binds no port in tests (mock README).

## 6. Privacy pass

### 6.1 New purposes and data categories

Added since the privacy analysis, from ERD v0.2.0 to v0.4.0 and ADR-0014 to ADR-0016 `[F]`, none inventoried as a `PDI-` row:

| Item | Where | Note |
|---|---|---|
| Operator staff identity: `db_login`, `operator_ref` | `TBL-076` | New purpose: operator accountability; `RC-00`, retention open (ERD §10.6) |
| Cross-tenant send guard | `TBL-071` | One keyed address hash shared across tenants: a joint-processing case for `OQP-01` |
| Abuse counters with keyed address hashes | `TBL-077` | Stored in PostgreSQL for the window plus a grace (`OQP-13`) |
| End-user address forwarded by the broker | `X-AWBMS-Client-Address` | New flow from the consumer to AWBMS, used only as a counter key |
| External erasure-ledger copy | ADR-0014 B | New store; location and processor unknown (`PPRQ-14`) |
| Export archives | `ALG-17`, `ALG-21` | Whole-tenant or whole-subject copies in the object store |
| Author byline, WhatsApp number, site address | `TBL-055`, `TBL-072` | Public once published; personal when the owner is an individual |
| Visit events allow-list | `TBL-073` | `occurred_hour`, `event_type`, `path` without query, `referrer_host`, `device_class`, `locale`; no visitor key |
| Subject-request verification and restriction | `TBL-041`, `TBL-070` | Verifier identity, method, restriction marker |

Removed or reduced: the consent address hash is dropped (ADR-0014 D), and so are the legacy session-handoff and broker-client tables (ERD §6).

### 6.2 Risk register delta

`DPR-` rows are not renumbered or edited. Proposed movements `[R]`, for the reviewers of section B of `#63`:

| `DPR-` | Movement proposed |
|---|---|
| `DPR-03` | Residual M to L, since no address hash is stored (ADR-0014 D), unless counsel asks for one (`OQP-06`) |
| `DPR-05` | Residual M to L once the `TBL-073` allow-list is accepted, which is `PPRQ-09` in substance |
| `DPR-06` | Stays M: the address now persists as a keyed hash in `TBL-077` for the window plus a grace; `OQP-13` is more pressing |
| `DPR-10` | Stays M: opaque `actor_ref` follows `PPRQ-11`; counsel still to confirm |
| `DPR-15` | Stays M: verification methods `M1`…`M3` exist (`ALG-17`); export delivery adds a risk (`RR-06`) |
| `DPR-16` | Stays M until per-table erasure values exist (`RR-08`) |
| `DPR-21` | L once the restore gate (`ALG-16`) and the external ledger are built; `REQ-044` is still Should |

New risks proposed without a number:

- raw one-time tokens at rest in the message log (`RR-01`);
- export archives reachable through a bearer link (`RR-06`);
- shared cross-tenant processing in the send guard (`RR-17`);
- operator staff data and the broker address flow outside the inventory (`RR-20`).

### 6.3 Subject-rights procedure against the contract and `ALG-17`

| Right ([privacy §8](AWBMS-PRIVACY-ANALYSIS.md#8-data-subject-rights-procedure)) | Contract and `ALG-17` | Gap |
|---|---|---|
| Access and copy, portability | `executeSubjectRequest` (outline) runs an export job; single-use link | Link reusable; no per-table export values (`RR-06`, `RR-08`) |
| Correction | "Through the owning module's port" | No contract operation names the effect (outline) |
| Erasure | `ALG-15` erasure with write-ahead ledger | Per-table erasure values missing (`RR-08`) |
| Restriction | `TBL-041` marker; enforcement per module `[O]` | `ALG-17` text still says the marker does not exist (`RR-12`); no enforcement specified (`RR-21`) |
| Objection | "As decided per right; counsel" | No path (`RR-21`; `OQP-02`) |
| Withdraw consent | Unsubscribe, suppression | ok (`REQ-069`) |
| Verification | `M1` session, `M2` proof of control, `M3` staff | `M2` works only for newsletter subscribers (`RR-09`) |

All 12 `CAP-07` operations are outline (contracts §3.1). The 72-hour path therefore has no complete contract yet.

### 6.4 Retention schedule against the ERD classes

| Item | Observation |
|---|---|
| Classes mapped to schedule rows | 28 of the 29 classes; `RC-00` has no row by design |
| Personal table on `RC-00` | `TBL-071` (expires by window; `RR-17`); `TBL-076` (operator data; open) |
| Trigger that does not fire | `TBL-047` for `failed` and `suppressed` rows (`RR-07`) |
| Class reused for another purpose | `RC-07` (unconfirmed subscriber) for `subject_verify` tokens (`RR-09`) |
| Stores with no schedule row | Export archives, external ledger copy, operator command-line output (`RR-06`, `RR-20`) |

### 6.5 Deadlines of ADR-0010

`[F]` Reflected in `PRM-13`, `TBL-041.due_at`, `CO-07` and `REQ-085`. Three points remain:

- the clock is not paused by a covering hold (`ALG-17`; counsel, `OQP-02`);
- a failed proof-of-control mail and an unavailable external ledger leave the clock running (`ALG-17.F1`, `ALG-15.F3`);
- the deadline watch raises alerts and a breach record but cannot make a human act in 72 hours (stated in `ALG-17`).

## 7. Findings register

**Severity** is the proposed inherent rating `[R]`, read from the threat-model matrix with L / I given per finding.

**Route:**

- "before gate 9": a document other than the drafts under review;
- "after #63": the threat model or the privacy analysis.

"Decision" names who must choose: **owner**, **counsel** or none (a correction).

### 7.1 Summary

| ID | Title | Severity | Route | Decision | `#63` overlap  Disposition (v0.2.0) |
|---|---|---|---|---|---|---|
| `RR-01` | Raw one-time tokens in the message log | High | before gate 9; after #63 | none | A1, A2  decided ADR-0021 and applied (#134) |
| `RR-02` | Editable templates receive raw tokens | High | before gate 9; after #63 | owner | A1  decided ADR-0021 and applied (#134) |
| `RR-03` | Broker sessions not sender-constrained | Medium | before gate 9; after #63 | owner | F1  decided ADR-0021 and applied (#134) |
| `RR-04` | Mismatch audit before verification | Medium | before gate 9 | none | A1  applied (#134) |
| `RR-05` | Callback budget charged before the MAC | Low | before gate 9 | none | A2, D2  applied (#134) |
| `RR-06` | Export link and archive retention | Medium | before gate 9; after #63 | owner | B1  decided ADR-0021 and applied (#134) |
| `RR-07` | Message rows that never purge | Medium | before gate 9 | none | B1  applied (#134) |
| `RR-08` | No per-table subject-rights values | Medium | before gate 9 | none | B1  applied (#134) |
| `RR-09` | Proof-of-control token in the newsletter table | Low | before gate 9 | none | B2  applied (#134) |
| `RR-10` | 128 KiB on credential-free routes | Low | before gate 9 | owner | D2  decided ADR-0021 and applied (#134) |
| `RR-11` | Unaudited reset request and subject intake | Low | before gate 9 | none | A1  applied (#134) |
| `RR-12` | Stale text in the algorithm specification | Low | before gate 9 | none | —  applied (#134) |
| `RR-13` | Contract trace and SoD metadata gaps | Low | before gate 9 | none | —  applied (#134) |
| `RR-14` | Threat model names no post-step-3 element | Medium | after #63 | none | A3, F3  open (after #63) |
| `RR-15` | Operator login authentication undefined | Medium | before gate 9; after #63 | owner | A1  decided ADR-0021 and applied (#134) |
| `RR-16` | Mock replays success for any request | Low | before gate 9 | none | —  applied in part (`#135`) |
| `RR-17` | Send-guard retention class and joint processing | Low | before gate 9; after #63 | counsel | C  open (counsel / after #63) |
| `RR-18` | Beacon minimisation stated only server-side | Low | before gate 9 | none | B2  applied (#134) |
| `RR-19` | Platform tenant not fenced from tenant features | Low | before gate 9 | none | —  applied (#134) |
| `RR-20` | New processing outside the privacy inventory | Medium | after #63 | counsel | B1, C  open (counsel / after #63) |
| `RR-21` | Objection and restriction paths undefined | Medium | before gate 9; after #63 | counsel | B1, C  open (counsel / after #63) |
| `RR-22` | Import audit names the wrong actor kind | Low | before gate 9 | none | B2  applied (#134) |
| `RR-23` | Staff-data masking and pseudonymous ids | Low | before gate 9; after #63 | counsel | B2, C  open (counsel / after #63) |

Totals: High 2, Medium 9, Low 12. By primary route: 21 before gate 9, 2 after #63 (`RR-14`, `RR-20`); 8 also have a threat-model or privacy-analysis part for after #63.

**Dispositions (v0.2.0).** Decided by ADR-0021 and applied in `#134`: `RR-01`, `RR-02`, `RR-03`, `RR-06`, `RR-10`, `RR-15` (6). Applied in `#134`: `RR-04`, `RR-05`, `RR-07`, `RR-08`, `RR-09`, `RR-11`, `RR-12`, `RR-13`, `RR-18`, `RR-19`, `RR-22` (11). Tracked in `#135`: `RR-16` (1). Open (counsel or after `#63`): `RR-14`, `RR-17`, `RR-20`, `RR-21`, `RR-23` (5). Every part of a finding that targets the threat model or the privacy analysis stays for after `#63` whatever the disposition of its other parts. "Applied" means the specification text, ERD, matrix or contract now says it; it does not mean an implementation exists, and a finding is not closed by this record until the human reviewers confirm it.

### 7.2 Details

#### `RR-01` Raw one-time tokens in the message log

- **Finding.** `ALG-18` ("Send") has the e-mail worker put the **unsealed** token into `email_messages.variables`, and clear it only after a successful send.
  - The column is classified `R`, not `S`, and the table is not a credential table, which contradicts ERD §3.5.
  - Holders of `message.read` (seeded for the privacy officer, matrix `RB-39`) read `TBL-047` with no column restriction on `variables` (matrix §8.4 row).
  - A row that ends `failed` keeps the token.
  - A reader can therefore obtain another principal's reset or invitation token while it is valid: a takeover that crosses `SOD-01` and `SOD-04`. The same holds for an operator under `OA-08`.
- **Evidence.** `ALG-18`; ERD `TBL-047`; matrix `RB-39`, §8.4 `TBL-047`; specification §4.3 `kp.token-seal`; `listEmailMessages` (outline).
- **Affected.** `THR-012`, `THR-035`, `PRQ-10`, `PRQ-32`, `ALG-18.I4`.
- **Rating.** L M / I H, High.
- **Proposed disposition.**
  - Keep the token sealed in `variables` and unseal it only in memory at send.
  - Classify the column `S`, and exclude it from every grant but the worker's.
  - Clear it on any terminal status.
  - Clear `tokenCiphertext` from the outbox payload after dispatch.
- **Route.** ERD, specification, matrix and contract before gate 9. A new threat for the threat model after #63.
- **Disposition (v0.2.0).** decided ADR-0021 and applied (#134). ERD `TBL-047` (`variables` sealed, class `S`, `NULL` at every terminal status) and `TBL-032` (the key leaves the payload in the copying transaction), ERD §3.5; matrix `CK-07`, `CK-14`, `AZV-48`, `AZV-52`; algorithms `ALG-05`, `ALG-06`, `ALG-13`, `ALG-18`; AsyncAPI; OpenAPI `listEmailMessages`. The new threat for the threat model stays after `#63`.

#### `RR-02` Editable templates receive raw tokens

- **Finding.**
  - `template.manage` is not privileged (matrix §5.1) and is seeded to the tenant administrator (`RB-09`).
  - Templates render security mail: `purpose_code` includes `password_reset` and `invitation` (`TBL-047`).
  - No document states that the token or link is composed outside the editable template, or that a template cannot place it under another host.
  - An administrator can therefore route another principal's token to a host they control, for example the privacy officer's, without the step-up or approval that `SOD-01` and `SOD-04` assume.
- **Evidence.** Matrix §5.1, `RB-09`; ERD `TBL-046`, `TBL-047`; `ALG-19` ("Domain used in links"); `updateEmailTemplate` (outline). A search finds no template rule in the specification or the threat model.
- **Affected.** `THR-012`, `PRQ-10`. A new threat (proposed): exfiltration of security tokens through tenant-edited message templates.
- **Rating.** L M / I H, High.
- **Proposed disposition.**
  - The system renders the security link as a fixed block on the primary verified domain, and templates never receive the token.
  - Editing a template of a security purpose is privileged (`^P`, step-up).
  - A render check refuses any URL host other than the tenant's verified domains.
- **Route.** Matrix, specification and contract before gate 9; threat model after #63.
- **Decision.** Owner: a catalogue flag change.
- **Disposition (v0.2.0).** decided ADR-0021 and applied (#134). Mechanism chosen: a new privileged key `email:template.manage-security` (step-up) required beside `template.manage` for a security-purpose template (matrix §5.1, `RB-61`, `AZV-49`), not an attribute per purpose; ERD `TBL-046`; the system composes the link and a render check refuses a foreign host (`ALG-18`); OpenAPI `updateEmailTemplate`. Whether `newsletter` and `system` purposes also need the key is open (ERD §10.6 item 14). The threat-model part stays after `#63`.

#### `RR-03` Broker sessions not sender-constrained

- **Finding.**
  - No human operation requires `brokerCredential` (0 of 93).
  - `signIn` and `verifySecondFactor` also accept no credential at all.
  - A session token taken from the broker's store, or obtained by an anonymous direct sign-in, is a plain bearer token usable from any network for up to 12 hours.
  - The CIDR binding of `MC-B` does not extend to the sessions it brokers.
- **Evidence.** [Query a](#query-a--public-and-anonymous-operations); [section 3.4](#34-http-surface); `ALG-08`; `CO-05`.
- **Affected.** `THR-011`, `THR-017`, `PRQ-09` (via `RVP-11`).
- **Rating.** L L / I H, Medium.
- **Proposed disposition.**
  - Record the issuing broker on the session.
  - Require requests on a broker-issued session to authenticate as that `MC-B` inside its CIDR.
  - Decide whether a credential-free sign-in is offered at all.
- **Route.** Contract and `ALG-08` before gate 9; threat model after #63.
- **Decision.** Owner. Complements F1 (`RVP-11`), which rewords the cookie obligation and does not address binding.
- **Disposition (v0.2.0).** decided ADR-0021 and applied (#134). ERD `TBL-011.issuing_credential_id`; `signIn` and `verifySecondFactor` require `brokerCredential` and `humanSession` carries the sender constraint (OpenAPI); `ALG-06`, `ALG-07`, `ALG-08`; matrix `AZV-50`, `RB-59`. Open: whether the rotation of `MC-B` may re-bind live sessions (ERD §10.6 item 13). The threat-model part stays after `#63`.

#### `RR-04` Mismatch audit before verification

- **Finding.**
  - `ALG-01` S07 audits a tenant mismatch under the asserted tenant **before** S08 identifies the credential.
  - The token checksum is not an authenticator (specification §4.3), so a syntactically valid but unknown token plus an `X-AWBMS-Tenant-ID` (or legacy `X-AWCMS-Tenant-ID`) naming any tenant writes an audit row into that tenant.
  - `REQ-022` says an unknown token is counted, not audited, and ADR-0017 adopted that rule to protect the `RC-04` capacity.
  - The writes are bounded only by the pre-authentication admission, whose dimensions for `EC-A` are not stated.
- **Evidence.** `ALG-01` S06 to S08; contract `TenantAssertion`, `LegacyTenantAssertion`; [contracts §5.3](../specs/AWBMS-CONTRACTS-STEP-8.md#53-tenant-carriers-so-02); PRD `REQ-014`, `REQ-022`.
- **Affected.** `THR-033`, `THR-034`, `REQ-014`, `REQ-022`.
- **Rating.** L M / I M, Medium.
- **Proposed disposition.** Identify the credential under its own locator first. A verified credential's mismatch is audited under the asserted tenant (`REQ-014`); an unverified one is counted.
- **Route.** Specification and contract before gate 9.
- **Disposition (v0.2.0).** applied (#134). `ALG-01` S07, S08 and the new S08b: the credential is identified under its own locator first and a mismatch is audited only for a verified credential; contracts §5.3; `ALG-01.V7`.

#### `RR-05` Callback budget charged before the MAC

- **Finding.**
  - `ALG-20` charges the global and source `EC-W` buckets before the stateless MAC check.
  - Junk callbacks therefore spend the webhook budget and, fail closed, delay genuine bounces and complaints, so suppression is late.
- **Evidence.** `ALG-20`; `ALG-02` class table.
- **Affected.** `THR-042`, `PRQ-25`, `REQ-071`.
- **Rating.** L M / I L, Low.
- **Proposed disposition.** Verify the MAC first, then charge a per-tenant bucket keyed by the verified locator.
- **Route.** Specification before gate 9.
- **Disposition (v0.2.0).** applied (#134). `ALG-20` verifies the path MAC before any counter is charged and charges the verified tenant; `ALG-02` class `EC-W`; OpenAPI note of `receiveEmailProviderCallback`; `ALG-20.V5`.

#### `RR-06` Export link and archive retention

- **Finding.**
  - Subject exports and offboarding exports are delivered as a presigned object-store URL by e-mail (`PRM-26`: 7 days).
  - A plain presigned URL cannot be single-use (`SO-14`).
  - No retention row covers the archive, which holds a whole subject's or tenant's data.
- **Evidence.** `ALG-17` (export), `ALG-21` (delivery of the export link); ERD §10.6 item 3.
- **Affected.** `DPR-12`, `DPR-15`, `THR-048`, `PPRQ-17`.
- **Rating.** L L / I H, Medium.
- **Proposed disposition.**
  - An archive retention value.
  - Deletion after first retrieval, or a short expiry.
  - Authenticated retrieval where the subject has a session (`M1`).
- **Route.** Specification before gate 9; privacy analysis §6 after #63.
- **Decision.** Owner: the period and the realisation of "single use".
- **Disposition (v0.2.0).** decided ADR-0021 and applied (#134). ERD class `RC-30` and §3.7 item 6; `ALG-17`, `ALG-21`, `PRM-26`, `SO-14`; OpenAPI note of `executeSubjectRequest`; `ALG-17.V6`, `ALG-21.V5`. Privacy analysis §6 stays after `#63`.

#### `RR-07` Message rows that never purge

- **Finding.** `RC-10` runs from `sent_at`, so rows that end `failed` or `suppressed` keep `purge_after` `NULL`, and `recipient_email` (`R`) is never purged.
- **Evidence.** ERD `TBL-047`, §2.3.
- **Affected.** `DPR-16`, `REQ-041`.
- **Rating.** L H / I L, Medium.
- **Proposed disposition.** Trigger on the time of any terminal status.
- **Route.** ERD before gate 9.
- **Disposition (v0.2.0).** applied (#134). ERD `TBL-047.terminal_at` is the trigger of `RC-10`; `ALG-18` Send sets it at every terminal status; `ALG-18.V10`.

#### `RR-08` No per-table subject-rights values

- **Finding.**
  - `REQ-040` and `VG-14` need each data-owning module to declare erasure and export behaviour.
  - No document gives a value for any table ([query e](#query-e--personal-data-tables-retention-and-subject-rights-path)), and 16 of 25 personal tables state no subject treatment.
  - Gate 9 and `VG-14` therefore have no target to check against.
- **Evidence.** ERD `TBL-040`; query e.
- **Affected.** `DPR-16`, `REQ-040`, `REQ-043`, `REQ-085`, `VG-14`.
- **Rating.** L M / I M, Medium.
- **Proposed disposition.** An ERD appendix with one row per personal table: export, correction, erasure or anonymisation, and restriction effect.
- **Route.** ERD before gate 9.
- **Disposition (v0.2.0).** applied (#134). ERD §15 gives one row of proposed `erasure_behaviour`, export, correction, restriction and hold values to each of the 26 personal-data tables (the 25 found here and `TBL-078`); the values stay proposals until the module descriptors carry them.

#### `RR-09` Proof-of-control token in the newsletter table

- **Finding.**
  - `subject_verify` tokens live in `newsletter_tokens`, which `newsletter` owns while `data_lifecycle` writes it. That is two writers (`AD-09`, ERD §3.1).
  - `subscriber_id` is `NOT NULL`, so `M2` works only for newsletter subscribers.
  - The class `RC-07` belongs to unconfirmed subscribers.
- **Evidence.** ERD `TBL-070`; `ALG-17`.
- **Affected.** `PPRQ-03`, `PRQ-29`.
- **Rating.** L M / I L, Low.
- **Proposed disposition.** A lifecycle-owned token kind or table with its own class.
- **Route.** ERD and specification before gate 9.
- **Disposition (v0.2.0).** applied (#134). ERD `TBL-078` `subject_verification_tokens`, owned by `data_lifecycle`, in `RC-13`; `TBL-070` loses the kind `subject_verify`; matrix `TBL-078`; `ALG-17` method `M2`; `ALG-17.V7`.

#### `RR-10` 128 KiB on credential-free routes

- **Finding.** The five `X` routes are `B-STD` (128 KiB) and callable with no credential. `REQ-028` bounds anonymous bodies to 16 KiB (`PD-19`); ADR-0018 D1 accepted the contract value with `A8-06` noted.
- **Evidence.** [Contracts §5.2](../specs/AWBMS-CONTRACTS-STEP-8.md#52-limits); query a; PRD `REQ-028`.
- **Affected.** `THR-005`, `THR-014`.
- **Rating.** L M / I L, Low.
- **Proposed disposition.** `B-ANON` when no `MC-B` is presented, or an explicit PRD wording.
- **Route.** Contract before gate 9.
- **Decision.** Owner.
- **Disposition (v0.2.0).** decided ADR-0021 and applied (#134). `acceptInvitation`, `requestPasswordReset` and `completePasswordReset` are `B-ANON`; a request with no credential reads at most 16 KiB (`ALG-01` S03, `PRM-07`); contracts §5.2 and `A8-06`; `signIn` and `verifySecondFactor` keep `B-STD` because they require `MC-B`.

#### `RR-11` Unaudited reset request and subject intake

- **Finding.**
  - `requestPasswordReset` creates a reset credential for an identified principal but declares no audit operation, while `REQ-022` asks for one on every credential change.
  - `submitSubjectRequest` declares none, while `ALG-17` intake writes `lifecycle.request.received`.
- **Evidence.** Query b; `ALG-17`; PRD `REQ-022`.
- **Affected.** `THR-034`, `THR-048`.
- **Rating.** L M / I L, Low.
- **Proposed disposition.** Align: audit server-side, keep the caller's response neutral.
- **Route.** Contract or specification before gate 9.
- **Disposition (v0.2.0).** applied (#134). OpenAPI audit operations `identity.password.reset-requested` (`requestPasswordReset`) and `lifecycle.request.received` (`submitSubjectRequest`); `ALG-06`; the AsyncAPI audit-only list; `ALG-06.V8`.

#### `RR-12` Stale text in the algorithm specification

- **Finding.**
  - `ALG-02` says `rate_counters` does not exist in the ERD, and gives `EC-A` as `[O]` fail closed. ADR-0016 B decided it fails open per actor.
  - `ALG-08` status says the owner still chooses, but ADR-0016 A decided.
  - `ALG-17` says the ERD has no restriction marker, but `TBL-041` has one.
  - `ALG-09` keeps "new network" as `[O]`, but ADR-0017 point 4 decided it.
  - The AsyncAPI envelope cites ERD v0.3.1.
  - An implementer could take the wrong `EC-A` posture.
- **Evidence.** The sections named.
- **Affected.** `THR-009`, `PRQ-07`.
- **Rating.** L M / I L, Low.
- **Proposed disposition.** Update the text to the accepted decisions.
- **Route.** Specification and AsyncAPI before gate 9.
- **Disposition (v0.2.0).** applied (#134). `ALG-02` (`rate_counters` exists, `EC-A` fails open), `ALG-08` (decided), `ALG-09` and `SO-12` (decided by ADR-0017), `ALG-17` (restriction marker exists), the AsyncAPI envelope cites ERD v0.5.0, and section 9 of the specification says its groups are decided.

#### `RR-13` Contract trace and SoD metadata gaps

- **Finding.**
  - `acceptInvitation` and `completePasswordReset` carry no `THR-` (`THR-012` applies), and nor do the four preflights (`THR-006`).
  - `createRole`, `updateRole` and `approveRoleGrant` do not declare `SOD-08`, which the database enforces on `TBL-020`/`TBL-021`.
- **Evidence.** Queries a and b; matrix §7.
- **Affected.** `VG-07`, `VG-08`.
- **Rating.** L L / I L, Low.
- **Proposed disposition.** Add the trace and SoD entries.
- **Route.** Contract before gate 9.
- **Disposition (v0.2.0).** applied (#134). OpenAPI: `THR-012` on `acceptInvitation`, `completePasswordReset` and `updateEmailTemplate`, `THR-006` on the four preflights, `SOD-08` on `createRole`, `updateRole` and `approveRoleGrant`.

#### `RR-14` Threat model names no post-step-3 element

- **Finding.**
  - 24 of the 25 tokens that [query f](#query-f--elements-born-after-step-3) searched for never appear in the threat model; the 25th, `callback`, appears only in the generic sense of `THR-042`.
  - The four boundaries of [section 3.3](#33-trust-boundaries) have no `TB-` row.
  - The STRIDE rows of [section 5](#5-stride-pass-over-the-new-elements) have no `THR-` numbers.
- **Evidence.** Query f.
- **Affected.** `TB-01`…`TB-08`; F3 (`RVP-13`).
- **Rating.** Medium (coverage).
- **Proposed disposition.** After #63, add the boundaries and threats with the numbers the reviewers allocate.
- **Route.** After #63.
- **Disposition (v0.2.0).** open (after #63). Stays open: the threat model is not edited until the reviewers of `#63` say their review is done (ADR-0017 point 3).

#### `RR-15` Operator login authentication undefined

- **Finding.**
  - `awbmsctl` connects as an individual PostgreSQL login.
  - Its authentication method, second factor, credential lifetime and network path are not specified (`SO-03` covers provisioning only).
  - `OA-02`/`OA-03` (suspend, reactivate) need no second person, so one stolen login suspends tenants.
- **Evidence.** [Contracts §9](../specs/AWBMS-CONTRACTS-STEP-8.md#9-operator-command-line-req-083); [matrix §3.5](AWBMS-AUTHORIZATION-MATRIX.md#35-platform-operators).
- **Affected.** `THR-063`, `THR-034`, `PRQ-21`.
- **Rating.** L M / I M, Medium.
- **Proposed disposition.** Strong per-person database authentication (certificate or short-lived credential) through a bastion; alert on every `OA-02`.
- **Route.** Contract §9 before gate 9; threat model after #63.
- **Decision.** Owner (operational standard).
- **Disposition (v0.2.0).** decided ADR-0021 and applied (#134). Contracts §9 (individual login, certificate or short-lived credential, bastion, alert on `tenant suspend`); matrix §3.5; `ALG-11` and `ALG-11.V4`. The bastion and the alert route are not specified yet `[A]`. The threat-model part stays after `#63`.

#### `RR-16` Mock replays success for any request

- **Finding.**
  - The example-replay mock ignores credentials and answers the first example.
  - A consumer developed against it alone does not exercise `401`, `403`, `429` or `503`.
  - Its router can be served on a port, although tests run it in process.
- **Evidence.** Mock README; `crates/verification/src/contract_mock.rs`.
- **Affected.** `REQ-047`, `VG-05`.
- **Rating.** L L / I L, Low.
- **Proposed disposition.**
  - State in the README that the mock is not an authentication oracle.
  - The `SC-2` harness selects the error examples.
  - Never bind beyond loopback.
- **Route.** Mock README and contracts §8 before gate 9.
- **Disposition (v0.2.1).** Applied in part in `#135`: the mock README, contracts §8 and the module documentation state that the mock is not an authentication oracle, ignores `Authorization`, checks no request shape and must be served only on loopback; error scenarios are selected with `Prefer: example=<name>` and replay their declared headers. A credential-presence check (opt-in or default) is **not** applied: it would turn the replay mock into a partial simulation outside ADR-0018 A2 and prove presence, not authorisation. It stays an owner option if a later `SC-2` run needs it.

#### `RR-17` Send-guard retention class and joint processing

- **Finding.**
  - `TBL-071` carries `RC-00` while its rows expire by window, and no schedule row exists.
  - It is the one global table holding pseudonymous data of every tenant's recipients.
- **Evidence.** ERD `TBL-071`, §3.8.
- **Affected.** `PPRQ-08`, `OQP-01`, `OQP-13`, `THR-044`.
- **Rating.** L L / I L, Low.
- **Proposed disposition.** An expiry class as for `TBL-077`; counsel answers the controller question within `OQP-01`.
- **Route.** ERD before gate 9; privacy analysis after #63.
- **Decision.** Counsel.
- **Disposition (v0.2.0).** open (counsel / after #63). Stays open: the send-guard class and the joint-processing question belong to counsel under `OQP-01`.

#### `RR-18` Beacon minimisation stated only server-side

- **Finding.** `analyticsCollect` accepts a full `referrer` (2,048 characters) and a `path` described, not constrained, as query-free. The ERD stores only `referrer_host` and a query-free path.
- **Evidence.** Contract `CollectVisitBeaconRequest`; ERD `TBL-073`.
- **Affected.** `PPRQ-09`, `REQ-063`, `DPR-22`.
- **Rating.** L L / I L, Low.
- **Proposed disposition.** The contract states that only the host is kept and that a query string is stripped before any use.
- **Route.** Contract before gate 9.
- **Disposition (v0.2.0).** applied (#134). OpenAPI `CollectVisitBeaconRequest`: the descriptions of `path` and `referrer` state that a query string is stripped on receipt and only the referrer host is kept (a statement, not a new constraint, so the consumer path is unchanged).

#### `RR-19` Platform tenant not fenced from tenant features

- **Finding.** The reserved platform tenant (`tenants.kind = platform`) holds platform audit. No rule keeps it from verified domains, machine credentials, modules or anonymous routes.
- **Evidence.** [Matrix §3.5](AWBMS-AUTHORIZATION-MATRIX.md#35-platform-operators); ERD `TBL-001`.
- **Affected.** `THR-034`, `SOD-07`.
- **Rating.** L L / I M, Low.
- **Proposed disposition.** A catalogue check that excludes those features for the platform kind.
- **Route.** Matrix and ERD before gate 9.
- **Disposition (v0.2.0).** applied (#134). ERD `TBL-001` (constraint triggers on `TBL-051`, `TBL-012`, `TBL-027`); matrix §3.5, `CK-13`, `AZV-51`.

#### `RR-20` New processing outside the privacy inventory

- **Finding.** The items of [section 6.1](#61-new-purposes-and-data-categories) have no `PDI-` row, lawful-basis candidate or processor entry. They include operator staff data, the broker address flow, the external ledger store and the export archives.
- **Evidence.** Section 6.1.
- **Affected.** `PDI-21`, `PDI-23`, `DPR-18`, `PPRQ-14`, `OQP-01`, `OQP-04`.
- **Rating.** Medium (coverage).
- **Proposed disposition.** Add inventory rows after #63.
- **Route.** After #63.
- **Decision.** Counsel: bases and processors.
- **Disposition (v0.2.0).** open (counsel / after #63). Stays open: inventory rows, lawful bases and processors are for counsel and for the privacy analysis after `#63`.

#### `RR-21` Objection and restriction paths undefined

- **Finding.**
  - Objection has no path ("counsel").
  - Restriction enforcement per module is `[O]`.
  - All `CAP-07` operations are outline.
  - A covering hold does not pause the clock.
- **Evidence.** [Section 6.3](#63-subject-rights-procedure-against-the-contract-and-alg-17), [section 6.5](#65-deadlines-of-adr-0010); `ALG-17`.
- **Affected.** `REQ-043`, `REQ-085`, `PPRQ-05`, `OQP-02`.
- **Rating.** L M / I M, Medium.
- **Proposed disposition.**
  - Define the restriction effect per module and the objection outcome in the contract before the wave 2 detailing.
  - Counsel answers the pause question under `OQP-02`.
- **Route.** Contract before gate 9; privacy analysis after #63.
- **Decision.** Counsel.
- **Disposition (v0.2.0).** open (counsel / after #63). Stays open: the restriction effect per module and the objection outcome need counsel (`OQP-02`). Only the stale text of `ALG-17` about the restriction marker was corrected (`RR-12`).

#### `RR-22` Import audit names the wrong actor kind

- **Finding.**
  - An import batch writes its audit row with `actor_kind = operator`, although the writer is a per-wave importer login.
  - The row does not say which login wrote it.
- **Evidence.** [Matrix §8.8](AWBMS-AUTHORIZATION-MATRIX.md#88-importer-policies); `ALG-22`.
- **Affected.** `THR-034`, `PPRQ-11`.
- **Rating.** L L / I L, Low.
- **Proposed disposition.** An `importer` actor kind with the opaque login reference.
- **Route.** Matrix and specification before gate 9.
- **Disposition (v0.2.0).** applied (#134). ERD `TBL-029.actor_kind` gains `importer` and `actor_ref` is the opaque `operator_ref` of the grant; matrix `TBL-029`, §8.8; `ALG-22`; `AZV-53`.

#### `RR-23` Staff-data masking and pseudonymous ids

- **Finding.**
  - `getPrincipal` and `unlockPrincipal` carry no masking obligation (query c).
  - Pseudonymous identifiers are classified `I` (query e).
  - The consumer read `blogListPosts` returns `authorTenantUserId`, an internal principal id, in a legacy shape `[C]`.
- **Evidence.** Queries c and e; contract `BlogPost`.
- **Affected.** `PPRQ-11`, `DPR-09`, `DPR-10`.
- **Rating.** L L / I L, Low.
- **Proposed disposition.**
  - Attach `CO-08` to the staff-data reads.
  - Counsel confirms the treatment of pseudonymous ids.
  - Map `authorTenantUserId` to an opaque public value if the fixture allows.
- **Route.** Contract before gate 9; privacy analysis after #63.
- **Decision.** Counsel.
- **Disposition (v0.2.0).** open (counsel / after #63). Stays open: masking of staff-data reads and the treatment of pseudonymous identifiers are for counsel; the contract part waits for that answer.

## 8. Relation to the #63 review package

The package has sections A (security, owner), B (privacy, owner and counsel), C (legal, counsel), D (rate-limit parity, `#72`), E (AWCMS delta inputs) and F (`RVP-11`…`RVP-13`). This pass refers to them and does not duplicate them.

| Section | Items this pass touches | How |
|---|---|---|
| A1, A2 | `THR-011`, `THR-012`, `THR-034`, `THR-042`, `THR-063`; `PRQ-09`, `PRQ-10`, `PRQ-21`, `PRQ-25` | `RR-01`…`RR-05`, `RR-11`, `RR-15` add evidence for the reviewers; ratings stay theirs |
| A3 | DFD and boundaries | `RR-14` lists the missing boundaries |
| B1, B2 | `DPR-03`, `DPR-05`, `DPR-06`, `DPR-10`, `DPR-15`, `DPR-16`, `DPR-21`; `PPRQ-03`, `PPRQ-09`, `PPRQ-11` | [Section 6.2](#62-risk-register-delta) proposes movements; `RR-06`…`RR-09`, `RR-18`, `RR-20`, `RR-22`, `RR-23` |
| C | `OQP-01`, `OQP-02`, `OQP-04`, `OQP-13` | `RR-17`, `RR-20`, `RR-21`, `RR-23` route new facts to these questions; no new question is numbered |
| D | D2, D3 (admission model, endpoint classes) | `RR-05`, `RR-10` |
| E | Sessions upstream hold an address hash and user-agent summary `[C]` | No new finding: ERD `TBL-004`/`TBL-011` store no address or user agent |
| F1 (`RVP-11`) | Who holds the browser session | `RR-03` is the complementary binding question, not a rewording |
| F2 (`RVP-12`) | Option 1 decided (ADR-0017 point 4) | The residual "credentials without `allowed_cidrs` get no new-network alert" is the reviewers' to accept; it is not repeated as a finding |
| F3 (`RVP-13`) | Six roles in `TB-03` | `RR-14` relies on it |

## 9. Not covered, and hand-off to gate 9

**Not covered by this pass.**

- Runtime behaviour, performance and limits (`VG-09`); no AWBMS code exists.
- Behavioural parity with AWCMS (`VG-05`), and the refresh of the pin before it (`#98`).
- Legal questions. They stay with counsel in `#63` section C. This document draws no legal conclusion.
- The consumer's own code, the edge and CDN configuration, and the hosting plane.
- A review of the wave 2 and 3 outline operations beyond their metadata.

**What gate 9 can check `[G]`, mechanically:**

1. Query a finds 0 public operations without a class, a posture or a `THR-` (6 trace exceptions at the baseline; 0 at contract `0.2.0-draft` after `RR-13`).
2. Query b finds 0 state-changing operations without authorization (0 today), and every SoD rule is declared where it applies.
3. Query e finds 0 personal tables without a retention class (0 today) and 0 without a declared subject-rights value (ERD §15 proposes a value for each of the 26 personal-data tables; they are proposals until the module descriptors carry them, `RR-08`).
4. Every finding routed "before gate 9" has a recorded disposition: applied, rejected with a reason, or deferred by the owner (v0.2.0: 17 are applied, `RR-16` is applied in part in `#135`, and `RR-17`, `RR-21` and `RR-23` are deferred to counsel or to after `#63`).
5. Every finding routed "after #63" is on the list the orchestrator applies once the reviewers state that `#63` is done.

**Status.** This re-review is an AI draft. Confirmation of each finding by the human reviewers (the owner for security, counsel for legal points) is pending, and until it is recorded this document stays DRAFT / PROPOSED.

## 10. Changes in v0.2.0

`[R]` The owner decided on 2026-12-10 ([ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md)) the six findings routed to the owner (`RR-01`, `RR-02`, `RR-03`, `RR-06`, `RR-10`, `RR-15`); the alignment change `#134` applied them and the findings that need no decision. This version adds a disposition to every finding and changes nothing else: the baseline counts, ratings and evidence of sections 2 to 6 are those of v0.1.0 and describe the documents at `63c018a`.

| Change | Where |
|---|---|
| Column "Disposition (v0.2.0)" in the summary table and the totals of the dispositions | [7.1](#71-summary) |
| A line "Disposition (v0.2.0)" under each finding, naming the documents and identifiers that carry it | [7.2](#72-details) |
| Hand-off items 1, 3 and 4 updated to the state after `#134` | [9](#9-not-covered-and-hand-off-to-gate-9) |
| Header: version, date and the sentence on the dispositions | Header |

`[O]` Two items that the application of `RR-02` and `RR-03` leaves open are not decisions of this document: whether the rotation of a broker credential may re-bind live sessions (ERD §10.6 item 13) and whether the purposes `newsletter` and `system` also need the key `template.manage-security` (ERD §10.6 item 14).
