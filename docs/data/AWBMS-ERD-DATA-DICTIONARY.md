# AWBMS Step 5 — ERD and Data Dictionary

| Field | Value |
|---|---|
| Document version | v0.5.1 |
| Date | 2026-12-10 |
| Status | **ACCEPTED as the step 5 output at v0.4.0 by [ADR-0020](../adr/0020-accept-step-5-to-8-artifacts.md) (owner, 2026-12-09) and revised from v0.5.0 under [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) (owner, 2026-12-10); revisable only by ADR, including after the #63 review; not a gate 9 decision and no authorisation of code.** v0.1.1: the owner chose A1, B1, C1 and D1 of §10 on 2026-12-08, recorded in [ADR-0014](../adr/0014-step-5-data-model-decisions.md); this document itself still decides nothing and individual tables are not approved by being listed. Two §10 references are corrected (`OD-05` is closed; `OQP-13` concerns limiter counters, not group D). v0.2.0: applies corrections `F-01`…`F-12` and `F-15` of [§12 of the step 6 authorization matrix](../security/AWBMS-AUTHORIZATION-MATRIX.md#12-points-where-the-step-5-draft-needs-correction), which the owner chose on 2026-12-08 and [ADR-0015](../adr/0015-step-6-authorization-decisions.md) records; ADR-0015 supersedes the mechanism of ADR-0014 group C (host resolution), so §3.9 and §10.3 change; adds `TBL-075` and `TBL-076` (76 tables); `F-13`, `F-14` and `F-16` stay open for step 7 (§10.6). The change map is in [§11](#11-changes-in-v020). v0.3.0: applies the findings `X-01`…`X-22` of [§10 of the step 7 algorithm specification](../specs/AWBMS-ALGORITHM-SPECIFICATION.md#10-findings-on-other-documents) and the new objects of [ADR-0016](../adr/0016-step-7-algorithm-decisions.md) (the global table `TBL-077` `rate_counters`, the sixth database role `awbms_importer`, the broker credential class `MC-B` and the layered subject hold), which the owner chose to apply in one alignment change on 2026-12-08; adds `TBL-077` (77 tables); `F-13`, `F-14`, `F-16` and item 5 of §10.6 are answered by ADR-0016; this document itself still decides nothing. The change map is in [§12](#12-changes-in-v030). v0.3.1: the open item `X-10` / `SO-12` at `TBL-012` is answered (decided: option 1, [ADR-0017](../adr/0017-revisions-after-steps-5-to-7.md); no networks stored); no table or column changes. v0.4.0: applies the findings `F8-02`, `F8-03`, `F8-04`, `F8-05` and `F8-08` of [§13 of the step 8 contracts document](../specs/AWBMS-CONTRACTS-STEP-8.md#13-findings-on-other-documents), which the owner chose to apply in one alignment change on 2026-12-08 ([ADR-0018](../adr/0018-step-8-contract-decisions.md)): the stored model now holds every field of the consumed shapes of the 15 consumer paths (columns added to `TBL-012`, `TBL-052`, `TBL-054`, `TBL-055`, `TBL-057`, `TBL-060`, `TBL-061`, `TBL-062`, `TBL-065` and `TBL-072`; value sets widened on `TBL-055`, `TBL-057` and `TBL-065`; `TBL-011` documents the assurance values); no table is added (77 tables); this document still decides nothing. The change map and the trace of each new column to a contract schema property are in [§13](#13-changes-in-v040) v0.4.1: status line only, recording the acceptance by ADR-0020; the content accepted is v0.4.0 and is unchanged. v0.5.0: applies, in the alignment change of `#134`, the decisions of [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) that touch the data model (`U1` content envelope, `RR-01` sealed message variables and the outbox payload, `RR-03` the issuing broker credential of a session, `RR-06` the export-archive rule) and the re-review findings that have no decision pending (`RR-07`, `RR-08`, `RR-09`, `RR-19`, `RR-22`) of the [security and privacy re-review](../security/AWBMS-SECURITY-PRIVACY-REREVIEW.md); adds `TBL-078` (78 tables); this document itself still decides nothing beyond those ADR points. The change map is in [§14](#14-changes-in-v050) and the per-table subject-rights values in [§15](#15-subject-rights-values-of-the-personal-data-tables) v0.5.1: section 10.6 items 13 and 14 and the rotation rule of the broker credential decided by [ADR-0022](../adr/0022-school-domain-admission-path-and-adr-0021-open-items.md); no table or column changes |
| Tracker | [#104](https://github.com/ahliweb/awbms/issues/104) |
| Lifecycle stage | Step 5 — ERD + Data Dictionary ([ADR-0004](../adr/0004-adopt-product-development-flow-v2.md), [validation §50](../architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md#50-mandatory-engineering-lifecycle)) |
| Inputs | [AWBMS PRD](../product/AWBMS-PRD.md) (`CAP-`, `REQ-`, `PD-`); [Master Blueprint](../architecture/AWBMS-MASTER-BLUEPRINT.md) §8, §12–§15, §19; [Privacy analysis](../security/AWBMS-PRIVACY-ANALYSIS.md) (`PDI-`, §5 classification, §6 retention); [Threat model](../security/AWBMS-THREAT-MODEL.md) (`THR-`, `PRQ-`); [RLS spike](../security/authorization-rls-spike-2026-12-08.md) and `tests/fixtures/vg04_rls.sql`; [step 4 draft](../product/AWBMS-STEP-4-CONSUMER-INTERFACE-VALIDATION.md); ADR-0010 to ADR-0013; [ADR-0014](../adr/0014-step-5-data-model-decisions.md); [ADR-0015](../adr/0015-step-6-authorization-decisions.md); [ADR-0016](../adr/0016-step-7-algorithm-decisions.md); [step 7 algorithm specification](../specs/AWBMS-ALGORITHM-SPECIFICATION.md) §5, §9, §10; [step 6 authorization matrix](../security/AWBMS-AUTHORIZATION-MATRIX.md) §3.5, §8, §9, §12; frozen AWCMS corpus under `contracts/legacy/awcms/frozen/` (`[C]`, pinned at `v10.1.0`, [ADR-0012](../adr/0012-keep-vg-01-pin-and-refresh-to-release-tag-before-vg-05.md)); [delta research](../research/awcms-rust-backend-delta-2026-12-08.md) §9 (`[C]`, `v10.12.0`); [step 8 contracts document](../specs/AWBMS-CONTRACTS-STEP-8.md) §13 and the contract file `contracts/awbms/openapi/awbms-api.openapi.yaml` (the source of truth for the consumed shapes, `AD-19`); [ADR-0018](../adr/0018-step-8-contract-decisions.md); [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md); [security and privacy re-review](../security/AWBMS-SECURITY-PRIVACY-REREVIEW.md) v0.2.0 |
| Decides | **Nothing.** Every table, column, key and policy below is a proposal `[R]`. No ADR, gate, register or requirement is changed |
| Implementation | **Blocked until gate 9.** This document contains no executable migration and authorises no code |

## Contents

1. [Purpose, scope and limits](#1-purpose-scope-and-limits)
2. [Conventions](#2-conventions)
3. [Cross-table rules](#3-cross-table-rules)
4. [Entity-relationship diagrams](#4-entity-relationship-diagrams)
5. [Data dictionary](#5-data-dictionary)
6. [Legacy coverage](#6-legacy-coverage)
7. [Traceability](#7-traceability)
8. [Alignment with the later AWCMS security migrations](#8-alignment-with-the-later-awcms-security-migrations)
9. [Assumptions](#9-assumptions)
10. [Open items and owner decisions](#10-open-items-and-owner-decisions)
11. [Changes in v0.2.0](#11-changes-in-v020)
12. [Changes in v0.3.0](#12-changes-in-v030)
13. [Changes in v0.4.0](#13-changes-in-v040)
14. [Changes in v0.5.0](#14-changes-in-v050)
15. [Subject-rights values of the personal-data tables](#15-subject-rights-values-of-the-personal-data-tables)

## 1. Purpose, scope and limits

**Purpose.** Step 5 turns the accepted capabilities and requirements into a relational model: entities, relationships, composite tenant keys, a column-level dictionary with data classification, retention as an explicit mechanism, and the row-level-security shape of each table. It is the input to step 6 (the RBAC/ABAC/RLS matrix, which fills in the per-command policies) and step 8 (contracts).

**Claim labels** are those of [validation §0.2](../architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md#02-claim-labels). In this document:

- `[R]` marks a proposed table, column, key, grant or policy. Almost everything below is `[R]`.
- `[D]` cites an existing decision (`AD-`, `OD-`, ADR); nothing here re-decides one.
- `[F]` is used only for a fact checked in this repository (for example the spike fixture).
- `[C]` is a recorded claim about AWCMS at the pinned release. **No AWCMS fact here has been re-verified**, and the frozen corpus holds column definitions from only 16 of 148 migrations ([privacy analysis §3](../security/AWBMS-PRIVACY-ANALYSIS.md#3-evidence-base-from-the-frozen-legacy-corpus), `OQP-10`). Legacy table names are parity references only; no AWCMS source or schema text is copied (`AD-01`, `AD-24`, `VG-15`).
- `[A]` marks an assumption, collected in [section 9](#9-assumptions). `[O]` marks an open item, collected in [section 10](#10-open-items-and-owner-decisions).

**Schema is a native design, not a translation.** Names, keys and splits differ from the legacy schema where the accepted requirements ask for it (`AD-01`, `OD-01`). Migration of data into this schema is deterministic and reconciled (`REQ-078`); the mapping is step 7/8 work and out of scope here.

**Not in this document.**

- Executable DDL. Illustrative fragments are marked *non-normative*; they exist to make a rule precise and are not migrations.
- Per-command policies, the permission catalogue and the role matrix (step 6); API shapes and event schemas (step 8); sizing, indexes beyond keys, partition boundaries and query plans (later, with `VG-09` evidence).
- The eight capabilities that remain in AWCMS and the 16 AWCMS descriptors added after the pin ([Blueprint §8.3](../architecture/AWBMS-MASTER-BLUEPRINT.md#83-temporarily-remain-in-awcms); [delta §9.5](../research/awcms-rust-backend-delta-2026-12-08.md#95-review-of-each-delta-class-against-approved-v1-scope)). Their tables are not modelled.
- Anything about the consumers' screens: `PD-03` is decided in [ADR-0013](../adr/0013-pd-03-v1-slices-are-contract-only.md), so no table exists to serve an AWBMS-owned screen.

**Counts.** 78 tables (`TBL-001` to `TBL-078`): 32 kernel, 21 runtime, 25 content. Of them, 68 are tenant-scoped (`TBL-051` has the host-lookup exception of [section 3.9](#39-two-cross-tenant-read-needs)) and 10 are global (allow-listed, [section 3.8](#38-global-tables-and-the-allow-list)). `TBL-075` and `TBL-076` were added in v0.2.0, `TBL-077` in v0.3.0 and `TBL-078` in v0.5.0, each at the end of the numbering; v0.4.0 adds no table; no identifier was renumbered. Six database roles ([section 3.2](#32-database-roles-and-grants)).

## 2. Conventions

### 2.1 Identifiers and standard columns

| Convention | Rule `[R]` |
|---|---|
| Table identifier | `TBL-nnn`, allocated in this document (the placeholder in [PRD §12](../product/AWBMS-PRD.md#12-traceability) anticipates it). IDs are not reused. Table names are `snake_case`, plural, without a legacy `awcms_` prefix |
| Primary key | Every tenant-scoped table has `tenant_id uuid NOT NULL` as its first column and the primary key `(tenant_id, id)` with `id uuid NOT NULL`. Id generation (random or time-ordered) is not decided here (`[O]`, [section 10](#10-open-items-and-owner-decisions)) |
| Foreign key | Every reference between tenant-scoped tables is **composite**: `FOREIGN KEY (tenant_id, x_id) REFERENCES x (tenant_id, id)`. A single-column reference to a tenant-scoped table is a defect: it would let a row point at another tenant's row ([threat model](../security/AWBMS-THREAT-MODEL.md) `THR-024`, `THR-025`). The spike fixture proves the pattern for owner linkage [F] (`tests/fixtures/vg04_rls.sql`, `awbms_authz_probe`) |
| Standard columns **S0** | `tenant_id`, `id`, `created_at timestamptz NOT NULL DEFAULT now()`, `updated_at timestamptz NOT NULL DEFAULT now()`. A table marked **S0-ro** omits `updated_at` (rows are immutable or append-only) and a table marked **S0-key** has no `id` (its key is natural). Tables below list only their *additional* columns |
| Time | `timestamptz` only, stored in UTC; durations as `interval`; dates that are calendar days as `date` |
| Text enumerations | `text` with a `CHECK (col IN (...))` rather than a PostgreSQL enum type, so that adding a value is an expand-contract change (`AD-27`) and the migration ledger stays simple (`AD-25`) |
| Secrets | Never `text` holding a plaintext secret. Hashes and ciphertext are `bytea` (or a self-describing PHC text string for password hashes), with a `*_alg` or `*_key_id` column naming the format, and a `CHECK` on the permitted formats and parameter bounds ([threat model](../security/AWBMS-THREAT-MODEL.md) `PRQ-12`, `PRQ-32`) |
| Free text | A column that could hold a description of a person is a coded value (`*_code text CHECK`) wherever practical (`PPRQ-21`); a free-text column is marked **FT** and is redacted from logs |
| Soft delete | Only where the owner module needs a restore window (media, blog). Soft-deleted rows carry `deleted_at` and a `purge_after` so the lifecycle job removes them |
| Names of legacy tables | Written in backticks with the `awcms_` prefix and labelled `[C]` |

### 2.2 Data classification codes

Classification vocabulary is [privacy analysis §5](../security/AWBMS-PRIVACY-ANALYSIS.md#5-data-classification-scheme). A column takes the highest level of any datum it can hold (`PPRQ-01`). The dictionary uses one-letter codes in the `Cl` column:

| Code | Level | Code | Level |
|---|---|---|---|
| `P` | Public | `R` | Restricted-personal |
| `I` | Internal | `S` | Secret-credential |
| `C` | Confidential | | |

A column that is `P` only after publication is written `P*` (it is `C` before). A column whose classification depends on the tenant's content is written with its worst case and a note.

### 2.3 Retention classes

A retention class `RC-nn` is a label defined **in this document** that binds a table to one row of the [retention schedule](../security/AWBMS-PRIVACY-ANALYSIS.md#6-retention-schedule). **The period itself lives only in that schedule** (and, for audit, analytics and logs, in `PD-11`); this document does not restate it ([validation §2.1](../architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md#21-documentation-drift-warning) no-duplicate rule). A period marked "(owner) gap" there is still a proposal, and so is every class here. Legal-review status is that of `OQP-07`.

The column "Trigger column" names the column from which the period runs, so that the mechanism of [section 3.7](#37-retention-and-legal-hold) is mechanical.

| Class | Schedule row (privacy §6) | Trigger column | Tables |
|---|---|---|---|
| `RC-01` | Visitor analytics, raw events | `visit_events.occurred_hour` (via `purge_after`) | `TBL-073` |
| `RC-02` | Visitor analytics, aggregates with no identifier | `visitor_daily_rollups.day` | `TBL-074` |
| `RC-04` | Audit records | `audit_events.occurred_at` | `TBL-029` |
| `RC-05` | Authorisation-decision records | `authz_decisions.decided_at` | `TBL-030` |
| `RC-06` | Newsletter subscriber, active | `newsletter_subscribers.unsubscribed_at`, erasure, offboarding | `TBL-069` |
| `RC-07` | Newsletter subscriber, unconfirmed | `newsletter_subscribers.confirmation_expires_at` | `TBL-069`, `TBL-070` |
| `RC-08` | Newsletter opt-out and suppression entry | `email_suppressions.suppressed_at` | `TBL-049` |
| `RC-09` | Consent proof | end of subscription (`newsletter_subscribers.unsubscribed_at`) | `TBL-069` |
| `RC-10` | Email delivery attempts and message bodies | `email_messages.terminal_at`, the time of the terminal status `sent`, `failed` or `suppressed` (`RR-07`); the attempt and callback rows run from their own `purge_after` | `TBL-047`, `TBL-048`, `TBL-050` |
| `RC-11` | Staff account and profile | `principals.removed_at` | `TBL-004` to `TBL-006`, `TBL-021` to `TBL-023` |
| `RC-12` | Authentication secrets | removal of the factor or account | `TBL-007` to `TBL-009` |
| `RC-13` | Sessions, lockout, reset, invitation and subject-verification tokens | `expires_at` of the row | `TBL-010`, `TBL-011`, `TBL-014`, `TBL-015`, `TBL-078` |
| `RC-14` | Federated identity links | unlink or account removal | `TBL-016` |
| `RC-15` | Machine credentials | `machine_credentials.expires_at` or `revoked_at` | `TBL-012`, `TBL-013` |
| `RC-16` | Idempotency keys | `idempotency_keys.created_at` | `TBL-038` |
| `RC-17` | Dispatched events, completed jobs | `dispatched_at` or `finished_at` | `TBL-032` to `TBL-036`, `TBL-067` |
| `RC-18` | Dead-letter items | resolution time | `TBL-032`, `TBL-035` |
| `RC-19` | Subject-request records | `subject_requests.closed_at` | `TBL-041`, `TBL-043` |
| `RC-20` | Erasure ledger | erasure time (plus oldest backup) | `TBL-044`, `TBL-045` |
| `RC-21` | Legal-hold records | `legal_holds.released_at` | `TBL-042` |
| `RC-22` | Search query log | `search_query_log.searched_at` | `TBL-068` |
| `RC-23` | Search index copy | source unpublished or erased | `TBL-065` |
| `RC-24` | Not-found observations | `seo_not_found_observations.last_seen_at` | `TBL-064` |
| `RC-25` | Blog content and revisions | deletion by editor (`deleted_at`) | `TBL-055` to `TBL-061` |
| `RC-26` | Media objects | deletion by editor (`deleted_at`) | `TBL-052` to `TBL-054` |
| `RC-27` | Site profile, tenant domain | tenant offboarding | `TBL-051`, `TBL-062`, `TBL-063`, `TBL-066`, `TBL-072`, `TBL-075` |
| `RC-28` | Tenant records | offboarding | `TBL-001` to `TBL-003`, `TBL-027`, `TBL-028`, `TBL-046` |
| `RC-29` | Abuse-control counters | `rate_counters.expires_at` (the end of the limiter window plus a grace, `ALG-02`) | `TBL-077` |
| `RC-30` | Export archives of a subject or an offboarding tenant. They sit in the object store, not in PostgreSQL, and the privacy schedule has no row for them yet; the rule is fixed by [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) point 6 | the first successful retrieval, or creation plus 7 days, whichever is earlier | none (object store, [section 3.7](#37-retention-and-legal-hold) item 6) |
| `RC-00` | No ordinary purge: operational reference data that lives as long as its owner row | n/a | catalogue and structural tables; `TBL-076` provisionally (its retention is an open question, [section 10.6](#106-questions-carried-to-step-7-and-deferred-corrections)) |

The `RC-` numbers are not contiguous with the schedule rows because several schedule rows describe data that is **not stored in PostgreSQL** and therefore has no table: operational logs and traces (outside the database, `AD-20`, `REQ-023`), migration staging copies, backups and archives, and AWCMS source rows. Their handling is not decided by this document. Abuse-control counters were in this list in v0.2.0; v0.3.0 stores them in `TBL-077` under `RC-29` ([ADR-0016](../adr/0016-step-7-algorithm-decisions.md), group B).

## 3. Cross-table rules

### 3.1 Table ownership

`[D]` A mutable table has exactly one authoritative module owner (`AD-09`, [validation §10.1](../architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md#101-one-table-one-writer-principle)); cross-module change goes through ports, capabilities, read models or events. This document proposes the owner of each table in the group registers of [section 5](#5-data-dictionary) (column **Owner**), using the module keys of the legacy descriptors as names (`[C]` `modules.json`, 24 descriptors; the mapping of a table to its module is by table-name family and is `[A]`).

- A table has one **writer module**. Other modules may read it only through a published read model or port; the architecture gate rejects an undeclared write (`REQ-025`, `VG-02`). Issue [#24](https://github.com/ahliweb/awbms/issues/24) tracks the enforcement of this rule and is the place to correct the proposed owners; this document is an input to it, not a decision.
- A table written by two capabilities is a defect to be resolved by splitting it. Examples already resolved here: sign-in secrets are separate from the profile (`TBL-007` to `TBL-010` against `TBL-006`), newsletter token hashes are separate from the subscriber (`TBL-070` against `TBL-069`), and the audit store is separate from the authorisation-decision records (`TBL-029` against `TBL-030`, `REQ-023`).
- Cross-module reads of personal data (for example the email capability reading a subscriber address) go through a declared port that returns the minimum fields and is audited when bulk (`PPRQ-16` proposes the audit of operator reads).

### 3.2 Database roles and grants

Roles are [Blueprint §12](../architecture/AWBMS-MASTER-BLUEPRINT.md#12-database-and-tenant-architecture): `awbms_migrator`, `awbms_app`, `awbms_worker`, `awbms_operator`; `[D]` ADR-0014 group A adds `awbms_owner` and [ADR-0016](../adr/0016-step-7-algorithm-decisions.md) group C-2 adds `awbms_importer`, so **six roles** in all (`X-21`). `[D]` `awbms_app` and `awbms_worker` are non-superuser, `NOBYPASSRLS`, not owners, with no DDL and minimum DML. The spike checked the catalogue flags and the least-privilege shape for a single probe role [F] (`crates/verification/tests/authorization.rs`, run by `verification.yml`); it did not model a worker, an operator, an owner role or an importer role.

| Role | Proposed use `[R]` | Grants on tenant-scoped tables |
|---|---|---|
| `awbms_owner` (`NOLOGIN`, added by [ADR-0014](../adr/0014-step-5-data-model-decisions.md) group A) | Owns every table, function and policy. Not a login role | Owner by definition; subject to `FORCE ROW LEVEL SECURITY` |
| `awbms_migrator` | Applies migrations by `SET ROLE awbms_owner`; no data access in normal operation | DDL only, through the owner role |
| `awbms_app` | Request path: the tenant-bound transaction ([Blueprint §12](../architecture/AWBMS-MASTER-BLUEPRINT.md#12-database-and-tenant-architecture)) | Per-table `SELECT`/`INSERT`/`UPDATE`/`DELETE` as listed in the dictionary; **column-level** grants on any table that also holds a credential column |
| `awbms_worker` | Outbox dispatch, job execution, retention purge, search indexing, email send (`AD-14`, `AD-15`) | Narrower than `awbms_app` and **explicit per workload**; on the credential tables only `DELETE` plus a column-listed `SELECT` of non-secret columns, never a grant on an `S` column, with one named exception: the sealed message variables `TBL-047.variables`, read by the mail workload only ([section 3.5](#35-credential-columns), [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) point 2). One `awbms_worker` role carries the union of the workload grants ([ADR-0015](../adr/0015-step-6-authorization-decisions.md), group A). The retention workload also holds the **export grants** of the registry: `SELECT` of the columns that `data_category_registry.export_behaviour` declares exportable (never an `S` column), used by the offboarding export job and the subject-export job; the worker is exempt from the active-tenant test `FS` by design, so it can read a tenant in `offboarding`, and no operator reads content for an export ([ADR-0016](../adr/0016-step-7-algorithm-decisions.md) group C-3, `ALG-21`, `F-16`) |
| `awbms_operator` | Audited command line: provisioning, ownership transfer, dead-letter replay (`REQ-083`) | Narrow table and column grants, each used only under a time-boxed individual grant row (`TBL-076`) tested by the policy; **no functions** and no standing access (`PRQ-21`, `PPRQ-16`, `PRQ-14`). Operator identity is an individual PostgreSQL login that is a member of this group role and is checked with `session_user` |
| `awbms_importer` (`NOLOGIN` group role, `NOINHERIT`; one individual login per migration wave is a member) | AWCMS data import (`REQ-078`, `ALG-22`, [ADR-0016](../adr/0016-step-7-algorithm-decisions.md) group C-2) | `INSERT` only, column-listed on the tables and columns the migration registry declares, including the `S` columns of credential tables (migrated hashes and re-encrypted seeds); **no `SELECT` of any `S` column, no `UPDATE`, no `DELETE`, no `TRUNCATE`, no function**. Under the tenant fence and under a grant test of class `OA-09` in `TBL-076`; it also reads `TBL-037` (to test that AWBMS does not own the capability) and its own rows of `TBL-076`. Same catalogue flags as `awbms_app` (`X-21`) |

Rules `[R]`:

- `PUBLIC` has no privileges on any table or function in the application schemas.
- A grant is **column-listed** wherever a table holds any column classified `S` or a column that a role does not need. The legacy evidence shows why: `[C]` a table-level grant to the worker role later exposed a credential column added afterwards (delta §9.4, `sql/304`), and `[C]` the frozen grant inventory shows `awcms_app` holding `UPDATE` and `DELETE` on `awcms_audit_events` at the pin (`live/table-grants.csv`; fixed upstream by `sql/408`).
- The catalogue is checked in CI: no table-level grant on a table with an `S` column, no `BYPASSRLS`, no ownership by a runtime role, no table without `ENABLE` and `FORCE` unless on the allow-list of [section 3.8](#38-global-tables-and-the-allow-list) (`VG-06`, `PRQ-14`, `THR-020`).
- Definer functions and views run with the caller's rights unless a function is individually listed and reviewed (`PRQ-14`). The two cross-tenant read needs ([section 3.9](#39-two-cross-tenant-read-needs)) are designed without definer functions.

### 3.3 Tenant fence

Every tenant-scoped table (`T`) is `ENABLE ROW LEVEL SECURITY` and `FORCE ROW LEVEL SECURITY`, and carries one `RESTRICTIVE` policy for all commands for `awbms_app`, `awbms_worker`, `awbms_operator` and `awbms_importer` that compares `tenant_id` to the transaction-local setting. The one exception is `TBL-051` (`tenant_domains`): its fence is declared for `INSERT`, `UPDATE` and `DELETE` only, so that the host lookup of [section 3.9](#39-two-cross-tenant-read-needs) can run before any tenant context exists. `RESTRICTIVE` policies are combined with `AND`, so a permissive policy can never widen a fence that covers `SELECT`; that is why the exception is by command and not by a second policy [F] (probe of [ADR-0015](../adr/0015-step-6-authorization-decisions.md): a fence for all commands returned zero rows to a lookup made without tenant context). Permissive per-command policies (read, create, update, delete by role, scope and ownership) are step 6; they can narrow access further but, being combined with the restrictive fence, can never widen it. This is the pattern proven for one table in CI [F] (`tests/fixtures/vg04_rls.sql`, `probe_tenant_fence`; spike [authorization-rls-spike-2026-12-08.md](../security/authorization-rls-spike-2026-12-08.md)).

Non-normative illustration (not a migration; the setting name follows the spike. The illustration casts the setting to `uuid`, but the spike probe used text identifiers, so its fixture does **not** exercise that cast: the fixture is to be revised to `uuid` before the cast is relied on (matrix vector `AZV-01`, point `F-15`; the revision belongs to the spike fixture and is not made by this document)):

```sql
-- non-normative: shape of the fence on one tenant-scoped table
ALTER TABLE principals ENABLE ROW LEVEL SECURITY;
ALTER TABLE principals FORCE ROW LEVEL SECURITY;
CREATE POLICY tenant_fence ON principals AS RESTRICTIVE FOR ALL
  TO awbms_app, awbms_worker, awbms_operator, awbms_importer
  USING      (tenant_id = NULLIF(current_setting('app.current_tenant_id', true), '')::uuid)
  WITH CHECK (tenant_id = NULLIF(current_setting('app.current_tenant_id', true), '')::uuid);
```

The setting is a context carrier, not a credential; it is bound by the tenant-bound transaction wrapper, with `set_config(..., true)` so it dies with the transaction ([validation §11.3](../architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md#113-tenant-transaction-wrapper), `THR-021`). An unset or empty setting yields `NULL`, so the fence denies. A caller with arbitrary SQL as the application role can change the setting; this is the residual risk the spike records, and no table design removes it.

Every query still carries an explicit `tenant_id` predicate; RLS is the backstop, not a substitute (`AD-10`, [validation §11.2](../architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md#112-tenant-security)).

### 3.4 Audit is append-only

`REQ-021` forbids any principal, including a tenant administrator, from altering or deleting an audit record in its retention period; `REQ-023` requires audit and operational logs in separate stores. Proposed `[R]`:

- `audit_events` (`TBL-029`) lives in its own schema `audit`. `awbms_app` has `INSERT` and `SELECT` only: **no `UPDATE`, no `DELETE`, no `TRUNCATE`**. The frozen corpus shows the weaker legacy state `[C]` (above), and the delta research records the upstream correction `[C]` (`sql/408`, `sql/409`), so this design starts at the stricter position.
- A trigger rejects `UPDATE` and `DELETE` for every role except through the retention path. Retention disposal is a `DELETE` by `awbms_worker` allowed **only** by a `DELETE` policy `USING (purge_after <= now() AND NOT held)`, where `held` is the legal-hold test of [section 3.7](#37-retention-and-legal-hold). Nothing else deletes.
- Authorisation denials are audit rows (`REQ-022`), including a denied attempt to modify an audit row (`REQ-021` acceptance scenario). Volume (`X-04`, `ALG-05`): a denial of an **identified** actor, or of a credential bound to a tenant, is a row; a failed sign-in or a flood of unknown tokens is **counted and alerted** (the per-principal failure counter, the limiter and metrics), and rows are written for the account lock and unlock, successful sign-in, sign-out, the step-up result and every credential and role change. At `RC-04` capacity (5,000,000 rows per tenant per year at S1) one row per failed attempt would let an anonymous flood fill the audit store. The wording of `REQ-020` and `REQ-022` is unchanged here; the clarification is a [revision proposal](../product/AWBMS-REVISION-PROPOSALS-2026-12-08.md) for the PRD. A person appears only as an opaque `actor_ref`, never a name or address, and `detail` carries only allow-listed safe keys, so erasure removes the mapping in the identity tables instead of editing an audit row (`PPRQ-11`).
- The write is in the same transaction as the change (`REQ-020`, [Blueprint §12](../architecture/AWBMS-MASTER-BLUEPRINT.md#12-database-and-tenant-architecture) order: mutation, audit, outbox, commit).
- Tamper-evidence (a hash chain) and export outside the application failure domain are proposals in the threat model (`PRQ-20`, priority Should) and are an owner question here ([section 10](#10-open-items-and-owner-decisions), group B); no chain column is modelled.

### 3.5 Credential columns

`[R]` Credentials, token hashes and ciphertext live **only in dedicated credential tables**, never beside profile or business data, so that "the worker holds no grant on any secret column" is a fact the catalogue check can assert from column privileges (matrix `CK-06`, `CK-07`; not by table name), with the one named exception of the sealed message variables below, and so that a column added later is never reachable by the worker, which holds no table-level `SELECT` on these tables:

| Credential table | `awbms_app` | `awbms_worker` |
|---|---|---|
| `TBL-007` `password_credentials`, `TBL-008` `mfa_factors`, `TBL-009` `mfa_recovery_codes`, `TBL-010` `mfa_challenges`, `TBL-011` `sessions`, `TBL-012` `machine_credentials`, `TBL-014` `password_reset_tokens`, `TBL-015` `invitations`, `TBL-017` `auth_providers`, `TBL-070` `newsletter_tokens`, `TBL-078` `subject_verification_tokens` | the minimum verbs listed per table; **no `SELECT` of a hash column outside the authentication path** where the path can be given a function-free, column-limited grant | **`DELETE` plus a column-listed `SELECT` of non-secret columns only** (`tenant_id`, `id` and `purge_after`, which the retention policy needs); **no grant of any kind on an `S` column**. It deletes through the retention policy of [section 3.7](#37-retention-and-legal-hold), which tests `purge_after` and the hold |

**Sealed message variables (`RR-01`, [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) point 2).** `[D]` `TBL-047` is not a credential table, but its column `variables` is class `S`: it holds only authenticated ciphertext of one-time secrets (reset, invitation and newsletter tokens) sealed under `kp.token-seal`, which the mail workload unseals in memory at send and never writes back in clear. `[R]` `awbms_app`, `awbms_operator` and `awbms_importer` hold no `SELECT` of this column, so `message.read` (`RB-39`) and the support read `OA-08` cannot return it and `listEmailMessages` has no such field; `awbms_worker` holds a column-listed `SELECT` of it for the workload `WK-MAIL` only, which makes it the single `S` column a runtime role other than `awbms_app` can read (the catalogue check `CK-07` names it). The column is set to `NULL` in the statement that gives the message a terminal status, and a `CHECK` makes a non-`NULL` value impossible for a message that is not `queued`. The ciphertext in the outbox payload is removed in the transaction in which the mail consumer copies it (`TBL-032`).

Further rules: every `S` column has a `CHECK` that constrains the stored format and, for password hashes, the cost parameters to declared bounds (`PRQ-12`, `PRQ-32`; `[C]` the legacy corpus found no format `CHECK` on session hashes, `THR-053`); a secret that must be recovered (MFA seed, provider client secret) is authenticated ciphertext under a key referenced by `key_id` and never a plaintext column (`REQ-084`, `PRQ-33`; `[C]` the legacy push `auth_secret`, OIDC `nonce` and `code_verifier` were plaintext candidates and are not modelled); hash comparison is constant-time in the application. A request must assert its tenant before any credential lookup: no credential is looked up by hash alone across tenants (`REQ-014`, [section 9](#9-assumptions)).

### 3.6 Idempotency key

`[D]` Idempotency is a platform capability (`AD-23`); `REQ-038`/`REQ-039` fix its behaviour and the 24-hour expiry. `[R]` `idempotency_keys` (`TBL-038`) has the natural key `(tenant_id, scope, actor_key, idempotency_key)`, where `scope` is the operation (route or command identifier) and `actor_key` is the typed principal or machine-credential identifier. Binding the key to the actor, and not only to the tenant, prevents one principal from replaying another principal's key and reading the stored response (`THR-037`); `[C]` upstream later changed its own key to include the actor for exactly this reason (delta §9.4, `sql/256`), so the legacy design at the pin is the weaker one and is not copied. A `request_hash` over the canonical request content makes reuse with different content a detectable conflict (`REQ-039`). Replay metadata (`status`, `response_status`, a bounded response body) allows an identical response (`REQ-038`). The table is `RC-16`: rows expire after 24 hours and are purged by the worker.

### 3.7 Retention and legal hold

`[R]` Retention is **both** a policy and a column:

1. **Policy.** `retention_classes` (`TBL-039`) and `data_category_registry` (`TBL-040`) are global reference tables written only by the migrator from the compile-time module descriptors (`AD-08`, `REQ-040`). They bind each `(module, table, column set)` to a data category, a classification, a retention class, a disposal action (`delete`, `anonymise`, `rebuild`), erasure, legal-hold and export behaviour. The period is looked up from the schedule, not stored per row.
2. **Column.** A table whose purge time depends on an event after row creation, or on a per-tenant setting, carries `purge_after timestamptz NULL` (the trigger column of [section 2.3](#23-retention-classes) plus the period, set by the owner module when the trigger fires). The lifecycle job selects `WHERE purge_after <= now()` through a partial index. A change of period is a recompute job, not a silent edit. Tables whose trigger is the creation time (`audit_events`, `visit_events`) also carry `purge_after` so that every purge uses one mechanism.
3. **Legal hold is non-bypassable in the database.** Every purgeable table has a `RESTRICTIVE` `DELETE` policy for `awbms_app` and `awbms_worker`: `USING (NOT EXISTS (SELECT 1 FROM legal_holds h WHERE h.tenant_id = tenant_id AND h.released_at IS NULL AND h.covers(this row)))`, in addition to the application-level check. The hold lookup is by subject or by owning-table reference and is an indexed point lookup; the cost of the policy on bulk purges is `[A]` and is a `VG-09` question. This is the "demonstrably non-bypassable" behaviour that `VG-14` asks to see; no code that holds `awbms_worker` can delete a held row, even a defective purge job (`REQ-042`). Three consequences of having no definer function (matrix [§8.6](../security/AWBMS-AUTHORIZATION-MATRIX.md#86-the-hold-policy), points `F-10`) `[R]`:
   - **Visibility.** The hold lookup runs with the caller's rights, so every actor of the tenant must be able to read `legal_holds` (`TBL-042`), at least the columns `table_name`, `row_id`, `subject_kind`, `subject_ref` and `released_at`. A lookup the caller could not read would return no row and **permit** the delete. The accepted visible fact is that some subject or row is under hold, shown by an opaque reference (ADR-0015, group A).
   - **Hold by table and row.** A hold by keyed subject cannot be tested row by row (the policy would need the key). A subject hold is therefore **expanded** by the application at placement into holds on `(table_name, row_id)` and refreshed by the retention worker for rows created later. A subject hold that is not expanded does not block a delete **in the database**, so [ADR-0016](../adr/0016-step-7-algorithm-decisions.md) group D adds a layered guard (`ALG-15`): (1) the subject-only hold row is consulted by every application path that disposes of subject data (purge, erasure, subject requests) before it deletes; (2) the expansion makes the database policy effective row by row; (3) a refresh job (`lifecycle_runs.run_kind = hold_refresh`) closes the window for rows created later; (4) a purge refuses a table that has an active subject hold with an unfinished or stale expansion. The residual window is a non-lifecycle application path that deletes a subject's row between its creation and the next refresh (at most `PRM-21.refresh`).
   - **Natural-key tables.** A table with a composite natural key has no `row_id uuid` to name. `TBL-020`, `TBL-027`, `TBL-034`, `TBL-054`, `TBL-058`, `TBL-062`, `TBL-066` and `TBL-072` are held **through their parent row**.
4. **Erasure and restore.** An erasure writes `erasure_ledger` (`TBL-044`) in the same transaction as the erasure; after any restore or rollback the ledger and `revocation_ledger` (`TBL-045`) are re-applied before serving traffic (`REQ-044`, `PPRQ-02`, `PRQ-35`). The ledger holds a keyed hash of the subject identifier, never the identifier, and outlives the oldest backup that can contain the erased data (`RC-20`). Whether a copy must also exist **outside** the restorable database is `[O]` ([section 10](#10-open-items-and-owner-decisions), group B).
5. **Derived copies.** Search documents, analytics roll-ups and event payloads inherit the purge of their source through the registry (`REQ-041`); a derived table that has no `tenant_id` or no registry row is rejected at admission (`PRQ-16`, `VG-14`).
6. **Export archives (`RR-06`, [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) point 6).** `[D]` An archive made for a subject export (`ALG-17`) or an offboarding export (`ALG-21`) is deleted after its first successful retrieval and in any case at most 7 days after it was created; retrieval is authenticated where the subject has a session. `[R]` The archive is in the object store, so no table holds it (class `RC-30`): the object store applies an expiry rule of 7 days to the export prefix, the first retrieval triggers the deletion (a one-time retrieval policy or a removal by the worker), and the retention run (`TBL-043`) lists the prefix and removes any archive older than 7 days, recording only counts. Whether the object store can realise the first-retrieval deletion is `[A]` (`SO-14`); without it the 7-day expiry is the bound.

For the two large append-only stores, whether disposal is by row `DELETE` or by dropping time partitions is `[O]`: partition drop is cheap but cannot honour a hold on a subset of rows, so a partition that contains held rows would have to be kept or split. This is part of group B of [section 10](#10-open-items-and-owner-decisions).

### 3.8 Global tables and the allow-list

`[R]` `PRQ-14` asks every table to be either tenant-scoped under forced RLS or on an explicit reviewed allow-list of global tables. The proposed allow-list is exactly these ten, each with the reason it has no `tenant_id` (v0.2.0 added `TBL-076`, the operator grants table that matrix §3.5 names `OPT-01`; the allow-list was eight in v0.1.1; v0.3.0 adds `TBL-077`, `rate_counters`, [ADR-0016](../adr/0016-step-7-algorithm-decisions.md) group B):

| Table | Reason | Who writes | Who reads |
|---|---|---|---|
| `TBL-001` `tenants` | The tenant registry itself: the row `id` *is* the tenant. A policy lets `awbms_app` read only its own row | `awbms_operator` under a time-boxed grant row of `TBL-076`, by its own narrow grants and policies, no functions (`REQ-003`, `REQ-004`) | `awbms_app` (own row), `awbms_worker` (id and status of all tenants, no other column, [section 3.9](#39-two-cross-tenant-read-needs)) |
| `TBL-018` `permissions` | The permission catalogue is declared by compile-time module descriptors, identical for every tenant (`REQ-025`) | `awbms_migrator` | `awbms_app`, `awbms_worker` read-only |
| `TBL-026` `module_catalog` | Mirror of the compile-time registry (`AD-08`) | `awbms_migrator` | read-only |
| `TBL-031` `schema_migrations` | Migration ledger with checksum and lock (`AD-25`) | `awbms_migrator` | `awbms_migrator` only |
| `TBL-037` `runtime_ownership` | Which implementation (AWCMS or AWBMS) owns a capability or queue (`REQ-079`, `REQ-082`, `AD-27`) | `awbms_operator` | `awbms_app`, `awbms_worker` read-only |
| `TBL-039` `retention_classes`, `TBL-040` `data_category_registry` | Policy reference data ([section 3.7](#37-retention-and-legal-hold)) | `awbms_migrator` | read-only |
| `TBL-071` `recipient_send_guard` | A per-recipient cap across all tenants, proposed by `PRQ-27`; keyed on a keyed hash of the address, no tenant dimension by design | `awbms_app` through a single insert-or-update path | `awbms_app` through the same path |
| `TBL-076` `operator_access_grants` | Time-boxed, individually attributable grants that let an operator login act on a tenant or on the platform (`PRQ-21`); a grant names a tenant (or none, for platform-scope classes), so the table has no tenant dimension of its own | `awbms_operator` (issue, approve by a different login, revoke) | `awbms_operator` (own rows, and rows awaiting approval by someone else); `awbms_importer` (own rows only, for the `OA-09` grant test); no grant to `awbms_app` or `awbms_worker` |
| `TBL-077` `rate_counters` | Abuse-control counters of the sensitive, webhook and authenticated-quota classes, correct across replicas (`PRQ-07`); pre-authentication buckets exist before any tenant is known and a bucket key is a keyed hash or a bucket identifier, so the table has no tenant dimension by design. Unlogged (`ALG-02`, [ADR-0016](../adr/0016-step-7-algorithm-decisions.md) group B) | `awbms_app` through the limiter's own pool and a single insert-or-update path; `awbms_worker` deletes expired rows (`ALG-15`) | `awbms_app` through the same path |

The first seven, `TBL-076` and `TBL-077` are reference or control data holding no tenant business data; `TBL-077` holds only keyed hashes and bucket identifiers and keeps a row no longer than the limiter window plus a grace (`PPRQ-08`, `RC-29`). `TBL-071` is the exception that holds pseudonymous personal data (a keyed hash); it is modelled only because `PRQ-27` is a `Must` proposal and the PRD's per-recipient cooldown (`REQ-065`) has no correct cross-tenant version without it. Whether to keep it is group C of [section 10](#10-open-items-and-owner-decisions).

### 3.9 Two cross-tenant read needs

Two operations must find a tenant **before** a tenant context exists, which a fully fenced table cannot answer. `[R]` Both are designed without definer functions (`PRQ-14`):

1. **Tenant resolution from a host or verified origin** (`REQ-045`, `THR-022`). `[R]` Mechanism as corrected by [ADR-0015](../adr/0015-step-6-authorization-decisions.md) (it supersedes the mechanism recorded in ADR-0014 group C; the direction, no definer function and option C1, is unchanged; points `F-01`, `F-02`). `tenant_domains` (`TBL-051`) is tenant-scoped, but its tenant fence and the active-tenant test are declared for `INSERT`, `UPDATE` and `DELETE` only, because a restrictive policy that covers `SELECT` is combined with `AND` and would deny the lookup that runs before any tenant context exists. `SELECT` has two **permissive** policies: a tenant read inside the tenant context (permission-keyed, step 6), and the host lookup `USING (status = 'verified')` with no tenant predicate. Column privileges belong to a role, not to a policy, and `awbms_app` must read more columns of its own tenant's domains than the lookup needs; a second policy would therefore expose those columns for every tenant's verified domains. `TBL-051` is hence reduced to the **lookup columns** `(hostname, tenant_id, status, verified_at)` (plus the standard columns), and the non-lookup columns (`verification_method`, `verification_challenge`, `last_checked_at`, `is_primary`) live in the fenced child table `tenant_domain_details` (`TBL-075`), which has no lookup policy. The lookup therefore returns only the tenant of an active verified hostname and nothing else about any tenant. A hostname is **verified** for at most one tenant: the key is a partial unique index `UNIQUE (hostname) WHERE status = 'verified'`, not a unique constraint over every status, so that a tenant cannot register a hostname it does not control and block the rightful owner; the first tenant to prove control wins and pending claims expire (`PRQ-15`, `THR-023`, `X-18`, `ALG-19`). An unknown or unverified host returns no row and no existence signal (`REQ-045`). The alternative, a global projection table, is an option in group C.
2. **Worker discovery of tenants with pending work** (`THR-026`, `PRQ-17`). Work is claimed **per tenant**: the worker reads `(id, status)` of active tenants from `tenants`, then for each opens a tenant-bound transaction and claims from that tenant's `jobs` and `outbox_events` with `FOR UPDATE SKIP LOCKED` ([validation §16](../architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md#16-job-architecture)). No role bypasses RLS. The cost is one claim query per tenant per cycle, which is acceptable at the capacity of [PRD §8](../product/AWBMS-PRD.md#8-capacity-assumptions) (at most 25 tenants at S1 and 100 at S2 `[A]`) and is a `VG-09` question; a fairness rule across tenants also answers `PRQ-18`. The alternative is a global work index table, an option in group C.

A third path that has no tenant context, the **provider callback** (`TBL-050`), is **not** a cross-tenant read ([ADR-0016](../adr/0016-step-7-algorithm-decisions.md) group C-1, `ALG-20`, `F-13`): each tenant has a stateless callback path segment protected by a MAC; the application verifies the MAC before it opens the tenant-bound transaction, then verifies the provider signature and timestamp. It adds no table and no third read path.

### 3.10 Order of effects in a request transaction

Unchanged from [Blueprint §12](../architecture/AWBMS-MASTER-BLUEPRINT.md#12-database-and-tenant-architecture): `BEGIN`, tenant context, authenticate, authorise, mutate with an explicit tenant predicate, audit row, outbox row, `COMMIT`. No provider call inside the transaction (`AD-15`): anything that reaches a provider is an `outbox_events` or `jobs` row written in that transaction and sent by the worker afterwards.

`X-01` (`ALG-01`): for an **authenticated** request the step "authenticate" is a separate, short *identify* transaction (a read, plus at most one throttled `last_seen_at` write) and the post-authentication admission is charged outside any business transaction; the **business** transaction then runs the order above and re-checks the actor at its start. A counter write inside the business transaction would roll back with a refused request and hold a hot counter row until commit. Blueprint §12 and validation §11.3 show one `BEGIN` ending at `COMMIT`; this document does not edit them, and the reword is a [revision proposal](../product/AWBMS-REVISION-PROPOSALS-2026-12-08.md).

## 4. Entity-relationship diagrams

Six diagrams, one per slice group. Every arrow between tenant-scoped tables is a composite `(tenant_id, …)` reference ([section 2.1](#21-identifiers-and-standard-columns)); the diagrams do not repeat `tenant_id`. `||--o{` reads "one to many". Entities from another diagram appear only where a relationship needs them. The diagrams are `[R]` and show keys and relationships, not columns; columns are in [section 5](#5-data-dictionary).

### 4.1 Kernel: tenant and identity

```mermaid
erDiagram
    tenants ||--o{ tenant_settings : "has"
    tenants ||--o{ tenant_status_transitions : "history"
    tenants ||--o{ principals : "scopes"
    principals ||--o{ principal_logins : "signs in as"
    principals ||--o| profiles : "described by"
    principals ||--o| password_credentials : "secret"
    principals ||--o{ mfa_factors : "enrols"
    mfa_factors ||--o{ mfa_recovery_codes : "backs up"
    principals ||--o{ mfa_challenges : "challenged"
    principals ||--o{ sessions : "holds"
    principals ||--o{ machine_credentials : "created by"
    machine_credentials ||--o{ machine_credential_scopes : "limited to"
    principals ||--o{ password_reset_tokens : "recovers with"
    principals ||--o{ invitations : "invited by"
    principals ||--o{ external_identities : "linked to"
    auth_providers ||--o{ external_identities : "issues"
    permissions ||--o{ machine_credential_scopes : "named by"
```

### 4.2 Kernel: access, modules and audit

```mermaid
erDiagram
    permissions ||--o{ role_permissions : "granted by"
    roles ||--o{ role_permissions : "carries"
    roles ||--o{ role_assignments : "assigned as"
    principals ||--o{ role_assignments : "receives"
    principals ||--o{ access_grant_requests : "requests"
    roles ||--o{ access_grant_requests : "for"
    principals ||--o{ business_scope_assignments : "scoped by"
    sod_rules }o--o{ permissions : "conflict pair"
    abac_policies }o--o{ permissions : "applies to"
    module_catalog ||--o{ tenant_modules : "enabled as"
    module_catalog ||--o{ module_settings : "configured by"
    module_catalog ||--o{ permissions : "declares"
    tenants ||--o{ tenant_modules : "enables"
    tenants ||--o{ audit_events : "records"
    tenants ||--o{ authz_decisions : "decisions"
    principals ||--o{ audit_events : "actor ref (opaque, no foreign key)"
    permissions ||--o{ operator_access_grants : "action class"
    tenants |o--o{ operator_access_grants : "for tenant (NULL = platform scope)"
```

### 4.3 Runtime: outbox, jobs and idempotency

```mermaid
erDiagram
    tenants ||--o{ outbox_events : "emits"
    outbox_events ||--o{ event_deliveries : "delivered to consumer"
    outbox_events ||--o{ event_consumer_effects : "deduplicated by"
    tenants ||--o{ jobs : "queues"
    jobs ||--o{ job_runs : "attempts"
    outbox_events }o--o| jobs : "may enqueue"
    runtime_ownership ||--o{ jobs : "owner of queue"
    tenants ||--o{ idempotency_keys : "scopes"
    rate_counters {
        text bucket_kind PK
        bytea bucket_key PK
        timestamptz window_start PK
    }
```

`rate_counters` (`TBL-077`, v0.3.0) is global and has no relationship: its bucket key is a keyed hash or an identifier, not a foreign key.

### 4.4 Runtime: data lifecycle and email

```mermaid
erDiagram
    retention_classes ||--o{ data_category_registry : "governs"
    tenants ||--o{ subject_requests : "receives"
    tenants ||--o{ legal_holds : "places"
    subject_requests ||--o{ lifecycle_runs : "executed by"
    legal_holds }o--o{ lifecycle_runs : "blocks purge"
    subject_requests ||--o{ erasure_ledger : "records erasure"
    subject_requests ||--o{ subject_verification_tokens : "proves control"
    tenants ||--o{ revocation_ledger : "records revocation"
    email_templates ||--o{ email_messages : "renders"
    email_messages ||--o{ email_delivery_attempts : "attempts"
    email_messages ||--o{ email_provider_events : "callbacks"
    tenants ||--o{ email_suppressions : "suppresses"
    outbox_events ||--o{ email_messages : "requested by"
```

### 4.5 Content: domains, media, blog, SEO and search

```mermaid
erDiagram
    tenants ||--o{ tenant_domains : "resolves from"
    tenant_domains ||--o| tenant_domain_details : "proof of control"
    media_objects ||--o{ media_upload_intents : "uploaded via"
    tenants ||--|| media_tenant_state : "quota"
    principals ||--o{ media_objects : "uploads"
    blog_posts ||--o{ blog_revisions : "revised as"
    blog_posts ||--o{ blog_post_terms : "tagged"
    blog_terms ||--o{ blog_post_terms : "classifies"
    blog_terms ||--o{ blog_terms : "parent of"
    blog_menus ||--o{ blog_menu_items : "contains"
    blog_menu_items ||--o{ blog_menu_items : "parent of"
    media_objects ||--o{ blog_posts : "featured in"
    principals ||--o{ blog_posts : "authors"
    blog_posts ||--o{ search_documents : "indexed as"
    search_documents }o--|| search_settings : "tenant settings"
    search_index_runs ||--o{ search_documents : "built"
    tenants ||--o{ seo_redirects : "redirects"
    tenants ||--o{ seo_not_found_observations : "observes"
    tenants ||--|| seo_settings : "discovery"
```

### 4.6 Content: newsletter, site profile and analytics

```mermaid
erDiagram
    tenants ||--o{ newsletter_subscribers : "audience"
    newsletter_subscribers ||--o{ newsletter_tokens : "confirm or unsubscribe"
    newsletter_subscribers }o--o| email_suppressions : "may be suppressed by"
    tenants ||--|| site_profiles : "composed profile"
    media_objects ||--o{ site_profiles : "logo"
    tenants ||--o{ visit_events : "measures"
    tenants ||--o{ visitor_daily_rollups : "aggregates"
    recipient_send_guard }o--o{ newsletter_subscribers : "keyed hash only, no foreign key"
```

Relationships drawn as "no foreign key" are deliberate: a reference from `audit_events` to a person, or from the global guard to a subscriber, would either block erasure or cross the tenant fence (`PPRQ-11`, `PRQ-27`).

## 5. Data dictionary

How to read a table block. **Scope** is `T` (tenant-scoped, `ENABLE` + `FORCE` RLS, restrictive tenant fence, [section 3.3](#33-tenant-fence)) or `G` (global, on the allow-list of [section 3.8](#38-global-tables-and-the-allow-list)). **Std** is the standard column set of [section 2.1](#21-identifiers-and-standard-columns). The `Key / reference` column names primary, unique and composite foreign keys; a reference written `→ roles` always means `(tenant_id, role_id) → roles (tenant_id, id)`. `Cl` is the classification of [section 2.2](#22-data-classification-codes). Traceability to `CAP-`, `REQ-`, `PDI-`, `THR-` and the proposed requirements is in [section 7](#7-traceability), not repeated per table.

Grants are listed only where they differ from the default of [section 3.2](#32-database-roles-and-grants); the per-command policies are step 6.

### 5.1 Kernel — tenant (`CAP-01`, module `tenant_admin`)

| TBL | Table | Scope | Owner | RC | Note |
|---|---|---|---|---|---|
| `TBL-001` | `tenants` | `G` | `tenant_admin` | `RC-28` | The tenant registry; `id` is the tenant |
| `TBL-002` | `tenant_settings` | `T` | `tenant_admin` | `RC-28` | Key/value settings with a per-key classification |
| `TBL-003` | `tenant_status_transitions` | `T` | `tenant_admin` | `RC-28` | Append-only lifecycle ledger |
| `TBL-076` | `operator_access_grants` | `G` | `tenant_admin` | `RC-00` | Time-boxed operator access grants (added in v0.2.0; `OPT-01` in the matrix) |

#### `TBL-001` tenants

No `tenant_id` column: `id` is the tenant identifier everywhere else. A policy lets `awbms_app` read only the row whose `id` equals the transaction's tenant; `awbms_worker` may read `(id, status)` of all rows ([section 3.9](#39-two-cross-tenant-read-needs)); writes only by `awbms_operator` under a grant row of `TBL-076`, with no functions ([section 3.8](#38-global-tables-and-the-allow-list)).

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `id` | `uuid` | `NOT NULL` | PK | I |
| `tenant_key` | `text` | `NOT NULL`, `CHECK` lowercase slug | `UNIQUE` | I |
| `display_name` | `text` | `NOT NULL` | | I |
| `status` | `text` | `NOT NULL`, `CHECK` in (`provisioning`, `active`, `suspended`, `offboarding`, `deleted`) | | I |
| `kind` | `text` | `NOT NULL DEFAULT 'customer'`, `CHECK` in (`customer`, `platform`); `platform` marks the reserved platform tenant that holds platform-scope audit rows and never receives customer data (matrix §3.5, ADR-0015 group B). At most one `platform` row is expected; a partial unique index is a step 7 detail `[O]`. The platform tenant is fenced from tenant features (`RR-19`): it has no `tenant_domains`, no `machine_credentials` and no module of `CAP-09` to `CAP-16`, and an anonymous route resolves no host to it; constraint triggers on `TBL-051`, `TBL-012` and `TBL-027` refuse such a row for a `platform` tenant, and the catalogue check `CK-13` asserts it | | I |
| `status_changed_at` | `timestamptz` | `NOT NULL` | | I |
| `deployment_ref` | `text` | `NULL` (set only for a dedicated-deployment exception, `OD-05`) | | I |
| `offboarding_started_at` | `timestamptz` | `NULL` | | I |
| `purge_after` | `timestamptz` | `NULL`, set at offboarding (`RC-28`) | partial index | I |
| `created_at`, `updated_at` | `timestamptz` | `NOT NULL DEFAULT now()` | | I |

A duplicate `tenant_key` is refused with no partial tenant (`REQ-003` boundary): provisioning is one transaction that also creates the initial administrator and the enabled module set. Suspension denies every principal of the tenant within the revocation bound of `PD-07` (`REQ-004`): the status is read per request, never only from a cache (`REQ-030`).

#### `TBL-002` tenant_settings

Std (S0). Owner `tenant_admin`.

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `key` | `text` | `NOT NULL` | `UNIQUE (tenant_id, key)` | I |
| `value` | `jsonb` | `NOT NULL` | | by `value_class` |
| `value_class` | `text` | `NOT NULL`, `CHECK` in (`I`, `C`, `R`) | | I |
| `updated_by_principal_id` | `uuid` | `NULL` | → principals | I |

A setting that can hold a contact field declares `value_class = 'R'` and is then redacted from logs (`PPRQ-01`).

#### `TBL-003` tenant_status_transitions

Std (S0-ro). Owner `tenant_admin`. Append-only. Status changes are operator-only ([section 3.8](#38-global-tables-and-the-allow-list)), so the writer is `awbms_operator`, which inserts the row in the same transaction as the status change of `TBL-001`; `awbms_app` has `SELECT` only (point `F-07`).

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `from_status`, `to_status` | `text` | `NOT NULL`, same `CHECK` as `tenants.status` | | I |
| `reason_code` | `text` | `NOT NULL`, coded (`PPRQ-21`) | | I |
| `actor_ref` | `uuid` | `NULL`, opaque, no foreign key | | I |
| `correlation_id` | `uuid` | `NOT NULL` | | I |

#### `TBL-076` operator_access_grants

Scope `G`; added in v0.2.0. The matrix calls it `OPT-01` ([matrix §3.5](../security/AWBMS-AUTHORIZATION-MATRIX.md#35-platform-operators), [section 8.7](../security/AWBMS-AUTHORIZATION-MATRIX.md#87-operator-policies)); ADR-0015 group B decided the model. Standard columns are `id` and `created_at` only: the table has no `tenant_id` as a fence column, because `tenant_id` below is the tenant the grant targets (the table is on the allow-list of [section 3.8](#38-global-tables-and-the-allow-list)). There is **no** operator identity table: the operator identity is an individual PostgreSQL login that is a member of the group role `awbms_operator`, and this table names that login. Row security is enabled and forced; `awbms_app` and `awbms_worker` hold no grant. Policies are step 6 and step 7 work.

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `id` | `uuid` | `NOT NULL` | PK | I |
| `db_login` | `text` | `NOT NULL`; the individual PostgreSQL login that may use the grant (a member of `awbms_operator` or, for `OA-09`, of `awbms_importer`), compared by policy with `session_user` (a session cannot change it without superuser rights `[A]`) | | I |
| `operator_ref` | `uuid` | `NOT NULL`; opaque reference to the person, held outside the database; no name or address (`PPRQ-11`) | | I |
| `action_class` | `text` | `NOT NULL`; a platform-scope permission key | FK → `permissions (permission_key)` (`TBL-018`) | I |
| `tenant_id` | `uuid` | `NULL` only for the platform-scope classes (checked by a constraint trigger on `permissions.platform_scope`) | FK → `tenants (id)` (`TBL-001`, single-column: `TBL-001` is global) | I |
| `justification_code` | `text` | `NOT NULL`, coded; no free text (`PPRQ-21`) | | I |
| `valid_from`, `valid_until` | `timestamptz` | `NOT NULL`, `CHECK (valid_until > valid_from)`; the maximum window is configuration enforced at issuance, as for sessions (`TBL-011`) | | I |
| `approved_by_login` | `text` | `NULL`; `CHECK (approved_by_login <> db_login)`; required by the operator policy when the action class has `permissions.high_impact` (`PRQ-21`) | | I |
| `approved_at` | `timestamptz` | `NULL`, set with `approved_by_login` | | I |
| `revoked_at` | `timestamptz` | `NULL` | | I |
| `created_at` | `timestamptz` | `NOT NULL DEFAULT now()` | | I |

Index on `(db_login, valid_until)`. Writer and reader: `awbms_operator` (own rows, and rows awaiting approval by a different login) and, for class `OA-09` only, the per-wave login of `awbms_importer` (`SELECT` and `INSERT` of rows whose `db_login` is its own `session_user`; it cannot approve, because the approving `UPDATE` policy is `TO awbms_operator`, [ADR-0016](../adr/0016-step-7-algorithm-decisions.md) group C-2); the approving `UPDATE` policy requires `session_user` to differ from `db_login` (`SOD-06`). A grant authorises one action class for one tenant (or the platform) inside its window; without a matching grant the operator has no access to any tenant table, because `FORCE ROW LEVEL SECURITY` denies by default. The retention of grant rows is an open question ([section 10.6](#106-questions-carried-to-step-7-and-deferred-corrections)).

### 5.2 Kernel — identity and credentials (`CAP-02`, `CAP-03`)

The identity model is the first owner decision of [section 10](#10-open-items-and-owner-decisions) (group A). This section is written for the recommended option: a principal belongs to exactly one tenant, so a person who works in two tenants has two principals, and no table in the identity family is global.

| TBL | Table | Scope | Owner | RC | Note |
|---|---|---|---|---|---|
| `TBL-004` | `principals` | `T` | `identity_access` | `RC-11` | Opaque core of a human account; status and lockout state |
| `TBL-005` | `principal_logins` | `T` | `identity_access` | `RC-11` | Login identifier and email, separated so erasure removes the person |
| `TBL-006` | `profiles` | `T` | `profile_identity` | `RC-11` | Display name, locale, profile attributes |
| `TBL-007` | `password_credentials` | `T` | `identity_access` | `RC-12` | Password hash; credential table |
| `TBL-008` | `mfa_factors` | `T` | `identity_access` | `RC-12` | Time-based second factor, ciphertext seed; credential table |
| `TBL-009` | `mfa_recovery_codes` | `T` | `identity_access` | `RC-12` | Recovery-code hashes; credential table |
| `TBL-010` | `mfa_challenges` | `T` | `identity_access` | `RC-13` | Pending second-factor and step-up challenges |
| `TBL-011` | `sessions` | `T` | `identity_access` | `RC-13` | Opaque server-side sessions; credential table |
| `TBL-012` | `machine_credentials` | `T` | `identity_access` | `RC-15` | Tenant-bound machine credentials; credential table |
| `TBL-013` | `machine_credential_scopes` | `T` | `identity_access` | `RC-15` | Declared scopes of a machine credential |
| `TBL-014` | `password_reset_tokens` | `T` | `identity_access` | `RC-13` | Single-use reset tokens; credential table |
| `TBL-015` | `invitations` | `T` | `identity_access` | `RC-13` | Invitations to join a tenant; credential table |
| `TBL-016` | `external_identities` | `T` | `identity_access` | `RC-14` | Federated links; provisional (`OQ-01`) |
| `TBL-017` | `auth_providers` | `T` | `identity_access` | `RC-00` | Federation provider configuration; provisional (`OQ-01`) |

#### `TBL-004` principals

Std (S0).

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `status` | `text` | `NOT NULL DEFAULT 'invited'`, `CHECK` in (`invited`, `active`, `locked`, `removed`); `locked` is an **administrative** lock only (set and cleared by an administrative act, `OA-07` for an administrator); the timed lock after failed sign-ins is `locked_until` (`X-05`, `ALG-06`) | | I |
| `failed_login_count` | `integer` | `NOT NULL DEFAULT 0`, `CHECK (>= 0)` | | R |
| `locked_until` | `timestamptz` | `NULL`; the **timed** lock (`PD-08`); a principal with `status = 'active'` and `locked_until > now()` is locked | | R |
| `last_login_at` | `timestamptz` | `NULL` | | R |
| `removed_at` | `timestamptz` | `NULL`, trigger of `RC-11` | | R |
| `purge_after` | `timestamptz` | `NULL` | partial index | I |

The lockout counter is per principal and independent of the client address (`REQ-009`, `THR-008`); the table holds no network address and no user agent. `[C]` the legacy `awcms_sessions` holds none either and `awcms_identities` holds the same lockout fields (privacy §3). Removing a principal sets `status = 'removed'` and `removed_at`, revokes its sessions and credentials in the same transaction (`REQ-006`), and later erasure deletes `principal_logins` and `profiles` while the row remains as an opaque identifier that audit rows may still name (`PPRQ-11`).

#### `TBL-005` principal_logins

Std (S0). Splitting the login identifier from the principal is what lets erasure sever "who" from audit's "which opaque id".

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `principal_id` | `uuid` | `NOT NULL` | → principals | I |
| `login_identifier` | `text` | `NOT NULL` | | R |
| `login_normalized` | `text` | `NOT NULL`, `CHECK (login_normalized = lower(btrim(login_normalized)))` | `UNIQUE (tenant_id, login_normalized)` | R |
| `email` | `text` | `NULL`, as typed | | R |
| `email_normalized` | `text` | `NULL`, same check | `UNIQUE (tenant_id, email_normalized)` where not null | R |
| `email_verified_at` | `timestamptz` | `NULL` | | R |
| `is_primary` | `boolean` | `NOT NULL DEFAULT true` | | I |

#### `TBL-006` profiles

S0-key: primary key `(tenant_id, principal_id)`. Owner `profile_identity`. `[C]` the legacy profile family also holds profile identifiers, entity links and preferences, whose columns are not frozen and whose content is unknown (`OQP-10`); only the columns below are proposed. `profile_identifiers` and entity links are **not modelled** until `OQP-10` is answered ([section 6](#6-legacy-coverage)).

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `principal_id` | `uuid` | `NOT NULL` | PK part; → principals | I |
| `display_name` | `text` | `NOT NULL`, `CHECK (char_length(display_name) <= 120)` | | R |
| `locale` | `text` | `NULL` | | I |
| `time_zone` | `text` | `NULL` | | I |
| `attributes` | `jsonb` | `NOT NULL DEFAULT '{}'`; keys limited to the module's declared allow-list | | R |
| `preferences` | `jsonb` | `NOT NULL DEFAULT '{}'` | | R |
| `updated_at` | `timestamptz` | `NOT NULL DEFAULT now()` | | R |

`display_name` is limited to 120 characters by the `REQ-015` acceptance scenario. A person reads and updates only their own profile without a granted permission (`REQ-015`); that is a step 6 policy.

#### `TBL-007` password_credentials

S0-key: primary key `(tenant_id, principal_id)`. Credential table: **no grant to `awbms_worker`**; `awbms_app` has `INSERT`, `UPDATE` of the listed columns, and `SELECT` of the hash only on the authentication path.

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `principal_id` | `uuid` | `NOT NULL` | PK part; → principals | I |
| `password_hash` | `text` (self-describing PHC string) | `NOT NULL`, `CHECK` begins `$argon2id$v=19$m=`; parameter bounds also enforced in the application before verification (`PRQ-12`) | | S |
| `hash_origin` | `text` | `NOT NULL`, `CHECK` in (`awbms`, `awcms-migrated`) | | I |
| `needs_rehash` | `boolean` | `NOT NULL DEFAULT false`; set when stored parameters differ from current | | I |
| `password_changed_at` | `timestamptz` | `NOT NULL` | | R |
| `must_change` | `boolean` | `NOT NULL DEFAULT false` | | I |

`[C]` the legacy password format is Argon2id with `m` = 65536 KiB, `t` = 2, `p` = 1 and has no rehash-on-login code (privacy §3); `AD-12` and `REQ-010` require AWBMS to verify it and rewrite it on the next successful sign-in, which `hash_origin`/`needs_rehash` track. A plaintext or unrecognised format is refused by the `CHECK` (`REQ-010` negative scenario). There is no column that could hold a plaintext password.

#### `TBL-008` mfa_factors

Std (S0). Credential table: no grant to `awbms_worker`.

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `principal_id` | `uuid` | `NOT NULL` | → principals | I |
| `kind` | `text` | `NOT NULL`, `CHECK` in (`totp`) | | I |
| `secret_ciphertext` | `bytea` | `NOT NULL`, authenticated encryption | | S |
| `key_id` | `text` | `NOT NULL`, names the key in AWBMS key management (`PRQ-33`) | | I |
| `status` | `text` | `NOT NULL`, `CHECK` in (`pending`, `active`, `revoked`) | | I |
| `enrolment_session_id` | `uuid` | `NULL`, the session that started enrolment | → sessions | I |
| `last_used_step` | `bigint` | `NULL`, the last accepted time step; each code is accepted once (`PRQ-10`) | | I |
| `failed_attempts` | `integer` | `NOT NULL DEFAULT 0` | | I |
| `locked_until` | `timestamptz` | `NULL` | | I |
| `enrolled_at` | `timestamptz` | `NULL` | | I |

`[C]` the legacy MFA seed is AES-256-GCM ciphertext with the key from an environment variable (privacy §3); migrated seeds are re-encrypted under AWBMS key management and the legacy format is not accepted at runtime (`REQ-084`). `enrolment_session_id` binds a pending factor to the session that began enrolment, following the issue class that `[C]` upstream later fixed (delta §9.4, `sql/260`, `sql/262`; name-level only, the SQL was not read).

#### `TBL-009` mfa_recovery_codes

Std (S0). Credential table.

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `principal_id` | `uuid` | `NOT NULL` | → principals | I |
| `code_hash` | `bytea` | `NOT NULL`, keyed hash | `UNIQUE (tenant_id, principal_id, code_hash)` | S |
| `used_at` | `timestamptz` | `NULL`; a code is accepted once (`PRQ-10`) | | I |

#### `TBL-010` mfa_challenges

Std (S0). Credential table.

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `principal_id` | `uuid` | `NOT NULL` | → principals | I |
| `purpose` | `text` | `NOT NULL`, `CHECK` in (`sign_in`, `step_up`) | | I |
| `challenge_hash` | `bytea` | `NOT NULL` | `UNIQUE (tenant_id, challenge_hash)` | S |
| `expires_at` | `timestamptz` | `NOT NULL` | | I |
| `consumed_at` | `timestamptz` | `NULL` | | I |
| `attempts` | `integer` | `NOT NULL DEFAULT 0` | | I |

#### `TBL-011` sessions

Std (S0). Credential table. Lookup is always by `(tenant_id, token_hash)` under the tenant fence ([section 9](#9-assumptions)), so a token presented to the wrong tenant finds nothing.

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `principal_id` | `uuid` | `NOT NULL` | → principals | I |
| `issuing_credential_id` | `uuid` | `NOT NULL`; the broker credential `MC-B` that issued the session at sign-in or second factor. A request on this session is accepted only if it also authenticates as this credential from inside its `allowed_cidrs` (`RR-03`, [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) point 4, `ALG-07`, `ALG-08`). Never updated: a session is not re-bound | composite → machine_credentials | I |
| `token_hash` | `bytea` | `NOT NULL`; only verification material is stored, the raw token is returned once (`REQ-005`) | `UNIQUE (tenant_id, token_hash)` | S |
| `hash_alg` | `text` | `NOT NULL`, `CHECK` in the permitted algorithms | | I |
| `issued_at` | `timestamptz` | `NOT NULL DEFAULT now()` | | I |
| `last_seen_at` | `timestamptz` | `NOT NULL` | | R |
| `idle_expires_at` | `timestamptz` | `NOT NULL` | | I |
| `absolute_expires_at` | `timestamptz` | `NOT NULL`, `CHECK (absolute_expires_at > issued_at)` | | I |
| `assurance_level` | `smallint` | `NOT NULL DEFAULT 0`, `CHECK (0..2)`: `0` restricted (a forced password change only), `1` password, `2` password and a second factor (`ALG-07`); the contract value `SessionIntrospection.assuranceLevel` is `aal0`, `aal1`, `aal2` for 0, 1, 2 (`F8-08`) | | I |
| `authenticated_at` | `timestamptz` | `NOT NULL` | | I |
| `step_up_at` | `timestamptz` | `NULL`; the last step-up, read for privileged operations (`REQ-008`) | | I |
| `revoked_at` | `timestamptz` | `NULL` | | I |
| `revoke_reason_code` | `text` | `NULL`, `CHECK` in (`logout`, `admin`, `password_reset`, `membership_removed`, `tenant_suspended`, `expired`) | | I |
| `purge_after` | `timestamptz` | `NULL`, expiry plus the `RC-13` period | partial index | I |

The numeric lifetimes (idle, absolute, step-up window) are owner decisions `PD-06` and are configuration, **not constants in the schema**: only the ordering is a `CHECK`. A session belongs to the broker credential that issued it: when that credential is revoked or expires, the sessions it issued stop being accepted, because no request can present the same credential (`RR-03`). The table holds no network address and no user agent; a device label for session inspection (`REQ-051`, Could) would need a new classified column and is not proposed. `last_seen_at` is updated at most once per interval to bound write amplification `[A]`.

**Column-level `UPDATE` grants of `awbms_app` on this table** (`X-07`, `ALG-07`): `last_seen_at` and `idle_expires_at` (the throttled touch); `token_hash`, `hash_alg`, `assurance_level` and `step_up_at` (in-place rotation at step-up and at every privilege change: the old token dies in the same compare-and-swap statement, the session identifier in audit stays stable and no new `revoke_reason_code` value is needed); `revoked_at` and `revoke_reason_code` (revocation). No other column is updatable; in particular `issuing_credential_id` is written at insert only.

**Credential epoch** (`X-06`, `ALG-07`): a session is valid only if `authenticated_at` is not earlier than the principal's `password_credentials.password_changed_at`, as defence in depth behind explicit revocation; this uses existing columns and adds none. If the join on the hot path misses `VG-09`, an explicit epoch counter on `principals` and `sessions` is the fallback `[O]`.

**Assurance level and the contract (`F8-08`).** The legacy introspection knows only `aal1` and `aal2`; the contract adds `aal0` as an additive enum value (`SessionIntrospection.assuranceLevel`, assumption `A8-09`). Level `0` is observable: `ALG-06` creates the session of a principal that must change its password at level 0, and the column already allows it, so no column or `CHECK` changes. Whether a level-0 session may call the introspection route is a contract matter (`introspectAuthSession` is the own-resource rule `self`).

#### `TBL-012` machine_credentials

Std (S0). Credential table.

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `name` | `text` | `NOT NULL` | `UNIQUE (tenant_id, name)` | I |
| `client_label` | `text` | `NOT NULL`, a coded consumer or environment label so that misuse is attributable (`THR-018`) | | I |
| `purpose_code` | `text` | `NOT NULL` | | I |
| `prefix` | `text` | `NOT NULL`, non-secret recognisable prefix for secret scanning (`PRQ-13`) | | I |
| `secret_hash` | `bytea` | `NOT NULL` | `UNIQUE (tenant_id, secret_hash)` | S |
| `hash_format` | `text` | `NOT NULL`, `CHECK` in (`awbms-v1`, `awcms-legacy`) | | I |
| `allowed_cidrs` | `cidr[]` | `NULL`; optional network restriction for high-risk write credentials; **required** for the broker class `MC-B` (below) | | I |
| `allowed_write_actions` | `text[]` | `NOT NULL DEFAULT '{}'`, `CHECK (allowed_write_actions <@ ARRAY['create','update'])`; `delete` is never grantable to a machine. Non-empty exactly when the credential holds a write scope, which the constraint trigger on `TBL-013` also checks (`F8-04`; contract `MachineCredential.allowedWriteActions`, `IssueMachineCredentialRequest.allowedWriteActions`) | | I |
| `expires_at` | `timestamptz` | `NOT NULL`; no non-expiring credential (`REQ-012`) | | I |
| `created_by_principal_id` | `uuid` | `NOT NULL` | → principals | I |
| `last_used_at` | `timestamptz` | `NULL` (`PRQ-13`) | | I |
| `revoked_at` | `timestamptz` | `NULL`; denial within the bound of `PD-07` | | I |
| `revoked_by_principal_id` | `uuid` | `NULL` | → principals | I |
| `revoke_reason_code` | `text` | `NULL`, coded | | I |
| `approved_by_principal_id` | `uuid` | `NULL`; the second person who approved issuing a credential that holds a write scope (`SOD-02`). `CHECK (approved_by_principal_id <> created_by_principal_id)`; `NULL` for a read-only credential. That a write-scope credential has an approver is checked by a constraint trigger on `TBL-013`, because the scope is a child row `[R]` | → principals | I |
| `approved_at` | `timestamptz` | `NULL`, set with `approved_by_principal_id` | | I |
| `purge_after` | `timestamptz` | `NULL` (`RC-15`) | partial index | I |

The maximum lifetime (`PD-09`) is enforced at issuance, not by a schema constant. A legacy credential is stored with `hash_format = 'awcms-legacy'` and an `expires_at` equal to the per-wave sunset date (`REQ-013`, `THR-015`), so "rejected after the sunset" needs no special code path; `[C]` the legacy token is `awcmsm_`, then 32 hexadecimal characters that are the tenant's UUID, then 43 characters of secret (32 random bytes), stored as `mc-sha256:` (privacy §3, threat model `THR-016`; the frozen source `machine-credential-token.ts`, `F8-02`). A legacy token therefore names its tenant itself, exactly as the tokens of [`ALG-09`](../specs/AWBMS-ALGORITHM-SPECIFICATION.md#alg-09-machine-credentials) do, and `hash_format` needs no separate locator column. The tenant binding is the `tenant_id` column: a request that asserts another tenant never reaches this row (`REQ-014`); the denial is audited under the **asserted** tenant, because a lookup across tenants is forbidden and the credential's own tenant cannot be named (`X-09`, `ALG-09`). No network address is stored, so "use from a new network" (`PRQ-13`) has no stored set of known sources to compare with; the open item `X-10` / `SO-12` of the step 7 specification is **answered** (decided: option 1, [ADR-0017](../adr/0017-revisions-after-steps-5-to-7.md); no networks stored): machine-credential alerts use the request rate only, and use from outside `allowed_cidrs` is refused where that restriction is set.

**Shape of the committed `access/machine-credentials` path (`F8-04`; schemas `MachineCredential` and `IssueMachineCredentialRequest`).** The ERD binds a credential to no end user and none is added: the contract returns `created_by_principal_id` in `tenantUserId` (as it does in `createdByTenantUserId`), and ignores `tenantUserId` on issue; the property is kept only for shape compatibility. `allowedPermissionKeys` is the set of `TBL-013.permission_key`; `allowedIpCidrs` is `allowed_cidrs` rendered as text; `credentialClass` is derived from the scope set (`broker` when the only scope is `session.broker`, `write` when any scope needs `credential.issue-write`, otherwise `read`); `status` is derived from `revoked_at` and `expires_at`; `clientLabel`, `purposeCode`, `prefix`, `approvedAt`, `expiresAt`, `lastUsedAt` and `revokedAt` are the columns of the same names. `token` and `tokenStatus` exist only in the issue response (`ALG-12`). **Shape of a write scope:** a scope is a catalogue key (`TBL-013`) of the write class, and `allowed_write_actions` narrows which of `create` and `update` the credential may perform with it; a machine credential can never delete.

**Rotation of `MC-B` and its sessions (`RR-03`).** `[D]` A session is valid only with the credential that issued it ([`TBL-011`](#tbl-011-sessions)), so the rotation of `ALG-09` (issue a successor, then revoke the predecessor after an overlap window) ends the live sessions of the predecessor at its revocation no re-bind is offered: the sessions end with the credential that issued it ([ADR-0022](../adr/0022-school-domain-admission-path-and-adr-0021-open-items.md) point 4; [section 10.6](#106-questions-carried-to-step-7-and-deferred-corrections) item 13).

**Broker class `MC-B`** (`X-08`, [ADR-0016](../adr/0016-step-7-algorithm-decisions.md) group A, `ALG-08`): a machine credential whose only scope is `session.broker`, a key of the permission catalogue ([matrix §5.1](../security/AWBMS-AUTHORIZATION-MATRIX.md#51-permission-catalogue-proposed)). The consumer's server holds the end user's AWBMS session token and the browser holds only the consumer's own cookie, so AWBMS sets no browser cookie. Only a request that authenticates as `MC-B` inside its `allowed_cidrs` may assert the end user's address, which AWBMS then uses as an additional source bucket besides a bucket keyed by the broker credential itself. No column marks the class: it is derived from the scope set, and a constraint trigger on `TBL-013` rejects a credential that holds `session.broker` together with any other scope, or without `allowed_cidrs`.

#### `TBL-013` machine_credential_scopes

Std (S0-ro).

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `credential_id` | `uuid` | `NOT NULL` | → machine_credentials | I |
| `permission_key` | `text` | `NOT NULL` | FK → `permissions (permission_key)`; `UNIQUE (tenant_id, credential_id, permission_key)` | I |

A scope is a declared permission, so a credential cannot hold an undeclared one (`REQ-012`, `REQ-025`). `session.broker` may be the only scope of a credential and requires `allowed_cidrs` on the credential (`X-08`). A credential that holds a write scope must have a non-empty `allowed_write_actions`, and one that holds none must have it empty (`F8-04`); the same constraint trigger checks both directions. `[C]` the legacy table stores allowed permission keys inside the credential row (privacy §3); a child table lets the foreign key enforce declaration.

#### `TBL-014` password_reset_tokens

Std (S0). Credential table.

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `principal_id` | `uuid` | `NOT NULL` | → principals | I |
| `token_hash` | `bytea` | `NOT NULL`, keyed hash | `UNIQUE (tenant_id, token_hash)` | S |
| `expires_at` | `timestamptz` | `NOT NULL` | | I |
| `used_at` | `timestamptz` | `NULL`; single use (`PRQ-10`) | | I |
| `link_domain_id` | `uuid` | `NOT NULL`; the configured tenant domain the link was built for, never the request Host (`PRQ-10`) | → tenant_domains | I |
| `purge_after` | `timestamptz` | `NULL` (`RC-13`) | partial index | I |

#### `TBL-015` invitations

Std (S0). Credential table.

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `invited_login` | `text` | `NOT NULL` | | R |
| `invited_display_name` | `text` | `NULL` | | R |
| `proposed_role_id` | `uuid` | `NULL` | → roles | I |
| `invited_by_principal_id` | `uuid` | `NOT NULL` | → principals | I |
| `token_hash` | `bytea` | `NOT NULL` | `UNIQUE (tenant_id, token_hash)` | S |
| `expires_at` | `timestamptz` | `NOT NULL` | | I |
| `accepted_at` | `timestamptz` | `NULL` | | I |
| `accepted_principal_id` | `uuid` | `NULL` | → principals | I |
| `revoked_at` | `timestamptz` | `NULL` | | I |
| `revoke_reason_code` | `text` | `NULL`, **coded**: `[C]` the legacy `revoke_reason` is free text that could hold any content (privacy §4.2); `PPRQ-21` proposes a code | | I |
| `purge_after` | `timestamptz` | `NULL` (`RC-13`) | partial index | I |

#### `TBL-016` external_identities

Std (S0). Provisional: the PRD has no federation requirement, yet legacy provider secrets are migrated (`REQ-084`); whether federation is in v1 is `OQ-01`.

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `principal_id` | `uuid` | `NOT NULL` | → principals | I |
| `provider_id` | `uuid` | `NOT NULL` | → auth_providers | I |
| `issuer` | `text` | `NOT NULL` | | I |
| `subject` | `text` | `NOT NULL` | `UNIQUE (tenant_id, provider_id, subject)` | R |
| `linked_at` | `timestamptz` | `NOT NULL DEFAULT now()` | | I |
| `last_login_at` | `timestamptz` | `NULL` | | R |

#### `TBL-017` auth_providers

Std (S0). Provisional (`OQ-01`). Credential table.

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `provider_key` | `text` | `NOT NULL` | `UNIQUE (tenant_id, provider_key)` | I |
| `kind` | `text` | `NOT NULL`, `CHECK` in (`oidc`) | | I |
| `issuer` | `text` | `NOT NULL` | | I |
| `discovery_url` | `text` | `NOT NULL`; fetched only through the SSRF-checked client (`PRQ-23`) | | C |
| `client_id` | `text` | `NOT NULL` | | C |
| `client_secret_ciphertext` | `bytea` | `NOT NULL` | | S |
| `key_id` | `text` | `NOT NULL` | | I |
| `link_policy` | `text` | `NOT NULL`, `CHECK` in (`verified_email_only`, `none`) so linking by an unverified claim cannot be configured (`THR-019`) | | I |
| `status` | `text` | `NOT NULL`, `CHECK` in (`enabled`, `disabled`) | | I |

### 5.3 Kernel — access control (`CAP-03`)

This section stores the **structure** of RBAC, ABAC, business scope and separation of duties. The meaning of each permission, the policy language and the matrix are step 6; nothing here fixes them.

| TBL | Table | Scope | Owner | RC | Note |
|---|---|---|---|---|---|
| `TBL-018` | `permissions` | `G` | `identity_access` | `RC-00` | Compile-time permission catalogue |
| `TBL-019` | `roles` | `T` | `identity_access` | `RC-00` | Tenant roles |
| `TBL-020` | `role_permissions` | `T` | `identity_access` | `RC-00` | Role to permission, allow or explicit deny |
| `TBL-021` | `role_assignments` | `T` | `identity_access` | `RC-11` | Principal to role |
| `TBL-022` | `access_grant_requests` | `T` | `identity_access` | `RC-11` | Request and approval of a grant (separation of duties) |
| `TBL-023` | `business_scope_assignments` | `T` | `identity_access` | `RC-11` | ABAC and business-scope attributes of a principal |
| `TBL-024` | `abac_policies` | `T` | `identity_access` | `RC-00` | Attribute rules; language is step 6 |
| `TBL-025` | `sod_rules` | `T` | `identity_access` | `RC-00` | Conflicting duty pairs |

#### `TBL-018` permissions

Scope `G`. Primary key `(permission_key)`. Written by `awbms_migrator` from the module descriptors; read-only to application roles.

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `permission_key` | `text` | `NOT NULL` | PK | I |
| `module_key` | `text` | `NOT NULL` | FK → `module_catalog (module_key)` | I |
| `privileged` | `boolean` | `NOT NULL DEFAULT false`; requires step-up (`REQ-008`) | | I |
| `platform_scope` | `boolean` | `NOT NULL DEFAULT false`; a platform-scoped permission cannot be attached to a tenant role ([validation §13](../architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md#13-authorization-architecture), enforced by a constraint trigger on `TBL-020`) | | I |
| `high_impact` | `boolean` | `NOT NULL DEFAULT false`; marks an operation that needs second-person approval, such as the high-impact operator classes of `PRQ-21`. It is reference data: changing the set is a data migration, not a schema change (matrix §3.5, point `F-06`) | | I |
| `description` | `text` | `NOT NULL` | | I |

#### `TBL-019` roles

Std (S0). Owner `identity_access`.

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `role_key` | `text` | `NOT NULL` | `UNIQUE (tenant_id, role_key)` | I |
| `name` | `text` | `NOT NULL` | | I |
| `is_system` | `boolean` | `NOT NULL DEFAULT false`; a seeded role that cannot be edited | | I |
| `status` | `text` | `NOT NULL`, `CHECK` in (`active`, `disabled`) | | I |

No column or value of any table grants implicit rights: a role named `admin` carries only the permissions assigned to it (`REQ-017` negative scenario); there is no `is_admin` flag (`REQ-016`, `AD-10`).

#### `TBL-020` role_permissions

S0-key: primary key `(tenant_id, role_id, permission_key)`.

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `role_id` | `uuid` | `NOT NULL` | PK part; → roles | I |
| `permission_key` | `text` | `NOT NULL` | PK part; FK → `permissions` | I |
| `effect` | `text` | `NOT NULL DEFAULT 'allow'`, `CHECK` in (`allow`, `deny`); explicit deny overrides allow ([validation §13](../architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md#13-authorization-architecture)) | | I |
| `granted_by_principal_id` | `uuid` | `NULL` (null for seeded rows) | → principals | I |
| `created_at` | `timestamptz` | `NOT NULL DEFAULT now()` | | I |

#### `TBL-021` role_assignments

Std (S0).

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `principal_id` | `uuid` | `NOT NULL` | → principals | I |
| `role_id` | `uuid` | `NOT NULL` | → roles | I |
| `grant_request_id` | `uuid` | `NULL` (null for seeded or provisioning grants **and for direct grants of roles that carry no privileged key**, `X-11`; a role that carries a privileged key is assigned only through an approved request) | → access_grant_requests | I |
| `valid_from` | `timestamptz` | `NOT NULL DEFAULT now()` | | I |
| `valid_until` | `timestamptz` | `NULL` | | I |
| `revoked_at` | `timestamptz` | `NULL`; effective within the bound of `PD-07` | | I |
| `revoked_by_principal_id` | `uuid` | `NULL` | → principals | I |

`UNIQUE (tenant_id, principal_id, role_id) WHERE revoked_at IS NULL`.

#### `TBL-022` access_grant_requests

Std (S0). Stores the request and approval so that the one conflict pair named in `PD-17` is enforceable in the database as well as in the application.

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `requester_principal_id` | `uuid` | `NOT NULL` | → principals | I |
| `target_principal_id` | `uuid` | `NOT NULL` | → principals | I |
| `role_id` | `uuid` | `NOT NULL` | → roles | I |
| `status` | `text` | `NOT NULL`, `CHECK` in (`requested`, `approved`, `rejected`, `cancelled`, `expired`) | | I |
| `approver_principal_id` | `uuid` | `NULL` | → principals | I |
| `decided_at` | `timestamptz` | `NULL` | | I |
| `reason_code` | `text` | `NULL`, coded | | I |

`CHECK (approver_principal_id IS NULL OR (approver_principal_id <> requester_principal_id AND approver_principal_id <> target_principal_id))` makes self-approval impossible at the lowest layer (`REQ-018` scenario) and also refuses an approver who is the **target** of the grant, so a person cannot approve their own privilege (`X-12`, `SOD-01`). The *catalogue* of conflicting pairs is `sod_rules` and is open (`PD-17`).

#### `TBL-023` business_scope_assignments

Std (S0).

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `principal_id` | `uuid` | `NOT NULL` | → principals | I |
| `scope_type` | `text` | `NOT NULL` | | I |
| `scope_value` | `text` | `NOT NULL` | | I |
| `valid_from`, `valid_until` | `timestamptz` | `NOT NULL DEFAULT now()` / `NULL` | | I |
| `assigned_by_principal_id` | `uuid` | `NOT NULL` | → principals | I |
| `revoked_at` | `timestamptz` | `NULL` | | I |

`[C]` the legacy design records assignment history in a separate events table (`awcms_business_scope_assignment_events`); here history is the append-only `audit_events` (`TBL-029`), so there is one history, not two.

#### `TBL-024` abac_policies

Std (S0).

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `policy_key` | `text` | `NOT NULL` | `UNIQUE (tenant_id, policy_key)` | I |
| `effect` | `text` | `NOT NULL`, `CHECK` in (`allow`, `deny`) | | I |
| `priority` | `integer` | `NOT NULL DEFAULT 0` | | I |
| `rule_schema_version` | `integer` | `NOT NULL` | | I |
| `rule` | `jsonb` | `NOT NULL`; shape defined by step 6, validated on write | | I |
| `status` | `text` | `NOT NULL`, `CHECK` in (`draft`, `active`, `disabled`) | | I |

#### `TBL-025` sod_rules

Std (S0).

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `rule_key` | `text` | `NOT NULL` | `UNIQUE (tenant_id, rule_key)` | I |
| `permission_a`, `permission_b` | `text` | `NOT NULL`, `CHECK (permission_a < permission_b)` | FK → `permissions` | I |
| `enforce_at` | `text` | `NOT NULL`, `CHECK` in (`assignment`, `action`, `both`) | | I |
| `status` | `text` | `NOT NULL`, `CHECK` in (`active`, `disabled`) | | I |
| `is_system` | `boolean` | `NOT NULL DEFAULT false`; `true` for the seeded core catalogue (`SOD-01` to `SOD-08` of matrix section 7). A seeded row cannot be changed, disabled or deleted per tenant; a tenant may add rows but not weaken seeded ones (ADR-0015 group C, point `F-09`) | | I |

`sod_rules` holds **pairs**. `SOD-08` is a set-against-set rule (evidence keys against control keys), so it is stored **expanded**: one seeded row per pair of an evidence key and a control key, with a `rule_key` made unique by the two permission keys (`SOD-08:` followed by the pair), and a violation is reported under the catalogue identifier `SOD-08`. Assignment-time evaluation refuses an assignment or role edit whose resulting effective set contains both keys of any pair (`X-20`, `ALG-10`, `AZV-44`). The pair expansion is `[A]`; a set-valued column is the alternative if the number of pairs makes it unwieldy.

### 5.4 Kernel — modules, audit and platform (`CAP-04`, `CAP-05`)

| TBL | Table | Scope | Owner | RC | Note |
|---|---|---|---|---|---|
| `TBL-026` | `module_catalog` | `G` | `module_management` | `RC-00` | Mirror of the compile-time registry |
| `TBL-027` | `tenant_modules` | `T` | `module_management` | `RC-28` | Which modules a tenant has enabled |
| `TBL-028` | `module_settings` | `T` | `module_management` | `RC-28` | Per-tenant module configuration |
| `TBL-029` | `audit_events` | `T` | `logging` | `RC-04` | Append-only audit store, schema `audit` |
| `TBL-030` | `authz_decisions` | `T` | `logging` | `RC-05` | Sensitive authorisation decisions, schema `oplog` |
| `TBL-031` | `schema_migrations` | `G` | platform | `RC-00` | Migration ledger with checksum |

#### `TBL-026` module_catalog

Scope `G`. Written only by `awbms_migrator` at deploy from the compile-time registry (`AD-08`); the registry, not this table, is the source of truth.

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `module_key` | `text` | `NOT NULL` | PK | I |
| `kind` | `text` | `NOT NULL` | | I |
| `version` | `text` | `NOT NULL` | | I |
| `data_owning` | `boolean` | `NOT NULL`; a data-owning module must have lifecycle rows in `TBL-040` (`REQ-040`) | | I |
| `descriptor_digest` | `bytea` | `NOT NULL`; digest of the compiled descriptor, compared by the drift gate (`MET-28`) | | I |
| `loaded_at` | `timestamptz` | `NOT NULL` | | I |

#### `TBL-027` tenant_modules

S0-key: primary key `(tenant_id, module_key)`.

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `module_key` | `text` | `NOT NULL` | PK part; FK → `module_catalog` | I |
| `enabled` | `boolean` | `NOT NULL` | | I |
| `changed_at` | `timestamptz` | `NOT NULL DEFAULT now()` | | I |
| `changed_by_principal_id` | `uuid` | `NULL` | → principals | I |

A disabled module denies every operation of the module within the bound of `REQ-026` (`REQ-019`). Each change writes an audit row (`REQ-026`).

#### `TBL-028` module_settings

Std (S0).

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `module_key` | `text` | `NOT NULL` | FK → `module_catalog` | I |
| `key` | `text` | `NOT NULL` | `UNIQUE (tenant_id, module_key, key)` | I |
| `value` | `jsonb` | `NOT NULL` | | by `value_class` |
| `value_class` | `text` | `NOT NULL`, `CHECK` in (`I`, `C`, `R`); `[C]` module settings may hold contact fields, so the descriptor must say (privacy §4.1) | | I |

#### `TBL-029` audit_events

Std (S0-ro) with `occurred_at` added to the key if the table is time-partitioned ([section 10](#10-open-items-and-owner-decisions), group B). Schema `audit`. Rules in [section 3.4](#34-audit-is-append-only).

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `occurred_at` | `timestamptz` | `NOT NULL DEFAULT clock_timestamp()` (not `now()`, which is the transaction start; `X-03`, `ALG-05`) | | I |
| `actor_kind` | `text` | `NOT NULL`, `CHECK` in (`principal`, `machine_credential`, `operator`, `importer`, `system`, `anonymous`); `importer` is the per-wave importer login of `ALG-22`, which is not an operator (`RR-22`) | | I |
| `actor_ref` | `uuid` | `NULL`; opaque identifier, **no foreign key** (`PPRQ-11`); for `operator` and `importer` the opaque `operator_ref` of the grant row that authorised the login (`TBL-076`), never the login name (`RR-22`) | | I |
| `operation` | `text` | `NOT NULL`; a declared permission key or operation identifier | | I |
| `target_type` | `text` | `NULL` | | I |
| `target_ref` | `text` | `NULL`; opaque identifier of the target, never a name or address | | I |
| `target_tenant_id` | `uuid` | `NULL`; for a denied cross-tenant attempt, **no foreign key** (`REQ-022`) | | I |
| `outcome` | `text` | `NOT NULL`, `CHECK` in (`allow`, `deny`, `error`) | | I |
| `reason_code` | `text` | `NULL`, coded | | I |
| `policy_ref` | `text` | `NULL`; the control or policy identifier (validation §14) | | I |
| `correlation_id` | `uuid` | `NOT NULL`; shared with the outbox and job rows of the same operation (`REQ-076`) | | I |
| `detail` | `jsonb` | `NOT NULL DEFAULT '{}'`, `CHECK (jsonb_typeof(detail) = 'object')`, bounded size; keys limited to an allow-list; **no secret, no free text** (`REQ-027`, `PPRQ-11`, `PRQ-22`) | | I |
| `purge_after` | `timestamptz` | `NOT NULL`; `RC-04`, deleted only through the retention path | partial index | I |

Grants: `awbms_app` `INSERT`, `SELECT`; `awbms_worker` `SELECT`, and `DELETE` only under the retention policy. Search by actor, time range and operation (`REQ-024`) is served by an index on `(tenant_id, occurred_at)` and one on `(tenant_id, actor_ref, occurred_at)`; the 500 ms target is `[A]` until `VG-09`. `[A]` capacity: up to 5,000,000 rows per tenant per year at S1 ([PRD §8](../product/AWBMS-PRD.md#8-capacity-assumptions)).

#### `TBL-030` authz_decisions

Std (S0-ro). Schema `oplog`, a **separate store with separate grants** from `audit` (`REQ-023`): an operational-log reader role cannot read audit rows.

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `decided_at` | `timestamptz` | `NOT NULL DEFAULT now()` | | I |
| `principal_ref` | `uuid` | `NULL`; opaque, no foreign key | | I |
| `operation` | `text` | `NOT NULL` | | I |
| `resource_type` | `text` | `NULL` | | I |
| `decision` | `text` | `NOT NULL`, `CHECK` in (`allow`, `deny`) | | I |
| `deciding_layer` | `text` | `NOT NULL`, `CHECK` in (`assurance`, `membership`, `module`, `permission`, `rbac`, `abac`, `scope`, `sod`, `resource`, `default`) | | I |
| `policy_ref` | `text` | `NULL` | | I |
| `correlation_id` | `uuid` | `NOT NULL` | | I |
| `purge_after` | `timestamptz` | `NOT NULL` (`RC-05`) | partial index | I |

Only sensitive decisions are logged (validation §14); every denial of a protected operation is also an `audit_events` row (`REQ-022`), so this table is evidence for tuning, not the audit record.

#### `TBL-031` schema_migrations

Scope `G`. Readable and writable only by `awbms_migrator` (`AD-25`). The cross-process lock is an advisory lock, not a table.

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `version` | `bigint` | `NOT NULL` | PK | I |
| `name` | `text` | `NOT NULL` | | I |
| `checksum_sha256` | `bytea` | `NOT NULL`; an applied migration is immutable | | I |
| `applied_at` | `timestamptz` | `NOT NULL DEFAULT now()` | | I |
| `applied_by` | `text` | `NOT NULL` | | I |
| `duration_ms` | `integer` | `NOT NULL` | | I |

### 5.5 Runtime — outbox, jobs and idempotency (`CAP-06`)

| TBL | Table | Scope | Owner | RC | Note |
|---|---|---|---|---|---|
| `TBL-032` | `outbox_events` | `T` | `domain_event_runtime` | `RC-17`, `RC-18` | Transactional outbox (`AD-13`) |
| `TBL-033` | `event_deliveries` | `T` | `domain_event_runtime` | `RC-17` | Per-consumer delivery state |
| `TBL-034` | `event_consumer_effects` | `T` | `domain_event_runtime` | `RC-17` | Consumer-side deduplication |
| `TBL-035` | `jobs` | `T` | `domain_event_runtime` | `RC-17`, `RC-18` | PostgreSQL-backed job queue (`AD-14`) |
| `TBL-036` | `job_runs` | `T` | `domain_event_runtime` | `RC-17` | Execution history |
| `TBL-037` | `runtime_ownership` | `G` | `domain_event_runtime` | `RC-00` | Production owner per capability and queue |
| `TBL-038` | `idempotency_keys` | `T` | `domain_event_runtime` | `RC-16` | Platform idempotency (`AD-23`) |
| `TBL-077` | `rate_counters` | `G` | `domain_event_runtime` | `RC-29` | Abuse-control counters, unlogged (added in v0.3.0; [ADR-0016](../adr/0016-step-7-algorithm-decisions.md) group B). Listed with the runtime tables because it is shared infrastructure; no legacy descriptor owns a limiter, so the owner is by family `[A]` |

#### `TBL-032` outbox_events

Std (S0-ro plus delivery state). Written in the business transaction (`REQ-033`); dispatched by `awbms_worker`.

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `seq` | `bigint` | `GENERATED ALWAYS AS IDENTITY`; the dispatcher orders by `(seq, id)` (`X-03`, `ALG-13`); assigned at insert, so it orders events of one aggregate only when the producer locked the aggregate row first (`ALG-05`) | `UNIQUE (tenant_id, seq)` | I |
| `event_name` | `text` | `NOT NULL` | | I |
| `schema_version` | `integer` | `NOT NULL` | | I |
| `aggregate_type`, `aggregate_key` | `text` | `NOT NULL`; identifies the aggregate. Fan-out preserves insertion order per aggregate but **execution is unordered**: a consumer that needs order compares the aggregate version carried in the payload and ignores a stale event (`X-14`, `ALG-13`); no job ordering key is modelled | | I |
| `occurred_at` | `timestamptz` | `NOT NULL DEFAULT clock_timestamp()` (`X-03`) | | I |
| `correlation_id`, `causation_id` | `uuid` | `NOT NULL` / `NULL` | | I |
| `privacy_class` | `text` | `NOT NULL`, `CHECK` in (`I`, `C`, `R`) | | I |
| `payload` | `jsonb` | `NOT NULL`; reviewed per event for personal data (validation §15); highest class of its content | | by `privacy_class` |
| `status` | `text` | `NOT NULL DEFAULT 'pending'`, `CHECK` in (`pending`, `dispatched`, `dead_letter`) | | I |
| `attempts` | `integer` | `NOT NULL DEFAULT 0`; the limit is `PD-18` configuration | | I |
| `next_attempt_at` | `timestamptz` | `NULL` | | I |
| `dispatched_at`, `dead_lettered_at` | `timestamptz` | `NULL` | | I |
| `purge_after` | `timestamptz` | `NULL` (`RC-17`, `RC-18`) | partial index | I |

**Sealed secret in the payload (`RR-01`, [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) point 2).** An event of privacy class `C` that carries a one-time secret (`identity.reset.requested`, `identity.invitation.issued`, `newsletter.confirmation.requested`) holds it only as the ciphertext `tokenCiphertext`. The mail consumer copies that ciphertext into `TBL-047.variables` and removes the key from the stored `payload` in the same transaction as its delivery effect (`ALG-13`, `ALG-18`); "cleared after dispatch" means after that committed effect, because `dispatched` marks only the end of the fan-out and the consumer reads the payload later. `[R]` `awbms_worker` holds an `UPDATE` of `payload` only through a reviewed trigger (not a definer function) that accepts a change if and only if the new value equals the old value without the key `tokenCiphertext`. A payload whose consumer never ran (a dead letter) keeps its ciphertext until its `RC-18` period ends.

Index `(tenant_id, status, next_attempt_at)` serves the per-tenant claim ([section 3.9](#39-two-cross-tenant-read-needs)). Replay of a dead-lettered event is an operator function that resets `status` and writes an audit row (`REQ-035`); no separate replay table is modelled.

#### `TBL-033` event_deliveries

Std (S0).

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `event_id` | `uuid` | `NOT NULL` | → outbox_events | I |
| `consumer` | `text` | `NOT NULL` | `UNIQUE (tenant_id, event_id, consumer)` | I |
| `status` | `text` | `NOT NULL`, `CHECK` in (`pending`, `delivered`, `dead_letter`) | | I |
| `attempts` | `integer` | `NOT NULL DEFAULT 0` | | I |
| `last_error_code` | `text` | `NULL`, coded; never the provider's message (`THR-035`) | | I |
| `purge_after` | `timestamptz` | `NULL` | partial index | I |

#### `TBL-034` event_consumer_effects

S0-key: primary key `(tenant_id, consumer, event_id)`. Delivery is at least once and deduplicated by the stable event identifier (`REQ-034`); a consumer inserts here in the same transaction as its effect, so a duplicate delivery is a key conflict.

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `consumer`, `event_id` | `text`, `uuid` | `NOT NULL` | PK; `event_id` → outbox_events | I |
| `applied_at` | `timestamptz` | `NOT NULL DEFAULT now()` | | I |
| `purge_after` | `timestamptz` | `NULL` | partial index | I |

#### `TBL-035` jobs

Std (S0).

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `queue` | `text` | `NOT NULL`; names a row of `runtime_ownership` | FK → `runtime_ownership` | I |
| `job_type` | `text` | `NOT NULL`; declared by a module descriptor | | I |
| `payload` | `jsonb` | `NOT NULL`; as `outbox_events.payload` | | highest content class |
| `status` | `text` | `NOT NULL DEFAULT 'queued'`, `CHECK` in (`queued`, `running`, `succeeded`, `failed`, `dead_letter`); `failed` is the **no-retry terminal** state, reserved for job types that declare "no retry"; the common path is `queued` with a later `run_at`, then `dead_letter`, which an operator may replay (`X-16`, `ALG-14`) | | I |
| `run_at` | `timestamptz` | `NOT NULL DEFAULT now()` | | I |
| `attempts` | `integer` | `NOT NULL DEFAULT 0` | | I |
| `lease_owner` | `text` | `NULL`; worker instance | | I |
| `lease_expires_at`, `heartbeat_at` | `timestamptz` | `NULL` | | I |
| `idempotency_ref` | `text` | `NULL`; a scheduled slot (`job_type` and the slot) or a fan-out reference (`event_id:consumer`). A **partial unique index** on `(tenant_id, queue, idempotency_ref) WHERE idempotency_ref IS NOT NULL AND status IN ('queued', 'running')` makes a duplicate slot or fan-out a conflict (`X-13`, `ALG-13`, `ALG-14`); a replay of a dead-lettered job whose reference a live job holds is refused by the index, which is the safe direction | partial `UNIQUE` | I |
| `correlation_id` | `uuid` | `NOT NULL` | | I |
| `source_event_id` | `uuid` | `NULL` | → outbox_events | I |
| `purge_after` | `timestamptz` | `NULL` (`RC-17`, `RC-18`) | partial index | I |

Claimed with `FOR UPDATE SKIP LOCKED` so exactly one worker holds a job at a time (`REQ-036`, `AD-14`). Database effects are **once in effect** (a worker that lost its lease cannot commit); an external effect cannot be exactly-once, so the job id is the provider-side idempotency token and the handler records the provider reference in the same transaction (`X-15`, `ALG-14`).

#### `TBL-036` job_runs

Std (S0-ro, but **not append-only**; point `F-11`). `finished_at`, `outcome` and `error_code` are null when the attempt starts and are written once, when it ends. The proposal is a **single `UPDATE`** of exactly those three columns (the row is written at the start so that an attempt that never finishes is visible); a trigger rejects a second update and any change of another column. There is no `updated_at` column.

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `job_id` | `uuid` | `NOT NULL` | → jobs | I |
| `attempt_no` | `integer` | `NOT NULL` | `UNIQUE (tenant_id, job_id, attempt_no)` | I |
| `started_at`, `finished_at` | `timestamptz` | `NOT NULL` / `NULL` | | I |
| `outcome` | `text` | `NULL`, `CHECK` in (`succeeded`, `failed`, `abandoned`) | | I |
| `error_code` | `text` | `NULL`, coded | | I |
| `worker` | `text` | `NOT NULL` | | I |
| `purge_after` | `timestamptz` | `NULL` | partial index | I |

#### `TBL-037` runtime_ownership

Scope `G`. Written only by `awbms_operator` under a grant row of `TBL-076` (action class `OA-05` of the matrix), with no functions (`REQ-083`).

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `key` | `text` | `NOT NULL`; a capability or queue name | PK | I |
| `kind` | `text` | `NOT NULL`, `CHECK` in (`capability`, `queue`) | | I |
| `owner` | `text` | `NOT NULL`, `CHECK` in (`awcms`, `awbms`, `draining`) | | I |
| `changed_at` | `timestamptz` | `NOT NULL DEFAULT now()` | | I |
| `changed_by_ref` | `uuid` | `NOT NULL`, opaque operator reference | | I |
| `evidence_ref` | `text` | `NULL`; the drain record that no item was processed by both owners (`REQ-082`) | | I |

The `draining` value makes the transfer protocol (old owner stops claiming and drains, then new owner starts) a state, not a convention (`AD-27`, `THR-061`). The metric is `MET-32`.

#### `TBL-038` idempotency_keys

S0-key: primary key `(tenant_id, scope, actor_key, idempotency_key)`; rules in [section 3.6](#36-idempotency-key).

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `scope` | `text` | `NOT NULL`; the operation | PK part | I |
| `actor_key` | `text` | `NOT NULL`; typed principal or credential identifier | PK part | I |
| `idempotency_key` | `text` | `NOT NULL`, length-bounded | PK part | I |
| `request_hash` | `bytea` | `NOT NULL`; digest of the canonical request content | | I |
| `status` | `text` | `NOT NULL`, `CHECK` in (`in_flight`, `completed`) | | I |
| `response_status` | `integer` | `NULL` | | I |
| `response_body` | `bytea` | `NULL`, size-bounded; may carry personal data, so classed up | | R |
| `created_at` | `timestamptz` | `NOT NULL DEFAULT now()` | | I |
| `expires_at` | `timestamptz` | `NOT NULL`; 24 hours is `REQ-039` configuration | partial index | I |

#### `TBL-077` rate_counters

Scope `G`; added in v0.3.0 (`X-02`, [ADR-0016](../adr/0016-step-7-algorithm-decisions.md) group B, `ALG-02`). An **unlogged** table `[A]` (`SA-06` of the step 7 specification: counters are lost on a crash, and short windows bound that loss). No standard columns: there is no `tenant_id` and no `id`; the primary key is `(bucket_kind, bucket_key, window_start)`. Row security is enabled and forced with a lookup-bound policy, as for `TBL-071`, so the application role cannot list other buckets. The table serves the sensitive (`EC-S`), webhook (`EC-W`) and authenticated-quota (`EC-A`) classes; public-read and telemetry classes use in-process token buckets and store nothing here.

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `bucket_kind` | `text` | `NOT NULL`; the dimension of the bucket (`glob`, `src`, `claim`, `acct`, `tenant`, `actor`, and quota kinds such as `queue.tenant`); the closed list and its `CHECK` are fixed with the endpoint registry at step 8 `[O]` | PK part | I |
| `bucket_key` | `bytea` | `NOT NULL`; a **keyed hash** (`kp.address-hash`) for source, claim and recipient buckets, so a database dump does not list client addresses (`PPRQ-08`, `REQ-063`); an identifier for global, tenant and actor buckets | PK part | R |
| `window_start` | `timestamptz` | `NOT NULL`; the window start computed from the database `now()` inside the statement, so replicas agree (`ALG-02.F2`) | PK part | I |
| `count` | `integer` | `NOT NULL DEFAULT 0`, `CHECK (count >= 0)`; never above the limit within a window (`ALG-02.I1`) | | I |
| `expires_at` | `timestamptz` | `NOT NULL`; the end of the window plus a grace; the trigger column of `RC-29` | index | I |

One statement charges and decides: `INSERT … ON CONFLICT (bucket_kind, bucket_key, window_start) DO UPDATE SET count = count + cost WHERE count + cost <= limit RETURNING count`; a row returned means admitted, none means refused, and a refused request does not raise the count (`ALG-02`). Grants: `awbms_app` `SELECT`, `INSERT` and `UPDATE` of `count` only, through the limiter's own small connection pool; `awbms_worker` `DELETE` of rows with `expires_at <= now()` plus a column-listed `SELECT` of `expires_at`; no grant to `awbms_operator` or `awbms_importer`; no `S` column. A counter row never survives its window plus the grace and is removed by the expiry purge (`ALG-15`); no legal hold applies. The table is never logged or exported (`PPRQ-08`); whether even a keyed address hash held for the window is "storage" is `OQP-13`.

### 5.6 Runtime — data lifecycle (`CAP-07`)

| TBL | Table | Scope | Owner | RC | Note |
|---|---|---|---|---|---|
| `TBL-039` | `retention_classes` | `G` | `data_lifecycle` | `RC-00` | Class to schedule binding |
| `TBL-040` | `data_category_registry` | `G` | `data_lifecycle` | `RC-00` | Lifecycle descriptors per module and table |
| `TBL-041` | `subject_requests` | `T` | `data_lifecycle` | `RC-19` | Data-subject requests with a deadline clock |
| `TBL-042` | `legal_holds` | `T` | `data_lifecycle` | `RC-21` | Holds that block purge and erasure |
| `TBL-043` | `lifecycle_runs` | `T` | `data_lifecycle` | `RC-19` | Run records and purge cursors (period is a gap, [section 9](#9-assumptions)) |
| `TBL-044` | `erasure_ledger` | `T` | `data_lifecycle` | `RC-20` | What was erased, keyed hash, date |
| `TBL-045` | `revocation_ledger` | `T` | `data_lifecycle` | `RC-20` | Revocations re-applied after a restore |
| `TBL-078` | `subject_verification_tokens` | `T` | `data_lifecycle` | `RC-13` | Proof-of-control token hashes of data-subject requests; credential table (v0.5.0, `RR-09`) |

#### `TBL-039` retention_classes

Scope `G`. Written by `awbms_migrator`. The period is **not** a column: `schedule_ref` points at the schedule row so the value has one home.

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `class_code` | `text` | `NOT NULL`; `RC-nn` | PK | I |
| `schedule_ref` | `text` | `NOT NULL`; anchor of the privacy schedule row | | I |
| `trigger_description` | `text` | `NOT NULL` | | I |
| `disposal` | `text` | `NOT NULL`, `CHECK` in (`delete`, `anonymise`, `rebuild`) | | I |
| `legal_review_status` | `text` | `NOT NULL`, `CHECK` in (`decided`, `proposed`, `needs_counsel`) | | I |

#### `TBL-040` data_category_registry

Scope `G`. One row per `(module_key, table_name)` of a data-owning module: the descriptor of `REQ-040` and `VG-14`.

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `module_key` | `text` | `NOT NULL` | FK → `module_catalog` | I |
| `table_name` | `text` | `NOT NULL` | PK with `module_key` | I |
| `data_category` | `text` | `NOT NULL` | | I |
| `classification` | `text` | `NOT NULL`, `CHECK` in (`P`, `I`, `C`, `R`, `S`) | | I |
| `purpose` | `text` | `NOT NULL` | | I |
| `retention_class` | `text` | `NOT NULL` | FK → `retention_classes` | I |
| `erasure_behaviour` | `text` | `NOT NULL`, `CHECK` in (`delete`, `anonymise`, `retain_by_law`, `n/a`) | | I |
| `legal_hold_behaviour` | `text` | `NOT NULL` | | I |
| `export_behaviour` | `text` | `NOT NULL` | | I |
| `may_hold_specific_data` | `boolean` | `NOT NULL`; `true` requires a completed impact assessment (`PPRQ-20`) | | I |

#### `TBL-041` subject_requests

Std (S0).

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `request_type` | `text` | `NOT NULL`, `CHECK` in (`access_copy`, `correction`, `stop_after_withdrawal`, `restrict`, `erasure`, `portability`, `objection`) | | I |
| `subject_kind`, `subject_ref` | `text` | `NOT NULL`; opaque id of the principal or subscriber, or keyed hash of an address | | R |
| `requester_verified_at` | `timestamptz` | `NULL`; verification of control before release (`PPRQ-03`, `PRQ-29`) | | I |
| `verified_by_principal_id` | `uuid` | `NULL`; who verified the requester, set together with `requester_verified_at` **only** for staff verification; the executor of the request must differ (`SOD-04`) | → principals | I |
| `verification_method` | `text` | `NULL` until verified; `CHECK` in (`session`, `proof_of_control`, `staff`): `session` is an authenticated session of the subject, `proof_of_control` a one-time token sent to the address, `staff` a verification by the privacy officer. Distinguishes system verification (no principal) from staff verification and from an unverified request; `CHECK ((verification_method = 'staff') = (verified_by_principal_id IS NOT NULL))` (`X-17`, `ALG-17`) | | I |
| `received_at` | `timestamptz` | `NOT NULL` | | I |
| `due_at` | `timestamptz` | `NOT NULL`; computed from the right by the deadlines of ADR-0010 (72 hours or 14 days; shorter if a legal duty requires, `PPRQ-04`) | | I |
| `status` | `text` | `NOT NULL`, `CHECK` in (`received`, `verifying`, `in_progress`, `completed`, `refused`, `blocked_by_hold`) | | I |
| `outcome_code` | `text` | `NULL`, coded | | I |
| `closed_at` | `timestamptz` | `NULL`, trigger of `RC-19` | | I |
| `restriction_applied_at`, `restriction_lifted_at` | `timestamptz` | `NULL`; the **restriction marker** (`PPRQ-05`): set when a `restrict` request completes (data retained, excluded from mailing, analytics and processing other than storage) and cleared when the restriction is lifted. Enforcement in each subject-bearing module is step 8 work `[O]` (`X-17`, `ALG-17`) | | I |
| `purge_after` | `timestamptz` | `NULL` | partial index | I |

#### `TBL-042` legal_holds

Std (S0). Creation and release are audited (`REQ-042`).

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `subject_kind`, `subject_ref` | `text` | `NULL` when the hold is by owner table; opaque reference only | | R |
| `table_name`, `row_id` | `text`, `uuid` | `NULL` when the hold is by subject | | I |
| `reason_code` | `text` | `NOT NULL`, coded; no free text (`PPRQ-21`) | | I |
| `placed_by_principal_id` | `uuid` | `NOT NULL` | → principals | I |
| `released_at` | `timestamptz` | `NULL` | | I |
| `released_by_principal_id` | `uuid` | `NULL`; who released the hold, set together with `released_at`; must differ from `placed_by_principal_id` (`SOD-03`) | → principals | I |
| `purge_after` | `timestamptz` | `NULL` (`RC-21`) | partial index | I |

`CHECK ((subject_ref IS NOT NULL OR table_name IS NOT NULL) AND ((table_name IS NULL) = (row_id IS NULL)))`. v0.1.1 required exactly one of the two forms; v0.2.0 relaxes it so that a hold expanded from a subject can keep the subject reference beside the `(table_name, row_id)` it was expanded into ([section 3.7](#37-retention-and-legal-hold), point `F-10`). This table is what the restrictive `DELETE` policy of section 3.7 consults, and it is **readable by every actor of the tenant** for the columns `table_name`, `row_id`, `subject_kind`, `subject_ref` and `released_at`, so that the lookup runs with the caller's rights. A hold by subject carries no `(table_name, row_id)` until it is expanded; the layered guard of [section 3.7](#37-retention-and-legal-hold) ([ADR-0016](../adr/0016-step-7-algorithm-decisions.md) group D, `ALG-15`) covers the gap before and after the expansion, and `TBL-043` records the expansion runs.

#### `TBL-043` lifecycle_runs

Std (S0).

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `run_kind` | `text` | `NOT NULL`, `CHECK` in (`retention_purge`, `erasure`, `export`, `recompute_purge_after`, `hold_expand`, `hold_refresh`); the two hold kinds record the expansion of a subject hold into `(table_name, row_id)` holds and its periodic refresh (`ALG-15`) | | I |
| `legal_hold_id` | `uuid` | `NULL`; the subject hold an expansion or refresh run belongs to, so a purge can refuse a table whose expansion for an active subject hold is unfinished or older than `PRM-21.refresh` | → legal_holds | I |
| `table_name` | `text` | `NULL` | | I |
| `subject_request_id` | `uuid` | `NULL` | → subject_requests | I |
| `cursor` | `jsonb` | `NULL`; resumable position | | I |
| `started_at`, `finished_at` | `timestamptz` | `NOT NULL` / `NULL` | | I |
| `rows_disposed`, `rows_held` | `bigint` | `NOT NULL DEFAULT 0`; counts only | | I |
| `purge_after` | `timestamptz` | `NULL` | partial index | I |

#### `TBL-044` erasure_ledger

Std (S0-ro). Keyed hash, never the identifier (`PPRQ-02`, `PPRQ-07`).

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `subject_kind` | `text` | `NOT NULL` | | I |
| `subject_key_hash` | `bytea` | `NOT NULL`; keyed hash under a key held with the ledger policy, not with the data | | R |
| `erased_tables` | `text[]` | `NOT NULL` | | I |
| `erased_at` | `timestamptz` | `NOT NULL` | | I |
| `subject_request_id` | `uuid` | `NULL` | → subject_requests | I |
| `purge_after` | `timestamptz` | `NOT NULL`; oldest backup plus a margin (`RC-20`) | partial index | I |

#### `TBL-045` revocation_ledger

Std (S0-ro). Proposed by `PRQ-35` (Must, proposal): what a restore must not resurrect.

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `kind` | `text` | `NOT NULL`, `CHECK` in (`session`, `machine_credential`, `tenant_suspension`, `legal_hold_release`) | | I |
| `subject_ref` | `uuid` | `NOT NULL`, opaque, no foreign key | | I |
| `revoked_at` | `timestamptz` | `NOT NULL` | | I |
| `purge_after` | `timestamptz` | `NOT NULL` (`RC-20`) | partial index | I |

#### `TBL-078` subject_verification_tokens

Std (S0). Added in v0.5.0 (`RR-09`, `X-17`). Credential table ([section 3.5](#35-credential-columns)) owned by `data_lifecycle`, the only writer (`AD-09`): the one-time proof of control that a data-subject requester receives **only if the address exists**, with the same neutral response either way (`ALG-17`, method `M2`). It replaces the kind `subject_verify` of `TBL-070`, so `newsletter` no longer shares a writer with `data_lifecycle` and `M2` works for any address-only subject, not only a newsletter subscriber.

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `request_id` | `uuid` | `NOT NULL` | → subject_requests | I |
| `token_hash` | `bytea` | `NOT NULL`, keyed hash, kind-separated (`kp.token-hash`, `ALG-17`) | `UNIQUE (tenant_id, token_hash)` | S |
| `hash_format` | `text` | `NOT NULL`, `CHECK` in (`awbms-keyed`) | | I |
| `expires_at` | `timestamptz` | `NOT NULL`; at most the request's own `due_at` | | I |
| `used_at` | `timestamptz` | `NULL` | | I |
| `purge_after` | `timestamptz` | `NULL`; `expires_at` plus the `RC-13` period (not `RC-07`, which belongs to unconfirmed subscribers) | partial index | I |

### 5.7 Runtime — email (`CAP-08`)

| TBL | Table | Scope | Owner | RC | Note |
|---|---|---|---|---|---|
| `TBL-046` | `email_templates` | `T` | `email` | `RC-28` | Tenant message templates |
| `TBL-047` | `email_messages` | `T` | `email` | `RC-10` | Message requests, enqueued after commit |
| `TBL-048` | `email_delivery_attempts` | `T` | `email` | `RC-10` | Hand-off attempts |
| `TBL-049` | `email_suppressions` | `T` | `email` | `RC-08` | Keyed-hash suppression entries |
| `TBL-050` | `email_provider_events` | `T` | `email` | `RC-10` | Verified provider callbacks, processed once |

#### `TBL-046` email_templates

Std (S0). Owner `email`. **A template never receives a token or a security link (`RR-02`, [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) point 3):** for a security purpose the system composes the link on the tenant's primary verified domain (`TBL-075`) and inserts it as a fixed block, and a render check refuses any URL whose host is not a verified domain of the tenant. A template of a security purpose is a row whose `template_key` equals its purpose code (`password_reset`, `invitation`, `newsletter_confirmation`); editing it needs `email:template.manage-security`, a privileged key, besides `template.manage` ([matrix §5.1](../security/AWBMS-AUTHORIZATION-MATRIX.md#51-permission-catalogue-proposed), `RB-61`).

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `template_key` | `text` | `NOT NULL` | `UNIQUE (tenant_id, template_key, locale)` | C |
| `locale` | `text` | `NOT NULL` | | I |
| `subject_template`, `body_template` | `text` | `NOT NULL` | | C |
| `status` | `text` | `NOT NULL`, `CHECK` in (`draft`, `active`) | | I |

#### `TBL-047` email_messages

Std (S0). Created by the worker from an outbox event, never inside the request transaction that wanted the mail (`REQ-070`, `AD-15`). The worker copies the sealed ciphertext of a one-time secret from the event payload into `variables` and clears it from the payload in the same transaction (`TBL-032`).

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `template_id` | `uuid` | `NOT NULL` | → email_templates | I |
| `recipient_email` | `text` | `NOT NULL` | | R |
| `purpose_code` | `text` | `NOT NULL`, `CHECK` in (`newsletter_confirmation`, `password_reset`, `invitation`, `newsletter`, `system`); the first three are the **security purposes** whose message carries a one-time token or security link (`RR-02`) | | I |
| `variables` | `jsonb` | `NULL`; **sealed** (`RR-01`): holds only ciphertext of one-time secrets under `kp.token-seal` plus non-secret merge values, never a token in clear; unsealed in memory at send; set to `NULL` at every terminal status, `CHECK (status = 'queued' OR variables IS NULL)` (bodies are not retained beyond send, `RC-10`); readable only by `WK-MAIL` ([section 3.5](#35-credential-columns)) | | S |
| `status` | `text` | `NOT NULL`, `CHECK` in (`queued`, `sent`, `failed`, `suppressed`) | | I |
| `provider_message_id` | `text` | `NULL` | | I |
| `source_event_id` | `uuid` | `NULL` | → outbox_events | I |
| `sent_at` | `timestamptz` | `NULL`; the time of the successful hand-off | | I |
| `terminal_at` | `timestamptz` | `NULL`; set in the statement that gives the message the status `sent`, `failed` or `suppressed`, so a row that never sends still purges (`RR-07`); trigger of `RC-10`. A message whose job is dead-lettered or cancelled becomes `failed`, so no row stays `queued` for ever | | I |
| `purge_after` | `timestamptz` | `NULL`; `terminal_at` plus the `RC-10` period | partial index | I |

A message to a suppressed address is not sent and is recorded as `suppressed` (`REQ-071`).

#### `TBL-048` email_delivery_attempts

Std (S0-ro).

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `message_id` | `uuid` | `NOT NULL` | → email_messages | I |
| `attempt_no` | `integer` | `NOT NULL` | `UNIQUE (tenant_id, message_id, attempt_no)` | I |
| `attempted_at` | `timestamptz` | `NOT NULL` | | I |
| `result_code` | `text` | `NOT NULL`, coded; the provider's text is not stored (`THR-035`) | | I |
| `purge_after` | `timestamptz` | `NULL` | partial index | I |

#### `TBL-049` email_suppressions

Std (S0). Keyed hash only: the address is not retained (`PPRQ-07`); `RC-08` is `B3` in the schedule, so rows must outlive restores that could contain the address.

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `address_key_hash` | `bytea` | `NOT NULL`, keyed hash of the normalised address | `UNIQUE (tenant_id, address_key_hash)` | R |
| `reason_code` | `text` | `NOT NULL`, `CHECK` in (`unsubscribed`, `hard_bounce`, `complaint`, `erased`) | | I |
| `suppressed_at` | `timestamptz` | `NOT NULL`, trigger of `RC-08` | | I |
| `purge_after` | `timestamptz` | `NOT NULL` | partial index | I |

#### `TBL-050` email_provider_events

Std (S0-ro).

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `provider` | `text` | `NOT NULL` | `UNIQUE (tenant_id, provider, provider_event_id)` | I |
| `provider_event_id` | `text` | `NOT NULL`; each callback is processed once (`PRQ-25`) | | I |
| `kind` | `text` | `NOT NULL`, `CHECK` in (`delivered`, `bounce`, `complaint`) | | I |
| `message_id` | `uuid` | `NULL` | → email_messages | I |
| `received_at` | `timestamptz` | `NOT NULL DEFAULT now()` | | I |
| `purge_after` | `timestamptz` | `NULL` | partial index | I |

Only a callback whose signature verifies and whose timestamp is fresh may insert here (`PRQ-25`, `THR-042`).

### 5.8 Content — domain, media, blog, SEO (`CAP-09` to `CAP-12`)

| TBL | Table | Scope | Owner | RC | Note |
|---|---|---|---|---|---|
| `TBL-051` | `tenant_domains` | `T` | `tenant_domain` | `RC-27` | Hostname, tenant and status only (the lookup columns); host lookup exception |
| `TBL-052` | `media_objects` | `T` | `media_library` | `RC-26` | Media metadata; content is in the object store |
| `TBL-053` | `media_upload_intents` | `T` | `media_library` | `RC-26` | Presigned upload bound to key, type, size, expiry |
| `TBL-054` | `media_tenant_state` | `T` | `media_library` | `RC-26` | Public origin and quota |
| `TBL-055` | `blog_posts` | `T` | `blog_content` | `RC-25` | Posts |
| `TBL-056` | `blog_revisions` | `T` | `blog_content` | `RC-25` | Revision snapshots |
| `TBL-057` | `blog_terms` | `T` | `blog_content` | `RC-25` | Categories and tags |
| `TBL-058` | `blog_post_terms` | `T` | `blog_content` | `RC-25` | Post to term |
| `TBL-059` | `blog_menus` | `T` | `blog_content` | `RC-25` | Menus |
| `TBL-060` | `blog_menu_items` | `T` | `blog_content` | `RC-25` | Menu items |
| `TBL-061` | `blog_widgets` | `T` | `blog_content` | `RC-25` | Widgets |
| `TBL-062` | `seo_settings` | `T` | `seo_distribution` | `RC-27` | Tenant discovery settings |
| `TBL-063` | `seo_redirects` | `T` | `seo_distribution` | `RC-27` | Redirect rules |
| `TBL-064` | `seo_not_found_observations` | `T` | `seo_distribution` | `RC-24` | Not-found paths with counts |
| `TBL-075` | `tenant_domain_details` | `T` | `tenant_domain` | `RC-27` | Proof-of-control and other non-lookup columns of a domain (added in v0.2.0); no lookup policy |

#### `TBL-051` tenant_domains

Std (S0). Mechanism of the host lookup is [section 3.9](#39-two-cross-tenant-read-needs). The tenant fence and the active-tenant test are declared for `INSERT`, `UPDATE` and `DELETE` only; `SELECT` has two permissive policies, one of them `USING (status = 'verified')`, which is the host lookup (points `F-01`, `F-02`, [ADR-0015](../adr/0015-step-6-authorization-decisions.md)). v0.2.0 moved `verification_method`, `verification_challenge`, `last_checked_at` and `is_primary` to `TBL-075`, because a column grant belongs to the role and not to a policy: with those columns here, the lookup policy would have exposed them for every tenant's verified domains. Every column left is lookup-safe.

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `hostname` | `text` | `NOT NULL`, `CHECK` lowercase | partial `UNIQUE (hostname) WHERE status = 'verified'` (not over every status, `X-18`) | I |
| `status` | `text` | `NOT NULL`, `CHECK` in (`pending`, `verified`, `failed`, `deactivated`) | | I |
| `verified_at` | `timestamptz` | `NULL` | | I |

The lookup returns `tenant_id` for a verified hostname and no other column of any tenant beyond the standard `id`, `created_at` and `updated_at`, which the tenant's own read needs and which reveal nothing beyond the existence of a verified host `[A]`. Activation only after proof of control (`REQ-046`); periodic re-verification deactivates a domain whose check fails (`PRQ-15`). Because uniqueness holds among **verified** rows only, several tenants may hold a `pending`, `failed` or `deactivated` row for one hostname, and the first to prove control becomes `verified` (the partial index makes a simultaneous second proof fail, `ALG-19`); a `pending` claim expires after the challenge time-to-live (`PRM-19`) when the verification job sets `status = 'failed'`, so no column is added (`X-18`). A browser origin is `https://` plus a verified hostname `[A]` ([section 9](#9-assumptions)).

#### `TBL-075` tenant_domain_details

Std (S0). Owner `tenant_domain`. Added in v0.2.0 as the fenced child of `TBL-051` that holds the non-lookup columns (point `F-02`). The tenant fence covers **all** commands; there is no lookup policy and `awbms_app` reads it only inside the tenant context. One row per domain.

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `domain_id` | `uuid` | `NOT NULL` | → tenant_domains; `UNIQUE (tenant_id, domain_id)` | I |
| `verification_method` | `text` | `NOT NULL`, `CHECK` in (`dns_txt`, `http_file`) | | I |
| `verification_challenge` | `text` | `NOT NULL` | | C |
| `last_checked_at` | `timestamptz` | `NULL` | | I |
| `is_primary` | `boolean` | `NOT NULL DEFAULT false` | | I |

#### `TBL-052` media_objects

Std (S0). Registration commits while the object store is unavailable and shows a pending or failed state (`REQ-053`, `AD-15`, `AD-17`).

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `object_key` | `text` | `NOT NULL`; controlled key containing the tenant | `UNIQUE (tenant_id, object_key)` | I |
| `status` | `text` | `NOT NULL`, `CHECK` in (`pending`, `available`, `failed`, `quarantined`) | | I |
| `content_type` | `text` | `NOT NULL`; validated against magic bytes (`PRQ-24`) | | I |
| `byte_size` | `bigint` | `NOT NULL`, `CHECK (> 0)` | | I |
| `width`, `height` | `integer` | `NULL`, `CHECK (> 0)`; pixel size of an image, set by the worker after the type is validated, `NULL` for other types (`F8-05`; contract `ResolvedMediaReference.width`, `ResolvedMediaReference.height`) | | I |
| `checksum_sha256` | `bytea` | `NOT NULL`; verified at upload (`REQ-053`) | | I |
| `original_filename` | `text` | `NULL`; may name a person | | R |
| `alt_text` | `text` | `NULL` (FT) | | P* |
| `uploaded_by_principal_id` | `uuid` | `NOT NULL` | → principals | I |
| `exif_stripped` | `boolean` | `NOT NULL DEFAULT false`; location metadata removed unless the tenant opts out (`PPRQ-18`) | | I |
| `deleted_at` | `timestamptz` | `NULL`, trigger of `RC-26` | | I |
| `purge_after` | `timestamptz` | `NULL` | partial index | I |

The media content may depict identifiable people and is classified `R` in the object store (`PDI-14`); this table's classification is that of metadata only. `uploaded_by_principal_id` is `NOT NULL` and references a principal, so a machine credential cannot upload media: the write-capable machine class `MC-W` is limited to scopes that need no ownership until the author of a machine write is decided (point `F-12`, [section 10.6](#106-questions-carried-to-step-7-and-deferred-corrections)). Unresolved identifiers never appear as rows: the read model returns an explicit unresolved marker (`REQ-052`).

**Consumed shape `ResolvedMediaReference` (`F8-05`).** `id` is `id`; `mimeType` is `content_type`; `sizeBytes` is `byte_size`; `altText` is `alt_text`; `width` and `height` are the two columns above; `publicUrl` is derived, `public_origin` of `TBL-054` plus `/` plus `object_key`, so no column holds a URL and a change of origin needs no rewrite.

#### `TBL-053` media_upload_intents

Std (S0).

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `media_id` | `uuid` | `NOT NULL` | → media_objects | I |
| `expected_content_type` | `text` | `NOT NULL` | | I |
| `expected_byte_size` | `bigint` | `NOT NULL` | | I |
| `expires_at` | `timestamptz` | `NOT NULL` | | I |
| `consumed_at` | `timestamptz` | `NULL` | | I |
| `purge_after` | `timestamptz` | `NULL` | partial index | I |

#### `TBL-054` media_tenant_state

S0-key: primary key `(tenant_id)`.

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `public_origin` | `text` | `NULL` until the operator sets it; origin exposed to authorised consumers (`REQ-054`); `NULL` means `configured: false` (`F8-05`; contract `MediaPublicOrigin.configured`, `MediaPublicOrigin.origin`) | | P |
| `quota_bytes` | `bigint` | `NOT NULL` | | I |
| `used_bytes` | `bigint` | `NOT NULL DEFAULT 0`, `CHECK (>= 0)` | | I |

Per-tenant quota is `PRQ-18` / `PRQ-24`. `MediaPublicOrigin.baseUrl` is derived: `public_origin` plus `/` plus the tenant prefix of `object_key`; `baseUrl` and `origin` are `null` while `public_origin` is `NULL`.

#### `TBL-055` blog_posts

Std (S0). Only `published` rows are returned to a consumer read of the credential-bound tenant (`REQ-056`); an unpublished post is unavailable within `REQ-057`'s bound, and the edge purge is a separate outbox consumer (`THR-002`, `PRQ-02`).

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `slug` | `text` | `NOT NULL` | `UNIQUE (tenant_id, slug, locale)` | P* |
| `locale` | `text` | `NOT NULL` | | I |
| `title` | `text` | `NOT NULL` | | P* |
| `excerpt` | `text` | `NULL` | | P* |
| `body` | `text` | `NOT NULL`; may name third parties | | P* |
| `body_format` | `text` | `NOT NULL`, `CHECK` in (`markdown`, `html`, `structured`); where sanitisation belongs is `OQ-02`. `structured` names `content_json` or `body_portable_text` as the authoring form and `body` is then the empty string (`F8-03`) | | I |
| `seo_title` | `text` | `NULL`; `[C]` an optional `seoTitle` appears in the newer consumer test (delta §9.4); presence in the frozen API is Unknown `[O]` | | P* |
| `content_json` | `jsonb` | `NULL`; the legacy block form, an object with a `blocks` array. **Every other top-level key is stored and returned unchanged** (a consumer's sidecar, `U1`, [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) point 1): bounded by the request body limit, class `P*` like the rest of the column, untrusted on output (`THR-047`, `CO-09`), and not modelled by AWBMS. `content_text` is derived from `blocks` only (`F8-03`; contract `BlogPost.contentJson`, `BlogContentJson`) | | P* |
| `body_portable_text` | `jsonb` | `NULL`; the Portable Text array (`F8-03`; contract `BlogPost.bodyPortableText`, `PortableTextBody`) | | P* |
| `content_text` | `text` | `NOT NULL DEFAULT ''`; plain text derived from the authoring form on every write, the source of the search `body_text` (`F8-03`; contract `BlogPost.contentText`) | | P* |
| `status` | `text` | `NOT NULL`, `CHECK` in (`draft`, `review`, `scheduled`, `published`, `archived`) (`F8-03`; contract `BlogPost.status`) | | I |
| `visibility` | `text` | `NOT NULL DEFAULT 'public'`, `CHECK` in (`public`, `private`, `unlisted`) (`F8-03`; contract `BlogPost.visibility`) | | I |
| `version` | `integer` | `NOT NULL DEFAULT 1`, `CHECK (>= 1)`; incremented by every update, the stale-version test of `RESOURCE_CONFLICT` (`F8-03`; contract `BlogPost.version`) | | I |
| `published_at` | `timestamptz` | `NULL` | | I |
| `scheduled_at` | `timestamptz` | `NULL`; set exactly when `status = 'scheduled'` (`F8-03`; contract `BlogPost.scheduledAt`) | | I |
| `unpublish_at` | `timestamptz` | `NULL`; a planned unpublication, `CHECK (unpublish_at IS NULL OR published_at IS NULL OR unpublish_at > published_at)` (`F8-03`; contract `BlogPost.unpublishAt`) | | I |
| `author_byline` | `text` | `NULL`, `CHECK (char_length(author_byline) <= 120)`; the public attribution line, may name a person (FT, `F8-03`; contract `BlogPost.authorByline`) | | P* |
| `meta_description` | `text` | `NULL` (`F8-03`; contract `BlogPost.metaDescription`) | | P* |
| `canonical_url` | `text` | `NULL`; absolute `https` URL, validated at write (`F8-03`; contract `BlogPost.canonicalUrl`) | | P* |
| `seo_image_media_id` | `uuid` | `NULL` | → media_objects (`F8-03`; contract `BlogPost.seoImageMediaId`) | I |
| `translation_group_id` | `uuid` | `NULL`; an opaque identifier shared by the translations of one post, with no table of its own; index on `(tenant_id, translation_group_id)` (`F8-03`; contract `BlogPost.translationGroupId`) | | I |
| `auto_internal_tag_links_disabled` | `boolean` | `NOT NULL DEFAULT false` (`F8-03`; contract `BlogPost.autoInternalTagLinksDisabled`) | | I |
| `author_principal_id` | `uuid` | `NOT NULL` | → principals | I |
| `featured_media_id` | `uuid` | `NULL` | → media_objects | I |
| `deleted_at` | `timestamptz` | `NULL`, trigger of `RC-25` | | I |
| `purge_after` | `timestamptz` | `NULL` | partial index | I |

`P*` here means `C` while the status is not `published`. Each change writes an audit row (`REQ-055`). **Consumed shape `BlogPost` and `BlogPostSummary` (`F8-03`).** `authorTenantUserId` is `author_principal_id`; `termIds` is the set of `term_id` of `TBL-058`; `featuredMediaId` is `featured_media_id`; `institutionIds` is returned as `[]`, because blog institutions are not modelled (section 6, [10.6](#106-questions-carried-to-step-7-and-deferred-corrections) item 9); the other properties are the columns of the same meaning above. A `scheduled` or `review` post is not `published`, so the consumer read never returns it (`REQ-056`); the job that moves a `scheduled` post to `published` and a post past `unpublish_at` to `archived` is not specified yet ([10.6](#106-questions-carried-to-step-7-and-deferred-corrections) item 11). Author attribution is a reference to a principal; erasing the person leaves the opaque id. `author_principal_id` is `NOT NULL`, so a machine credential cannot author a post; the same limit and the same deferred decision apply as for `TBL-052` (point `F-12`, [section 10.6](#106-questions-carried-to-step-7-and-deferred-corrections)).

#### `TBL-056` blog_revisions

Std (S0-ro).

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `post_id` | `uuid` | `NOT NULL` | → blog_posts | I |
| `revision_no` | `integer` | `NOT NULL` | `UNIQUE (tenant_id, post_id, revision_no)` | I |
| `snapshot` | `jsonb` | `NOT NULL` | | C |
| `author_principal_id` | `uuid` | `NOT NULL` | → principals | I |
| `purge_after` | `timestamptz` | `NULL`, with the post (`RC-25`) | partial index | I |

`author_principal_id` is `NOT NULL`; a machine credential cannot create a revision (point `F-12`, as for `TBL-055`).

#### `TBL-057` blog_terms

Std (S0).

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `kind` | `text` | `NOT NULL`, `CHECK` in (`category`, `tag`, `channel`, `topic`) (`F8-05`; contract `BlogTerm.taxonomyType`) | | I |
| `slug` | `text` | `NOT NULL` | `UNIQUE (tenant_id, kind, slug)` | P |
| `name` | `text` | `NOT NULL` | | P |
| `parent_id` | `uuid` | `NULL` | → blog_terms | I |
| `description` | `text` | `NULL` (`F8-05`; contract `BlogTerm.description`) | | P |

`BlogTerm.taxonomyType` is `kind`, `parentId` is `parent_id`, and the consumer's ordering by creation uses `created_at` of the standard columns.

#### `TBL-058` blog_post_terms

S0-key: primary key `(tenant_id, post_id, term_id)`.

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `post_id` | `uuid` | `NOT NULL` | PK part; → blog_posts | I |
| `term_id` | `uuid` | `NOT NULL` | PK part; → blog_terms | I |

#### `TBL-059` blog_menus

Std (S0).

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `menu_key` | `text` | `NOT NULL` | `UNIQUE (tenant_id, menu_key)` | I |
| `name` | `text` | `NOT NULL` | | P |

#### `TBL-060` blog_menu_items

Std (S0).

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `menu_id` | `uuid` | `NOT NULL` | → blog_menus | I |
| `parent_id` | `uuid` | `NULL` | → blog_menu_items | I |
| `label` | `text` | `NOT NULL` | | P |
| `link_type` | `text` | `NOT NULL DEFAULT 'url'`, `CHECK` in (`post`, `page`, `url`) (`F8-05`; contract `BlogMenuItem.linkType`) | | I |
| `target_post_id` | `uuid` | `NULL`; set exactly when `link_type = 'post'` (`F8-05`; contract `BlogMenuItem.targetId`) | → blog_posts | I |
| `target_page_id` | `uuid` | `NULL`; set exactly when `link_type = 'page'`; **no foreign key**, because pages are not modelled (section 6, [10.6](#106-questions-carried-to-step-7-and-deferred-corrections) item 10) (`F8-05`; contract `BlogMenuItem.targetId`) | | I |
| `target_url` | `text` | `NULL`; set exactly when `link_type = 'url'`; validated scheme (`F8-05`; contract `BlogMenuItem.url`) | | P |
| `sort_order` | `integer` | `NOT NULL DEFAULT 0` | | I |

`BlogMenuItem.targetId` is `target_post_id` or `target_page_id` according to `link_type`, and `null` for `url`; `BlogMenuItem.parentItemId` is `parent_id`. `CHECK` ties each of the three target columns to its `link_type`. For `BlogMenu`, `key` is `menu_key`; `itemsTruncated` and the item cap are the read model's; `deletedAt` is returned as `null`, because a menu is deleted outright (`BlogMenu.deletedAt`).

#### `TBL-061` blog_widgets

Std (S0).

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `widget_key` | `text` | `NOT NULL` | `UNIQUE (tenant_id, widget_key)` | I |
| `area` | `text` | `NOT NULL`, `CHECK` in (`header`, `sidebar`, `footer`, `content_before`, `content_after`) (`F8-05`; contract `BlogWidget.position`) | | I |
| `title` | `text` | `NOT NULL` (`F8-05`; contract `BlogWidget.title`) | | P* |
| `body_text` | `text` | `NOT NULL DEFAULT ''`; plain text, never markup, the consumer escapes it (`THR-047`, `OQ-02`) (`F8-05`; contract `BlogWidget.bodyText`) | | P* |
| `config` | `jsonb` | `NOT NULL`; other settings of the widget; editor markup is a stored-content risk (`THR-047`, `OQ-02`) | | P* |
| `sort_order` | `integer` | `NOT NULL DEFAULT 0` | | I |
| `status` | `text` | `NOT NULL`, `CHECK` in (`active`, `disabled`) | | I |

`BlogWidget.position` is `area`; `BlogWidget.isActive` is `status = 'active'` and has no column; `sortOrder` is `sort_order`. The consumer read returns active widgets only (finding `F8-06`; the legacy read returns inactive ones and the consumer filters them `[C]`), so `isActive` is `true` on every consumed row.

#### `TBL-062` seo_settings

S0-key: primary key `(tenant_id)`.

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `robots_policy` | `text` | `NOT NULL` | | P |
| `default_meta` | `jsonb` | `NOT NULL DEFAULT '{}'` | | P |
| `sitemap_enabled` | `boolean` | `NOT NULL DEFAULT true` | | I |
| `organization_logo_media_id` | `uuid` | `NULL` | → media_objects (`F8-05`; contract `ComposedSiteIdentity.organizationLogoMediaId`) | I |
| `default_social_media_id` | `uuid` | `NULL` | → media_objects (`F8-05`; contract `ComposedSiteIdentity.defaultSocialMediaId`) | I |

#### `TBL-063` seo_redirects

Std (S0).

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `from_path` | `text` | `NOT NULL`; no query string | `UNIQUE (tenant_id, from_path)` | P |
| `to_path` | `text` | `NOT NULL` | | P |
| `status_code` | `smallint` | `NOT NULL`, `CHECK` in (301, 302) | | I |

#### `TBL-064` seo_not_found_observations

Std (S0).

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `path` | `text` | `NOT NULL`; **path only, the query string is dropped** because it may carry personal data (`PPRQ-19`, `PDI-16`) | `UNIQUE (tenant_id, path)` | I |
| `hit_count` | `bigint` | `NOT NULL DEFAULT 1` | | I |
| `first_seen_at`, `last_seen_at` | `timestamptz` | `NOT NULL` | | I |
| `purge_after` | `timestamptz` | `NOT NULL` (`RC-24`) | partial index | I |

No client address is stored (`PPRQ-19`).

### 5.9 Content — search, newsletter, site profile, analytics (`CAP-13` to `CAP-16`)

| TBL | Table | Scope | Owner | RC | Note |
|---|---|---|---|---|---|
| `TBL-065` | `search_documents` | `T` | `site_search` | `RC-23` | Derived copy of published content; store choice open (`OD-07`) |
| `TBL-066` | `search_settings` | `T` | `site_search` | `RC-27` | Tenant search settings |
| `TBL-067` | `search_index_runs` | `T` | `site_search` | `RC-17` | Indexing runs with failure counts |
| `TBL-068` | `search_query_log` | `T` | `site_search` | `RC-22` | Visitor query text, counts only after retention |
| `TBL-069` | `newsletter_subscribers` | `T` | `newsletter` | `RC-06`, `RC-07`, `RC-09` | Subscriber and consent proof |
| `TBL-070` | `newsletter_tokens` | `T` | `newsletter` | `RC-07` | Confirm and unsubscribe token hashes; credential table |
| `TBL-071` | `recipient_send_guard` | `G` | `newsletter` | `RC-00` | Cross-tenant per-recipient cap; provisional (`PRQ-27`) |
| `TBL-072` | `site_profiles` | `T` | `site_profile` | `RC-27` | Composed site profile |
| `TBL-073` | `visit_events` | `T` | `visitor_analytics` | `RC-01` | Raw telemetry events from an allow-list |
| `TBL-074` | `visitor_daily_rollups` | `T` | `visitor_analytics` | `RC-02` | Aggregates with no identifier |

#### `TBL-065` search_documents

Std (S0). All of this is a derived copy: rebuilt, not restored (PRD §7), removed within the unpublish bound (`REQ-057`). The index representation (`tsvector`, `pg_trgm`, or a dedicated index) is `OD-07`, open; the column below is a placeholder for the `OD-07` outcome.

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `source_type` | `text` | `NOT NULL`, `CHECK (source_type ~ '^[a-z][a-z0-9_]{1,31}$')`; a coded name, so that a further resource type is an additive change (`AD-27`); `blog_post` is the only type produced in v1 (`F8-05`; contract `SiteSearchResultItem.resourceType`) | | I |
| `source_id` | `uuid` | `NOT NULL` | → blog_posts (for `blog_post`; no foreign key for a type without a table) (contract `SiteSearchResultItem.resourceId`) | I |
| `url_path` | `text` | `NOT NULL`; path of the public page, fixed when the document is indexed (`F8-05`; contract `SiteSearchResultItem.url`, `SiteSearchSuggestionItem.url`) | | P |
| `locale` | `text` | `NOT NULL` | | I |
| `title`, `body_text` | `text` | `NOT NULL` | | P |
| `search_vector` | `tsvector` | `NULL`; **only if `OD-07` keeps search in PostgreSQL** | GIN index | P |
| `published_at` | `timestamptz` | `NOT NULL` | | I |
| `index_run_id` | `uuid` | `NULL` | → search_index_runs | I |

`UNIQUE (tenant_id, source_type, source_id, locale)`. A draft is never inserted (`THR-046`). **Consumed shapes (`F8-05`).** `SiteSearchResultItem` and `SiteSearchSuggestionItem`: `title` and `locale` are columns; `snippet` is cut from `body_text` at query time and `rank` is computed by the query, so neither is stored; `facets.terms` are counted from `TBL-058` for a `blog_post` source and `facets.resourceTypes` from `source_type`.

#### `TBL-066` search_settings

S0-key: primary key `(tenant_id)`.

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `enabled` | `boolean` | `NOT NULL DEFAULT true` | | I |
| `max_query_length`, `max_terms` | `integer` | `NOT NULL`; bounds from `PRQ-28` | | I |
| `suggest_enabled` | `boolean` | `NOT NULL DEFAULT true` | | I |

#### `TBL-067` search_index_runs

Std (S0).

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `kind` | `text` | `NOT NULL`, `CHECK` in (`full`, `incremental`) | | I |
| `started_at`, `finished_at` | `timestamptz` | `NOT NULL` / `NULL` | | I |
| `documents_indexed`, `documents_failed` | `integer` | `NOT NULL DEFAULT 0` | | I |
| `failure_codes` | `jsonb` | `NOT NULL DEFAULT '{}'`; coded counts only | | I |
| `purge_after` | `timestamptz` | `NULL` | partial index | I |

#### `TBL-068` search_query_log

Std (S0-ro).

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `searched_at` | `timestamptz` | `NOT NULL DEFAULT now()` | | R |
| `query_text` | `text` | `NULL`, length-bounded; **raw text kept only for the `RC-22` period**, then nulled and only counts remain | | R |
| `result_count` | `integer` | `NOT NULL` | | I |
| `kind` | `text` | `NOT NULL`, `CHECK` in (`query`, `suggest`) | | I |
| `purge_after` | `timestamptz` | `NOT NULL` | partial index | I |

No client address and no user agent are stored (`PPRQ-19`).

#### `TBL-069` newsletter_subscribers

Std (S0). **No token and no address hash in this table.**

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `email` | `text` | `NOT NULL`, as typed | | R |
| `email_normalized` | `text` | `NOT NULL` | `UNIQUE (tenant_id, email_normalized)` | R |
| `status` | `text` | `NOT NULL`, `CHECK` in (`pending`, `confirmed`, `unsubscribed`, `suppressed`) | | I |
| `source` | `text` | `NOT NULL`, coded | | I |
| `locale` | `text` | `NULL` | | I |
| `consent_text_version` | `text` | `NULL`; with `consent_at` and `source` this is the consent proof (`PPRQ-06`) | | I |
| `consent_at` | `timestamptz` | `NULL` | | R |
| `confirmation_sent_at` | `timestamptz` | `NULL`; drives the per-recipient cooldown (`REQ-065`) | | I |
| `confirmation_expires_at` | `timestamptz` | `NULL`, trigger of `RC-07` | | I |
| `confirmed_at` | `timestamptz` | `NULL` | | R |
| `unsubscribed_at` | `timestamptz` | `NULL`, trigger of `RC-06` and `RC-09` | | R |
| `suppression_reason_code` | `text` | `NULL`, coded; `[C]` the legacy `suppression_reason` is free text that could hold specific data (privacy §4.2) | | I |
| `purge_after` | `timestamptz` | `NULL` | partial index | I |

`[C]` the legacy table stores `consent_ip_hash` (privacy §3); this proposal **omits it** (`PPRQ-06`; `OQP-06` asks counsel whether it is necessary), so consent proof is time, text version and source only. The response to a repeat subscription is identical whether or not the row exists (`REQ-065`), and a refused repeat does not invalidate an issued token (`REQ-067`): rows are not rewritten on a repeat attempt.

#### `TBL-070` newsletter_tokens

Std (S0). Credential table: **no grant to `awbms_worker`**.

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `subscriber_id` | `uuid` | `NOT NULL` | → newsletter_subscribers | I |
| `kind` | `text` | `NOT NULL`, `CHECK` in (`confirm`, `unsubscribe`). Until v0.4.1 the kind `subject_verify` also lived here with a `subject_request_id`; it moved to `TBL-078`, which `data_lifecycle` owns, because this table has one writer module and a subscriber is not always the subject (`RR-09`) | | I |
| `token_hash` | `bytea` | `NOT NULL`, **keyed** hash (`[C]` the legacy token is an unsalted SHA-256 digest, `THR-043`) | `UNIQUE (tenant_id, token_hash)` | S |
| `hash_format` | `text` | `NOT NULL`, `CHECK` in (`awbms-keyed`, `awcms-legacy-sha256`) | | I |
| `expires_at` | `timestamptz` | `NOT NULL`; a pre-cutover link is honoured for its remaining validity (`REQ-069`) | | I |
| `used_at` | `timestamptz` | `NULL` | | I |
| `purge_after` | `timestamptz` | `NULL` | partial index | I |

#### `TBL-071` recipient_send_guard

Scope `G`, provisional. Primary key `(address_key_hash, window_start)`. The one global table that holds pseudonymous personal data ([section 3.8](#38-global-tables-and-the-allow-list)).

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `address_key_hash` | `bytea` | `NOT NULL`; keyed hash of the normalised address | PK part | R |
| `window_start` | `timestamptz` | `NOT NULL` | PK part | I |
| `send_count` | `integer` | `NOT NULL DEFAULT 0` | | I |
| `expires_at` | `timestamptz` | `NOT NULL`; no longer than the limiter window (`PPRQ-08`) | | I |

#### `TBL-072` site_profiles

S0-key: primary key `(tenant_id)` (one profile per tenant, [section 9](#9-assumptions)).

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `site_name` | `text` | `NULL` (`F8-05`; contract `ComposedSiteIdentity.siteName`) | | P* |
| `organisation_name` | `text` | `NOT NULL` (contract `ComposedSiteIdentity.organizationName`) | | P* |
| `tagline` | `text` | `NULL`, `CHECK (char_length(tagline) <= 200)` (`F8-05`; contract `ComposedSiteIdentity.tagline`) | | P* |
| `copyright_notice` | `text` | `NULL`, `CHECK (char_length(copyright_notice) <= 300)` (`F8-05`; contract `ComposedSiteIdentity.copyrightNotice`) | | P* |
| `description` | `text` | `NULL` | | P* |
| `contact_email`, `contact_phone` | `text` | `NULL` | | P* (`R` if the organisation is an individual) |
| `whatsapp_number` | `text` | `NULL`, `CHECK (char_length(whatsapp_number) <= 50)` (`F8-05`; contract `ComposedSiteIdentity.whatsappNumber`) | | P* (`R` if the organisation is an individual) |
| `address` | `text` | `NULL` (contract `ComposedSiteIdentity.editorialAddress`) | | P* (`R` if the organisation is an individual) |
| `social_links` | `jsonb` | `NOT NULL DEFAULT '[]'`, `CHECK (jsonb_typeof(social_links) = 'array')`; each element has `platform` (at most 40 characters) and an absolute `http` or `https` `url` (at most 500), the shape of `SocialProfileLink` (`F8-05`; v0.3.1 declared an object default) | | P* |
| `logo_media_id` | `uuid` | `NULL` | → media_objects (contract `ComposedSiteIdentity.logoMediaId`) | I |
| `favicon_media_id` | `uuid` | `NULL` | → media_objects (`F8-05`; contract `ComposedSiteIdentity.faviconMediaId`) | I |
| `updated_by_principal_id` | `uuid` | `NULL` | → principals | I |

`ComposedSiteIdentity` merges this table with the discovery half (`TBL-062`), which is why the composed read needs both `site-profile.read` and `seo.read` (assumption `A8-03`): `siteName`, `organizationName`, `tagline`, `copyrightNotice`, `logoMediaId`, `faviconMediaId`, `editorialAddress`, `contactEmail`, `contactPhone`, `whatsappNumber` and `socialLinks` come from here, `updatedAt` is `updated_at`, and `organizationLogoMediaId` and `defaultSocialMediaId` come from `TBL-062`.

#### `TBL-073` visit_events

Std (S0-ro). **Allow-listed columns only** (`PPRQ-09`); an event with any other field is rejected. No network address, no user agent string, no persistent identifier across sites (`REQ-063`, `PD-15`).

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `occurred_hour` | `timestamptz` | `NOT NULL`; truncated to the hour | | I |
| `event_type` | `text` | `NOT NULL`, `CHECK` in the declared set | | I |
| `path` | `text` | `NOT NULL`; **no query string** | | I |
| `referrer_host` | `text` | `NULL`; host only | | I |
| `device_class` | `text` | `NULL`, `CHECK` in (`desktop`, `mobile`, `tablet`, `other`) | | I |
| `locale` | `text` | `NULL` | | I |
| `purge_after` | `timestamptz` | `NOT NULL` (`RC-01`) | partial index | I |

Whether a short-lived within-site visit key is allowed is open (`OQP-05`, group D of [section 10](#10-open-items-and-owner-decisions)); none is modelled. `[A]` classified `I` because no direct identifier is stored; the `I` claim is falsified if the owner adds one (`DPR-05`).

#### `TBL-074` visitor_daily_rollups

S0-key: primary key `(tenant_id, day, path, event_type)`.

| Column | Type | Null / default | Key / reference | Cl |
|---|---|---|---|---|
| `day` | `date` | `NOT NULL` | PK part | I |
| `path`, `event_type` | `text` | `NOT NULL` | PK part | I |
| `event_count` | `bigint` | `NOT NULL`, `CHECK (>= 0)` | | I |
| `purge_after` | `timestamptz` | `NOT NULL` (`RC-02`) | partial index | I |

## 6. Legacy coverage

`[C]` Every row names legacy table families of the pinned corpus (`contracts/legacy/awcms/frozen/live/tables-rls.csv`: 152 tables, 134 with FORCE RLS, 18 without) as a parity reference. The disposition is `[R]`. A family not listed under "modelled" is **not** covered by this draft; that is stated, not hidden.

| Legacy family `[C]` | Disposition `[R]` | AWBMS tables |
|---|---|---|
| `tenants`, `tenant_settings`, `tenant_status_transitions` | Modelled | `TBL-001` to `TBL-003` |
| `partners`, `partner_managed_tenants`, `setup_state`, `offices`, plans, entitlements, tenant entitlements and subscriptions | **Not modelled; scope unconfirmed** (`PDI-01` lists partners and setup state; no `REQ-` mentions plans or partners) | none (group D) |
| `identities`, `principals`, `tenant_users`, `profiles`, `principal_preferences` | Modelled with the split of [section 5.2](#52-kernel--identity-and-credentials-cap-02-cap-03) | `TBL-004` to `TBL-006` |
| `profile_identifiers`, `profile_entity_links` | **Not modelled** until the columns are known (`OQP-10`) | none |
| MFA factors and recovery codes, MFA challenges, sessions, machine credentials, password reset tokens, invitations | Modelled | `TBL-007` to `TBL-015` |
| `external_identities`, `auth_providers`, `oidc_auth_requests` | Provisional; the request table (state, nonce, code verifier) is **not modelled**, to be redesigned if federation is accepted (`OQ-01`, `THR-019`) | `TBL-016`, `TBL-017` |
| `session_handoff_codes`, `bff_clients`, `delegated_access_grants`, `registration_requests`, `invitation_policies`, tenant auth and MFA policies | **Not modelled.** `session_handoff_codes` and `bff_clients` are **not needed**: [ADR-0016](../adr/0016-step-7-algorithm-decisions.md) group A (broker) keeps the browser session on the consumer's server, so AWBMS needs neither a handoff code nor a broker-client table (the broker is a machine credential of class `MC-B`, `TBL-012`); the other families depend on scope decisions not yet made | none |
| `roles`, `permissions`, `role_permissions`, `access_assignments`, `access_policies`, `abac_policies`, `business_scope_assignments`, `sod_conflict_exceptions`, `user_groups`, `user_group_members` | Modelled except groups and SoD exceptions (no requirement) | `TBL-018` to `TBL-025` |
| `access_policy_events`, `business_scope_assignment_events`, `audit_events` | Merged into one append-only store | `TBL-029` |
| `abac_decision_logs`, `sod_conflict_evaluations` | Merged into one decision store | `TBL-030` |
| `modules`, `tenant_modules`, `module_settings` | Modelled; `module_dependencies`, `module_health_checks`, `module_navigation`, `module_jobs` not modelled (dependencies live in the compile-time registry; jobs are `TBL-035`) | `TBL-026` to `TBL-028` |
| `domain_events`, `domain_event_deliveries`, `domain_event_consumer_effects` | Modelled; `domain_event_replays` and `domain_event_consumer_state` folded into audit and delivery state; `domain_event_activity_daily` not modelled | `TBL-032` to `TBL-034` |
| `idempotency_keys` | Redesigned with the actor in the key | `TBL-038` |
| `data_lifecycle_legal_holds`, `subject_requests`, `data_lifecycle_runs`, `data_lifecycle_cursors` | Modelled; `data_lifecycle_archive_manifests` **not modelled** (archive rules are undefined, group D) | `TBL-041` to `TBL-043` |
| `email_templates`, `email_messages`, `email_delivery_attempts`, `email_suppression_list` | Modelled; a provider-events table added | `TBL-046` to `TBL-050` |
| `tenant_domains` | Modelled; split in v0.2.0 into the lookup columns and a fenced child for the proof-of-control columns | `TBL-051`, `TBL-075` |
| `news_media_objects`, `media_library_tenant_state` | Modelled; `object_sync_queue` belongs to `sync_storage`, which remains in AWCMS | `TBL-052` to `TBL-054` |
| `blog_posts`, `blog_revisions`, `blog_terms`, `blog_post_terms`, `blog_menus`, `blog_menu_items`, `blog_widgets` | Modelled (the four consumed read paths; extended in v0.4.0 so that every field of the consumed shapes is stored, `F8-03`, `F8-05`) | `TBL-055` to `TBL-061` |
| `blog_institutions`, `blog_post_institutions`, `blog_pages`, `blog_redirects`, `blog_settings`, `blog_templates`, `blog_theme_settings`, `blog_ads`, `blog_ad_placements`, `blog_internal_tag_link_settings`, `news_portal_*` | **Not modelled**: not on the consumed surface; `PDI-15` lists institutions, so whether they are v1 is group D; the consumed `institutionIds` is returned as an empty list meanwhile (`F8-03`, [10.6](#106-questions-carried-to-step-7-and-deferred-corrections) item 9) | none |
| `seo_tenant_settings`, `seo_redirect_settings`, `seo_redirects`, `seo_not_found_observations`, `edge_cache_purges` | Modelled except `edge_cache_purges` (a purge is an outbox consumer, `PRQ-02`) | `TBL-062` to `TBL-064` |
| `site_search_documents`, `site_search_settings`, `site_search_index_runs`, `site_search_index_failures`, `site_search_query_log` | Modelled; failures folded into runs | `TBL-065` to `TBL-068` |
| `newsletter_subscribers` | Modelled and split; the consent address hash is dropped | `TBL-069`, `TBL-070` |
| `site_profile` | Modelled | `TBL-072` |
| `visit_events`, `visitor_daily_rollups`, `visitor_sessions` | Modelled except sessions (needs an identifier decision, `PD-15`) | `TBL-073`, `TBL-074` |
| `comments_*`, `push_*`, `form_drafts`, `workflow_*`, `reporting_*`, `sync_*`, `theming_*`, `idn_*` | **Remain in AWCMS** ([Blueprint §8.3](../architecture/AWBMS-MASTER-BLUEPRINT.md#83-temporarily-remain-in-awcms)) | none |
| `schema_migrations` | Modelled | `TBL-031` |
| (no legacy equivalent) | New: `runtime_ownership`, `revocation_ledger`, `erasure_ledger`, `retention_classes`, `data_category_registry`, `recipient_send_guard`, `media_upload_intents`, `access_grant_requests`, `email_provider_events`, `job_runs`, `operator_access_grants`, `rate_counters` | `TBL-037`, `TBL-044`, `TBL-045`, `TBL-039`, `TBL-040`, `TBL-071`, `TBL-053`, `TBL-022`, `TBL-050`, `TBL-036`, `TBL-076`, `TBL-077` |

`[C]` Of the 18 legacy tables without RLS, those in this table's families are the tenant registry, the permission catalogue, module registry rows, plans and entitlements, setup state, `principals`, principal preferences, MFA factors of principals, and regional datasets (`tables-rls.csv`). The proposed allow-list of [section 3.8](#38-global-tables-and-the-allow-list) is smaller, and the identity tables are tenant-scoped under the recommended option; that change is group A of [section 10](#10-open-items-and-owner-decisions).

## 7. Traceability

Only identifiers that exist in the cited documents are used (checked by search at drafting). `CAP-` and `REQ-` are PRD identifiers; `PDI-` are privacy inventory rows; `THR-` and `PRQ-` are the threat model's; `PPRQ-` are the privacy analysis proposals. `PRQ-` and `PPRQ-` are proposals, not requirements.

| TBL | CAP | REQ | PDI | THR | PRQ / PPRQ |
|---|---|---|---|---|---|
| `TBL-001` | `CAP-01` | `REQ-001` to `REQ-004`, `REQ-079` | `PDI-01` | `THR-020`, `THR-027` | `PRQ-14`, `PRQ-18` |
| `TBL-002` | `CAP-01` | `REQ-003`, `REQ-040` | `PDI-01` | `THR-025` | `PRQ-16`, `PPRQ-01` |
| `TBL-003` | `CAP-01` | `REQ-004`, `REQ-020` | `PDI-01` | `THR-034` | `PPRQ-21` |
| `TBL-004` | `CAP-03` | `REQ-006`, `REQ-009`, `REQ-017` | `PDI-02`, `PDI-04` | `THR-007`, `THR-008` | `PRQ-06`, `PRQ-08`, `PPRQ-11` |
| `TBL-005` | `CAP-03` | `REQ-005`, `REQ-043` | `PDI-02` | `THR-013` | `PRQ-11`, `PPRQ-11` |
| `TBL-006` | `CAP-02` | `REQ-015` | `PDI-02` | `THR-024` | `PPRQ-01` |
| `TBL-007` | `CAP-03` | `REQ-010`, `REQ-011` | `PDI-03` | `THR-014`, `THR-053` | `PRQ-12`, `PRQ-32` |
| `TBL-008` | `CAP-03` | `REQ-008`, `REQ-084` | `PDI-03` | `THR-012`, `THR-054` | `PRQ-10`, `PRQ-33` |
| `TBL-009` | `CAP-03` | `REQ-008` | `PDI-03` | `THR-012` | `PRQ-10` |
| `TBL-010` | `CAP-03` | `REQ-008` | `PDI-04` | `THR-012` | `PRQ-10` |
| `TBL-011` | `CAP-03` | `REQ-005` to `REQ-007`, `REQ-011`, `REQ-051` | `PDI-04` | `THR-011`, `THR-030` | `PRQ-09` |
| `TBL-012` | `CAP-03` | `REQ-012` to `REQ-014`, `REQ-051` | `PDI-07` | `THR-015` to `THR-018` | `PRQ-13` |
| `TBL-013` | `CAP-03` | `REQ-012`, `REQ-025`, `REQ-051` | `PDI-07` | `THR-017` | `PRQ-13` |
| `TBL-014` | `CAP-03` | `REQ-006` | `PDI-06` | `THR-012` | `PRQ-10` |
| `TBL-015` | `CAP-03` | `REQ-017` | `PDI-06` | `THR-012` | `PPRQ-21` |
| `TBL-016` | `CAP-03` | `REQ-084` | `PDI-05` | `THR-019` | `PRQ-23` |
| `TBL-017` | `CAP-03` | `REQ-084` | `PDI-05` | `THR-019`, `THR-040` | `PRQ-23`, `PRQ-33` |
| `TBL-018` | `CAP-03` | `REQ-016`, `REQ-025` | n/a | `THR-028` | `PRQ-14`, `PRQ-21` |
| `TBL-019` | `CAP-03` | `REQ-016`, `REQ-017` | `PDI-02` | `THR-029` | `PRQ-19` |
| `TBL-020` | `CAP-03` | `REQ-016`, `REQ-017` | `PDI-02` | `THR-029` | `PRQ-19` |
| `TBL-021` | `CAP-03` | `REQ-017`, `REQ-006` | `PDI-02` | `THR-029`, `THR-030` | `PRQ-19` |
| `TBL-022` | `CAP-03` | `REQ-018` | `PDI-02` | `THR-029` | `PRQ-19` |
| `TBL-023` | `CAP-03` | `REQ-017` | `PDI-02` | `THR-029` | none |
| `TBL-024` | `CAP-03` | `REQ-016` | `PDI-02` | `THR-028` | none |
| `TBL-025` | `CAP-03` | `REQ-018` | n/a | `THR-029` | none |
| `TBL-026` | `CAP-04` | `REQ-025` | n/a | `THR-028`, `THR-032` | none |
| `TBL-027` | `CAP-04` | `REQ-019`, `REQ-026` | n/a | `THR-028`, `THR-030` | none |
| `TBL-028` | `CAP-04` | `REQ-025`, `REQ-040` | n/a | `THR-025` | `PPRQ-01` |
| `TBL-029` | `CAP-05` | `REQ-020` to `REQ-024` | `PDI-08` | `THR-033`, `THR-034`, `THR-036` | `PRQ-20`, `PRQ-22`, `PPRQ-11` |
| `TBL-030` | `CAP-05` | `REQ-022`, `REQ-023` | `PDI-09` | `THR-035`, `THR-036` | `PRQ-22` |
| `TBL-031` | `PLT` | `REQ-078` | n/a | `THR-059` | none |
| `TBL-032` | `CAP-06` | `REQ-033` to `REQ-035` | `PDI-10` | `THR-038`, `THR-039` | none |
| `TBL-033` | `CAP-06` | `REQ-034`, `REQ-035` | `PDI-10` | `THR-038` | none |
| `TBL-034` | `CAP-06` | `REQ-034` | `PDI-10` | `THR-038` | none |
| `TBL-035` | `CAP-06` | `REQ-035`, `REQ-036`, `REQ-037` | `PDI-10` | `THR-026`, `THR-038`, `THR-039` | `PRQ-17` |
| `TBL-036` | `CAP-06` | `REQ-036`, `REQ-076` | `PDI-10` | `THR-038` | none |
| `TBL-037` | `CAP-06` | `REQ-079`, `REQ-082` | n/a | `THR-061` | none |
| `TBL-038` | `CAP-06` | `REQ-038`, `REQ-039` | `PDI-10` | `THR-037` | `PRQ-16` |
| `TBL-039` | `CAP-07` | `REQ-040`, `REQ-041` | n/a | `THR-048` | `PPRQ-01` |
| `TBL-040` | `CAP-07` | `REQ-040` | n/a | `THR-048` | `PPRQ-01`, `PPRQ-20` |
| `TBL-041` | `CAP-07` | `REQ-043`, `REQ-085` | `PDI-11` | `THR-048` | `PRQ-29`, `PPRQ-03`, `PPRQ-04` |
| `TBL-042` | `CAP-07` | `REQ-042` | `PDI-11` | `THR-048` | `PPRQ-05` |
| `TBL-043` | `CAP-07` | `REQ-041` | `PDI-11` | `THR-048` | none |
| `TBL-044` | `CAP-07` | `REQ-044` | `PDI-11` | `THR-057` | `PRQ-35`, `PPRQ-02` |
| `TBL-045` | `CAP-07` | `REQ-044`, `REQ-006` | `PDI-11` | `THR-057` | `PRQ-35` |
| `TBL-046` | `CAP-08` | `REQ-070` | `PDI-12` | `THR-047` | none |
| `TBL-047` | `CAP-08` | `REQ-070`, `REQ-065` | `PDI-12` | `THR-044` | `PRQ-27` |
| `TBL-048` | `CAP-08` | `REQ-070`, `REQ-071` | `PDI-12` | `THR-035` | none |
| `TBL-049` | `CAP-08` | `REQ-069`, `REQ-071` | `PDI-12`, `PDI-19` | `THR-042` | `PPRQ-07` |
| `TBL-050` | `CAP-08` | `REQ-071` | `PDI-12` | `THR-042` | `PRQ-25` |
| `TBL-051` | `CAP-09` | `REQ-045`, `REQ-046` | `PDI-13` | `THR-022`, `THR-023` | `PRQ-15` |
| `TBL-052` | `CAP-10` | `REQ-047`, `REQ-052`, `REQ-053` | `PDI-14` | `THR-041` | `PRQ-24`, `PPRQ-18` |
| `TBL-053` | `CAP-10` | `REQ-053` | `PDI-14` | `THR-041` | `PRQ-24` |
| `TBL-054` | `CAP-10` | `REQ-047`, `REQ-054` | `PDI-14` | `THR-027` | `PRQ-18` |
| `TBL-055` | `CAP-11` | `REQ-047`, `REQ-055` to `REQ-057` | `PDI-15` | `THR-002`, `THR-047` | `PRQ-02` |
| `TBL-056` | `CAP-11` | `REQ-055` | `PDI-15` | `THR-047` | none |
| `TBL-057` to `TBL-061` | `CAP-11` | `REQ-047`, `REQ-056` | `PDI-15` | `THR-047` | none |
| `TBL-062` | `CAP-12` | `REQ-047`, `REQ-060`, `REQ-061` | `PDI-16` | `THR-001` | `PRQ-01` |
| `TBL-063` | `CAP-12` | `REQ-061` | `PDI-16` | `THR-001` | `PRQ-01` |
| `TBL-064` | `CAP-12` | `REQ-061` | `PDI-16` | `THR-045` | `PPRQ-19` |
| `TBL-065` | `CAP-13` | `REQ-047`, `REQ-057`, `REQ-058`, `REQ-059` | `PDI-17` | `THR-025`, `THR-046` | `PRQ-16`, `PRQ-28` |
| `TBL-066`, `TBL-067` | `CAP-13` | `REQ-058`, `REQ-059` | `PDI-17` | `THR-046` | `PRQ-28` |
| `TBL-068` | `CAP-13` | `REQ-027` | `PDI-17` | `THR-046` | `PPRQ-19` |
| `TBL-069` | `CAP-14` | `REQ-065` to `REQ-069` | `PDI-19` | `THR-043`, `THR-044` | `PPRQ-06`, `PPRQ-07` |
| `TBL-070` | `CAP-14` | `REQ-067`, `REQ-069` | `PDI-19` | `THR-043` | `PRQ-26` |
| `TBL-071` | `CAP-14` | `REQ-065`, `REQ-066` | `PDI-21` | `THR-044` | `PRQ-27`, `PPRQ-08` |
| `TBL-072` | `CAP-15` | `REQ-047`, `REQ-060` | `PDI-18` | `THR-001` | none |
| `TBL-073` | `CAP-16` | `REQ-062`, `REQ-063`, `REQ-064` | `PDI-20` | `THR-045` | `PPRQ-09` |
| `TBL-074` | `CAP-16` | `REQ-062`, `REQ-063` | `PDI-20` | `THR-045` | `PPRQ-09`, `PPRQ-10` |
| `TBL-075` | `CAP-09` | `REQ-045`, `REQ-046` | `PDI-13` | `THR-022`, `THR-023` | `PRQ-15` |
| `TBL-076` | `CAP-01` | `REQ-003`, `REQ-004`, `REQ-083` | n/a | `THR-034`, `THR-063` | `PRQ-21`, `PPRQ-16` |
| `TBL-077` | `CAP-01` to `CAP-16` | `REQ-009`, `REQ-063`, `REQ-064`, `REQ-066` | `PDI-21` | `THR-005`, `THR-007`, `THR-008`, `THR-027`, `THR-044` | `PRQ-07`, `PRQ-18`, `PRQ-27`, `PPRQ-08` |
| `TBL-078` | `CAP-07` | `REQ-043`, `REQ-085` | `PDI-11` | `THR-048` | `PRQ-29`, `PPRQ-03` |

Requirements with **no table** because they are behaviour, not data: `REQ-016` (chokepoint, partly `TBL-018`), `REQ-027` (redaction), `REQ-028` to `REQ-032`, `REQ-048` to `REQ-050` (contract) and `REQ-047`, `REQ-051` for the behaviour of the consumed paths (their stored fields are traced in the rows above since v0.4.0), `REQ-072` to `REQ-077` (service levels), `REQ-080` to `REQ-083` (migration and operator tooling; `REQ-083` is partly served by `TBL-076`). Per [PRD §12](../product/AWBMS-PRD.md#12-traceability) the `TBL-` column of the matrix there is filled from this section; this draft does not edit the PRD.

## 8. Alignment with the later AWCMS security migrations

`[C]` The delta research reports security-relevant AWCMS migrations after the pin (delta §9.4: names and header comments only; the SQL bodies were not read). AWBMS does not copy them (`AD-01`), but a native schema should be **at least as strict**. `[R]` mapping, with the status of the evidence:

| Upstream change `[C]` (header-level) | AWBMS proposal | Where |
|---|---|---|
| Audit events append-only for the runtime role (`sql/408`, `sql/409`) | Append-only from the first migration; deletion only through the retention policy | [section 3.4](#34-audit-is-append-only), `TBL-029` |
| Worker and setup roles must not read credential columns; a table-level grant had leaked a later column (`sql/304`, `sql/310`) | Credential tables with no worker grant; catalogue check on table-level grants | [section 3.5](#35-credential-columns) |
| Idempotency key includes the actor (`sql/256`), worker purge grant (`sql/276`) | Actor in the key; purge under the retention policy | [section 3.6](#36-idempotency-key), `TBL-038` |
| MFA pending-factor binding and enrolment grant origin; MFA factor is principal-global (`sql/260`, `sql/261`, `sql/262`) | `enrolment_session_id`; principal is tenant-scoped under the recommended option, so the cross-tenant exemption problem does not arise. **Under option A2 (global principal) it returns** | `TBL-008`, group A |
| `search_path` pinned on trigger functions (`sql/296`) | Every function and trigger declares `SET search_path`; checked with the catalogue gate | [section 3.2](#32-database-roles-and-grants) (a rule to carry into step 7, not a column) |
| Sensitive read windows (`sql/224`, header-level only) | Not modelled; meaning unknown | group D |

These are the same invariants that make parity tests derived from `v10.1.0` possibly encode behaviour upstream has since corrected on purpose (delta §9.5). [ADR-0012](../adr/0012-keep-vg-01-pin-and-refresh-to-release-tag-before-vg-05.md) keeps the pin until the refresh before `VG-05`; this document is therefore revised after that refresh.

## 9. Assumptions

| # | Assumption `[A]` | If false |
|---|---|---|
| 1 | The tenant is the isolation unit and a person's account in two tenants is two principals (`AS-05`) | Group A option A2 applies and `TBL-004` to `TBL-017` gain a global person table |
| 2 | Every request asserts its tenant (host, verified origin, or credential-bound) before any credential lookup, so no lookup by token hash alone across tenants is needed (`REQ-014`, `REQ-045`) | A global credential lookup table is required and enters the allow-list |
| 3 | One site per tenant for the consumed surface (`TBL-072` has a tenant key); the PRD's "1 to 3 sites per tenant" ([PRD §8](../product/AWBMS-PRD.md#8-capacity-assumptions)) means several domains, not several profiles | A `sites` table is added and domains, profile and search settings gain a `site_id` |
| 4 | A browser origin is `https://` plus a verified hostname; no separate origin table | An origin table is added (`TBL-051` split) |
| 5 | The mapping of legacy tables to module owners by name family is correct (`modules.json` lists descriptors, not tables) | Owners change; no column changes |
| 6 | `purge_after` plus a partial index is cheap enough at the capacity of PRD §8, and the restrictive hold policy is cheap on bulk purge | `VG-09` shows otherwise; fall back to application-checked holds plus a trigger |
| 7 | `lifecycle_runs` and `subject_requests` records follow `RC-19` (two years after closure); the schedule has no row for run records | Counsel or the owner sets another period |
| 8 | Hashes of session and machine-credential tokens can be plain SHA-256 (256-bit random tokens); human-chosen or low-entropy inputs (recovery codes, newsletter tokens, addresses) use a keyed hash | Algorithms change; columns do not |
| 9 | The per-tenant claim loop of [section 3.9](#39-two-cross-tenant-read-needs) meets the dispatch lag of `REQ-034` at 25 to 100 tenants | A global work index (group C option C2) is needed |
| 10 | Counts and sizes in `PRD §8` hold; no table is partitioned in v1 except possibly the two append-only stores (group B) | Partitioning is added with `VG-09` evidence |
| 11 | Platform-scope audit rows (operator actions on global tables) live in a reserved platform tenant, a `tenants` row with `kind = 'platform'`, so that the audit store stays single (ADR-0015 group B) | A separate global audit store is needed and enters the allow-list |
| 12 | Operator identity is an individual PostgreSQL login, and `session_user` cannot be changed by an unprivileged session (matrix assumption 6) | Attribution falls back to a context setting and loses its integrity (matrix `AZV-40`) |
| 13 | An unlogged `rate_counters` is acceptable: counters are lost on a crash, and short windows bound that loss (step 7 specification `SA-06`) | A logged table with its write cost, or another store (`VG-09`) |
| 14 | The consumed `ComposedSiteIdentity.organizationName` is `site_profiles.organisation_name`, and only the two media references of the discovery half are new columns of `TBL-062` (`F8-05`) | `TBL-062` gains its own organisation name and the composed read merges two names |
| 15 | `PortableTextNode`, `BlogContentBlock` and the other nested shapes are stored as `jsonb` and validated by the contract schema at write, not by columns (`F8-03`) | A relational block table is added (a larger change, not needed by any gate) |

## 10. Open items and owner decisions

These are options with a recommendation `[R]`; the owner decides, through the orchestrator's standard dialog (AGENTS.md, item 15). **Nothing below is decided, and no table above is approved by being listed.** The 11 criteria are those of the execution standard: advantages and disadvantages, security, performance, maintainability, scalability, accessibility, SEO impact, UI/UX, compatibility, operational complexity and long-term implications. Accessibility, SEO and UI/UX are marked n/a where a choice is invisible to every consumer (ADR-0013 makes all v1 slices contract-only).

### 10.1 Group A — identity model

| Option | Description |
|---|---|
| **A1 (recommended)** | A principal belongs to one tenant; a person in two tenants has two principals; no global identity table. Identity data is split: `principals` (opaque), `principal_logins`, `profiles` |
| A2 | AWCMS parity: a global person (principal) plus a per-tenant account; MFA factors are principal-global |
| A3 | A1 plus a global `operator_principals` table for platform operators (an addition, not an alternative) |

| Criterion | A1 | A2 |
|---|---|---|
| Pros and cons | Simple isolation; the same person enrols MFA per tenant | One MFA and SSO identity across tenants; a global table |
| Security | No global identity data; `REQ-001` holds by construction | Needs the cross-tenant MFA exemption fixed upstream (`sql/261`) |
| Performance | One tenant fenced lookup | Extra global lookup per sign-in |
| Maintainability | One rule for every table | Global-table exceptions grow |
| Scalability | Per-tenant tables partition naturally later | Global table is a shared hot spot |
| Accessibility, SEO | n/a | n/a |
| UI/UX | Repeated sign-in and MFA setup per tenant for multi-tenant staff | Smoother for multi-tenant staff |
| Compatibility | Migration must map one legacy person to several principals | Closer to legacy shape |
| Operational complexity | Lower | Higher (global-table governance) |
| Long-term | Hard to change to A2 later without merging identities | Can narrow to A1 only by splitting |

Operator identities (A3): `PRQ-21` requires individual attribution of operator access. Decided in [ADR-0015](../adr/0015-step-6-authorization-decisions.md) group B: no operator identity table, but one global grants table, `operator_access_grants` (`TBL-076`), naming an individual PostgreSQL login checked with `session_user`. Also decided in [ADR-0014](../adr/0014-step-5-data-model-decisions.md) group A: `awbms_owner` as a separate `NOLOGIN` owner role (an addition to the four roles of Blueprint §12, because `awbms_migrator` should not own data objects) and time-ordered uuid identifiers, subject to `VG-09`; [ADR-0016](../adr/0016-step-7-algorithm-decisions.md) group C-2 adds the sixth role `awbms_importer`.

### 10.2 Group B — retention mechanism and the audit store

| Option | Description |
|---|---|
| **B1 (recommended)** | Hybrid of [section 3.7](#37-retention-and-legal-hold): global registry plus `purge_after` columns plus restrictive hold policy on `DELETE` |
| B2 | Policy only: no per-row column; the job computes expiry from trigger columns and the registry |
| B3 | A `retention_class` column on every row, resolved at purge |

| Criterion | B1 | B2 | B3 |
|---|---|---|---|
| Pros and cons | Cheap indexed purge; explicit and auditable per row | No extra column; every purge scans trigger columns | Per-row class; large storage cost |
| Security | Hold enforced in the database | Hold enforced only in the job | Same as B1 if policy added |
| Performance | Partial index on `purge_after` | Needs an index per trigger column | Needs join to resolve period |
| Maintainability | Period change needs a recompute job | Period change is free | Class change is a rewrite |
| Scalability | Good | Weaker on the two large stores | Weakest |
| Accessibility, SEO, UI/UX | n/a | n/a | n/a |
| Compatibility | New schema, no legacy dependency | same | same |
| Operational complexity | Medium | Low | High |
| Long-term | Matches "retention as a column" in the lifecycle standard | May need columns later anyway | Duplicates the registry |

Sub-decisions for the same group: (i) whether `audit_events` and `visit_events` are time-partitioned and disposed of by partition drop, which cannot honour a hold on a subset of rows (recommend partition by month with row-level holds handled by keeping the partition until the hold is released; evidence at `VG-09`); (ii) whether to add a hash chain and an export outside the failure domain (`PRQ-20`, Should; recommend deciding with the audit export design, not in step 5); (iii) whether an erasure-ledger copy must exist outside the restorable database (recommend yes, since `RC-20` must outlive restores).

### 10.3 Group C — the two cross-tenant read paths and global tables

| Option | Description |
|---|---|
| **C1 (recommended)** | Host lookup by a second, permissive `SELECT` policy on `tenant_domains`, whose fence covers `INSERT`, `UPDATE`, `DELETE` only and whose non-lookup columns are in a fenced child table (the mechanism as corrected by ADR-0015; ADR-0014 had a column-limited second policy); worker claims per tenant; keep `recipient_send_guard` as the single global personal-data table |
| C2 | Global projection tables: `domain_routes` (hostname to tenant) and a global work index, both written by the owning module |
| C3 | Definer functions for host lookup and tenant discovery |

| Criterion | C1 | C2 | C3 |
|---|---|---|---|
| Pros and cons | No new global table; loop per tenant | Single-query lookups; two more global tables | Fast; privilege boundary in code |
| Security | No bypass; lookup exposes only verified hostname to tenant | Global writable data needs its own fence | Contradicts `PRQ-14` unless each function is reviewed |
| Performance | One claim query per tenant per cycle | Lowest | Low |
| Maintainability | Rule-based | Two projections to keep in sync with sources | Functions are code outside the schema model |
| Scalability | Adequate to about 100 tenants `[A]` | Better at large tenant counts | Better |
| Accessibility, SEO, UI/UX | n/a | n/a | n/a |
| Compatibility | Fine | Fine | Fine |
| Operational complexity | Lowest | Medium | Medium |
| Long-term | Revisit if sharding or dedicated deployments become the norm (would reopen the answer recorded when `OD-05` was closed by ADR-0008) | Easier to shard around | Hardest to audit |

v0.2.0: [ADR-0015](../adr/0015-step-6-authorization-decisions.md) supersedes **the mechanism** of the option the owner chose in ADR-0014 (C1) after the probe it records showed the second policy denies the lookup under a fence for all commands and leaks non-lookup columns; the direction (no definer functions, per-tenant worker claims, `recipient_send_guard` kept) is unchanged.

Also in this group: whether `recipient_send_guard` (`PRQ-27`) stays in v1; the alternative is the per-tenant cooldown from `confirmation_sent_at` only, which leaves a victim address mail-bombable through many tenants (`THR-044`).

### 10.4 Group D — personal-data columns and scope

| Option | Description |
|---|---|
| **D1 (recommended)** | Accept the proposed columns: no consent address hash; analytics event allow-list with no visitor key; raw search query text for the `RC-22` period; provisional tables (`TBL-016`, `TBL-017`, `TBL-071`) kept pending `OQ-01` and group C; legacy families not modelled until answered |
| D2 | Keep legacy fields for parity: `consent_ip_hash`, a visitor session table with a within-site key |
| D3 | Remove the provisional tables now and re-add them by a later decision |

| Criterion | D1 | D2 | D3 |
|---|---|---|---|
| Pros and cons | Least personal data; model may need a field added later | Parity; more personal data | Smallest model; later rework |
| Security / privacy | Best (`PPRQ-06`, `PPRQ-09`, `REQ-063`) | Pseudonymous data persists (consent hash needs `OQP-06`; a visitor key conflicts with `PPRQ-09`, `REQ-063`) | Same as D1 |
| Performance | n/a | n/a | n/a |
| Maintainability | Fewer columns to protect | More | Fewest |
| Scalability | n/a | n/a | n/a |
| Accessibility, SEO, UI/UX | n/a | n/a | n/a |
| Compatibility | Frozen consumer paths unchanged (`REQ-047`) | Same | Same |
| Operational complexity | Low | Higher | Lowest |
| Long-term | Reversible by adding a column | Hard to remove once collected | Reversible |

Questions for the owner or counsel that this group depends on, none answered here: the lawful basis for analytics (`OQP-05`), whether a hashed address is acceptable as consent proof (`OQP-06`), and the columns of the unknown legacy tables (`OQP-10`), which can only be answered from the live schema. Also open and not blocking this draft: whether plans, entitlements, partners, blog institutions, archive manifests and campaign sending (`REQ-069` implies mailing) are in v1 (the scope question in group D, see [section 6](#6-legacy-coverage)); whether a migration id map belongs in the schema or in migration tooling (recommend tooling, destroyed after the wave per `PPRQ-13`).

### 10.5 What this draft does not change

No PRD row, ADR, register, gate, threat-model or privacy-analysis entry is edited. Documents that will need an update **if** the owner approves this draft are listed to the orchestrator in the delivery report, not changed here.

### 10.6 Questions carried to step 7 and deferred corrections

Points of [matrix §12](../security/AWBMS-AUTHORIZATION-MATRIX.md#12-points-where-the-step-5-draft-needs-correction) that the owner did **not** approve for this revision (ADR-0015, "Step 5 draft"), and consequences that the corrections leave open. None is decided here `[O]`.

| # | Open question | Source | To be settled at |
|---|---|---|---|
| 1 | **Answered in v0.3.0.** A provider callback (`TBL-050`) carries no tenant context either; [ADR-0016](../adr/0016-step-7-algorithm-decisions.md) group C-1 chose a stateless per-tenant callback path segment protected by a MAC (`ALG-20`): no table and no third cross-tenant read ([section 3.9](#39-two-cross-tenant-read-needs)) | `F-13` | Closed by ADR-0016 |
| 2 | **Answered in v0.3.0.** The database role that imports AWCMS data (`REQ-078`): [ADR-0016](../adr/0016-step-7-algorithm-decisions.md) group C-2 chose a dedicated sixth role `awbms_importer` with a per-wave login, `INSERT` only, under the tenant fence and an `OA-09` grant ([section 3.2](#32-database-roles-and-grants), `ALG-22`) | `F-14` | Closed by ADR-0016 |
| 3 | **Answered in v0.3.0.** The reader of an offboarding tenant for the `PPRQ-17` export: [ADR-0016](../adr/0016-step-7-algorithm-decisions.md) group C-3 chose the worker, tenant-bound and exempt from `FS` by design, with the export grants of the registry; administrators receive a single-use link; no operator reads content ([section 3.2](#32-database-roles-and-grants), `ALG-21`). v0.4.0: the link is a pre-signed object-store URL and no AWBMS route serves it (`F8-13`) | `F-16` | Closed by ADR-0016 |
| 4 | Who is the author of a write by a machine credential (`author_principal_id`, `uploaded_by_principal_id` are `NOT NULL` references to principals)? Until a write-capable consumer is needed, `MC-W` is limited to scopes without ownership | `F-12` (approved; the correction is conditional) | When a write-capable consumer is first needed |
| 5 | **Answered in v0.3.0.** A hold placed by subject and not expanded does not block a delete in the database: [ADR-0016](../adr/0016-step-7-algorithm-decisions.md) group D chose the layered guard with an expansion job, a refresh job and a purge that refuses a stale expansion ([section 3.7](#37-retention-and-legal-hold), `ALG-15`) | `F-10` | Closed by ADR-0016 |
| 6 | Retention of `operator_access_grants` rows (`TBL-076`, `RC-00` provisionally): the privacy schedule has no row for operator grants | `F-05` | Owner and counsel (privacy schedule) |
| 7 | The spike fixture casts the tenant setting from text identifiers; revise it to `uuid` before the cast of [section 3.3](#33-tenant-fence) is relied on (`AZV-01`). This document does not edit the fixture | `F-15` | Before gate 9 work relies on it |
| 8 | At most one `tenants` row with `kind = 'platform'`: a partial unique index, and who may create it | `F-05` | Step 7 |
| 9 | Blog institutions: the consumed `BlogPost.institutionIds` is returned as `[]` because `blog_institutions` and `blog_post_institutions` are not modelled; whether they are v1 is group D (`PDI-15`) `[O]` | `F8-03` | Owner, group D |
| 10 | Menu items of `link_type = 'page'` carry `target_page_id` with no foreign key, because pages (`blog_pages`) are not modelled `[O]` | `F8-05` | Owner, group D |
| 11 | The job that moves a `scheduled` post to `published` and a post past `unpublish_at` to `archived` is not specified by step 7; it must emit the publication events of the AsyncAPI file (`blog.post.published`, `blog.post.unpublished`, `F8-12`) and honour `REQ-057` `[O]` | `F8-03` | Step 9, with the content slice |
| 12 | Whether a `published` post of `visibility` `private` or `unlisted` is returned to a consumer read: the `PUB` predicate of the matrix tests status and liveness only, and `visibility` is returned as data `[O]` | `F8-03` | Owner, with the consumer inventory (`SC-2`) |
| 13 | Whether the rotation of a broker credential `MC-B` may re-bind the live sessions it issued to its successor, or ends them at the revocation of the predecessor (the literal reading of the same `MC-B`, `RR-03`) **Decided by ADR-0022 point 4: the sessions end with the credential** `[D]` | `RR-03` | Owner, before the first consumer rotates a broker credential |
| 14 | Whether the purposes `newsletter` and `system` (the unsubscribe link of a newsletter, the export link) also need `template.manage-security`; the three security purposes are those whose message carries a one-time token or a bearer link of the sign-in, invitation or consent flow (`RR-02`) **Decided by ADR-0022 point 5: no, the three purposes stay** `[D]` | `RR-02` | Owner, with the wave 2 detailing of `CAP-08` |

## 11. Changes in v0.2.0

`[R]` The owner chose on 2026-12-08 to apply `F-01`…`F-12` and `F-15` of [matrix §12](../security/AWBMS-AUTHORIZATION-MATRIX.md#12-points-where-the-step-5-draft-needs-correction) (recorded in [ADR-0015](../adr/0015-step-6-authorization-decisions.md)). `F-13`, `F-14` and `F-16` are not applied ([section 10.6](#106-questions-carried-to-step-7-and-deferred-corrections)). No `TBL-` identifier was renumbered; `TBL-075` and `TBL-076` are new.

| Point | What changed | Where |
|---|---|---|
| `F-01` | Fence and active-tenant test on `TBL-051` declared for `INSERT`, `UPDATE`, `DELETE` only; two permissive `SELECT` policies; the probe is cited | [3.3](#33-tenant-fence), [3.9](#39-two-cross-tenant-read-needs), `TBL-051`, [10.3](#103-group-c--the-two-cross-tenant-read-paths-and-global-tables) |
| `F-02` | `verification_method`, `verification_challenge`, `last_checked_at`, `is_primary` moved to the new `TBL-075` `tenant_domain_details`; option C1 kept | [3.9](#39-two-cross-tenant-read-needs), [4.5](#45-content-domains-media-blog-seo-and-search), `TBL-051`, `TBL-075`, [6](#6-legacy-coverage), [7](#7-traceability) |
| `F-03` | `awbms_operator` has narrow grants and grant-tested policies and **no functions**; "named functions only" removed | [3.2](#32-database-roles-and-grants), [3.8](#38-global-tables-and-the-allow-list), `TBL-001`, `TBL-037` |
| `F-04` | `awbms_operator` added to the fence roles | [3.3](#33-tenant-fence) |
| `F-05` | Allow-list is nine: new global `TBL-076` `operator_access_grants` (`OPT-01` in the matrix); `tenants.kind` (`customer`, `platform`) | [3.8](#38-global-tables-and-the-allow-list), [4.2](#42-kernel-access-modules-and-audit), `TBL-001`, `TBL-076`, [9](#9-assumptions) |
| `F-06` | `permissions.high_impact boolean` | `TBL-018` |
| `F-07` | The writer of `TBL-003` is `awbms_operator`, in the transaction of the status change; `awbms_app` has `SELECT` only | `TBL-003` |
| `F-08` | Worker on credential tables: `DELETE` plus `SELECT` of `tenant_id`, `id`, `purge_after` only; no grant on an `S` column | [3.2](#32-database-roles-and-grants), [3.5](#35-credential-columns) |
| `F-09` | `verified_by_principal_id` (`TBL-041`), `released_by_principal_id` (`TBL-042`), `sod_rules.is_system` (`TBL-025`), approval columns for a write-scope credential (`TBL-012`, for `SOD-02`) | `TBL-012`, `TBL-025`, `TBL-041`, `TBL-042` |
| `F-10` | Visibility consequence of the hold lookup stated; hold by table and row, expanded from the subject; natural-key tables held through the parent; `TBL-042` readable by every actor of the tenant and its `CHECK` relaxed | [3.7](#37-retention-and-legal-hold), `TBL-042` |
| `F-11` | `TBL-036` is not append-only: one `UPDATE` of `finished_at`, `outcome`, `error_code` | `TBL-036` |
| `F-12` | The `NOT NULL` principal references are kept and the limit on `MC-W` is stated; the decision about machine authorship is deferred | `TBL-052`, `TBL-055`, `TBL-056`, [10.6](#106-questions-carried-to-step-7-and-deferred-corrections) |
| `F-15` | The illustration of the fence states that the spike fixture does not exercise the `uuid` cast and must be revised before the cast is relied on | [3.3](#33-tenant-fence), [10.6](#106-questions-carried-to-step-7-and-deferred-corrections) |
| (consequence) | Counts 74 to 76 tables, 66 to 67 tenant-scoped, 8 to 9 global; ADR-0015 group C mechanism recorded | Header, [1](#1-purpose-scope-and-limits), [3.8](#38-global-tables-and-the-allow-list), [10](#10-open-items-and-owner-decisions) |

## 12. Changes in v0.3.0

`[R]` The owner chose on 2026-12-08 to apply the findings `X-01`…`X-22` of [§10 of the step 7 algorithm specification](../specs/AWBMS-ALGORITHM-SPECIFICATION.md#10-findings-on-other-documents) in one alignment change, and [ADR-0016](../adr/0016-step-7-algorithm-decisions.md) records the new objects. No `TBL-` identifier was renumbered; `TBL-077` is new. Changes to the PRD, the Master Blueprint and the threat model are **not** made here; they are collected in the [revision proposals](../product/AWBMS-REVISION-PROPOSALS-2026-12-08.md). A finding that targets only another document is listed as "no ERD change".

| Finding | Status | What changed | Where |
|---|---|---|---|
| `X-01` | Applied as a note; Blueprint §12 and validation §11.3 are **not** edited | The order of effects states that the identify step of an authenticated request is a separate short transaction; the reword of the Blueprint is a proposal | [3.10](#310-order-of-effects-in-a-request-transaction) |
| `X-02` | Applied | New global table `TBL-077` `rate_counters` (unlogged), the tenth on the allow-list; retention class `RC-29`; the amendment of ADR-0011 for `EC-A` is not made here | [1](#1-purpose-scope-and-limits), [2.3](#23-retention-classes), [3.8](#38-global-tables-and-the-allow-list), [4.3](#43-runtime-outbox-jobs-and-idempotency), [5.5](#55-runtime--outbox-jobs-and-idempotency-cap-06), `TBL-077`, [6](#6-legacy-coverage), [7](#7-traceability), [9](#9-assumptions) |
| `X-03` | Applied | `occurred_at DEFAULT clock_timestamp()` on `TBL-029` and `TBL-032`; identity column `seq` on `TBL-032` | `TBL-029`, `TBL-032` |
| `X-04` | Applied as stated behaviour; the PRD wording of `REQ-020` and `REQ-022` is **not** edited | Authentication failures are counted and alerted; rows for locks, successes and changes | [3.4](#34-audit-is-append-only) |
| `X-05` | Applied | `locked` is administrative, `locked_until` is the timed lock | `TBL-004` |
| `X-06` | Applied as a note; **no column added** | The credential epoch is derived from `authenticated_at` and `password_changed_at`; an explicit counter is the `VG-09` fallback `[O]` | `TBL-011` |
| `X-07` | Applied | Column-level `UPDATE` grants of `awbms_app` for rotation and revocation | `TBL-011` |
| `X-08` | Applied | Broker class `MC-B` and key `session.broker`: `allowed_cidrs` required, constraint trigger on `TBL-013`, no cookie in AWBMS | `TBL-012`, `TBL-013`, [6](#6-legacy-coverage) |
| `X-09` | Applied as a note; the PRD scenario of `REQ-014` is **not** edited | The mismatch denial is audited under the asserted tenant | `TBL-012` |
| `X-10` | **Not applied** in v0.3.0; answered in v0.3.1 ([ADR-0017](../adr/0017-revisions-after-steps-5-to-7.md), option 1: no networks stored) | Alerting on use from a new network needs stored sources; metrics-only or a bounded column is an owner choice (`SO-12`). The ERD keeps no network address and notes the open item | `TBL-012` |
| `X-11` | Applied | `grant_request_id` is also `NULL` for direct grants of non-privileged roles | `TBL-021` |
| `X-12` | Applied | The approver of a grant may not be its target | `TBL-022` |
| `X-13` | Applied | Partial unique index on `(tenant_id, queue, idempotency_ref)` for `queued` and `running` rows | `TBL-035` |
| `X-14` | Applied as documentation; validation §15 and §16 are **not** edited | Execution is unordered, consumers compare versions; no job ordering key | `TBL-032` |
| `X-15` | Applied as a note; the PRD wording of `REQ-036` is **not** edited | "Once in effect", with the provider-side idempotency token | `TBL-035` |
| `X-16` | Applied | `failed` is the no-retry terminal state | `TBL-035` |
| `X-17` | Applied | `verification_method` and restriction columns on `TBL-041`; token kind `subject_verify` and `subject_request_id` on `TBL-070` | `TBL-041`, `TBL-070` |
| `X-18` | Applied | `hostname` unique among `verified` rows; pending claims expire | [3.9](#39-two-cross-tenant-read-needs), `TBL-051` |
| `X-19` | No ERD change | The finding concerns the operator classes of matrix §3.5 | matrix v0.2.0 |
| `X-20` | Applied | `SOD-08` stored expanded, one row per pair | `TBL-025` |
| `X-21` | Applied | Six database roles; `awbms_importer`; export grants of the worker; fence roles | [1](#1-purpose-scope-and-limits), [3.2](#32-database-roles-and-grants), [3.3](#33-tenant-fence), [3.8](#38-global-tables-and-the-allow-list), `TBL-076` |
| `X-22` | No ERD change (threat-model `PRQ-09`); the legacy coverage of the handoff families is updated | `session_handoff_codes` and `bff_clients` are not needed under the broker | [6](#6-legacy-coverage) |
| ADR-0016 group D | Applied | Layered subject hold: `lifecycle_runs.run_kind` gains `hold_expand`, `hold_refresh` and a `legal_hold_id` column | [3.7](#37-retention-and-legal-hold), `TBL-042`, `TBL-043` |
| ADR-0016 groups C-1, C-3 | Applied | The provider callback is not a cross-tenant read (no table); the worker reads an offboarding tenant for the export | [3.2](#32-database-roles-and-grants), [3.9](#39-two-cross-tenant-read-needs), [10.6](#106-questions-carried-to-step-7-and-deferred-corrections) |
| (consequence) | Applied | Counts 76 to 77 tables, 19 to 20 runtime, 9 to 10 global, 5 to 6 database roles; items 1, 2, 3 and 5 of §10.6 marked answered; `awbms_owner` and the identifier scheme marked as decided by ADR-0014 in §3.2 and §10.1 | Header, [1](#1-purpose-scope-and-limits), [10.1](#101-group-a--identity-model), [10.6](#106-questions-carried-to-step-7-and-deferred-corrections) |

## 13. Changes in v0.4.0

`[R]` The owner chose on 2026-12-08 to apply the findings `F8-01`…`F8-14` of [§13 of the step 8 contracts document](../specs/AWBMS-CONTRACTS-STEP-8.md#13-findings-on-other-documents) in one alignment change ([ADR-0018](../adr/0018-step-8-contract-decisions.md)). The contract files under `contracts/awbms/` are the source of truth for the consumed shapes (`AD-19`); the ERD was changed to hold them, and no contract file was changed. No `TBL-` identifier was renumbered and **no table was added**: every missing field fits a column of an existing table. Changes to the PRD (`F8-06`, `F8-07`, `F8-09`) are not made here; they are collected in the [revision proposals](../product/AWBMS-REVISION-PROPOSALS-2026-12-08.md) (`RVP-14`…`RVP-16`).

| Finding | Status | What changed | Where |
|---|---|---|---|
| `F8-01` | No ERD change | Concerns validation §21 (layout of the contract files) | validation §21.1, §21.2 |
| `F8-02` | Applied as a correction | The legacy machine token carries the tenant UUID; the `hash_format` text of `TBL-012` says so and no column is added | `TBL-012` |
| `F8-03` | Applied | `blog_posts` gains `content_json`, `body_portable_text`, `content_text`, `visibility`, `version`, `scheduled_at`, `unpublish_at`, `author_byline`, `meta_description`, `canonical_url`, `seo_image_media_id`, `translation_group_id`, `auto_internal_tag_links_disabled`; `status` gains `review` and `scheduled`; `body_format` gains `structured`; term links are `TBL-058`; institution links are returned as `[]` (open, [10.6](#106-questions-carried-to-step-7-and-deferred-corrections) item 9) | `TBL-055`, [6](#6-legacy-coverage), [10.6](#106-questions-carried-to-step-7-and-deferred-corrections) |
| `F8-04` | Applied | `tenantUserId` is `created_by_principal_id` (no column); `machine_credentials.allowed_write_actions` added with its constraint; the shape of a write scope stated | `TBL-012`, `TBL-013` |
| `F8-05` | Applied | `media_objects.width`, `height`; `media_tenant_state.public_origin` nullable; `blog_terms.kind` gains `channel`, `topic`, plus `description`; `blog_menu_items.link_type`, `target_post_id`, `target_page_id`, nullable `target_url`; `blog_widgets.title`, `body_text`, `area` closed set; `site_profiles` gains `site_name`, `tagline`, `copyright_notice`, `whatsapp_number`, `favicon_media_id` and an array default for `social_links`; `seo_settings.organization_logo_media_id`, `default_social_media_id`; `search_documents.source_type` widened to a coded name, `url_path` added | `TBL-052`, `TBL-054`, `TBL-057`, `TBL-060`, `TBL-061`, `TBL-062`, `TBL-065`, `TBL-072` |
| `F8-06` | No ERD change | PRD `REQ-056`; the consumed widgets are active ones only, which `status` already supports | `RVP-14`, `TBL-061` |
| `F8-07` | No ERD change | PRD `REQ-045`; `tenantCode` is not stored (`TBL-073` has no tenant column beyond the standard one) | `RVP-15` |
| `F8-08` | Applied as a note | The meanings of `assurance_level` 0, 1, 2 and their contract names; `0` is observable | `TBL-011` |
| `F8-09` | No ERD change | PRD `REQ-047` | `RVP-16` |
| `F8-10` | No ERD change | `TBL-022` already has `rejected` and `reason_code`; the step is added to `ALG-10` | specification `ALG-10` |
| `F8-11` | No ERD change | The anonymous routes use `TBL-041` and `TBL-070` (`subject_verify`) as before | specification `ALG-17` |
| `F8-12` | No ERD change | The event catalogue is the AsyncAPI file; `TBL-032` is unchanged | specification section 4.7 |
| `F8-13` | Applied as a note | The export link is a pre-signed object-store URL, no AWBMS route | [10.6](#106-questions-carried-to-step-7-and-deferred-corrections) item 3 |
| `F8-14` | No ERD change | A statement about the migration plan | none |
| (consequence) | Applied | Counts unchanged: 77 tables, 67 tenant-scoped, 10 global; open items 9 to 12 added to §10.6; assumptions 14 and 15 added | Header, [9](#9-assumptions), [10.6](#106-questions-carried-to-step-7-and-deferred-corrections) |

### 13.1 Trace of each new column to the contract

`[F]` Each row names the OpenAPI schema and property (file `contracts/awbms/openapi/awbms-api.openapi.yaml`, `components.schemas`) that the column serves. A property that has no column is listed after the table.

| Column | Contract schema and property |
|---|---|
| `machine_credentials.allowed_write_actions` | `MachineCredential.allowedWriteActions`; `IssueMachineCredentialRequest.allowedWriteActions` |
| `media_objects.width`, `media_objects.height` | `ResolvedMediaReference.width`, `ResolvedMediaReference.height` |
| `media_tenant_state.public_origin` (now nullable) | `MediaPublicOrigin.configured`, `MediaPublicOrigin.origin` |
| `blog_posts.content_json` | `BlogPost.contentJson` (`BlogContentJson`, `BlogContentBlock`) |
| `blog_posts.body_portable_text` | `BlogPost.bodyPortableText` (`PortableTextBody`, `PortableTextNode`) |
| `blog_posts.content_text` | `BlogPost.contentText` |
| `blog_posts.status` (widened) | `BlogPost.status`, `BlogPostSummary.status` |
| `blog_posts.visibility` | `BlogPost.visibility`, `BlogPostSummary.visibility` |
| `blog_posts.version` | `BlogPost.version` |
| `blog_posts.scheduled_at`, `blog_posts.unpublish_at` | `BlogPost.scheduledAt`, `BlogPost.unpublishAt` |
| `blog_posts.author_byline` | `BlogPost.authorByline` |
| `blog_posts.meta_description` | `BlogPost.metaDescription` |
| `blog_posts.canonical_url` | `BlogPost.canonicalUrl` |
| `blog_posts.seo_image_media_id` | `BlogPost.seoImageMediaId` |
| `blog_posts.translation_group_id` | `BlogPost.translationGroupId` |
| `blog_posts.auto_internal_tag_links_disabled` | `BlogPost.autoInternalTagLinksDisabled` |
| `blog_terms.kind` (widened), `blog_terms.description` | `BlogTerm.taxonomyType`, `BlogTerm.description` |
| `blog_menu_items.link_type` | `BlogMenuItem.linkType` |
| `blog_menu_items.target_post_id`, `blog_menu_items.target_page_id` | `BlogMenuItem.targetId` |
| `blog_menu_items.target_url` (now nullable) | `BlogMenuItem.url` |
| `blog_widgets.area` (closed set) | `BlogWidget.position` |
| `blog_widgets.title`, `blog_widgets.body_text` | `BlogWidget.title`, `BlogWidget.bodyText` |
| `site_profiles.site_name` | `ComposedSiteIdentity.siteName` |
| `site_profiles.tagline`, `site_profiles.copyright_notice` | `ComposedSiteIdentity.tagline`, `ComposedSiteIdentity.copyrightNotice` |
| `site_profiles.whatsapp_number` | `ComposedSiteIdentity.whatsappNumber` |
| `site_profiles.favicon_media_id` | `ComposedSiteIdentity.faviconMediaId` |
| `site_profiles.social_links` (array default) | `ComposedSiteIdentity.socialLinks`, `SocialProfileLink` |
| `seo_settings.organization_logo_media_id`, `seo_settings.default_social_media_id` | `ComposedSiteIdentity.organizationLogoMediaId`, `ComposedSiteIdentity.defaultSocialMediaId` |
| `search_documents.source_type` (widened), `search_documents.url_path` | `SiteSearchResultItem.resourceType`, `SiteSearchResultItem.url`, `SiteSearchSuggestionItem.resourceType`, `SiteSearchSuggestionItem.url` |

Properties with no column, and why: `BlogPost.institutionIds` (fixed `[]`, institutions not modelled); `BlogPost.termIds` (from `TBL-058`); `BlogPost.authorTenantUserId` and `MachineCredential.tenantUserId`, `MachineCredential.createdByTenantUserId` (the principal references already stored); `BlogMenu.deletedAt` (always `null`); `BlogWidget.isActive` (from `status`); `ResolvedMediaReference.publicUrl` and `MediaPublicOrigin.baseUrl` (derived from `public_origin` and `object_key`); `SiteSearchResultItem.snippet` and `rank` (computed by the query); `SessionIntrospection.assuranceLevel` (from `assurance_level`); `MachineCredential.credentialClass`, `status` and `IssuedMachineCredential.tokenStatus` (derived or response-only); `CollectVisitBeaconRequest.tenantCode` (ignored; the tenant comes from the verified origin).

## 14. Changes in v0.5.0

`[R]` The owner decided on 2026-12-10 ([ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md)) to apply its points 1 to 8 and the findings of the [security and privacy re-review](../security/AWBMS-SECURITY-PRIVACY-REREVIEW.md) that need no further decision in one alignment change (`#134`). `[D]` marks a change that an ADR point decides; `[R]` marks a change that applies a proposed disposition of the re-review. `TBL-078` is added at the end of the numbering and no identifier was renumbered. The contract files, the authorization matrix and the algorithm specification carry the matching changes.

| Item | Status | What changed | Where |
|---|---|---|---|
| `U1` | Applied `[D]` (point 1) | `blog_posts.content_json` keeps every top-level key other than `blocks` unchanged; `content_text` is derived from `blocks` only | `TBL-055` |
| `RR-01` | Applied `[D]` (point 2) | `email_messages.variables` is class `S`, sealed, read only by `WK-MAIL`, `NULL` at every terminal status with a `CHECK`; the sealed ciphertext leaves the outbox payload in the transaction in which the mail consumer copies it, through a reviewed trigger | `TBL-047`, `TBL-032`, [3.2](#32-database-roles-and-grants), [3.5](#35-credential-columns) |
| `RR-02` | Applied `[D]` (point 3) | The three security purposes are named; a template never receives a token or a link; the system composes the link on the primary verified domain; the template of a security purpose is edited under a privileged key (mechanism in the matrix, `RB-61`) | `TBL-046`, `TBL-047` |
| `RR-03` | Applied `[D]` (point 4) | `sessions.issuing_credential_id`, written at insert only; the rotation consequence is open | `TBL-011`, `TBL-012`, [10.6](#106-questions-carried-to-step-7-and-deferred-corrections) items 13 and 14 |
| `RR-06` | Applied `[D]` (point 6) | Retention class `RC-30` and rule 6 of section 3.7: an export archive is deleted after its first retrieval and at most 7 days after creation | [2.3](#23-retention-classes), [3.7](#37-retention-and-legal-hold) |
| `RR-07` | Applied `[R]` | `email_messages.terminal_at` is the trigger of `RC-10`, so `failed` and `suppressed` rows purge too | `TBL-047`, [2.3](#23-retention-classes) |
| `RR-08` | Applied `[R]` | One row per personal-data table with erasure, export, correction, restriction and hold values | [15](#15-subject-rights-values-of-the-personal-data-tables) |
| `RR-09` | Applied `[R]` | `TBL-078` `subject_verification_tokens` owned by `data_lifecycle`; `TBL-070` loses the kind `subject_verify` and `subject_request_id`; the token joins `RC-13`, not `RC-07` | `TBL-078`, `TBL-070`, [4.4](#44-runtime-data-lifecycle-and-email) |
| `RR-19` | Applied `[R]` | The platform tenant is fenced from domains, machine credentials and the content modules, by constraint triggers and the check `CK-13` | `TBL-001` |
| `RR-22` | Applied `[R]` | `audit_events.actor_kind` gains `importer`, with the opaque `operator_ref` of the grant as `actor_ref` | `TBL-029` |
| `RR-04`, `RR-05`, `RR-10`, `RR-11`, `RR-12`, `RR-13`, `RR-15`, `RR-18` | No ERD change | Concern the algorithm specification, the contract or the contracts document | specification, contracts |
| (consequence) | Applied | Counts: 77 to 78 tables, 67 to 68 tenant-scoped, 20 to 21 runtime, 10 global unchanged; tables with a column of class `R` or `S`: 25 to 26 (`TBL-047` was already counted; `TBL-078` is new); open items 13 and 14 added to section 10.6; retention classes 29 to 30 | Header, [1](#1-purpose-scope-and-limits), [2.3](#23-retention-classes), [10.6](#106-questions-carried-to-step-7-and-deferred-corrections) |

## 15. Subject-rights values of the personal-data tables

`[R]` Answers `RR-08`: the re-review found no per-table value of `data_category_registry` (`TBL-040`: `erasure_behaviour`, `export_behaviour`, `legal_hold_behaviour`) in any document, so gate 9 and `VG-14` had no target to check against. The rows below are the **proposed values** of the module descriptors (`REQ-040`) for each table that holds a column of class `R` or `S` (26 tables: the 25 of the re-review and `TBL-078`). They are proposals until a descriptor carries them; they decide nothing.

Vocabulary: **Erasure** is the `erasure_behaviour` value (`delete`, `anonymise`, `retain_by_law`, `n/a`). `retain_by_law` is used for no table, because no legal retention duty has been decided (`OQP-02`, counsel). **Export** says in which export the table's data appears: `subject` (access, copy, portability, `ALG-17`) and `tenant` (offboarding, `ALG-21`); `none` means never exported; no export ever contains an `S` column. **Correction** is how the subject's data is corrected through the owning module's port. **Restriction** is the effect of the marker of `TBL-041` (`PPRQ-05`): data stays, and the table is excluded from processing other than storage; enforcement per module is open (`RR-21`, counsel). **Hold** is the code of [matrix §8.4](../security/AWBMS-AUTHORIZATION-MATRIX.md#84-per-table-registry): `Y` held by row, `Yp` held through the parent row, `Nr` reference or expiry data, `Nl` ledger or hold record.

| TBL | Table | Erasure | Export | Correction | Restriction | Hold | Note |
|---|---|---|---|---|---|---|---|
| `TBL-004` | `principals` | `anonymise` | subject, tenant | none (system-written) | stored only; no new sign-in or mail | `Y` | The row stays as the opaque principal id that audit rows name; counters and `last_login_at` are dropped |
| `TBL-005` | `principal_logins` | `delete` | subject, tenant | by the subject (`RB-05`, step-up) | stored only | `Y` | |
| `TBL-006` | `profiles` | `delete` | subject, tenant | by the subject or `profile.write-others` | stored only | `Yp` | |
| `TBL-007` | `password_credentials` | `delete` | none | none (a password change is not a correction) | n/a | `Yp` | Erased with the principal |
| `TBL-008` | `mfa_factors` | `delete` | none | none | n/a | `Y` | Erased with the principal |
| `TBL-009` | `mfa_recovery_codes` | `delete` | none | none | n/a | `Y` | Erased with the principal |
| `TBL-010` | `mfa_challenges` | `delete` | none | none | n/a | `Y` | Expires in minutes |
| `TBL-011` | `sessions` | `delete` | subject | none | n/a | `Y` | Revoked first, then purged; only times are exported, never the hash |
| `TBL-012` | `machine_credentials` | `n/a` | none | none | n/a | `Y` | No data subject: the creator is an opaque principal id |
| `TBL-014` | `password_reset_tokens` | `delete` | none | none | n/a | `Y` | Expires in minutes |
| `TBL-015` | `invitations` | `delete` | subject, tenant | revoke and re-issue | stored only | `Y` | The invitee's login and name; the token hash is never exported |
| `TBL-016` | `external_identities` | `delete` | subject, tenant | unlink and link again | stored only | `Y` | Provisional (`OQ-01`) |
| `TBL-017` | `auth_providers` | `n/a` | none | none | n/a | `Y` | Provider configuration, no data subject |
| `TBL-038` | `idempotency_keys` | `n/a` | none | none | n/a | `Nr` | Expires after 24 hours (`RC-16`) |
| `TBL-041` | `subject_requests` | `anonymise` | subject | none | none (the record of the request itself) | `Y` | Keeping the processing record against an erasure request is for counsel (`OQP-02`) |
| `TBL-042` | `legal_holds` | `n/a` | none | none | none | `Nl` | A hold is released before erasure; the row follows `RC-21` |
| `TBL-044` | `erasure_ledger` | `n/a` | none | none | none | `Nl` | A keyed hash that proves an erasure; period `RC-20` |
| `TBL-047` | `email_messages` | `delete` | subject, tenant | none (a log) | no new message to the address; queued rows cancelled | `Y` | `variables` is never exported and is already `NULL` after a terminal status |
| `TBL-049` | `email_suppressions` | `anonymise` | none | none | unchanged (the suppression applies) | `Y` | Already a keyed hash; the entry stops mail to the address |
| `TBL-052` | `media_objects` | `anonymise` | subject, tenant | by the editor (`media.edit-*`) | stored only | `Y` | The file name is replaced; persons depicted need an editor's decision and are not found by key |
| `TBL-068` | `search_query_log` | `n/a` | none | none | n/a | `Y` | No subject key; the raw text is nulled after `RC-22` |
| `TBL-069` | `newsletter_subscribers` | `delete` | subject, tenant | by `subscriber.manage` or a new subscription | excluded from mailing | `Y` | The suppression entry keeps the address from being mailed again; whether consent proof outlives an erasure is for counsel (`OQP-02`) |
| `TBL-070` | `newsletter_tokens` | `delete` | none | none | n/a | `Y` | Erased with the subscriber |
| `TBL-071` | `recipient_send_guard` | `n/a` | none | none | n/a | `Nr` | A keyed hash that expires within its window (`RR-17` concerns its class) |
| `TBL-077` | `rate_counters` | `n/a` | none | none | n/a | `Nr` | A keyed hash that expires within its window plus a grace (`RC-29`) |
| `TBL-078` | `subject_verification_tokens` | `delete` | none | none | n/a | `Y` | Erased with the request; expires by `expires_at` |
