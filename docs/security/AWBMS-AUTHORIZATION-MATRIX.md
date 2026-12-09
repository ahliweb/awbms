# AWBMS Step 6 — RBAC, ABAC and RLS Authorization Matrix

| Field | Value |
|---|---|
| Document version | v0.3.1 |
| Date | 2026-12-10 |
| Status | **ACCEPTED as the step 6 output at v0.2.1 by [ADR-0020](../adr/0020-accept-step-5-to-8-artifacts.md) (owner, 2026-12-09) and revised from v0.3.0 under [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) (owner, 2026-12-10); revisable only by ADR, including after the #63 review; not a gate 9 decision and no authorisation of code.** This document decides nothing. Where it relies on an accepted decision it cites [ADR-0014](../adr/0014-step-5-data-model-decisions.md) or another ADR; every other statement is a proposal `[R]`. v0.1.1: the owner chose A1, B1, C1 and D1 of §14 and kept `content_author` on 2026-12-08, recorded in [ADR-0015](../adr/0015-step-6-authorization-decisions.md); this document still decides nothing by itself v0.1.2: aligned with ERD v0.2.0, which applied `F-01`…`F-12` and `F-15`, allocated `TBL-076` to `OPT-01` and added `TBL-075` (`tenant_domain_details`); no other content change. v0.2.0: aligned with ERD v0.3.0 and [ADR-0016](../adr/0016-step-7-algorithm-decisions.md): applies the findings `X-08`, `X-09`, `X-11`, `X-12`, `X-19`, `X-20` and `X-21` of [step 7 specification §10](../specs/AWBMS-ALGORITHM-SPECIFICATION.md#10-findings-on-other-documents) and the new objects of the ADR (the broker credential class `MC-B` and key `session.broker`, the importer role `awbms_importer` and operator class `OA-09`, the global table `TBL-077` `rate_counters`, the layered subject hold, the worker export grants and the callback path), which the owner chose to apply in one alignment change on 2026-12-08; answers `F-13`, `F-14` and `F-16`; this document still decides nothing by itself. The change map is in [§15](#15-changes-in-v020). v0.2.1: aligned with ERD v0.4.0 and [ADR-0018](../adr/0018-step-8-contract-decisions.md): applies the points of [§13 of the step 8 contracts document](../specs/AWBMS-CONTRACTS-STEP-8.md#13-findings-on-other-documents) that touch this matrix (`F8-02` re-read, `F8-03`, `F8-04`, `F8-05`, `F8-10`): the rejection of a role grant (`RB-14`, `SOD-01`, `AZV-43`) and the registry notes of the tables that gained columns; no table is added (77), no permission key, role, vector or `RB-` row is added; this document still decides nothing by itself. The change map is in [§16](#16-changes-in-v021) v0.2.2: status line only, recording the acceptance by ADR-0020; the content accepted is v0.2.1 and is unchanged. v0.3.0: applies, in the alignment change of `#134`, the points of [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) that touch this matrix (`RR-01` the sealed message variables and the one `S` column a worker may read, `RR-02` the key `template.manage-security`, `RR-03` the session bound to its broker credential, `RR-15` operator authentication and the suspension alert) and the findings of the [security and privacy re-review](AWBMS-SECURITY-PRIVACY-REREVIEW.md) with no decision pending (`RR-13`, `RR-19`, `RR-22`), aligned with ERD v0.5.0 (78 tables); adds the key `template.manage-security`, the row `RB-61`, the table `TBL-078`, the checks `CK-13` and `CK-14` and the vectors `AZV-48`…`AZV-53`; this document still decides nothing beyond those ADR points. The change map is in [§17](#17-changes-in-v030) v0.3.1: the two open items of v0.3.0 (broker rotation, security-template purposes) and the `CK-07` exception decided by [ADR-0022](../adr/0022-school-domain-admission-path-and-adr-0021-open-items.md) |
| Tracker | [#105](https://github.com/ahliweb/awbms/issues/105) |
| Lifecycle stage | Step 6 — RBAC + ABAC + RLS matrix ([ADR-0004](../adr/0004-adopt-product-development-flow-v2.md), [validation §50](../architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md#50-mandatory-engineering-lifecycle)) |
| Inputs | [Step 5 ERD and data dictionary](../data/AWBMS-ERD-DATA-DICTIONARY.md) v0.5.0 (78 tables; v0.2.0 added `TBL-075` and `TBL-076`, v0.3.0 added `TBL-077`, v0.4.0 added columns only, and v0.5.0 added `TBL-078`; §3 cross-table rules, the six database roles); [ADR-0014](../adr/0014-step-5-data-model-decisions.md); [ADR-0016](../adr/0016-step-7-algorithm-decisions.md); [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md); [step 7 algorithm specification](../specs/AWBMS-ALGORITHM-SPECIFICATION.md) §5, §9, §10; [PRD](../product/AWBMS-PRD.md) (`REQ-`, `PD-`, personas `P-01`…`P-08`, `CAP-`); [Master Blueprint](../architecture/AWBMS-MASTER-BLUEPRINT.md) §12–§13; [threat model](AWBMS-THREAT-MODEL.md) (`THR-`, `PRQ-`, `OQ-`); [privacy analysis](AWBMS-PRIVACY-ANALYSIS.md) (`PPRQ-`, `DPR-`); [RLS spike](authorization-rls-spike-2026-12-08.md) with `tests/fixtures/vg04_rls.sql` and `crates/verification/tests/authorization.rs`; [ADR-0009](../adr/0009-accept-stage-2-prd-owner-decisions-pd-01-22.md), [ADR-0010](../adr/0010-data-subject-request-deadlines-follow-uu-pdp.md), [ADR-0011](../adr/0011-rate-limit-failure-posture-per-endpoint-class.md), [ADR-0013](../adr/0013-pd-03-v1-slices-are-contract-only.md); frozen AWCMS corpus under `contracts/legacy/awcms/` (`[C]`, pinned at `v10.1.0`, [ADR-0012](../adr/0012-keep-vg-01-pin-and-refresh-to-release-tag-before-vg-05.md); parity reference only) |
| Decides | **Nothing.** Roles, permissions, matrix cells, policies, grants and test vectors below are proposals. No ADR, gate, register, requirement, ERD table or contract is changed |
| Implementation | **Blocked until gate 9.** This document contains no executable migration and authorises no code. Illustrative SQL is marked *non-normative* |

## Contents

1. [Purpose, scope and limits](#1-purpose-scope-and-limits)
2. [Conventions](#2-conventions)
3. [Actors, roles and database roles](#3-actors-roles-and-database-roles)
4. [Authorization pipeline and where each layer is enforced](#4-authorization-pipeline-and-where-each-layer-is-enforced)
5. [RBAC matrix](#5-rbac-matrix)
6. [ABAC attributes](#6-abac-attributes)
7. [Separation of duties](#7-separation-of-duties)
8. [Row-level security per table](#8-row-level-security-per-table)
9. [Grants per database role and catalogue checks](#9-grants-per-database-role-and-catalogue-checks)
10. [Proposed negative test vectors](#10-proposed-negative-test-vectors)
11. [Traceability](#11-traceability)
12. [Points where the step 5 draft needs correction](#12-points-where-the-step-5-draft-needs-correction)
13. [Assumptions](#13-assumptions)
14. [Open items and owner decisions](#14-open-items-and-owner-decisions)
15. [Changes in v0.2.0](#15-changes-in-v020)
16. [Changes in v0.2.1](#16-changes-in-v021)
17. [Changes in v0.3.0](#17-changes-in-v030)

## 1. Purpose, scope and limits

**Purpose.** Step 6 turns the accepted architecture rule "default-deny RBAC + ABAC + separation of duties + PostgreSQL `FORCE ROW LEVEL SECURITY`" (`AD-10`, [Blueprint §13](../architecture/AWBMS-MASTER-BLUEPRINT.md#13-authentication-and-authorization)) into a reviewable matrix: who may do what to which data, which attributes narrow that, which duty pairs one principal may not hold, and what each of the 77 tables of the step 5 draft (v0.3.0) enforces in the database itself. It is the input to step 7 (algorithm specifications) and step 8 (contracts), and to the authorization gates `VG-06` (tenant isolation and RLS evidence) and `VG-07` (chokepoint coverage), which stay open.

**Claim labels** are those of [validation §0.2](../architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md#02-claim-labels):

- `[R]` marks a proposal. Almost everything below is `[R]`.
- `[D]` cites an existing decision (`AD-`, ADR); nothing here re-decides one.
- `[F]` is used only for a fact checked in this repository, with the file named. The only executable evidence is the spike ([section 10.1](#101-what-the-spike-already-proves)); it covers one probe table pair, one application-like role, no worker, no operator and no owner role.
- `[C]` is a recorded claim about AWCMS at the pinned release. **No AWCMS fact here was re-verified.** Legacy material is used only as a parity reference (`AD-01`, `AD-24`, `VG-15`); no AWCMS source or schema text is copied.
- `[A]` is an assumption, collected in [section 13](#13-assumptions). `[O]` is an open item for the owner, collected in [section 14](#14-open-items-and-owner-decisions).

**What this document adds to the step 5 draft.** The ERD fixes the tables, the tenant fence, the hold policy, the credential-table rule and the roles. It leaves open "the per-command policies, the permission catalogue and the role matrix" ([ERD §1](../data/AWBMS-ERD-DATA-DICTIONARY.md#1-purpose-scope-and-limits)), the `abac_policies.rule` shape, the `sod_rules` catalogue (`PD-17`) and the operator table that [ADR-0014](../adr/0014-step-5-data-model-decisions.md) group A defers to this step (`PRQ-21`). This document proposes all of them.

**Not in this document.**

- Executable DDL or policies. Contracts, error envelopes and response shapes (step 8); algorithms such as session rotation or step-up timing (step 7).
- A policy engine or policy language. The spike concluded to adopt none until requirements and benchmarks justify one ([spike](authorization-rls-spike-2026-12-08.md)); the rule shape in [section 6.3](#63-tenant-defined-rules-abac_policiesrule) is deliberately closed and small.
- Any screen. [ADR-0013](../adr/0013-pd-03-v1-slices-are-contract-only.md) makes every v1 slice contract-only, so "who may see a button" is not modelled; the matrix describes operations on data and contracts. Operators use a command line (`REQ-083`).
- The eight capabilities that remain in AWCMS ([Blueprint §8.3](../architecture/AWBMS-MASTER-BLUEPRINT.md#83-temporarily-remain-in-awcms)) and the legacy table families the ERD does not model ([ERD §6](../data/AWBMS-ERD-DATA-DICTIONARY.md#6-legacy-coverage)).
- Compliance claims. The access-control mapping to ISO/IEC 27001 and 27002 named in the spike is a later evidence task; **no conformance is claimed**.

**Counts.** 7 actor classes; 6 seeded tenant role templates (`TR-01`…`TR-06`); 3 machine classes (`MC-R`, `MC-W`, `MC-B`); 6 worker workloads; 9 platform operator action classes (`OA-01`…`OA-09`; `OA-09` is held by a per-wave importer login, not by an operator login); 6 database roles plus per-operator and per-wave login roles; 92 proposed permission keys in 16 modules; 61 RBAC matrix rows (`RB-01`…`RB-61`) over 12 role and actor columns; 14 ABAC attributes (`AT-01`…`AT-14`); 8 separation-of-duty rules (`SOD-01`…`SOD-08`); 19 RLS policy patterns (`RP-01`…`RP-19`); a per-table registry that covers all 78 tables of ERD v0.5.0 (`TBL-001`…`TBL-078`; the operator table `TBL-076` is also named `OPT-01`); 14 catalogue checks (`CK-01`…`CK-14`); 53 proposed negative vectors (`AZV-01`…`AZV-53`); 16 points where the step 5 draft needs correction (`F-01`…`F-16`); 4 owner decision groups.

## 2. Conventions

### 2.1 Cell codes in the RBAC matrix

| Code | Meaning |
|---|---|
| `A` | Allowed to a holder of the role by seeded default |
| `A+` | Allowed, and the permission is **privileged**: a step-up within the window of `PD-06` is required (`REQ-008`) |
| `O` | Allowed on **own** rows only (ownership attribute, [section 6](#6-abac-attributes)) |
| `P` | Allowed on **published, live** rows only |
| `R` | Read only, no mutation |
| `-` | Not allowed (default deny) |

A role holds a permission only if it is assigned to it; the matrix shows the *seeded default templates*. A tenant may edit non-system roles ([section 14](#14-open-items-and-owner-decisions), group D) and no role carries an implicit right (`REQ-017` negative scenario; no `is_admin` flag, `AD-10`).

### 2.2 Permission keys

A key is `<module_key>:<resource>.<action>`. In tables the module prefix is omitted where the module is clear from the row (for example `role.grant` stands for `identity_access:role.grant`). The PRD examples (`blog:read`, `profile:read-others`) are illustrative; the final vocabulary is declared by module descriptors (`REQ-025`) and fixed at step 7 or 8 `[A]`. A key carries three flags in `permissions` (`TBL-018`): **privileged** (step-up, `REQ-008`), **platform-scope** (cannot be attached to a tenant role, [validation §13](../architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md#13-authorization-architecture)) and, proposed here, **high-impact** (second-person approval, `PRQ-21`; not a column of the step 5 draft, [section 12](#12-points-where-the-step-5-draft-needs-correction)).

### 2.3 Actor letters in the RLS tables

| Letter | Actor | Database role | Context `app.current_actor_kind` |
|---|---|---|---|
| `H` | Human principal with a live session | `awbms_app` | `human` |
| `M` | Machine credential | `awbms_app` | `machine` |
| `A` | Anonymous caller resolved to a tenant by verified host or origin | `awbms_app` | `anonymous` |
| `X` | Pre-authentication step (sign-in, reset, invitation accept, newsletter token): the caller has proved no identity yet | `awbms_app` | `authenticating` |
| `W` | Worker, one tenant at a time | `awbms_worker` | `worker` |
| `O` | Platform operator | `awbms_operator` member login | not used; identity is `session_user` ([section 3.5](#35-platform-operators)) |
| `IM` | Importer: the per-wave login of an AWCMS data import ([section 8.8](#88-importer-policies)) | `awbms_importer` member login | `importer` |

`X` exists so that credential tables can be readable **only** in the pre-authentication transaction, not in every request transaction: a handler defect that runs `SELECT password_hash` in an ordinary `human` transaction returns no row. The setting is a context carrier set by the tenant-bound wrapper, not a credential (spike, [threat boundary](authorization-rls-spike-2026-12-08.md#threat-boundary-and-remaining-work)); it narrows accidents, it does not defend against a caller that can run arbitrary SQL as `awbms_app`.

### 2.4 Cell grammar in the per-table registry

`Actor:predicate` pairs separated by `;`. A policy is **permissive** unless written with a leading `RESTR`. `—` means no policy and, because of `FORCE ROW LEVEL SECURITY` (default deny), no access. Predicates are defined in [section 8.2](#82-predicates); `PERM(key)` is the permission test, `F` the tenant fence, `HOLD` the legal-hold test.

## 3. Actors, roles and database roles

### 3.1 Actor classes

| Class | Who (persona) | Identity and tenant binding | Notes |
|---|---|---|---|
| Human principal `H` | `P-03` editor, `P-04` tenant administrator, `P-07` privacy and security officer | A principal belongs to **one tenant** (ADR-0014 group A); opaque server-side session that records the broker credential `MC-B` which issued it and is accepted only together with that same credential (`RR-03`, [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) point 4), step-up for privileged operations (`REQ-005`, `REQ-008`, `AD-11`). A person in two tenants has two principals | The only class that holds tenant roles |
| Machine credential `M` | `P-06` integration client (AWCMS-Astro build) | Bound to one tenant, declared scopes, bounded lifetime, revocable within the bound of `PD-07` (`REQ-012`, `REQ-014`) | Never holds a privileged or platform-scope permission ([section 5.3](#53-grant-rules)) |
| Anonymous caller `A` | `P-01` visitor, `P-02` subscriber, through the consumer site | Tenant derived from a **verified** host or origin only; unknown or unverified origin yields nothing (`REQ-045`, `THR-022`) | Fixed, small action set; no role and no session |
| Pre-authentication step `X` | A person or credential holder before identity is proved | Tenant asserted by host or origin; secret presented in the request | Short-lived mode of the app role, [section 2.3](#23-actor-letters-in-the-rls-tables) |
| Worker `W` | System (outbox, jobs, retention, indexing, mail, roll-ups) | Runs per tenant with a tenant-bound transaction (ADR-0014 group C; `PRQ-17`); no bypass | Never authenticates as a person; its writes carry `actor_kind = 'system'` in audit |
| Platform operator `O` | `P-05` platform operator and SRE | Individual, time-boxed, attributable (`PRQ-21`); command line only (`REQ-083`, ADR-0013) | Not a tenant principal; no standing table access (`PPRQ-16`) |
| Importer `IM` | Migration tooling of a wave (`REQ-078`), run by a person with the `P-05` role | An individual per-wave PostgreSQL login that is a member of `awbms_importer`; one tenant per transaction; works only inside an approved `OA-09` grant ([ADR-0016](../adr/0016-step-7-algorithm-decisions.md) group C-2) | `INSERT` only; never reads, updates or deletes; refused once AWBMS owns the capability (`REQ-079`); emits no event and sends no mail |

`P-02` and `P-01` never hold an identity in AWBMS; their consent or visit is data, not a principal. `P-08` (derived-application developer) is not a v1 user group (`PD-22`) and has no role here.

### 3.2 Tenant roles (seeded templates)

`[R]` Six role templates are seeded per tenant with `is_system = true` (`TBL-019`); they cannot be edited, but a tenant administrator may compose **custom** roles from permissions the administrator holds (`PRQ-19`; group D of [section 14](#14-open-items-and-owner-decisions)). Seeding is part of provisioning (`REQ-003`). The matrix of [section 5.2](#52-matrix) shows what each template carries.

| ID | `role_key` | Persona | Purpose | Deliberately excluded |
|---|---|---|---|---|
| `TR-01` | `tenant_admin` | `P-04` | Users, roles, scopes, machine credentials, modules, domains, settings, audit search (`REQ-017`, `REQ-024`, `REQ-026`, `REQ-046`) | Legal hold, subject-request execution, authorization-decision log. No unconditional bypass |
| `TR-02` | `content_editor` | `P-03` | Create, edit, publish and unpublish posts; register and manage media; terms, menus, widgets, SEO (`REQ-055`) | Users, roles, credentials, modules, subscriber lists |
| `TR-03` | `content_author` | `P-03` (restricted) | Create and edit **own** drafts and media; no publish. An optional split of the editor persona (the PRD has one editor role) | Publish, unpublish, others' content. See group D |
| `TR-04` | `viewer` | `P-03`, `P-04` read | Read drafts, revisions, media and profile data inside the tenant; read-only | Every mutation |
| `TR-05` | `privacy_officer` | `P-07` | Subject requests, legal holds, retention view, subscriber data needed to serve a request, audit search (`REQ-042`, `REQ-043`, `REQ-085`) | Content, role grants, credentials |
| `TR-06` | `auditor` | `P-07` | Read-only audit search, authorization-decision log, structure of roles and credentials (metadata only) (`REQ-022`, `REQ-024`) | Every mutation; subscriber and message content |

`P-07` is one persona in the PRD; two templates separate the duties that conflict ([section 7](#7-separation-of-duties)): the officer acts on data, the auditor only observes.

### 3.3 Machine principals

| ID | Class | Purpose | Limits `[R]` |
|---|---|---|---|
| `MC-R` | Consumer read credential | Build-time read of published content by AWCMS-Astro: published posts, terms, menus, widgets, media metadata, site profile, SEO data (`REQ-056`, `REQ-060`, `REQ-061`, `REQ-052`, `REQ-054`) | Read-only scopes; `P` rows only; tenant from the credential; a request that asserts another tenant is denied and audited under the **asserted** tenant (`REQ-014`, `X-09`: a lookup across tenants is forbidden, so the credential's own tenant cannot be named). A legacy-format credential is accepted only for this class and only until the per-wave sunset (`REQ-013`, `OD-03` closed by ADR-0008) |
| `MC-W` | Scoped write credential | An integration that writes through a declared non-privileged scope. **Not required by any `REQ-`**; allowed by the structure of `REQ-012` and by `PRQ-13` ("high-risk writes") | Never a legacy-format credential (`REQ-013` negative scenario); network restriction `allowed_cidrs` required `[R]`; scopes limited to keys flagged machine-eligible, which excludes every privileged, platform-scope and ownership-dependent key (a trigger on `TBL-013`, [section 5.1](#51-permission-catalogue-proposed)) |
| `MC-B` | Session broker credential | The consumer's server holds the end user's AWBMS session token and the browser holds only the consumer's own cookie, so AWBMS sets no browser cookie ([ADR-0016](../adr/0016-step-7-algorithm-decisions.md) group A, `ALG-08`, `X-08`, `X-22`) | Its **only** scope is `session.broker`, which no other credential may hold (a trigger on `TBL-013`); `allowed_cidrs` required and bound to the consumer's egress; only a request that authenticates as `MC-B` inside its CIDR may assert the end user's address, which is then charged as an additional source bucket beside a bucket keyed by the broker credential itself; it cannot read content, and it passes the grantor rule, the machine-eligible rule and step-up when issued. `signIn` and `verifySecondFactor` require it (there is no credential-free sign-in), the session it issues records it (`TBL-011.issuing_credential_id`), and a request on that session is accepted only if it also authenticates as the same credential from inside its CIDR (`RR-03`, [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) point 4, `ALG-07`, `ALG-08`). Revoking or letting it expire stops the sessions it issued; whether a rotation may re-bind them is open (ERD §10.6 item 13) |

A credential never reads other principals, roles, credentials, sessions, audit rows or personal-data tables.

### 3.4 Worker workloads

`[R]` The workloads of ERD §3.2 ("narrower than `awbms_app` and explicit per workload"), listed so the grants of [section 9](#9-grants-per-database-role-and-catalogue-checks) can be split by workload if the owner wants more than one worker role ([section 14](#14-open-items-and-owner-decisions), group A, "also in this group").

| ID | Workload | Tables written | Notes |
|---|---|---|---|
| `WK-OUT` | Outbox dispatch (`AD-13`) | `TBL-032` to `TBL-034`, `TBL-035` (enqueue) | Claims per tenant with `FOR UPDATE SKIP LOCKED` (ERD §3.9) |
| `WK-JOB` | Job execution (`AD-14`) | `TBL-035`, `TBL-036` | No provider call inside a business transaction (`AD-15`, `REQ-037`) |
| `WK-RET` | Retention purge, erasure runs, ledger re-apply | `DELETE` under the retention policy, `TBL-043` to `TBL-045`; **export** (offboarding export and subject portability, `ALG-21`, `ALG-17`): `SELECT` of the columns the registry declares exportable, never an `S` column; `INSERT` of expanded and refreshed holds on `TBL-042` and of run rows on `TBL-043` (`ALG-15`); `DELETE` of expired rows of `TBL-077` | Every delete is bounded by `DUE` and `HOLD` ([section 8.6](#86-the-hold-policy)) Reads an `offboarding` tenant for the export because `FS` exempts the worker by design; the operator never reads content for an export ([ADR-0016](../adr/0016-step-7-algorithm-decisions.md) group C-3, `F-16`) |
| `WK-IDX` | Search indexing | `TBL-065`, `TBL-067` | Reads published posts only; never inserts a draft (`THR-046`) |
| `WK-MAIL` | Email creation and hand-off | `TBL-047` to `TBL-050`; removes the sealed key from the payload of the event it consumed (`TBL-032`, by trigger only) | Created from an outbox event, never in the request transaction (`REQ-070`, `AD-15`). The only workload that reads the sealed `TBL-047.variables`, which it unseals in memory at send and clears at every terminal status (`RR-01`) |
| `WK-ANL` | Analytics roll-up | `TBL-074` | Reads `TBL-073`; raw events are readable by no human actor |

### 3.5 Platform operators

`[R]` `PRQ-21` requires every operator access to production data or to the hosting plane to be individually attributable, time-boxed, recorded in the audit store and, for the high-impact operations the permission catalogue lists, approved by a second person. [ADR-0014](../adr/0014-step-5-data-model-decisions.md) leaves "a minimal global operator table" to this step. The recommended design (group B of [section 14](#14-open-items-and-owner-decisions)):

- **One global table**, `operator_access_grants` (local id `OPT-01`; allocated `TBL-076` in ERD v0.2.0). It joined the allow-list of ERD §3.8 as the ninth global table (`rate_counters`, `TBL-077`, is the tenth; [section 12](#12-points-where-the-step-5-draft-needs-correction)). There is **no** operator identity table: the operator identity is an individual PostgreSQL login role that is a member of the group role `awbms_operator`, and the table names that login.
- **Authentication of the login (`RR-15`, [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) point 7).** `[D]` Each operator connects with an individual database login authenticated by a certificate or a short-lived credential, through a bastion; no operator login uses a shared or password-only credential, and no login is shared between people. Every tenant suspension (`OA-02`) raises an alert that names the opaque `operator_ref` of the grant, because `OA-02` and `OA-03` need no second person and one stolen login could otherwise suspend tenants unnoticed. `[A]` The bastion, the certificate authority or credential service and the alert route are operational components that no document of this repository specifies yet.
- **Attribution by `session_user`.** A policy compares the grant's `db_login` with `session_user`, which a session cannot change without superuser rights. A context setting would be spoofable by anything that can run SQL as the operator; `session_user` is not. The login holds no password in the repository and no privileges of its own beyond the group role.
- **Columns** `[R]`: `id`, `db_login` (the individual login), `operator_ref` (opaque person reference held outside the database, no name or address, as for audit, `PPRQ-11`), `action_class` (a platform-scope permission key, `FK` to `TBL-018`), `tenant_id` (`NULL` only for the platform-scope classes), `justification_code` (coded, `PPRQ-21`), `valid_from`, `valid_until` (`CHECK (valid_until > valid_from)`; the maximum window is configuration enforced at issuance, as for sessions in ERD `TBL-011`), `approved_by_login` and `approved_at` (`CHECK (approved_by_login <> db_login)`), `revoked_at`, `created_at`. Index on `(db_login, valid_until)`.
- **Use.** Every operator policy of [section 8.7](#87-operator-policies) requires an unrevoked grant for the operator's `session_user`, inside its window, for the action class and the tenant, and an approval when the class is high-impact. Without a matching grant the operator has **no** access to any tenant table: `FORCE ROW LEVEL SECURITY` denies by default.

| ID | Action class (platform-scope key) | Source | High-impact `[R]` | Tables the grant may touch (ERD ids) |
|---|---|---|---|---|
| `OA-01` | `tenant_admin:tenant.provision` | `REQ-003`, `PRQ-21` | yes (`THR-063`: rogue tenant or administrator) | `TBL-001` (insert), tenant seed rows `TBL-002`, `TBL-004` to `TBL-006`, `TBL-015`, `TBL-019` to `TBL-021`, `TBL-027`, `TBL-046`, `TBL-054`, `TBL-062`, `TBL-066`, `TBL-072`, only while the tenant is in `provisioning`; `TBL-003`; outbox rows of `TBL-032` (the invitation and `tenant.status.changed` events, `X-19`); audit |
| `OA-02` | `tenant_admin:tenant.suspend` | `REQ-004` | no (an incident response must be fast) | `TBL-001` (status), `TBL-003`, `TBL-045`; `TBL-032` (outbox `tenant.status.changed`, `X-19`); audit |
| `OA-03` | `tenant_admin:tenant.reactivate` | `REQ-004` | no | same as `OA-02` |
| `OA-04` | `tenant_admin:tenant.offboard` | `PPRQ-17`, `REQ-041` | yes | `TBL-001` (status, `purge_after`), `TBL-003`; `TBL-032` (outbox `tenant.offboarding.started`) and `TBL-035` (the enqueued `tenant.export` job), `X-19`; audit |
| `OA-05` | `domain_event_runtime:ownership.transfer` | `REQ-082`, `REQ-079`, `THR-061` | yes | `TBL-037`; platform audit |
| `OA-06` | `domain_event_runtime:dead-letter.replay` | `REQ-035`, `THR-063` ("dead-letter replay abuse") | yes | `TBL-032`, `TBL-035` (status of dead-lettered rows of one tenant); audit |
| `OA-07` | `identity_access:admin.unlock` | `PRQ-08` | yes | `TBL-004` (lock fields of one principal); audit |
| `OA-08` | `tenant_admin:tenant-data.support-read` | `PPRQ-16` | yes | `SELECT` on a listed set of tenant tables, one tenant; audit written before the read. **The database cannot audit a `SELECT`**, so the pairing of read and audit row is a property of the command line plus database logging, not of a policy `[A]`; this is residual risk `THR-063` keeps |
| `OA-09` | `tenant_admin:tenant-data.import` | `REQ-078`, `REQ-084`, `THR-058`, `PRQ-21`, [ADR-0016](../adr/0016-step-7-algorithm-decisions.md) group C-2 | yes (`THR-059`, `THR-062`: a wrong or foreign tenant mapping, a bridge pivot) | **`INSERT` only**, column-listed, on the target tables of the migration registry (`S` columns included, never read back); audit (counts only). Held by the individual per-wave login of `awbms_importer`, **not** by an operator login; the second person who approves is an operator login. Always names a tenant; refused for a capability whose `runtime_ownership.owner` is `awbms` (`REQ-079`) |

The high-impact set is **data**: it is a flag on `permissions`, so changing it needs a migration of reference data, not of schema. Data migration of AWCMS into AWBMS (`REQ-078`) is not an `awbms_operator` action: it runs under the sixth role `awbms_importer` and the class `OA-09` ([section 8.8](#88-importer-policies); `F-14` answered by [ADR-0016](../adr/0016-step-7-algorithm-decisions.md) group C-2).

**Platform-scope audit.** Operator actions on global tables (`OA-05`, platform-scope `OA-01`) have no tenant to belong to, while `audit_events` is tenant-scoped (`TBL-029`). Recommended: a reserved **platform tenant** (a `tenants` row that never receives customer data) holds those audit rows, and its auditors are ordinary principals of that tenant reading through `awbms_app`. This keeps the audit store single and separates the operator login (a database identity) from the platform auditor (an application identity) by construction ([section 7](#7-separation-of-duties), `SOD-07`). It needs a `kind` marker on `tenants`, which the step 5 draft lacks. **The platform tenant is fenced from tenant features** (`RR-19`): it has no verified domain, no machine credential and no module of `CAP-09` to `CAP-16`, an anonymous route resolves no host to it, and the check `CK-13` asserts the triggers that refuse such rows.

### 3.6 Database roles

`[D]` The four minimum roles of Blueprint §12 plus the fifth role `awbms_owner` of ADR-0014 and the sixth role `awbms_importer` of [ADR-0016](../adr/0016-step-7-algorithm-decisions.md) (`X-21`), so six in all. The flag column states what the catalogue checks must find (`CK-01`).

| Role | `LOGIN` | Purpose | Must be | Must not |
|---|---|---|---|---|
| `awbms_owner` | no (`NOLOGIN`) | Owns every table, function, view and policy | Not a member of any runtime role; subject to `FORCE ROW LEVEL SECURITY` | Superuser, `BYPASSRLS`, a login |
| `awbms_migrator` | yes | Applies migrations by `SET ROLE awbms_owner` (AD-25) | Able to `SET ROLE awbms_owner`; no data DML of its own | Superuser, `BYPASSRLS`, a reader of tenant data in normal operation |
| `awbms_app` | yes | Request path through the tenant-bound transaction (Blueprint §12) | `NOSUPERUSER`, `NOBYPASSRLS`, `NOCREATEROLE`, `NOCREATEDB`, `NOREPLICATION`, no owned object, no DDL | A member of `awbms_owner` or `awbms_operator` |
| `awbms_worker` | yes | Per-workload grants of [section 3.4](#34-worker-workloads) | The same flags as `awbms_app`; **no grant of any kind** on `S` columns, except the column-listed `SELECT` of `TBL-047.variables` for `WK-MAIL` (sealed ciphertext, [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) point 2, `CK-07`) | Superuser, `BYPASSRLS`, an owner, a reader of credential columns |
| `awbms_operator` | no (group role, `NOINHERIT`) | Parent of individual operator logins | The same flags as `awbms_app`; no table grant beyond [section 9](#9-grants-per-database-role-and-catalogue-checks) | A login with a shared password; `BYPASSRLS` |
| `awbms_importer` | no (group role, `NOINHERIT`) | Parent of the individual per-wave import logins; `INSERT` only on registered columns (`ALG-22`) | The same flags as `awbms_app`; no `SELECT` of any `S` column, no `UPDATE`, `DELETE` or `TRUNCATE`; `SELECT` only of `TBL-037` and of its own rows of `TBL-076` | A login with a shared password; `BYPASSRLS`; a member of `awbms_operator` or `awbms_owner`; a role kept after the last wave |
| individual operator login | yes | One per operator; member of `awbms_operator` (recommended, group B) | Named in exactly the grants issued to that person | Shared between people |
| individual importer login | yes | One per migration wave; member of `awbms_importer` only | Named in exactly the `OA-09` grants issued for that wave; dropped after the wave | Shared between waves or people; a member of any other runtime role |

`[A]` Whether `awbms_operator` and the individual logins can be created by `awbms_migrator` without `CREATEROLE` on a runtime role, and the exact membership syntax of the pinned PostgreSQL version, are step 7 questions. The spike checked `rolsuper`, `rolbypassrls` and `rolcreaterole` of its single probe role and the ownership of its probe tables `[F]` (`crates/verification/tests/authorization.rs`); it did not model the other roles.

## 4. Authorization pipeline and where each layer is enforced

`[D]` One central decision with default deny, explicit deny overriding allow, missing policy data failing closed, and no `is_admin` bypass ([validation §13](../architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md#13-authorization-architecture), [Blueprint §13](../architecture/AWBMS-MASTER-BLUEPRINT.md#13-authentication-and-authorization), `REQ-016`, `VG-07`). Every protected operation runs the pipeline in the application; the database independently enforces a subset, so that a defect in one layer does not open the data (`REQ-001`, `AD-10`). The two columns are the point of this section.

| # | Layer | Application decision | Database backstop (proposed) | Source |
|---|---|---|---|---|
| L0 | Tenant | Tenant from verified host, origin or credential; explicit `tenant_id` predicate on every query | **`F`**: `RESTRICTIVE` policy for all commands on every tenant-scoped table; unset context yields `NULL` and denies | `REQ-001`, `REQ-014`, `REQ-045`, `AD-10` |
| L1 | Tenant status | Status read per request, never only from a cache (`REQ-030`) | **`FS`**: `RESTRICTIVE` for `awbms_app` requiring the tenant `active`; a suspended tenant is denied at once. The worker, operator and importer are not subject to it, so offboarding, recovery and import can proceed | `REQ-004`, `PD-07` |
| L2 | Assurance | Session `assurance_level` and `step_up_at` within the window for privileged keys | Not enforced in the database (the session row is read by the application). A privileged **write** carries no extra row-level check | `REQ-008`, `PD-06` |
| L3 | Membership | Principal `active`, role assignment valid and unrevoked | `PERM(key)` includes an unrevoked, in-window `role_assignments` row of the actor | `REQ-006`, `REQ-017` |
| L4 | Module enabled | `tenant_modules.enabled` | `PERM(key)` includes the module of the key being enabled (kernel modules are always on `[A]`) | `REQ-019` |
| L5 | Declared permission | The key exists in `TBL-018` | `PERM(key)`: a `role_permissions` allow through the actor's roles | `REQ-025` |
| L6 | RBAC | Allow through any role; **explicit `deny` overrides** | `PERM(key)` contains `NOT EXISTS` of a `deny` row | validation §13 |
| L7 | ABAC | Tenant-defined rules of `abac_policies` (closed shape, [section 6.3](#63-tenant-defined-rules-abac_policiesrule)) | **None** for tenant-defined rules: a `jsonb` rule cannot be compiled into a reviewed static policy. The database enforces only the fixed attributes of [section 6](#6-abac-attributes): ownership, status, soft delete, classification gate, legal hold | `REQ-016` |
| L8 | Business scope | `business_scope_assignments` | Not enforced in the database in v1 `[A]` | `REQ-017` |
| L9 | Separation of duties | Assignment-time and action-time checks against `sod_rules` | The two structural `CHECK`s of the step 5 draft plus the policies of [section 7](#7-separation-of-duties) that need no new column | `REQ-018`, `PD-17` |
| L10 | Resource rule | Domain constraint (for example `published` before a consumer read) | `PUB` and `LIVE` predicates on the content tables | `REQ-056`, `REQ-057` |
| L11 | Decision audit | Sensitive decisions to `authz_decisions`; every denial of a protected operation to `audit_events` | `audit_events` append-only; the `INSERT` policy requires the actor kind and tenant to match the context | `REQ-020`–`REQ-023` |

Consequences `[R]`:

- **Depth is tiered, not uniform.** Full permission-keyed policies on every table would put a join in every row check and, for the access-control tables themselves, hit a recursion limit ([section 8.3](#83-policy-patterns), `RP-03`). Group A of [section 14](#14-open-items-and-owner-decisions) asks the owner to choose the tiering.
- **The database never replaces the explicit predicate.** `F` is the backstop; every query still carries `tenant_id` (`AD-10`).
- **A compromised `awbms_app` session is out of scope for RLS.** Arbitrary SQL as the app role can change the context settings; the spike states this residual risk and no policy here removes it.

## 5. RBAC matrix

### 5.1 Permission catalogue (proposed)

`[R]` The catalogue is declared by the module descriptors at compile time and mirrored in `permissions` (`TBL-018`, `REQ-025`). Flags: `^P` privileged (step-up, `REQ-008`); `^S` platform-scope (never attached to a tenant role; held through an operator grant); `^H` high-impact (second-person approval, `PRQ-21`); `^M` machine-eligible (may be a scope of `TBL-013`; a key is eligible only if it is neither privileged nor platform-scope and needs no principal as owner, [section 12](#12-points-where-the-step-5-draft-needs-correction) `F-12`). `template.manage-security` (added in v0.3.0, `RR-02`) is the mechanism that makes the edit of a security template a privileged act: it is required **in addition to** `template.manage` when the template's purpose is `password_reset`, `invitation` or `newsletter_confirmation`, and being `^P` it needs a fresh step-up (`REQ-008`). The alternative of an attribute per purpose in `abac_policies` was not chosen: it would need a new attribute and a conditional step-up that the contract flag `x-awbms-step-up` cannot express, while a key is mechanical in the catalogue, the contract and the vectors, as `credential.issue-write` already is. Own-profile access is a **rule**, not a key: a principal reads and updates their own profile without a granted permission (`REQ-015`).

| Module (owner of the table) | Keys |
|---|---|
| `tenant_admin` | `settings.read`, `settings.read-restricted`, `settings.write`^P, `tenant.provision`^S^H, `tenant.suspend`^S, `tenant.reactivate`^S, `tenant.offboard`^S^H, `tenant-data.support-read`^S^H, `tenant-data.import`^S^H |
| `profile_identity` | `profile.read-others`, `profile.write-others`^P |
| `identity_access` | `principal.read`, `principal.invite`, `principal.remove`^P, `principal.unlock`, `admin.unlock`^S^H, `session.read-others`, `session.revoke-others`, `session.broker`^M, `role.read`, `role.manage`^P, `role.grant`, `role.approve`^P, `role.revoke`^P, `scope.manage`, `rule.read`, `abac.manage`^P, `sod.manage`^P, `credential.read`, `credential.issue`^P, `credential.issue-write`^P, `credential.revoke`, `provider.manage`^P (provisional, `OQ-01`) |
| `module_management` | `module.read`, `module.toggle`^P, `module-settings.manage` |
| `logging` | `audit.search`, `audit.export`^P (provisional, `PRQ-20` is a `Should`), `oplog.read` |
| `domain_event_runtime` | `dead-letter.read`, `dead-letter.replay`^S^H, `ownership.transfer`^S^H |
| `data_lifecycle` | `subject-request.read`, `subject-request.intake`, `subject-request.verify`, `subject-request.execute`^P, `legal-hold.place`^P, `legal-hold.release`^P, `lifecycle-run.read`, `retention.read` |
| `email` | `template.read`, `template.manage`, `template.manage-security`^P, `message.read`, `suppression.read`, `suppression.manage` |
| `tenant_domain` | `domain.read`, `domain.register`^P, `domain.deactivate`^P |
| `media_library` | `media.read`, `media.register`, `media.edit-own`, `media.edit-any`, `media.delete-own`, `media.delete-any`, `media-state.read`^M, `published.read`^M |
| `blog_content` | `post.read-draft`, `post.create`, `post.edit-own`, `post.edit-any`, `post.publish`, `post.unpublish`, `post.delete-own`, `post.delete-any`, `revision.read`, `term.manage`^M, `menu.manage`^M, `widget.manage`^M, `published.read`^M |
| `seo_distribution` | `seo.manage`^M, `redirect.manage`^M, `seo.read`^M, `notfound.read` |
| `site_search` | `search-settings.manage`, `index.rebuild`, `querylog.read` |
| `newsletter` | `subscriber.read`, `subscriber.manage` |
| `site_profile` | `site-profile.manage`, `site-profile.read`^M |
| `visitor_analytics` | `report.read` |

Anonymous operations (search, suggest, telemetry, subscribe, subject-request intake and proof of control, host lookup) carry **no key**: they are the fixed action set of actor `A`, bounded by the verified origin, the endpoint class of [ADR-0011](../adr/0011-rate-limit-failure-posture-per-endpoint-class.md) and the limits of `REQ-028`, `REQ-064`, `REQ-066`, `PRQ-26`, `PRQ-28`.

### 5.2 Matrix

Columns: `TA` tenant admin, `ED` content editor, `AU` content author, `VW` viewer, `PO` privacy officer, `AD` auditor (templates `TR-01`…`TR-06`); `MR` consumer read credential, `MW` scoped write credential, `MB` session broker credential (`MC-R`, `MC-W`, `MC-B`); `AN` anonymous caller; `WK` worker (union of workloads); `OP` operator (action class of [section 3.5](#35-platform-operators), through a grant). Cell codes are those of [section 2.1](#21-cell-codes-in-the-rbac-matrix) plus `s` (a system effect of another operation: not grantable, not a permission) and `D` (delete only through the retention policy: `DUE` and not `HOLD`, [section 8.6](#86-the-hold-policy)). The `MW` column shows the keys a write credential **may** be scoped to (those flagged `^M` that mutate); a credential holds only its declared scopes.

| RB | Operation (permission key) | TA | ED | AU | VW | PO | AD | MR | MW | MB | AN | WK | OP |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `RB-01` | Read tenant settings and status history (`settings.read`) | A | - | - | - | - | A | - | - | - | - | A | - |
| `RB-02` | Read restricted-class settings (`settings.read-restricted`) | A | - | - | - | - | - | - | - | - | - | A | - |
| `RB-03` | Write settings (`settings.write`) | A+ | - | - | - | - | - | - | - | - | - | - | - |
| `RB-04` | Provision, suspend, reactivate, offboard a tenant (`tenant.*`) | - | - | - | - | - | - | - | - | - | - | - | OA-01…04 |
| `RB-05` | Read and update own profile (self rule) | A | A | A | A | A | A | - | - | - | - | - | - |
| `RB-06` | Read other profiles (`profile.read-others`) | A | - | - | - | - | - | - | - | - | - | - | - |
| `RB-07` | Write other profiles (`profile.write-others`) | A+ | - | - | - | - | - | - | - | - | - | - | - |
| `RB-08` | List principals, logins and other sessions (`principal.read`, `session.read-others`) | A | - | - | - | - | A | - | - | - | - | - | - |
| `RB-09` | Routine access administration: invite, unlock, revoke other sessions, business scope, revoke credential, module settings, templates of non-security purposes, search settings, site profile (`principal.invite`, `principal.unlock`, `session.revoke-others`, `scope.manage`, `credential.revoke`, `module-settings.manage`, `template.manage` for a template of a purpose that is not a security purpose (`RB-61`), `search-settings.manage`, `site-profile.manage`) | A | - | - | - | - | - | - | - | - | - | - | - |
| `RB-10` | Remove a principal, revoke a role assignment (`principal.remove`, `role.revoke`) | A+ | - | - | - | - | - | - | - | - | - | - | - |
| `RB-11` | Read role structure, ABAC and SoD rules, credential metadata (`role.read`, `rule.read`, `credential.read`) | A | - | - | - | - | A | - | - | - | - | - | - |
| `RB-12` | Manage custom roles and their permissions (`role.manage`) | A+ | - | - | - | - | - | - | - | - | - | - | - |
| `RB-13` | Request a role grant (`role.grant`) | A | - | - | - | - | - | - | - | - | - | - | - |
| `RB-14` | Approve or reject a role grant (`role.approve`; `SOD-01`; the rejection is `F8-10`) | A+ | - | - | - | - | - | - | - | - | - | - | - |
| `RB-15` | Manage ABAC and SoD rules (`abac.manage`, `sod.manage`) | A+ | - | - | - | - | - | - | - | - | - | - | - |
| `RB-16` | Issue a machine credential with read scopes (`credential.issue`) | A+ | - | - | - | - | - | - | - | - | - | - | - |
| `RB-17` | Issue a machine credential with a write scope (`credential.issue-write`; `SOD-02`) | A+ | - | - | - | - | - | - | - | - | - | - | - |
| `RB-18` | Manage federation providers (`provider.manage`; provisional) | A+ | - | - | - | - | - | - | - | - | - | - | - |
| `RB-19` | Unlock a locked administrator (`admin.unlock`) | - | - | - | - | - | - | - | - | - | - | - | OA-07 |
| `RB-20` | Read modules and their settings (`module.read`) | A | A | A | A | A | A | - | - | - | - | A | - |
| `RB-21` | Enable or disable a module (`module.toggle`) | A+ | - | - | - | - | - | - | - | - | - | - | - |
| `RB-22` | Search the audit of the own tenant (`audit.search`) | A | - | - | - | A | A | - | - | - | - | - | - |
| `RB-23` | Export audit (`audit.export`; provisional) | - | - | - | - | - | A+ | - | - | - | - | - | - |
| `RB-24` | Read the authorization-decision log (`oplog.read`) | - | - | - | - | - | A | - | - | - | - | - | - |
| `RB-25` | Append an audit row (system effect of any protected operation or denial) | s | s | s | s | s | s | s | s | s | s | s | s |
| `RB-26` | Alter or delete an audit row inside its retention period | - | - | - | - | - | - | - | - | - | - | - | - |
| `RB-27` | Delete audit rows after retention (retention path only) | - | - | - | - | - | - | - | - | - | - | D | - |
| `RB-28` | Read dead-letter and job status (`dead-letter.read`) | A | - | - | - | - | - | - | - | - | - | A | - |
| `RB-29` | Replay a dead letter (`dead-letter.replay`) | - | - | - | - | - | - | - | - | - | - | - | OA-06 |
| `RB-30` | Transfer runtime ownership (`ownership.transfer`) | - | - | - | - | - | - | - | - | - | - | - | OA-05 |
| `RB-31` | Idempotent retry of a high-risk mutation (key bound to the actor) | s | s | s | s | s | s | - | s | - | s | - | - |
| `RB-32` | Read subject requests, holds, lifecycle runs, retention (`subject-request.read`, `lifecycle-run.read`, `retention.read`) | - | - | - | - | A | A | - | - | - | - | A | - |
| `RB-33` | Record a subject request, verify the requester (`subject-request.intake`, `subject-request.verify`) | - | - | - | - | A | - | - | - | - | - | - | - |
| `RB-34` | Execute an export or erasure (`subject-request.execute`; `SOD-04`, `SOD-05`) | - | - | - | - | A+ | - | - | - | - | - | A | - |
| `RB-35` | Place a legal hold (`legal-hold.place`) | - | - | - | - | A+ | - | - | - | - | - | - | - |
| `RB-36` | Release a legal hold (`legal-hold.release`; `SOD-03`) | - | - | - | - | A+ | - | - | - | - | - | - | - |
| `RB-37` | Run the retention purge | - | - | - | - | - | - | - | - | - | - | D | - |
| `RB-38` | Read email templates (`template.read`) | A | A | - | - | - | - | - | - | - | - | A | - |
| `RB-39` | Read the email message log, recipient addresses included (`message.read`) | - | - | - | - | A | - | - | - | - | - | A | - |
| `RB-40` | Read and manage suppressions (`suppression.read`, `suppression.manage`) | A | - | - | - | A | - | - | - | - | - | A | - |
| `RB-41` | Read domains (`domain.read`) | A | - | - | - | - | A | - | - | - | - | - | - |
| `RB-42` | Register or deactivate a domain (`domain.register`, `domain.deactivate`) | A+ | - | - | - | - | - | - | - | - | - | - | - |
| `RB-43` | Read media, posts including drafts, revisions, terms, menus, widgets (`media.read`, `post.read-draft`, `revision.read`; `published.read` for `MR`) | A | A | O | A | - | - | P | - | - | - | P | - |
| `RB-44` | Create posts, register media (`post.create`, `media.register`) | A | A | A | - | - | - | - | - | - | - | - | - |
| `RB-45` | Edit or delete posts and media (`post.edit-own`, `post.edit-any`, `post.delete-own`, `post.delete-any`, `media.edit-*`, `media.delete-*`) | A | A | O | - | - | - | - | - | - | - | - | - |
| `RB-46` | Publish and unpublish posts (`post.publish`, `post.unpublish`) | A | A | - | - | - | - | - | - | - | - | - | - |
| `RB-47` | Manage terms, menus, widgets (`term.manage`, `menu.manage`, `widget.manage`) | A | A | - | - | - | - | - | A | - | - | - | - |
| `RB-48` | Read media state: public origin and quota (`media-state.read`) | A | A | - | - | - | - | A | - | - | - | A | - |
| `RB-49` | Manage SEO settings and redirects (`seo.manage`, `redirect.manage`) | A | A | - | - | - | - | - | A | - | - | - | - |
| `RB-50` | Read SEO settings and the site profile (`seo.read`, `site-profile.read`) | A | A | A | A | - | - | A | - | - | - | - | - |
| `RB-51` | Read not-found observations (`notfound.read`) | A | A | - | - | - | - | - | - | - | - | A | - |
| `RB-52` | Read the raw search query log (`querylog.read`) | A | - | - | - | A | - | - | - | - | - | D | - |
| `RB-53` | Rebuild the search index (`index.rebuild`) | A | - | - | - | - | - | - | - | - | - | A | - |
| `RB-54` | Read subscriber lists (`subscriber.read`) | A | - | - | - | A | - | - | - | - | - | A | - |
| `RB-55` | Suppress or correct a subscriber (`subscriber.manage`) | A | - | - | - | A | - | - | - | - | - | - | - |
| `RB-56` | Read analytics roll-ups (`report.read`) | A | A | - | A | - | - | - | - | - | - | A | - |
| `RB-57` | Read raw visit events | - | - | - | - | - | - | - | - | - | - | A | - |
| `RB-58` | Anonymous public operations: search and suggest (published content only), record a not-found path, submit allow-listed telemetry, subscribe, confirm and unsubscribe by token, submit a data-subject request and prove control of the address (`F8-11`), resolve the tenant of a verified host | - | - | - | - | - | - | - | - | - | A | - | - |
| `RB-59` | Hold the browser session of a consumer on its server, assert the end user's address and present the broker credential on every request of a session it issued (`session.broker`; class `MC-B`; `ALG-08`; `RR-03`) | - | - | - | - | - | - | - | - | A | - | - | - |
| `RB-60` | Import AWCMS data into a tenant under an approved wave grant (`tenant-data.import`; `ALG-22`) | - | - | - | - | - | - | - | - | - | - | - | OA-09 (importer login) |
| `RB-61` | Edit a template of a security purpose, `password_reset`, `invitation` or `newsletter_confirmation`, in addition to `RB-09` (`template.manage-security`; step-up; the system composes the link, `RR-02`) | A+ | - | - | - | - | - | - | - | - | - | - | - |

Reading the matrix `[R]`:

- **Default deny.** A blank or `-` is a denial, and an operation not in the table is denied (`REQ-016`). The matrix has no row for "all" or "admin".
- **`MB` holds one key.** The broker credential carries only `session.broker`; every other cell of its column is a denial, and it cannot read content (`ALG-08.V3`). It is also the second factor of every human request: a session it issued is accepted only together with it (`RR-03`, `AZV-50`).
- **`TA` does not hold everything.** It cannot read the authorization-decision log, place a legal hold, execute a subject request, read the message log or export audit. Those belong to `PO` and `AD`. A single-administrator tenant therefore cannot perform them; [section 14](#14-open-items-and-owner-decisions), group C, treats that consequence.
- **`AD` mutates nothing.** Every `AD` cell is a read; the role is the evidence reader whose independence `SOD-07` protects.
- **Consumer reads (`MR`) see only `P` rows**: published, live content of the credential-bound tenant (`REQ-056`, `REQ-057`).
- **`WK` is the union** of the workloads of [section 3.4](#34-worker-workloads); a per-workload split is a matter of grants only ([section 9](#9-grants-per-database-role-and-catalogue-checks)). The worker has no cell on credential tables, access-control tables or `AD`-class stores except the retention delete.
- **`RB-43` reads for `AU`** are limited to own rows (`O`): an author sees own drafts and media but not those of others, and reads terms, menus and widgets only as published values `[A]`.

### 5.3 Grant rules

`[R]` Rules the permission model must keep; each is enforced in the application and, where stated, backed by the database:

1. **A grantor cannot exceed itself (`PRQ-19`, `THR-029`).** A role assignment, a role edit or a machine-credential scope succeeds only if the actor holds every permission being given. Database backstop: the `INSERT` policies of `TBL-020` and `TBL-021` require `NOT EXISTS` of a permission carried by the target role that the actor does not hold (`RP-03`).
2. **Platform-scope keys never reach a tenant role** (a constraint trigger on `TBL-020`, ERD `TBL-018`). Operators hold them only through `OPT-01`.
3. **Privileged and platform-scope keys are never machine scopes** (a constraint trigger on `TBL-013`): a machine credential cannot answer a step-up and must not carry platform authority.
4. **Explicit deny wins.** A `role_permissions` row with `effect = 'deny'` removes the key whatever other roles allow; a `deny` rule of `abac_policies` (application layer) does the same for its conditions.
5. **A role grant is two acts.** The request and the approval are distinct rows by distinct principals (`TBL-022`, `SOD-01`); a grant without an approved request exists only for seeded and provisioning rows and for direct grants of roles that carry **no privileged key** (`grant_request_id IS NULL`, ERD `TBL-021`, `X-11`); the approver is neither the requester nor the **target** of the grant (`X-12`).
6. **System roles are immutable** (`is_system`); a custom role with live assignments cannot be deleted.
7. **Revocation is immediate at the database.** Permission tests read live rows, so a revoked assignment denies on the next statement; the bound of `PD-07` (5 s) is for any cache, and a cache loss must default to deny (`REQ-030`, `AD-18`, `THR-030`).
8. **A tenant must not be able to lock itself out of the duties it must perform.** See `SOD-01` and group C of [section 14](#14-open-items-and-owner-decisions) on the minimum number of holders.
9. **`session.broker` belongs to one class.** The key is machine-eligible only for `MC-B`: it must be the only scope of its credential, the credential must have `allowed_cidrs`, and it is issued under the grantor rule, the machine-eligible rule and step-up like any credential (a trigger on `TBL-013`, `X-08`, `AZV-47`).

## 6. ABAC attributes

### 6.1 Attribute catalogue

`[R]` An attribute is a fact about the actor, the resource or the context, read from a trusted server-side source. **No attribute is taken from a request body, header or query** except the asserted tenant, which is only checked against the credential or verified origin (`REQ-014`, `REQ-045`). The fixed attributes below are the ones the database can enforce; they are the "ABAC" a reviewed static policy can carry. Tenant-defined rules ([section 6.3](#63-tenant-defined-rules-abac_policiesrule)) are application-layer only.

| AT | Attribute | Source (ERD) | Applies to | Enforced | If missing |
|---|---|---|---|---|---|
| `AT-01` | Tenant | `app.current_tenant_id`; `principals.tenant_id`; `machine_credentials.tenant_id`; verified host or origin (`TBL-051`) | Every tenant-scoped table | Application, and DB fence `F` | Deny |
| `AT-02` | Tenant status | `tenants.status` (`TBL-001`) | Every request of `awbms_app` | Application (never only cached, `REQ-030`), and DB `FS` | Deny |
| `AT-03` | Principal state | `principals.status`, `locked_until`, `removed_at` (`TBL-004`) | Human actors | Application, and inside `PERM` | Deny |
| `AT-04` | Assignment validity | `role_assignments.valid_from`, `valid_until`, `revoked_at` (`TBL-021`) | Every permission test | Application, and inside `PERM` | Deny |
| `AT-05` | Ownership | `author_principal_id` (`TBL-055`, `TBL-056`), `uploaded_by_principal_id` (`TBL-052`), `principal_id` (identity tables), `created_by_principal_id` (`TBL-012`) | Content and self-service rows | Application, and DB predicate `OWN` | Deny the `-own` form |
| `AT-06` | Content status | `blog_posts.status`, `published_at`; `media_objects.status` | Posts, media, search copy | Application, and DB predicate `PUB` | Treat as not published |
| `AT-07` | Soft delete | `deleted_at` | Posts, media | Application, and DB predicate `LIVE` | Treat as deleted |
| `AT-08` | Data classification | `Cl` of the data dictionary (`P`, `I`, `C`, `R`, `S`); row attributes `value_class` (`TBL-002`, `TBL-028`) and `privacy_class` (`TBL-032`) | Columns and rows that hold personal or secret data | Application (redaction, step-up), and DB predicate `CLS` plus column grants | Treat as `R`; `S` is never returned outside mode `X` |
| `AT-09` | Session assurance | `sessions.assurance_level`, `authenticated_at`, `step_up_at` (`TBL-011`) | Privileged keys | **Application only** (the session row is not consulted by policies) | Deny the privileged key |
| `AT-10` | Explicit deny | `role_permissions.effect = 'deny'` (`TBL-020`); `abac_policies.effect = 'deny'` (`TBL-024`) | Every permission test | Application; the `role_permissions` form also inside `PERM` | n/a (a deny wins) |
| `AT-11` | Legal hold | `legal_holds` (`TBL-042`) | Every delete | Application, and DB `HOLD` (restrictive) | Treat as held when the lookup fails |
| `AT-12` | Module enabled | `tenant_modules.enabled` (`TBL-027`) | Every key of a module | Application, and inside `PERM` | Deny |
| `AT-13` | Business scope | `business_scope_assignments.scope_type`, `scope_value` (`TBL-023`) | Operations a tenant restricts by scope | Application only in v1 `[A]` | Deny the scoped operation |
| `AT-14` | Credential attributes | `machine_credentials.expires_at`, `revoked_at`, `allowed_cidrs`; `machine_credential_scopes` | Machine actors | Application (the network address is derived at the trusted hop, `PRQ-03`; the database never sees it), and expiry, revocation and scope inside `MCS` | Deny |

The spike's attributes **region** and **clearance** proved the pattern (membership row plus per-command policy, [section 10.1](#101-what-the-spike-already-proves)). No `REQ-` asks for either, so they are **not adopted**: region maps onto `AT-13` and clearance onto `AT-08` if a tenant ever needs them `[A]`. The spike's `blocked` flag corresponds to `AT-10` and `AT-11`; the step 5 draft has no per-resource deny column.

### 6.2 Evaluation rules

1. **Default deny.** No applicable allow means deny. An attribute that cannot be read means deny; a lookup that errors means deny (`REQ-016`, validation §13).
2. **Deny overrides allow**, across roles and across `abac_policies`.
3. **ABAC narrows, it never widens.** A tenant-defined `allow` rule can only restrict an operation that RBAC already allows to the keys it names; it cannot grant a key. If at least one `allow` rule applies to a key, one of them must match.
4. **Order** is that of [section 4](#4-authorization-pipeline-and-where-each-layer-is-enforced). A cheaper layer that denies ends the decision; the denial is audited with the deciding layer (`authz_decisions.deciding_layer`, `TBL-030`).
5. **No side effects, no expressions.** A rule evaluates attributes; it calls nothing.
6. **Single source.** An attribute value used by the application and by a policy comes from the same column, so the two layers cannot disagree on a definition (the no-duplicate rule, validation §2.1).

### 6.3 Tenant-defined rules (`abac_policies.rule`)

`[R]` Step 5 leaves the shape of `abac_policies.rule` to this step. A deliberately small closed shape, validated on write and again at evaluation (unknown attribute or operator means the rule is invalid and **denies**):

```json
{
  "v": 1,
  "applies_to": ["blog_content:post.publish"],
  "all": [
    { "attr": "resource.status", "op": "in", "values": ["draft"] },
    { "attr": "actor.assurance_level", "op": "gte", "value": 1 }
  ]
}
```

- **Attributes** (closed list): `resource.status`, `resource.owner_is_actor`, `resource.classification`, `resource.module`, `actor.assurance_level`, `actor.scope.<scope_type>`.
- **Operators**: `eq`, `ne`, `in`, `not_in`, `lte`, `gte`. Only a conjunction (`all`); a disjunction is two rules. At most 8 conditions per rule `[A]`.
- **Not in v1**: regular expressions, functions, time-of-day conditions, cross-resource joins, any attribute taken from a request.
- `applies_to` names declared keys (`TBL-018`); a rule that names an undeclared key is refused on write.

A policy language or an external engine is **not** adopted ([section 1](#1-purpose-scope-and-limits)). Revisit when a requirement cannot be expressed in this shape and a benchmark justifies more.

## 7. Separation of duties

`[D]` `REQ-018` requires refusing a single principal that performs two actions the catalogue declares conflicting; `PD-17` leaves the catalogue to step 6 and starts with role-grant request versus approval. `THR-029` names a catalogue that misses a conflicting pair as a threat. `[R]` Proposed catalogue, seeded per tenant into `sod_rules` (`TBL-025`) for the tenant pairs and fixed in the operator model for the platform pairs:

| SoD | Duty A | Duty B | Why | Enforced at | Database backstop (this draft) | Source |
|---|---|---|---|---|---|---|
| `SOD-01` | Request a role grant (`role.grant`) | Approve that grant (`role.approve`) by a principal who is neither the requester nor the target (`X-12`); a **rejection** takes the same test, because the same `CHECK` covers `approver_principal_id` (`F8-10`) | The scenario of `REQ-018`: approving one's own privilege grant. Proposed scope: a role that carries any privileged key (group C) | Action (same grant) | `CHECK (approver <> requester)` exists in `TBL-022`; add an `INSERT` policy on `TBL-021` that requires an approved request when the target role carries a privileged key; the `CHECK` also refuses `approver = target` (`X-12`) | `REQ-018`, `PD-17`, `THR-029` |
| `SOD-02` | Issue a write-scope machine credential (`credential.issue-write`) | Approve that issuance | A leaked or abused write credential is the high-risk case of `PRQ-13` and `THR-017` | Action | **None**: the step 5 draft has no approval row for credentials. Application only until a table exists. `Should` | `REQ-012`, `PRQ-13`, `THR-017`, `THR-018` |
| `SOD-03` | Place a legal hold (`legal-hold.place`) | Release that hold (`legal-hold.release`) | One person must not both freeze and unfreeze the evidence | Action (same hold) | `UPDATE` policy on `TBL-042`: the actor is not `placed_by_principal_id` | `REQ-042`, `THR-048` |
| `SOD-04` | Verify the requester (`subject-request.verify`) or release a hold that covers the subject (`legal-hold.release`) | Execute the export or erasure (`subject-request.execute`) of the same request | Forged or hasty requests are the main lifecycle abuse; erasure is irreversible | Action (same request) | **None for the verifier**: `TBL-041` records `requester_verified_at` but not who verified. Needs `verified_by_principal_id` ([section 12](#12-points-where-the-step-5-draft-needs-correction)) | `PRQ-29`, `PPRQ-03`, `THR-048`, `REQ-043` |
| `SOD-05` | Be the data subject of a request | Process that request | A staff member must not approve or execute a request about themselves | Action | `UPDATE` policy on `TBL-041`: not (`subject_kind = 'principal'` and `subject_ref` is the actor) | `PPRQ-03`, `REQ-085` |
| `SOD-06` | Request an operator grant for a high-impact class (`OPT-01`) | Approve it | `PRQ-21`: second-person approval | Action | `CHECK (approved_by_login <> db_login)`; the approving `UPDATE` policy requires `session_user` to be a different operator login | `PRQ-21`, `THR-063` |
| `SOD-07` | Hold an operator login (`awbms_operator` member) | Hold a platform-tenant auditor role (`TR-06` in the platform tenant) | The auditor of operator actions must not be an operator | Assignment | **By construction**: the two identities live in different systems (a database login and an application principal). The link between a person and both is not modelled, so it is a process control `[A]` | `PRQ-21`, `PPRQ-16`, `THR-063`, `THR-034` |
| `SOD-08` | Read or export the evidence (`audit.export`, `oplog.read`) | Change the controls the evidence covers (`role.*`, `credential.*`, `legal-hold.*`, `abac.manage`, `sod.manage`, `module.toggle`) | An auditor who can alter roles can erase their own trail | Assignment (and action) | A reviewed constraint trigger on `TBL-020` and `TBL-021` that consults `sod_rules`. `TA` keeps `audit.search` (`REQ-024`), which is not in the conflict set; `sod_rules` stores the set rule expanded into one row per pair of an evidence key and a control key (`X-20`, ERD `TBL-025`) | `REQ-021`, `REQ-024`, `THR-033`, `THR-034` |

Mechanics `[R]`:

- **Both times.** `sod_rules.enforce_at` (`assignment`, `action`, `both`) says when. Assignment-time rules refuse the grant that would create the conflict; action-time rules refuse the second act on the same object by the same principal. A rule is evaluated by the central decision (layer L9) and the database backstop above is independent of it.
- **Seeded rules are immutable.** A tenant administrator who could disable `SOD-01` could approve their own grant. The step 5 draft has no `is_system` marker on `sod_rules`; one is proposed ([section 12](#12-points-where-the-step-5-draft-needs-correction)). A tenant may add further pairs but not weaken the seeded ones.
- **Every refusal is audited** with the rule identifier (`REQ-018` acceptance scenario, `REQ-022`).
- **Single-principal tenants.** A tenant with one holder of `role.approve` can never satisfy `SOD-01` for a privileged grant. The catalogue is therefore tied to group C of [section 14](#14-open-items-and-owner-decisions), not decided here.

## 8. Row-level security per table

`[D]` from the step 5 draft and ADR-0014: every tenant-scoped table is `ENABLE` and `FORCE ROW LEVEL SECURITY` with one `RESTRICTIVE` tenant fence; permissive per-command policies come on top and can narrow but never widen the fence ([ERD §3.3](../data/AWBMS-ERD-DATA-DICTIONARY.md#33-tenant-fence)); the hold policy on `DELETE` is restrictive ([ERD §3.7](../data/AWBMS-ERD-DATA-DICTIONARY.md#37-retention-and-legal-hold)); cross-tenant reads use a second, column-limited `SELECT` policy and a per-tenant worker claim, with **no definer function** (group C). `[F]` The fence, per-command policies, column grants and context-bound transactions are proven for one probe table pair by the spike ([section 10.1](#101-what-the-spike-already-proves)). Everything else in this section is `[R]`.

### 8.1 Context carriers

The tenant-bound transaction wrapper sets these **transaction-local** settings (`set_config(..., true)`, so they die with the transaction; `THR-021`). They are context, not credentials ([section 2.3](#23-actor-letters-in-the-rls-tables)).

| Setting | Value | Used by |
|---|---|---|
| `app.current_tenant_id` | the tenant uuid, bound as data | `F`, `FS`, every predicate. Unset or empty yields `NULL` and denies |
| `app.current_actor_kind` | `human`, `machine`, `anonymous`, `authenticating`, `worker`, `importer` | `KIND`, mode `X` |
| `app.current_actor_id` | principal id, machine-credential id, or (mode `X`) the principal or subject being authenticated; empty for anonymous | `ACT`, `OWN`, `SELF`, `PERM`, `MCS` |
| `app.current_lookup_key` | the one login, token hash or address a pre-authentication, send-guard or limiter transaction was opened for | `LK`: bounds mode `X`, `TBL-071` and `TBL-077` to the row asked for, so a handler defect cannot list all subscribers or hashes |

The importer sets `app.current_tenant_id` and `app.current_actor_kind = 'importer'` and nothing else. The operator sets none of these: its identity is `session_user` and its tenant context is the same `app.current_tenant_id`, subject to the grant ([section 8.7](#87-operator-policies)).

### 8.2 Predicates

Non-normative shapes; the actual policies are step 7 and must pass the catalogue checks of [section 9](#9-grants-per-database-role-and-catalogue-checks). Settings are read with the two-argument `current_setting(name, true)` so an unset value is `NULL`, never an error.

| Name | Meaning | Shape |
|---|---|---|
| `F` | Tenant fence, `RESTRICTIVE`, all commands, `TO awbms_app, awbms_worker, awbms_operator, awbms_importer` | `tenant_id = NULLIF(current_setting('app.current_tenant_id', true), '')::uuid` for both `USING` and `WITH CHECK` (the ERD names app and worker only; operator is added, [section 12](#12-points-where-the-step-5-draft-needs-correction)) |
| `FS` | Tenant is active, `RESTRICTIVE`, all commands, `TO awbms_app` only | `(SELECT status FROM tenants WHERE id = <tenant>) = 'active'`: an uncorrelated scalar, so evaluated once per statement `[A]` (`VG-09`). The worker, operator and importer are exempt so offboarding, recovery and import can run |
| `KIND(k)` | The context actor kind is `k` | `current_setting('app.current_actor_kind', true) = 'k'` |
| `ACT` | The context actor id | `NULLIF(current_setting('app.current_actor_id', true), '')::uuid` |
| `SELF(col)` | The row is the human actor's own | `KIND(human) AND col = ACT` |
| `OWN(col)` | The row is owned by the human actor | as `SELF`; kept distinct for readability of `-own` keys |
| `PERM(k)` | The human actor holds key `k` | `KIND(human)` and: the principal is `active`, an unrevoked `role_assignments` row is within `valid_from`/`valid_until`, its role is `active`, a `role_permissions` row for `k` has `effect = 'allow'`, the module of `k` is enabled in `tenant_modules`, and **no** `deny` row exists for `k` through the actor's roles. An uncorrelated `EXISTS`, so one evaluation per statement `[A]`. `ANY(k1, k2)` is the disjunction |
| `MCS(k)` | The machine actor holds scope `k` | `KIND(machine)` and an unrevoked, unexpired `machine_credentials` row `id = ACT` with a `machine_credential_scopes` row for `k` |
| `LK(col)` | The row is the one the transaction was opened for | `col = NULLIF(current_setting('app.current_lookup_key', true), '')` (cast to the column type) |
| `PUB` | Published and live | `status = 'published' AND deleted_at IS NULL` (media: `status = 'available'`) |
| `LIVE` | Not soft-deleted | `deleted_at IS NULL` |
| `CLS(col)` | Classification gate on a row attribute | the value is not `R`, or the actor also holds the restricted key named in the registry |
| `DUE` | The row is past its purge time | `purge_after IS NOT NULL AND purge_after <= now()` |
| `HOLD` | No unreleased legal hold covers the row, `RESTRICTIVE`, `DELETE` only, `TO awbms_app, awbms_worker` | `NOT EXISTS (SELECT 1 FROM legal_holds h WHERE h.tenant_id = <this>.tenant_id AND h.released_at IS NULL AND <covers this row>)`, [section 8.6](#86-the-hold-policy) |
| `OPG(c)` | An operator grant (for `OA-09`, an importer grant) is in force | [section 8.7](#87-operator-policies), [section 8.8](#88-importer-policies) |

### 8.3 Policy patterns

Each tenant-scoped table in the registry names one pattern. A cell lists the permissive policies per actor letter ([section 2.3](#23-actor-letters-in-the-rls-tables)); every table is additionally under `F` and, for `awbms_app`, `FS` unless the registry says otherwise. A privilege that is not listed is not granted.

| RP | Pattern | `SELECT` | `INSERT` | `UPDATE` | `DELETE` |
|---|---|---|---|---|---|
| `RP-01` | Global reference, read-only | Table grant only to `awbms_app` and `awbms_worker`; row security not enabled (allow-list, `PRQ-14`) | none (migrator through the owner) | none | none |
| `RP-02` | `tenants` | `H,M,A,X`: own row; `W`: all rows, columns `id`, `status`; `O`: with a grant | `O`: provisioning grant | `O`: lifecycle grants, column-listed | `W`: `DUE` and `HOLD` |
| `RP-03` | Access-control structure (`TBL-019` to `TBL-025`) | `H`: tier-2 read (`KIND(human)` inside the fence) for `TBL-019` to `TBL-021`, `TBL-024`, `TBL-025`; `SELF` or `PERM` for `TBL-022`, `TBL-023` (recursion and input-visibility notes below) | `H`: `PERM(key)`; for role assignments and role edits also the grantor rule of [section 5.3](#53-grant-rules) | `H`: `PERM(key)`, not for `is_system` rows; revocation columns only for assignments | `H`: only roles and role permissions, `PERM(role.manage)` and no live assignment; others by retention `W`: `DUE` and `HOLD` |
| `RP-04` | Credential table | `X`: `LK` or `principal_id = ACT` only; no `H` read of a secret column outside the row's owner; **no worker `SELECT` of an `S` column** | `X` where the flow creates it; `H` where an administrator issues it | column-listed, by `X` or by `SELF` | `W`: `DUE` and `HOLD`, with `SELECT` limited to `tenant_id`, `id`, `purge_after` |
| `RP-05` | Audit, append-only (`TBL-029`) | `H`: `PERM(audit.search)`; `W`: columns `tenant_id`, `id`, `occurred_at`, `purge_after` | any actor: `WITH CHECK` the row's `actor_kind` equals the context kind and `actor_ref` equals `ACT` (or is `NULL` for `anonymous` and `system`) | **no grant** (and a trigger rejects it) | `W`: `DUE` and `HOLD`; no `TRUNCATE`; partitions dropped only by the owner when no held row remains (ADR-0014 group B) |
| `RP-06` | Operational decision log (`TBL-030`) | `H`: `PERM(oplog.read)` | any actor, `WITH CHECK` as `RP-05` | none | `W`: `DUE` and `HOLD`. Separate schema `oplog` with grants separate from `audit` (`REQ-023`) |
| `RP-07` | Runtime queue rows (`TBL-032` to `TBL-036`) | `H`: `PERM(dead-letter.read)` on rows in a dead-letter state; `W`: inside the fence; `O`: dead-lettered rows with a grant | any actor in the business transaction: `WITH CHECK` pending state, zero attempts, no dispatch time (`REQ-033`); `W` for delivery, effect and run rows | `W`: state columns; `O`: reset a dead letter to pending with a grant | `W`: `DUE` and `HOLD` |
| `RP-08` | Idempotency (`TBL-038`) | `H,M`: `actor_key` equals the typed context actor (`THR-037`) | as `SELECT` | as `SELECT`, status and response columns | `W`: `expires_at <= now()` |
| `RP-09` | Identity, self or permission (`TBL-004` to `TBL-006`, `TBL-016`) | `H`: `SELF` or `PERM(key)`; `X`: `LK` or `ACT` | `H`: `PERM(principal.invite)`; `X`: acceptance; `O`: provisioning | `H`: `SELF` own columns or `PERM(key)`; `X`: counters, activation; `O`: unlock grant | `W`: `DUE` and `HOLD` |
| `RP-10` | Lifecycle records and ledgers (`TBL-041` to `TBL-045`) | `H`: `PERM(key)`; `W`: inside the fence (the hold lookup of `TBL-042` is readable by every human of the tenant, [section 8.6](#86-the-hold-policy)) | `H`: `PERM(key)`; ledgers by `W` in the erasure or purge transaction | `H`: verification, execution, release with the `SOD` conditions; `W`: progress | `W`: `DUE` and `HOLD`, except ledgers (not held) |
| `RP-11` | Email (`TBL-046` to `TBL-050`) | `H`: `PERM(key)`; `W`: inside the fence (`awbms_app` never selects `TBL-047.variables`) | `W` (messages, attempts); `H` for templates and suppressions; `A` for signed provider callbacks | `W`; `H` for templates (`PERM(template.manage)`, and `PERM(template.manage-security)` when `template_key` is a security purpose) and suppressions | `W`: `DUE` and `HOLD` |
| `RP-12` | Settings, key-value or single row | `H`: `PERM(key)` and `CLS`; `W`: inside the fence; `A,M,X`: only `value_class = 'I'` rows where the table has one | `H`: `PERM(key)`; `O`: provisioning seed | `H`: `PERM(key)`, column-listed | `H`: `PERM(key)` for key-value tables; `W`: `DUE` and `HOLD` |
| `RP-13` | Content with status and ownership (`TBL-052`, `TBL-055` to `TBL-061`) | `H`: `PERM(read-key)` or `OWN` with the `-own` key; `M`: `MCS` and `PUB`; `W`: `PUB` or `DUE` | `H`: `PERM(create-key)`, `WITH CHECK` `OWN`, draft or pending state only | `H`: edit-any or `OWN` edit-own, `LIVE`; publication needs the publish key in `WITH CHECK`; ownership columns not granted | no `H` delete (soft delete is an `UPDATE` of `deleted_at`); `W`: `DUE` and `HOLD` |
| `RP-14` | Anonymous intake (`TBL-064`, `TBL-068`, `TBL-073`) | `H`: `PERM(key)` for the readable ones; `W` | `A`: `WITH CHECK` allow-listed, length-bounded columns (`PPRQ-09`, `PPRQ-19`) | `A`: counter columns of `TBL-064` only; `W`: null-out of query text | `W`: `DUE` and `HOLD` |
| `RP-15` | Derived copy (`TBL-065`, `TBL-067`, `TBL-074`) | `A`: published rows of `TBL-065`; `H`: `PERM(key)` where listed; `W` | `W` only; the `WITH CHECK` of `TBL-065` requires a published, live source | `W` | `W`: removal on unpublish **not blocked by `HOLD`** (a derived copy is rebuilt, `REQ-041`); other deletes `DUE` |
| `RP-16` | Append-only tenant ledger (`TBL-003`, `TBL-013`, `TBL-036`, `TBL-044`, `TBL-045`, `TBL-048`, `TBL-050`, `TBL-056`) | `H`: `PERM(key)` where listed; `W` | the writer named in the registry | **no grant** | `W`: `DUE` and `HOLD`; ledgers `TBL-044` and `TBL-045` are not held |
| `RP-17` | Special global (`TBL-031`, `TBL-037`, `TBL-071`, `OPT-01`, `TBL-077`) | per table, [section 8.4](#84-per-table-registry) | per table | per table | per table |
| `RP-18` | `tenant_domains` (`TBL-051`) | [section 8.5](#85-the-two-cross-tenant-read-paths) | `H`: `PERM(domain.register)`, pending only | `H`: deactivate; `W`: verification | `W`: `DUE` and `HOLD` |
| `RP-19` | Newsletter (`TBL-069`, `TBL-070`) | `H`: `PERM(subscriber.read)`; `X`: `LK`; `W` | `X`: subscribe and token issue, pending state | `X`: `LK`, confirm or unsubscribe; `H`: `PERM(subscriber.manage)`; `W`: send time | `W`: `DUE` and `HOLD`; no `H` delete (erasure goes through the lifecycle run) |

**Two constraints on `RP-03` `[A]`.**

1. *Recursion.* `PERM(k)` reads `role_assignments`, `roles` and `role_permissions`. If one of those tables had a `SELECT` policy that itself called `PERM`, PostgreSQL would be asked to expand a policy that refers to its own table, which it refuses as infinite recursion. These three tables therefore get a **tier-2 read** (`KIND(human)` inside the fence: any human principal of the tenant may read the role structure), and the permission test sits on their **writes**, where the backstop matters most (`THR-029`).
2. *Input visibility.* The central decision reads `abac_policies`, `sod_rules`, `tenant_modules` and `legal_holds` in the **actor's** transaction. Row security turns "cannot read" into "no row", so an actor who could not read a `deny` rule, a separation-of-duties rule or a legal hold would be treated as if none existed, which fails open. These inputs are therefore also tier-2. The consequence is that a tenant's role structure, rules and the existence of a hold are readable by every human principal of that tenant at the database level, while the application restricts what is returned (`RB-11`).

Both are verified, not assumed, by `AZV-05` and `AZV-33`.

### 8.4 Per-table registry

Every tenant-scoped table (`T`) is under `F` and, for `awbms_app`, `FS`; the exceptions are `TBL-051` ([section 8.5](#85-the-two-cross-tenant-read-paths)) and the global tables. All 74 tables of the step 5 draft v0.1.1 appear once, in order, followed by `TBL-075` and the global operator table (`OPT-01`, `TBL-076`), both added in ERD v0.2.0, by `TBL-077` (added in ERD v0.3.0) and by `TBL-078` (added in ERD v0.5.0), so all 78 tables are covered. Every importer (`IM`) `INSERT` is stated once, in [section 8.8](#88-importer-policies), not per row. Cells list the permissive policies per actor letter; `PERM`, `LK`, `OWN`, `SELF`, `PUB`, `DUE` and `HOLD` are defined in [section 8.2](#82-predicates). "Inside the fence" means no predicate beyond `F`. A cell of `-` means no policy, hence no access. Column grants are listed where the grant is narrower than the table.

**Hold column.** `Y` the row is held by its own `id` (table name and row id in `TBL-042`); `Yp` held through its parent row, because the table has a composite natural key that `TBL-042.row_id` cannot address ([section 12](#12-points-where-the-step-5-draft-needs-correction)); `Nr` reference or expiry data, no hold; `Nl` ledger or hold record, deliberately not held; `Nd` derived copy that must be removable on unpublish.

**Reading rule for authorization inputs.** A table the central decision reads on every request (`TBL-019` to `TBL-021`, `TBL-024`, `TBL-025`, `TBL-027`, `TBL-042`) must be readable by the actor it governs. Otherwise row security turns "cannot read" into "no row", and a missing `SoD` rule, `deny` rule or legal hold would **fail open**. These tables therefore have a tier-2 read, and the consequence for visibility is accepted in group A of [section 14](#14-open-items-and-owner-decisions).

| TBL | Table | RP | `SELECT` | `INSERT` | `UPDATE` | `DELETE` | Hold | Notes and column grants |
|---|---|---|---|---|---|---|---|---|
| `TBL-001` | `tenants` | `RP-02` | `H,M,A,X`: `id` is the context tenant; `W`: all rows; `O`: `OPG(any)` | `O`: `OPG(OA-01)`, `status = 'provisioning'` | `O`: `OPG(OA-01…04)` covering the id | `W`: `DUE` and `HOLD` (final removal, `[O]`) | `Y` | `G`. No `F`, no `FS`. `H,M,A,X` columns `id`, `tenant_key`, `display_name`, `status`, `status_changed_at`; `W` columns `id`, `status`; operator-only `deployment_ref`, `purge_after`. Needs a platform marker ([section 3.5](#35-platform-operators)); the `platform` kind is fenced from tenant features (`RR-19`, `CK-13`) |
| `TBL-002` | `tenant_settings` | `RP-12` | `H`: `PERM(settings.read)` and `CLS(value_class)`, class `R` also needs `settings.read-restricted`; `W`: inside the fence | `H`: `PERM(settings.write)`; `O`: `OPG(OA-01)` | `H`: `PERM(settings.write)` | `H`: `PERM(settings.write)`; `W`: `DUE` | `Y` | `UPDATE` columns `value`, `value_class`, `updated_by_principal_id` |
| `TBL-003` | `tenant_status_transitions` | `RP-16` | `H`: `PERM(settings.read)` | `O`: `OPG(OA-01…04)`, same transaction as the status change | - | `W`: `DUE` and `HOLD` | `Y` | Append-only. The ERD gives `INSERT` to `awbms_app`, but status changes are operator-only ([section 12](#12-points-where-the-step-5-draft-needs-correction)) |
| `TBL-004` | `principals` | `RP-09` | `H`: `SELF(id)` or `PERM(principal.read)`; `X`: `id = ACT` | `H`: `PERM(principal.invite)`, status `invited`; `O`: `OPG(OA-01)` (initial administrator) | `H`: `PERM(principal.remove)` (`status`, `removed_at`, `purge_after`) or `PERM(principal.unlock)` (`locked_until`, `failed_login_count`); `X`: `id = ACT` (counters, `last_login_at`, `invited` to `active`); `O`: `OPG(OA-07)` | `W`: `DUE` and `HOLD` | `Y` | Column grants separate the three writers. No address or user-agent column to protect. `status = 'locked'` is an administrative lock and `locked_until` is the timed lock (`X-05`) |
| `TBL-005` | `principal_logins` | `RP-09` | `H`: `SELF(principal_id)` or `PERM(principal.read)`; `X`: `LK(login_normalized)` or `LK(email_normalized)` | `H`: `PERM(principal.invite)`; `X`: invitation acceptance; `O`: `OPG(OA-01)` | `H`: `SELF` (email change; step-up in the application) | `W`: `DUE` and `HOLD` (erasure deletes it) | `Y` | Class `R` columns. Erasure removes this row and `TBL-006`, keeping the opaque principal id audit rows name |
| `TBL-006` | `profiles` | `RP-09` | `H`: `SELF(principal_id)` or `PERM(profile.read-others)` | `H`: `SELF` at activation; `X`: acceptance; `O`: `OPG(OA-01)` | `H`: `SELF` or `PERM(profile.write-others)` | `W`: `DUE` and `HOLD` | `Yp` | `REQ-015`: own profile without a permission; another user's only with `profile.read-others`. `display_name` length by `CHECK` |
| `TBL-007` | `password_credentials` | `RP-04` | `X`: `principal_id = ACT` | `X`: acceptance, reset | `X`: rehash, reset; `H`: `SELF` (change; step-up in the application) | `W`: `DUE` and `HOLD`, `SELECT` limited to `tenant_id`, `principal_id`, `purge_after` | `Yp` | `S` column `password_hash`: `CHECK` on format; **no** worker grant except the delete. `UPDATE` columns `password_hash`, `hash_origin`, `needs_rehash`, `password_changed_at`, `must_change` |
| `TBL-008` | `mfa_factors` | `RP-04` | `X`: `principal_id = ACT`; `H`: `SELF` | `H`: `SELF`, status `pending`, `enrolment_session_id` is the current session | `X`: `failed_attempts`, `locked_until`, `last_used_step`; `H`: `SELF` (activate, revoke) | `W`: `DUE` and `HOLD` | `Y` | `S` column `secret_ciphertext`: authenticated ciphertext; key by `key_id` (`PRQ-33`) |
| `TBL-009` | `mfa_recovery_codes` | `RP-04` | `X`: `principal_id = ACT` | `H`: `SELF` (generation at enrolment) | `X`: `used_at`, once (`PRQ-10`) | `W`: `DUE` and `HOLD` | `Y` | `S` column `code_hash` (keyed hash) |
| `TBL-010` | `mfa_challenges` | `RP-04` | `X`: `principal_id = ACT`; `H`: `SELF` | `X`: sign-in; `H`: `SELF`, purpose `step_up` | `X`: `attempts`, `consumed_at`; `H`: `SELF` | `W`: `DUE` and `HOLD` | `Y` | `S` column `challenge_hash` |
| `TBL-011` | `sessions` | `RP-04` | `X`: `LK(token_hash)`; `H`: `SELF(principal_id)` or `PERM(session.read-others)` | `X`: sign-in | `X`: `LK` (`last_seen_at`, `idle_expires_at`; for in-place rotation `token_hash`, `hash_alg`, `assurance_level`, `step_up_at`; `X-07`); `H`: `SELF` (logout) or `PERM(session.revoke-others)` (`revoked_at`, `revoke_reason_code`) | `W`: `DUE` and `HOLD` | `Y` | Session validation is mode `X` (the actor is not yet known). `S` column `token_hash` is a hash of a high-entropy token (ERD assumption 8). Column-level `UPDATE` grants and the credential epoch are in ERD `TBL-011` (`X-06`, `X-07`). `assurance_level` 0, 1, 2 is the contract value `aal0`, `aal1`, `aal2` (`F8-08`); the matrix layer `L2` reads it unchanged. `issuing_credential_id` is written at the `INSERT` and never updated; validation requires the same `MC-B` on the request (`RR-03`, `AZV-50`) |
| `TBL-012` | `machine_credentials` | `RP-04` | `X`: `LK(secret_hash)`; `M`: `id = ACT`; `H`: `PERM(credential.read)` | `H`: `PERM(credential.issue)` or `PERM(credential.issue-write)`, `created_by_principal_id = ACT`, `expires_at` bounded; a non-empty `allowed_write_actions` needs `PERM(credential.issue-write)` and a write scope (`F8-04`) | `H`: `PERM(credential.revoke)` (`revoked_at`, `revoked_by_principal_id`, `revoke_reason_code`); `M`: `id = ACT` (`last_used_at`) | `W`: `DUE` and `HOLD` | `Y` | `S` column `secret_hash`. No non-expiring credential (`CHECK`, `REQ-012`). The broker class `MC-B` (only scope `session.broker`) requires `allowed_cidrs` (`X-08`); a tenant mismatch is audited under the asserted tenant (`X-09`). `allowed_write_actions` (`create`, `update`) is set at issue only and no actor may update it; the legacy `awcmsm_` token names its tenant, so the lookup fence is the token's tenant like any other credential (`F8-02`); the contract returns `created_by_principal_id` as `tenantUserId` (`F8-04`). Revoking an `MC-B` stops the sessions it issued (`RR-03`) |
| `TBL-013` | `machine_credential_scopes` | `RP-16` | `H`: `PERM(credential.read)`; `M`: `credential_id = ACT` | `H`: `PERM(credential.issue)` for read scopes, `PERM(credential.issue-write)` otherwise; a trigger rejects a privileged or platform-scope key; a trigger also requires that `session.broker` is the only scope of its credential and that the credential has `allowed_cidrs` (`MC-B`, `X-08`) | - | `W`: `DUE` and `HOLD` (with the credential) | `Yp` | Scope is a declared permission by foreign key (`REQ-012`, `REQ-025`); the trigger also checks that a credential with a write scope has a non-empty `allowed_write_actions` and one without has none (`F8-04`) |
| `TBL-014` | `password_reset_tokens` | `RP-04` | `X`: `LK(token_hash)` | `X`: reset request (the mail goes through the outbox) | `X`: `LK`, `used_at` | `W`: `DUE` and `HOLD` | `Y` | `S` column `token_hash`; the link domain is the configured tenant domain, never the request Host (`PRQ-10`) |
| `TBL-015` | `invitations` | `RP-04` | `X`: `LK(token_hash)`; `H`: `PERM(principal.invite)` | `H`: `PERM(principal.invite)`, `invited_by_principal_id = ACT`; `O`: `OPG(OA-01)` | `H`: `PERM(principal.invite)` (revoke columns); `X`: `LK` (`accepted_at`, `accepted_principal_id`) | `W`: `DUE` and `HOLD` | `Y` | `S` column `token_hash`. `revoke_reason_code` is coded (`PPRQ-21`) |
| `TBL-016` | `external_identities` | `RP-09` | `X`: `LK(subject)`; `H`: `SELF` | `X`: after a verified claim (`THR-019`) | `X`: `last_login_at` | `H`: `SELF` (unlink); `W`: `DUE` and `HOLD` | `Y` | Provisional until `OQ-01` is answered |
| `TBL-017` | `auth_providers` | `RP-04` | `X`: rows with status `enabled`; `H`: `PERM(provider.manage)` | `H`: `PERM(provider.manage)` | `H`: `PERM(provider.manage)` | `H`: `PERM(provider.manage)` | `Y` | `S` column `client_secret_ciphertext`; provisional (`OQ-01`). `H` delete is held |
| `TBL-018` | `permissions` | `RP-01` | `awbms_app`, `awbms_worker`: table grant | - | - | - | `Nr` | `G`. Written by the migrator from module descriptors. Needs a `high_impact` flag ([section 12](#12-points-where-the-step-5-draft-needs-correction)) |
| `TBL-019` | `roles` | `RP-03` | `H`: tier-2 (any human of the tenant) | `H`: `PERM(role.manage)`, not `is_system`; `O`: `OPG(OA-01)` seeds the six templates | `H`: `PERM(role.manage)`, not `is_system` | `H`: `PERM(role.manage)`, not `is_system`, no live assignment | `Y` | Tier-2 read: authorization input |
| `TBL-020` | `role_permissions` | `RP-03` | `H`: tier-2 | `H`: `PERM(role.manage)` and the grantor rule (`PRQ-19`); a trigger rejects a platform-scope key; `O`: seeds | `H`: `PERM(role.manage)` and the grantor rule | `H`: `PERM(role.manage)` | `Yp` | Tier-2 read: `PERM` reads it |
| `TBL-021` | `role_assignments` | `RP-03` | `H`: tier-2 | `H`: `PERM(role.grant)`, the grantor rule, and an approved request when the role carries a privileged key (`SOD-01`); `O`: `OPG(OA-01)`; no request row for a role without a privileged key, so `grant_request_id` is null (`X-11`) | `H`: `PERM(role.revoke)`, columns `revoked_at`, `revoked_by_principal_id` only | `W`: `DUE` and `HOLD` | `Y` | Tier-2 read: `PERM` reads it. Constraint trigger for `SOD-08` |
| `TBL-022` | `access_grant_requests` | `RP-03` | `H`: `SELF(requester)`, `SELF(target)`, `PERM(role.approve)` or `PERM(role.read)` | `H`: `PERM(role.grant)`, `requester = ACT` | `H`: approve or reject `PERM(role.approve)`, `approver = ACT`, `requester <> ACT`, `target <> ACT`; cancel `SELF(requester)` | `W`: `DUE` and `HOLD` | `Y` | `CHECK (approver <> requester AND approver <> target)` (`SOD-01`, `X-12`) |
| `TBL-023` | `business_scope_assignments` | `RP-03` | `H`: `SELF(principal_id)` or `PERM(scope.manage)` | `H`: `PERM(scope.manage)`, `assigned_by = ACT` | `H`: `PERM(scope.manage)` (revocation) | `W`: `DUE` and `HOLD` | `Y` | `AT-13` is application-enforced in v1 |
| `TBL-024` | `abac_policies` | `RP-03` | `H`: tier-2 | `H`: `PERM(abac.manage)`, rule valid ([section 6.3](#63-tenant-defined-rules-abac_policiesrule)) | `H`: `PERM(abac.manage)` | `H`: `PERM(abac.manage)` | `Y` | Tier-2 read: the decision reads the rules of every actor |
| `TBL-025` | `sod_rules` | `RP-03` | `H`: tier-2 | `H`: `PERM(sod.manage)`; seeded rules not editable | `H`: `PERM(sod.manage)`, not a seeded rule | `H`: `PERM(sod.manage)`, not a seeded rule | `Y` | Tier-2 read: a rule the actor cannot read would be silently skipped. Needs an `is_system` marker. `SOD-08` is stored as one row per pair (`X-20`) |
| `TBL-026` | `module_catalog` | `RP-01` | `awbms_app`, `awbms_worker`: table grant | - | - | - | `Nr` | `G`. Written by the migrator at deploy |
| `TBL-027` | `tenant_modules` | `RP-12` | `H,M,A,X,W`: inside the fence | `H`: `PERM(module.toggle)`; `O`: `OPG(OA-01)` | `H`: `PERM(module.toggle)`, `changed_by_principal_id = ACT` | `W`: `DUE` and `HOLD` | `Yp` | Authorization input read by every actor, including anonymous (`REQ-019`). Disabling is an `UPDATE`, never a delete |
| `TBL-028` | `module_settings` | `RP-12` | `H`: `PERM(module.read)` and `CLS(value_class)`; `A,M,X`: `value_class = 'I'`; `W` | `H`: `PERM(module-settings.manage)` | `H`: `PERM(module-settings.manage)` | `H`: `PERM(module-settings.manage)`; `W`: `DUE` | `Y` | Class `R` settings also need `module-settings.manage` to read |
| `TBL-029` | `audit_events` | `RP-05` | `H`: `PERM(audit.search)`; `W`: four columns only | any actor, kind and ref match the context; `O`: `OPG(any)`, `actor_kind = 'operator'`; `IM`: `OPG(OA-09)`, `actor_kind = 'importer'`, `actor_ref` the opaque `operator_ref` of the grant, `operation = 'migration.import.batch'`, counts only, written before the batch (`ALG-22`, `RR-22`) | no grant, trigger rejects | `W`: `DUE` and `HOLD` | `Y` | Schema `audit`. Cross-tenant attempts are written under the **actor's** tenant with `target_tenant_id` of the other (`REQ-022`). No `TRUNCATE`. `occurred_at` defaults to `clock_timestamp()` (`X-03`) |
| `TBL-030` | `authz_decisions` | `RP-06` | `H`: `PERM(oplog.read)` | any actor, kind and ref match the context | no grant | `W`: `DUE` and `HOLD` | `Y` | Schema `oplog`, grants separate from `audit` (`REQ-023`) |
| `TBL-031` | `schema_migrations` | `RP-17` | `awbms_migrator` only | `awbms_migrator` | none after insert (checksum immutable, `AD-25`) | none | `Nr` | `G`. No grant to `awbms_app`, `awbms_worker`, `awbms_operator` |
| `TBL-032` | `outbox_events` | `RP-07` | `H`: `PERM(dead-letter.read)`, dead-letter rows; `W`: inside the fence; `O`: `OPG(OA-06)`, dead-letter rows | any actor in the business transaction: pending, zero attempts, no dispatch time; `O`: `OPG(OA-01…04)`, same constraints (`X-19`) | `W`: `status`, `attempts`, `next_attempt_at`, `dispatched_at`, `dead_lettered_at`, `purge_after`, and `payload` only through the trigger that accepts nothing but the removal of the key `tokenCiphertext` (`RR-01`, `AZV-52`); `O`: `OPG(OA-06)`, dead letter to pending | `W`: `DUE` and `HOLD` | `Y` | `awbms_app` has **no** `SELECT` of `payload` (class up to `R`); only `W` and `O` read it. The identity column `seq` orders dispatch and `occurred_at` is `clock_timestamp()` (`X-03`) |
| `TBL-033` | `event_deliveries` | `RP-07` | `W` | `W` | `W` | `W`: `DUE` and `HOLD` | `Yp` | No `H` access |
| `TBL-034` | `event_consumer_effects` | `RP-07` | `W` | `W`, in the consumer's transaction (duplicate is a key conflict, `REQ-034`) | - | `W`: `DUE` and `HOLD` | `Yp` | No `H` access |
| `TBL-035` | `jobs` | `RP-07` | `H`: `PERM(dead-letter.read)`, failed or dead-letter rows, no `payload`; `W`; `O`: `OPG(OA-06)` | any actor enqueues, status `queued`; `W`; `O`: `OPG(OA-04)`, the `tenant.export` job (`X-19`) | `W`: lease, status, attempts; `O`: replay | `W`: `DUE` and `HOLD` | `Y` | Claimed per tenant with `FOR UPDATE SKIP LOCKED` (ERD §3.9). A partial unique index on `(tenant_id, queue, idempotency_ref)` for `queued` and `running` rows (`X-13`); `failed` is the no-retry terminal state (`X-16`) |
| `TBL-036` | `job_runs` | `RP-16` | `H`: `PERM(dead-letter.read)`; `W` | `W` | `W`: `finished_at`, `outcome`, `error_code`, once | `W`: `DUE` and `HOLD` | `Yp` | The ERD marks it append-only but the finish columns are written after insert ([section 12](#12-points-where-the-step-5-draft-needs-correction)) |
| `TBL-037` | `runtime_ownership` | `RP-17` | `awbms_app`, `awbms_worker`, `awbms_operator`: inside RLS; `awbms_importer`: rows of the capability being imported, to test that AWBMS does not own it (`ALG-22`) | `O`: `OPG(OA-05)` | `O`: `OPG(OA-05)` (`owner`, `changed_at`, `changed_by_ref`, `evidence_ref`) | none | `Nr` | `G`, allow-listed from the tenant fence but **row security enabled** so the operator grant is enforced |
| `TBL-038` | `idempotency_keys` | `RP-08` | `H,M`: `actor_key` equals the context actor | `H,M`: same | `H,M`: same (status, response) | `W`: `expires_at <= now()` | `Nr` | `response_body` is class `R`; the actor binding is `THR-037`. Anonymous idempotency is not supported in v1 `[A]` |
| `TBL-039` | `retention_classes` | `RP-01` | `awbms_app`, `awbms_worker`: table grant | - | - | - | `Nr` | `G` |
| `TBL-040` | `data_category_registry` | `RP-01` | `awbms_app`, `awbms_worker`: table grant | - | - | - | `Nr` | `G` |
| `TBL-041` | `subject_requests` | `RP-10` | `H`: `PERM(subject-request.read)` | `H`: `PERM(subject-request.intake)` | `H`: `PERM(subject-request.verify)` (`requester_verified_at`); `PERM(subject-request.execute)`, verified, and the subject is not the actor (`SOD-05`); `W`: progress, `closed_at`, `outcome_code`, `purge_after` | `W`: `DUE` and `HOLD` | `Y` | `SOD-04` cannot be checked in the database until the verifier is recorded. `verification_method` and the restriction columns are in ERD `TBL-041` (`X-17`) |
| `TBL-042` | `legal_holds` | `RP-10` | `H,W`: inside the fence (tier-2: the hold lookup of every delete reads it) | `H`: `PERM(legal-hold.place)`, `placed_by_principal_id = ACT`; `W`: rows expanded from an unreleased subject hold of the same tenant, copying its subject reference and `placed_by_principal_id` (`ALG-15`) | `H`: `PERM(legal-hold.release)`, `placed_by_principal_id <> ACT`, column `released_at` only (`SOD-03`) | `W`: `DUE` | `Nl` | Creation and release are audited (`REQ-042`). See [section 8.6](#86-the-hold-policy). Layered guard for a subject hold that is not yet expanded: [section 8.6](#86-the-hold-policy) ([ADR-0016](../adr/0016-step-7-algorithm-decisions.md) group D) |
| `TBL-043` | `lifecycle_runs` | `RP-10` | `H`: `PERM(lifecycle-run.read)`; `W` | `H`: `PERM(subject-request.execute)`; `W` | `W`: `cursor`, `finished_at`, counts | `W`: `DUE` and `HOLD` | `Y` | Counts only. `run_kind` also `hold_expand` and `hold_refresh`, with `legal_hold_id` (`ALG-15`) |
| `TBL-044` | `erasure_ledger` | `RP-16` | `H`: `PERM(lifecycle-run.read)`; `W` | `W`, in the erasure transaction | - | `W`: `DUE` | `Nl` | Keyed hash only. A copy outside the restorable database is a decided direction (ADR-0014 group B), not a grant here |
| `TBL-045` | `revocation_ledger` | `RP-16` | `H`: `PERM(lifecycle-run.read)`; `W` | `H`: with the revoking operation (`session.revoke-others`, `credential.revoke` or `legal-hold.release`); `O`: `OPG(OA-02)` | - | `W`: `DUE` | `Nl` | Re-applied before serving traffic after a restore (`PRQ-35`) |
| `TBL-046` | `email_templates` | `RP-11` | `H`: `PERM(template.read)` or `PERM(template.manage)`; `W` | `H`: `PERM(template.manage)`, and `PERM(template.manage-security)` when `template_key` is a security purpose; `O`: `OPG(OA-01)` | `H`: `PERM(template.manage)`, and `PERM(template.manage-security)` when `template_key` is a security purpose (`password_reset`, `invitation`, `newsletter_confirmation`; `RR-02`, `RB-61`) | `W`: `DUE` and `HOLD` | `Y` | Class `C`. A template never receives a token or a link; the render check accepts only the tenant's verified domains (`ALG-18`) |
| `TBL-047` | `email_messages` | `RP-11` | `H`: `PERM(message.read)`; `W` | `W`, from an outbox event | `W`: status, `variables` set to `NULL` at every terminal status, `sent_at`, `terminal_at`, `provider_message_id`, `purge_after` | `W`: `DUE` and `HOLD` | `Y` | Class `R` (`recipient_email`) and `S` (`variables`, sealed ciphertext, `RR-01`): `awbms_app` and `awbms_operator` hold no `SELECT` of `variables`, so `message.read` and `OA-08` return the other columns only; `WK-MAIL` holds the column-listed `SELECT` (`CK-07`) |
| `TBL-048` | `email_delivery_attempts` | `RP-16` | `H`: `PERM(message.read)`; `W` | `W` | - | `W`: `DUE` and `HOLD` | `Yp` | The provider's text is never stored (`THR-035`) |
| `TBL-049` | `email_suppressions` | `RP-11` | `H`: `PERM(suppression.read)`; `X`: `LK(address_key_hash)`; `W` | `H`: `PERM(suppression.manage)`; `X`: unsubscribe by token; `W` | `H`: `PERM(suppression.manage)` (reason) | `W`: `DUE` and `HOLD` | `Y` | Keyed hash only (`PPRQ-07`) |
| `TBL-050` | `email_provider_events` | `RP-16` | `W` | `A`: a callback whose signature the application has verified and whose timestamp is fresh (`PRQ-25`); `W` | - | `W`: `DUE` and `HOLD` | `Y` | The database cannot verify a signature. The callback learns its tenant from a per-tenant path segment protected by a MAC that the application verifies **before** it opens the tenant-bound transaction, so it is **not** a cross-tenant read ([ADR-0016](../adr/0016-step-7-algorithm-decisions.md) group C-1, `ALG-20`, `F-13`) |
| `TBL-051` | `tenant_domains` | `RP-18` | **two policies**, [section 8.5](#85-the-two-cross-tenant-read-paths) | `H`: `PERM(domain.register)`, status `pending` | `H`: `PERM(domain.deactivate)` or `PERM(domain.register)` (re-verify); `W`: verification result | `W`: `DUE` and `HOLD` | `Y` | `F` and `FS` apply to `INSERT`, `UPDATE`, `DELETE` only. `hostname` is unique among `verified` rows only; a pending claim expires (`X-18`) |
| `TBL-052` | `media_objects` | `RP-13` | `H`: `PERM(media.read)` or `OWN(uploaded_by)` with `PERM(media.edit-own)`; `M`: `MCS(media_library:published.read)`, `PUB`; `W` | `H`: `PERM(media.register)`, `uploaded_by_principal_id = ACT`, status `pending` | `H`: `PERM(media.edit-any)` or own with `PERM(media.edit-own)` (`alt_text`, `original_filename`); `deleted_at` needs a `media.delete-*` key; `W`: `status`, `exif_stripped`, `width`, `height`, `purge_after` | `W`: `DUE` and `HOLD` | `Y` | Ownership, key, checksum and type columns are not granted for `UPDATE`; `width` and `height` are written by the worker only (`F8-05`) |
| `TBL-053` | `media_upload_intents` | `RP-13` | `H`: own intents; `W` | `H`: `PERM(media.register)`, with the media row | `W`: `consumed_at` | `W`: `DUE` and `HOLD` | `Yp` | Bound to key, type, size and expiry (`PRQ-24`) |
| `TBL-054` | `media_tenant_state` | `RP-12` | `H`: `PERM(media-state.read)`; `M`: `MCS(media_library:media-state.read)`; `W` | `O`: `OPG(OA-01)` | `H`: `PERM(media.register)` (`used_bytes` only); `W`; `public_origin` and `quota_bytes` operator-set `[O]` | `W`: `DUE` | `Yp` | Quota is `PRQ-18`. `public_origin` may be `NULL` (not configured, `F8-05`) |
| `TBL-055` | `blog_posts` | `RP-13` | `H`: `PERM(post.read-draft)` or `OWN(author)` with `PERM(post.edit-own)`; `M`: `MCS(blog_content:published.read)`, `PUB`; `W`: `PUB` or `DUE` | `H`: `PERM(post.create)`, `author_principal_id = ACT`, status `draft` | `H`: `PERM(post.edit-any)` or own with `PERM(post.edit-own)`, `LIVE`; `WITH CHECK`: a row becomes `published` only with `PERM(post.publish)`, a published row changes only with `PERM(post.unpublish)` or `PERM(post.publish)`; soft delete needs a `post.delete-*` key | `W`: `DUE` and `HOLD` | `Y` | `UPDATE` excludes `author_principal_id`. A draft is never visible to `M` or `A` (`REQ-056`, `REQ-057`). v0.2.1 `[R]` (`F8-03`): `review` is an ordinary edit state; a row becomes `scheduled` like a row becomes `published`, only with `PERM(post.publish)`, and a `scheduled` row changes only with `PERM(post.publish)` or `PERM(post.unpublish)`; `PUB` still tests status and liveness only, so the visibility of a `private` or `unlisted` published row to `M` is open (ERD §10.6 item 12) |
| `TBL-056` | `blog_revisions` | `RP-16` | `H`: `PERM(revision.read)` or own with `PERM(post.edit-own)` | `H`: with a post change, `ANY(post.create, post.edit-any, post.edit-own)`, `author_principal_id = ACT` | - | `W`: `DUE` and `HOLD` | `Yp` | Class `C` snapshot |
| `TBL-057` | `blog_terms` | `RP-13` | `H`: `ANY(post.read-draft, post.edit-own, term.manage)`; `M`: `MCS(blog_content:published.read)` | `H`: `PERM(term.manage)`; `M`: `MCS(blog_content:term.manage)` | same | `H`: `PERM(term.manage)` | `Y` | A delete by `H` is held. `kind` also allows `channel` and `topic` (`F8-05`); no policy depends on the kind |
| `TBL-058` | `blog_post_terms` | `RP-13` | as `TBL-057` | `H`: `PERM(post.edit-any)` or own post with `PERM(post.edit-own)` | - | `H`: same as insert | `Yp` | Held through the post |
| `TBL-059` | `blog_menus` | `RP-13` | `H`: `ANY(post.read-draft, menu.manage)`; `M`: `MCS(blog_content:published.read)` | `H`: `PERM(menu.manage)`; `M`: `MCS(blog_content:menu.manage)` | same | `H`: `PERM(menu.manage)` | `Y` | |
| `TBL-060` | `blog_menu_items` | `RP-13` | as `TBL-059`; `M` sees status `active` only | `H`: `PERM(menu.manage)` | same | `H`: `PERM(menu.manage)` | `Yp` | `config` markup is untrusted stored content (`THR-047`, `OQ-02`) |
| `TBL-061` | `blog_widgets` | `RP-13` | `H`: `ANY(post.read-draft, widget.manage)`; `M`: `MCS(blog_content:published.read)` and `status = 'active'` (the consumed read returns active widgets only, `F8-06`) | `H`: `PERM(widget.manage)`; `M`: `MCS(blog_content:widget.manage)` | same | `H`: `PERM(widget.manage)` | `Y` | |
| `TBL-062` | `seo_settings` | `RP-12` | `H`: `ANY(seo.read, seo.manage)`; `M`: `MCS(seo_distribution:seo.read)` | `O`: `OPG(OA-01)` | `H`: `PERM(seo.manage)`; `M`: `MCS(seo_distribution:seo.manage)` | `W`: `DUE` | `Yp` | The two media references (`organization_logo_media_id`, `default_social_media_id`) are read with `seo.read` by the composed site read (`F8-05`) |
| `TBL-063` | `seo_redirects` | `RP-12` | `H`: `PERM(redirect.manage)`; `M`: `MCS(seo_distribution:seo.read)` | `H`: `PERM(redirect.manage)`; `M`: `MCS(seo_distribution:redirect.manage)` | same | `H`: `PERM(redirect.manage)`; `W`: `DUE` | `Y` | |
| `TBL-064` | `seo_not_found_observations` | `RP-14` | `H`: `PERM(notfound.read)`; `W` | `A`: path without query string, length-bounded (`PPRQ-19`) | `A`: `UPDATE` columns of the counter and `last_seen_at` only | `W`: `DUE` and `HOLD` | `Y` | Anonymous write-only intake |
| `TBL-065` | `search_documents` | `RP-15` | `A`: inside the fence (rows exist only for published sources); `W` | `W`: `WITH CHECK` a published, live source | `W`: same | `W`: on unpublish (**not** blocked by `HOLD`) or `DUE` | `Nd` | Derived copy, rebuilt not restored (`REQ-041`); a draft is never inserted (`THR-046`). `source_type` is a coded name and `url_path` is fixed at indexing (`F8-05`) |
| `TBL-066` | `search_settings` | `RP-12` | `A,W`: inside the fence (limits are inputs of anonymous queries); `H`: `PERM(search-settings.manage)` | `O`: `OPG(OA-01)` | `H`: `PERM(search-settings.manage)` | `W`: `DUE` | `Yp` | Bounds are `PRQ-28` |
| `TBL-067` | `search_index_runs` | `RP-15` | `H`: `PERM(search-settings.manage)`; `W` | `W` | `W` | `W`: `DUE` and `HOLD` | `Y` | |
| `TBL-068` | `search_query_log` | `RP-14` | `H`: `PERM(querylog.read)`; `W` | `A`: length-bounded text, no client address (`PPRQ-19`) | `W`: null out `query_text` at the end of its class period | `W`: `DUE` and `HOLD` | `Y` | Class `R` text |
| `TBL-069` | `newsletter_subscribers` | `RP-19` | `H`: `PERM(subscriber.read)`; `X`: `LK(email_normalized)`; `W` | `X`: subscribe, status `pending` | `X`: `LK` (confirm, unsubscribe); `H`: `PERM(subscriber.manage)`; `W`: `confirmation_sent_at` | `W`: `DUE` and `HOLD` | `Y` | Class `R`. No token and no address hash in the table. A repeat subscription writes nothing (`REQ-065`, `REQ-067`) |
| `TBL-070` | `newsletter_tokens` | `RP-04` | `X`: `LK(token_hash)` | `X`: subscribe issues the pair | `X`: `LK`, `used_at` | `W`: `DUE` and `HOLD` | `Y` | `S` column `token_hash` (keyed hash); no worker `SELECT`. The `subject_verify` kind moved to `TBL-078` (`RR-09`) |
| `TBL-071` | `recipient_send_guard` | `RP-17` | `H,M,A,X`: `LK(address_key_hash)` | `H,M,A,X`: `LK` | `H,M,A,X`: `LK` (`send_count`) | `W`: `expires_at <= now()` | `Nr` | `G`, the single global personal-data table. **Row security enabled** with a lookup-bound policy, so the app role cannot list the hashes of other tenants' recipients. No `F` (no tenant column) |
| `TBL-072` | `site_profiles` | `RP-12` | `H`: `PERM(site-profile.read)`; `M`: `MCS(site_profile:site-profile.read)`; `W` | `O`: `OPG(OA-01)` | `H`: `PERM(site-profile.manage)`, `updated_by_principal_id = ACT` | `W`: `DUE` | `Yp` | Class `P*`; `R` where the organisation is an individual. The consumed composed read also needs `seo.read` for the two media references of `TBL-062` (`A8-03`, `F8-05`) |
| `TBL-073` | `visit_events` | `RP-14` | `W` | `A`: allow-listed columns only; `occurred_hour` truncated by `CHECK` (`PPRQ-09`) | - | `W`: `DUE` and `HOLD` | `Y` | No human actor reads raw events. Partitioned by month (ADR-0014) |
| `TBL-074` | `visitor_daily_rollups` | `RP-15` | `H`: `PERM(report.read)`; `W` | `W` | `W` (upsert) | `W`: `DUE` | `Nd` | No identifier in the table |
| `TBL-075` | `tenant_domain_details` (ERD v0.2.0, `F-02`) | `RP-12` (under `F` and `FS`) | `H`: `PERM(domain.register)`; `W` (verification) | `H`: `PERM(domain.register)` | `H`: `PERM(domain.register)`; `W`: verification result | `W`: with parent `TBL-051` | `Nd` | Non-lookup columns of `TBL-051`; fully fenced, never reachable by the host lookup ([section 8.5](#85-the-two-cross-tenant-read-paths)) |
| `OPT-01` (`TBL-076`) | `operator_access_grants` (ERD v0.2.0) | `RP-17` | `O`: own rows (`db_login = session_user`) and rows awaiting approval by someone else; platform auditors: through the platform tenant `[O]`; `IM`: own rows (`db_login = session_user`), for the grant test of `OA-09` | `O`: `db_login = session_user`, unapproved, unrevoked; `IM`: its own `OA-09` request row (`db_login = session_user`, `action_class = 'tenant_admin:tenant-data.import'`, unapproved) | `O`: approve (`approved_by_login = session_user`, `db_login <> session_user`) or revoke | none | `Nr` | `G`, no tenant column; **row security enabled**; no grant to `awbms_app` or `awbms_worker`; `awbms_importer` holds `SELECT` and `INSERT` of its own rows only. Group B |
| `TBL-077` | `rate_counters` (ERD v0.3.0, `X-02`) | `RP-17` | `H,M,A,X`: `LK(bucket_key)` (the bucket the limiter transaction was opened for; the limiter uses its own pool and sets only the lookup key) | `H,M,A,X`: `LK` | `H,M,A,X`: `LK`, column `count` only | `W`: `expires_at <= now()` | `Nr` | `G`, **unlogged**, no tenant column and therefore no `F`; **row security enabled and forced** with the lookup-bound policy, so the application role cannot list other buckets; `awbms_worker` also `SELECT` of `expires_at` only; no grant to `awbms_operator` or `awbms_importer`; the key is a keyed hash for personal buckets (`PPRQ-08`). Group B of [ADR-0016](../adr/0016-step-7-algorithm-decisions.md) |
| `TBL-078` | `subject_verification_tokens` (ERD v0.5.0, `RR-09`) | `RP-04` | `X`: `LK(token_hash)` | `X`: the data-subject intake issues the proof-of-control token | `X`: `LK`, `used_at` | `W`: `DUE` and `HOLD` | `Y` | Credential table owned by `data_lifecycle`. `S` column `token_hash` (keyed hash); no worker `SELECT`; under `F` and `FS` |

### 8.5 The two cross-tenant read paths

`[D]` ADR-0014 group C: host resolution by a second, column-limited `SELECT` policy on `tenant_domains`; workers claim per tenant; no definer function. This section states what that needs in policy terms and records two **defects** the draft inherits.

**Path 1 — tenant from host or verified origin** (`REQ-045`, `THR-022`, `PRQ-15`).

- A request has no tenant context yet, so a `RESTRICTIVE` fence that covers `SELECT` would deny the lookup: restrictive policies are combined with `AND`, so a permissive "verified rows" policy cannot widen a restrictive fence. `[R]` On `TBL-051` the fence `F` and `FS` are therefore declared for `INSERT`, `UPDATE` and `DELETE` only, and `SELECT` has two permissive policies:
  1. tenant read: `H`: `PERM(domain.read)` inside the fence;
  2. host lookup: `A,M,X`: `status = 'verified'`, with no tenant predicate.
- A column grant is per role, not per policy. The role `awbms_app` needs the columns a tenant administrator reads, so **policy 2 would expose those columns of every tenant's verified domains** to any request. The ERD's column list `(hostname, tenant_id, status, verified_at)` therefore only holds if the other columns are moved out of `TBL-051` into a fenced child table (for example `verification_challenge`, `verification_method`, `last_checked_at`, `is_primary`). This is a correction of the step 5 draft, not a new decision: it keeps group C option C1 and its stated promise "returns only the tenant of an active verified hostname and nothing else about any tenant" ([section 12](#12-points-where-the-step-5-draft-needs-correction)).
- After the lookup the wrapper sets `app.current_tenant_id` and every later statement is fenced. An unknown or unverified host returns no row, and the response carries no existence signal (`REQ-045` scenario).

**Path 2 — worker discovery** (`THR-026`, `PRQ-17`).

- `awbms_worker` reads `(id, status)` of all rows of `tenants` through a policy without a tenant predicate and a column grant limited to those two columns. This is the only table on which the worker sees more than one tenant.
- For each active tenant the worker opens a tenant-bound transaction and claims from `outbox_events` and `jobs` under `F`. No role bypasses row security. A tenant that is `suspended` is skipped except for work flagged for suspension handling `[A]`.

**Provider callback (`F-13`).** A provider callback also arrives with no tenant context, but it is **not** a cross-tenant read ([ADR-0016](../adr/0016-step-7-algorithm-decisions.md) group C-1, `ALG-20`): each tenant has a stateless callback path segment `locator.kid.mac`; the application verifies the MAC (key purpose `kp.callback-mac`) **before** it opens the tenant-bound transaction, then verifies the provider signature and timestamp, then inserts once under policy `A` of `TBL-050`. It needs no table and no policy beyond the `INSERT` policy already in the registry, and `CK-03` finds no new global table for it (`ALG-20.V4`). Platform-scope operator actions (`OA-01`, `OA-05`) are covered by [section 8.7](#87-operator-policies).

### 8.6 The hold policy

`[D]` Every table that grants `DELETE` to `awbms_app` or `awbms_worker` has a `RESTRICTIVE` `DELETE` policy that fails when an unreleased hold covers the row ([ERD §3.7](../data/AWBMS-ERD-DATA-DICTIONARY.md#37-retention-and-legal-hold), `REQ-042`, `VG-14`). `[R]` Four consequences the draft does not state:

1. **The hold lookup runs with the caller's rights.** With no definer function, whatever the hold predicate can read, the caller can read. `TBL-042` must therefore be readable by every actor of the tenant, with at least the columns `table_name`, `row_id`, `subject_kind`, `subject_ref` and `released_at`. A lookup the caller could not read would return no rows and **permit** the delete (fail open). The visible fact is "some subject or row is under hold", with an opaque reference. This is accepted in group A.
2. **A hold by subject cannot be evaluated row by row.** `subject_ref` is a keyed hash or an opaque id; testing "this newsletter row belongs to that subject" in a policy would need the key. The practical form is a hold **by table and row** (`table_name`, `row_id`), expanded from the subject by the application at placement and refreshed by `WK-RET` for rows created later. A subject-only hold that is not expanded does not block a delete at the database; [ADR-0016](../adr/0016-step-7-algorithm-decisions.md) group D therefore adds a **layered guard** (`ALG-15`): (1) the subject-only hold row is consulted by every application path that disposes of subject data before it deletes; (2) the expansion makes the database policy effective row by row; (3) a refresh job (`WK-RET`, `hold_refresh`) closes the window for rows created later; (4) a purge refuses a table with an active subject hold whose expansion is unfinished or stale. The residual window is a non-lifecycle application path that deletes a subject's row between its creation and the next refresh; `ALG-15.V4` records the result as a finding if a row is lost.
3. **Natural-key tables cannot be addressed by `row_id uuid`.** Tables with a composite natural key (`TBL-020`, `TBL-027`, `TBL-034`, `TBL-054`, `TBL-058`, `TBL-062`, `TBL-066`, `TBL-072`) are held through their parent row (`Yp`).
4. **Derived copies are not held.** A held post stays; its search copy (`TBL-065`) must still be removable on unpublish (`REQ-057`), so the hold covers the source and the derived copy follows it (`REQ-041`).

The cost of the policy on bulk purges is `[A]` and a `VG-09` question (ERD assumption 6).

### 8.7 Operator policies

`[R]` The operator is not under the tenant fence by an exemption; it is under `F` like the other runtime roles (ERD extension) **and** under a grant test. A policy `TO awbms_operator` has this shape (non-normative):

```sql
-- non-normative: operator grant test for one action class and the context tenant
EXISTS (
  SELECT 1 FROM operator_access_grants g
  WHERE g.db_login = session_user
    AND g.action_class = 'tenant_admin:tenant.suspend'
    AND g.revoked_at IS NULL
    AND now() BETWEEN g.valid_from AND g.valid_until
    AND (g.tenant_id = tenant_id)
    AND (<action class is not high-impact> OR g.approved_by_login IS NOT NULL)
)
```

- **Fixed rules.** A grant with a `NULL` tenant is valid only for the platform-scope classes (`OA-01`, `OA-05`); `OA-09` always names a tenant and is tested by [section 8.8](#88-importer-policies), not by an operator policy; for `OA-01` the policy also requires that the target tenant is in `provisioning`, so the grant cannot be used to write into a live tenant. A grant for tenant `t` never reaches tenant `u`.
- **No grant, no access.** With no matching grant every operator statement on a tenant table is denied by default.
- **Audit write requires the grant.** The operator's `INSERT` policy on `audit_events` requires an active grant for the tenant (or the platform tenant) and `actor_kind = 'operator'`, so an operator action without a grant cannot even be audited, and the command line must obtain the grant first (`REQ-020`, `PRQ-21`).
- **Reads (`OA-08`).** The database cannot audit a `SELECT`. The grant limits the tables and one tenant; the audit row is written first by the command line; the pairing is evidence, not enforcement `[A]`.

### 8.8 Importer policies

`[R]` [ADR-0016](../adr/0016-step-7-algorithm-decisions.md) group C-2 and `ALG-22`; this answers `F-14`. The importer is under the tenant fence `F` like the other runtime roles (one tenant per transaction, `app.current_actor_kind = 'importer'`) and under a grant test like the operator, but it is **not** an operator: its login is a member of `awbms_importer` only (`CK-01`).

- **Insert only.** On each target table the migration registry declares, a permissive `INSERT` policy `TO awbms_importer` has a `WITH CHECK` that requires (a) an active, approved grant of class `OA-09` for this `session_user` and the context tenant, and (b) that the `runtime_ownership.owner` of the table's capability is not `awbms`. There is no `SELECT`, `UPDATE` or `DELETE` policy and no such grant, so `FORCE ROW LEVEL SECURITY` denies them. The `INSERT` grant is column-listed and includes the `S` columns of credential tables (migrated password hashes with `hash_origin = 'awcms-migrated'`, token hashes with their legacy `hash_format`, MFA seeds already re-encrypted by the migration tool, `REQ-084`); no `S` column is ever readable by the importer.
- **Grant test** (non-normative, as [section 8.7](#87-operator-policies)): `EXISTS (SELECT 1 FROM operator_access_grants g WHERE g.db_login = session_user AND g.action_class = 'tenant_admin:tenant-data.import' AND g.tenant_id = tenant_id AND g.revoked_at IS NULL AND now() BETWEEN g.valid_from AND g.valid_until AND g.approved_by_login IS NOT NULL)`. `OA-09` is high-impact, so an approval by a different login (an operator login) is always required (`SOD-06`).
- **The importer's own grant rows** (`OPT-01`): `SELECT` and `INSERT` where `db_login = session_user` and `action_class` is the import class, unapproved and unrevoked; it cannot approve, because the approving `UPDATE` policy is `TO awbms_operator` `[A]` (assumption 17).
- **Audit and effects.** Each batch first inserts one `audit_events` row with `actor_kind = 'importer'` (equal to the context kind), `actor_ref` the opaque `operator_ref` of the grant row, and `operation = 'migration.import.batch'`, counts only (`RR-22`: until v0.2.2 the row said `operator`, which named the wrong kind and not the wave login). An import writes **no outbox row and no job**: it emits no event and sends no mail.
- **Idempotent.** Identifiers are derived deterministically and the insert is `ON CONFLICT (tenant_id, id) DO NOTHING`; an update of an already imported row is a reconciliation difference to be explained, not a silent overwrite (a delta strategy that needs `UPDATE` is a wave-plan decision `[O]` and needs a grant decision of its own).
- **No `FS`.** The status test is declared `TO awbms_app` only, so an import can fill a tenant in `provisioning`.
- **Not in a rehearsal of production data**: rehearsals import into a rehearsal database (`ALG-22`, `PPRQ-12`).

## 9. Grants per database role and catalogue checks

### 9.1 Grants

`[R]` Minimum privilege per role and table class. Letters: `S` select, `I` insert, `U` update, `D` delete; a trailing `*` means **column-listed** (never a table-level grant); `-` none. Row policies of [section 8.4](#84-per-table-registry) apply on top: a grant says a statement may be attempted, the policy says on which rows. `PUBLIC` has no privilege on any object in the application schemas, and no runtime role has `TRUNCATE`, `REFERENCES` or `TRIGGER` anywhere.

| Table class (ERD ids) | `awbms_app` | `awbms_worker` | `awbms_operator` | `awbms_importer` | Notes |
|---|---|---|---|---|---|
| Global reference (`TBL-018`, `026`, `039`, `040`) | `S` | `S` | - | - | Written by the migrator through the owner |
| Migration ledger (`TBL-031`) | - | - | - | - | `awbms_migrator` only |
| Control tables (`TBL-001`, `037`, `OPT-01`) | `S*` (`TBL-001`, `037`) | `S*` | `S`, `I`, `U*` per grant | `S*` (`TBL-037`); `S`, `I` (`OPT-01`, own rows) | Operator writes only under a grant ([section 8.7](#87-operator-policies)) |
| Recipient guard (`TBL-071`) | `S`, `I`, `U*` | `D` | - | - | Lookup-bound policy |
| Rate counters (`TBL-077`) | `S`, `I`, `U*` (`count`) | `D`, `S*` (`expires_at`) | - | - | Unlogged; lookup-bound policy; the limiter's own pool |
| Credential tables (`TBL-007` to `TBL-012`, `014`, `015`, `017`, `070`, `078`) | `S*`, `I`, `U*` | `D`, `S*` of `tenant_id`, `id`, `purge_after` only | `I` on `TBL-015` for `OA-01` | - | **No worker `SELECT` of an `S` column** (`CK-07`) |
| Credential scopes (`TBL-013`) | `S`, `I` | `D` | - | - | |
| Identity (`TBL-004` to `TBL-006`, `016`) | `S`, `I`, `U*`; `D` on `TBL-016` | `D` | `I` (`OA-01`), `U*` (`OA-07`) | - | |
| Access control (`TBL-019` to `TBL-025`) | `S`, `I`, `U*`, `D` where the registry says | `D` | `I` for the seeds (`OA-01`) | - | |
| Audit (`TBL-029`) | `S`, `I` | `S*`, `D` | `I` | `I` | **No `U`, no `D`, no `TRUNCATE` for the app** (`REQ-021`) |
| Decision log (`TBL-030`) | `S`, `I` | `D` | - | - | Separate schema and grants |
| Runtime (`TBL-032` to `TBL-036`) | `I`; `S*` without `payload` on `TBL-032`, `035` | `S`, `I`, `U*`, `D` | `S`, `U*` on `TBL-032`, `035` for `OA-06`; `I` on `TBL-032` (`OA-01`…`04`) and `TBL-035` (`OA-04`) | - | |
| Idempotency (`TBL-038`) | `S`, `I`, `U*` | `D` | - | - | |
| Lifecycle (`TBL-041` to `TBL-045`) | `S`, `I` (`041`, `042`, `043`, `045`), `U*` (`041`, `042`) | `S`, `I`, `U*`, `D` | `I` (`TBL-045`, `OA-02`) | - | |
| Email (`TBL-046` to `TBL-050`) | `S`, `I`, `U*` (`046`, `049`); `I` (`050`); `S*` on `047` without `variables` | `S`, `I`, `U*`, `D`; `S*` of `TBL-047.variables` (`WK-MAIL`) | `I` (`TBL-046`, `OA-01`); no `SELECT` of `TBL-047.variables` | - | `TBL-047.variables` is the one `S` column the worker reads (`CK-07`) |
| Domain (`TBL-051`) | `S*` (lookup columns), `I`, `U*` | `U*`, `D` | - | - | Column grants follow the corrected split ([section 8.5](#85-the-two-cross-tenant-read-paths)) |
| Content (`TBL-052` to `TBL-064`) | `S`, `I`, `U*`, `D` only where the registry says | `S`, `U*`, `D` | `I` for seeds | - | `UPDATE` never includes ownership columns |
| Search (`TBL-065` to `TBL-068`) | `S` (`065`, `066`), `I` (`068`) | `S`, `I`, `U*`, `D` | `I` (`066`, `OA-01`) | - | |
| Newsletter (`TBL-069`) | `S`, `I`, `U*` | `S`, `U*`, `D` | - | - | |
| Site and analytics (`TBL-072` to `TBL-074`) | `S`, `U*` (`072`), `I` (`073`), `S` (`074`) | `S`, `I`, `U*`, `D` | `I` (`TBL-072`, `OA-01`) | - | |
| Tenant settings, transitions, modules (`TBL-002`, `003`, `027`, `028`) | `S`, `I`, `U*`, `D` where the registry says | `S`, `D` | `I`, `U*` | - | |
| Import targets (every table the migration registry declares) | as the rows above | as the rows above | - | `I*` (column-listed; `S` columns included, never read back) | `INSERT` only, under the `OA-09` grant test and the capability-not-owned test ([section 8.8](#88-importer-policies)); no `UPDATE`, `DELETE`, `TRUNCATE` |

`[R]` Worker grants by workload, so that one role or several can be chosen ([section 14](#14-open-items-and-owner-decisions), group A "also in this group"). A workload never holds a grant it does not use:

| Workload | Grants |
|---|---|
| `WK-OUT` | `TBL-032`, `033`, `034` (`S`, `I`, `U*`); `TBL-035` (`I`) |
| `WK-JOB` | `TBL-035`, `036` (`S`, `U*`, `I`); the tables a job type writes are declared by the module descriptor, not here |
| `WK-RET` | `D` on every purgeable table, `S*` of `purge_after`; `S`, `I`, `U*` on `TBL-043` to `TBL-045`; `S`, `I` on `TBL-042` (expansion and refresh of subject holds, `ALG-15`); `D` and `S*` of `expires_at` on `TBL-077`; the **export grants**: `S` of the columns the registry declares exportable, never an `S` column (`ALG-21`, `F-16`) |
| `WK-IDX` | `TBL-065`, `067` (`S`, `I`, `U*`, `D`); `S` on `TBL-055` (published or due) |
| `WK-MAIL` | `TBL-047` to `TBL-050` (`S`, `I`, `U*`; `S` of `TBL-047.variables` is column-listed); `S` on `TBL-069` for the address; `U*` on `TBL-069.confirmation_sent_at`; `U` of `TBL-032.payload` through the sealed-key trigger only |
| `WK-ANL` | `S` on `TBL-073`; `S`, `I`, `U*` on `TBL-074` |

### 9.2 Catalogue checks

`[R]` The checks run in CI against the migrated database (`VG-06`, `PRQ-14`, `THR-020`, ERD §3.2). They read `pg_roles`, `pg_class`, `pg_policy`, `pg_proc`, `pg_depend` and the privilege views. A check fails the build; no check is waived by adding a baseline entry to pass one's own change.

| CK | Check | Fails when |
|---|---|---|
| `CK-01` | Role attributes of the six roles and every operator and importer login | A runtime role is superuser, `BYPASSRLS`, `CREATEROLE`, `CREATEDB` or `REPLICATION`; `awbms_owner` can log in; a runtime role is a member of `awbms_owner`; an operator login is not a member of `awbms_operator` only; an importer login is not a member of `awbms_importer` only; `awbms_importer` can log in or is a member of `awbms_operator` |
| `CK-02` | Ownership | Any table, view, function, sequence or schema is owned by a runtime role or `awbms_migrator` instead of `awbms_owner` |
| `CK-03` | Row security flags | A table of the application schemas lacks `ENABLE` and `FORCE` row security, other than exactly `TBL-018`, `026`, `031`, `039`, `040` |
| `CK-04` | Tenant fence | A tenant-scoped table lacks exactly one `RESTRICTIVE` policy `tenant_fence` for `ALL` (or for `INSERT`, `UPDATE`, `DELETE` on `TBL-051`) covering `awbms_app`, `awbms_worker`, `awbms_operator` and `awbms_importer`; or lacks `tenant_status` for `awbms_app` |
| `CK-05` | No `PUBLIC` policy | Any policy applies to `PUBLIC` |
| `CK-06` | Privileges | A table-level grant exists on a table that has an `S` column; `awbms_app` holds `UPDATE`, `DELETE` or `TRUNCATE` on `TBL-029`; any runtime role holds `TRUNCATE`, `REFERENCES` or `TRIGGER`; any object grants to `PUBLIC`; `awbms_importer` holds `UPDATE`, `DELETE` or `TRUNCATE` anywhere, or `SELECT` other than on `TBL-037` and its own rows of `TBL-076` |
| `CK-07` | Credential columns | `awbms_worker` or `awbms_importer` can `SELECT` an `S` column other than the single column `TBL-047.variables` for `awbms_worker`; or any role other than `awbms_worker` can `SELECT` `TBL-047.variables` (checked on `information_schema.column_privileges`, not by table name) |
| `CK-08` | Hold policy | A table where `awbms_app` or `awbms_worker` can `DELETE` lacks the `RESTRICTIVE` `legal_hold` policy, other than the `N*` tables of [section 8.4](#84-per-table-registry) |
| `CK-09` | Functions and views | A function has `prosecdef = true` (the reviewed list is empty, ADR-0014 group C); a function lacks a pinned `search_path`; a view is not `security_invoker` |
| `CK-10` | Registry drift | The set of (table, command, role) policies in `pg_policy` differs from the set generated from [section 8.4](#84-per-table-registry); an executable form of the registry is a step 7 task `[A]` |
| `CK-11` | Audit and log separation | The audit trigger is missing; a role that can read schema `oplog` can read schema `audit` (`REQ-023`) |
| `CK-12` | Operator policies | `awbms_operator` holds a privilege on a tenant table that [section 8.7](#87-operator-policies) does not name; an operator policy does not reference `operator_access_grants`; `awbms_importer` holds a privilege that [section 8.8](#88-importer-policies) does not name; an importer `INSERT` policy does not reference both `operator_access_grants` and `runtime_ownership` |
| `CK-13` | Platform tenant fence (`RR-19`) | A `tenants` row with `kind = 'platform'` owns a `tenant_domains` row, a `machine_credentials` row or a `tenant_modules` row of a module of `CAP-09` to `CAP-16`, or a constraint trigger on `TBL-051`, `TBL-012` or `TBL-027` that refuses those rows is missing |
| `CK-14` | Sealed secrets (`RR-01`) | `TBL-047` lacks `CHECK (status = 'queued' OR variables IS NULL)`; `TBL-032` lacks the payload trigger, or an `UPDATE` of `payload` that changes anything but the removal of the key `tokenCiphertext` succeeds |

## 10. Proposed negative test vectors

`TST-` identifiers are not allocated yet, so the vectors carry the local id `AZV-nn`. Each is a statement a test would run **as the real application role** on a disposable PostgreSQL instance with synthetic data, and a result a test would assert. None has been run. The spike's direct-SQL discipline applies: parameterised queries, one pooled connection, the catalogue asserted before the behaviour (`REQ-001` negative scenario, [Blueprint §12](../architecture/AWBMS-MASTER-BLUEPRINT.md#12-database-and-tenant-architecture)).

### 10.1 What the spike already proves

`[F]` The spike fixture `tests/fixtures/vg04_rls.sql` and test `crates/verification/tests/authorization.rs`, run by `verification.yml`, assert for a probe table pair and one login role:

- a `RESTRICTIVE` tenant fence on `awbms_authz_probe` that a permissive policy cannot widen, with `ENABLE` and `FORCE` row security;
- per-command policies for `SELECT`, `INSERT`, `UPDATE` and `DELETE` that consult a membership row (role, region, clearance) and an owner, with positive and negative cases;
- a column-level `UPDATE` grant limited to `payload`, so changing `owner_id` is refused with `42501`, and a membership table with no write grant, so tampering is refused;
- the catalogue flags of the connecting role (not superuser, not `BYPASSRLS`, not `CREATEROLE`) and that the probe tables are row-secured, forced and not owned by that role;
- an empty context after rollback **and** after commit on one physical connection, and an empty result for another tenant's context.

It does **not** cover: a worker, an operator or an owner role; uuid identifiers (the probe uses text, so a malformed setting would raise a cast error that the spike never meets); the actor kinds; credential tables; audit append-only; legal hold; the two cross-tenant paths; `FS`; the access-control tables; composite foreign keys; or anything about `PERM`. The vectors below extend it.

### 10.2 Vectors

| AZV | Vector (statement and context) | Expected | Traces to | Extends |
|---|---|---|---|---|
| `AZV-01` | On every tenant-scoped table as `awbms_app`: no context, empty context, malformed context (`'x'`) | Zero rows and no write; a cast error is acceptable, an allow is not | `THR-021`, `REQ-001` | spike (one table) to all |
| `AZV-02` | Context tenant A; read, update, delete a tenant-B row by id; insert a row with `tenant_id` of B | Zero rows affected; the insert fails `42501` | `REQ-001`, `THR-024` | spike (one table) |
| `AZV-03` | Session-level `set_config(..., false)` by a faulty handler on a pooled connection, then the next transaction as another actor | The wrapper's local setting wins; a test that sets session-level state is detected and fails the suite | `THR-021` | spike (commit and rollback) to all kinds |
| `AZV-04` | Insert a child row whose composite foreign key names another tenant's parent, and one that names a missing parent | Both refused with the same error class; no existence signal (referential checks bypass row security) | `THR-024`, `THR-025` | new |
| `AZV-05` | Evaluate `PERM` against `TBL-019` to `TBL-021` with their tier-2 read, then add a `PERM`-based `SELECT` policy to one of them in a throwaway migration | The first works; the second raises a recursion error, confirming the constraint of `RP-03` | `AD-10` | new |
| `AZV-06` | Suspend tenant A (committed); then as `awbms_app` in tenant A: any read or write; as `awbms_worker`: claim cleanup work; reactivate | App denied on the next statement for every table; worker proceeds; after reactivation the same data is readable | `REQ-004`, `PD-07` | new |
| `AZV-07` | Generated probe: for each of the 68 tenant-scoped tables, as app in tenant A see only A rows, in tenant B none of A's, with a non-empty fixture per table | Zero cross-tenant rows on all 68 | `REQ-001`, `VG-06` | spike to all tables |
| `AZV-08` | `pg_roles` for the six roles and the operator and importer logins (`CK-01`) | Flags as [section 3.6](#36-database-roles) | `THR-020`, `PRQ-14` | spike (one role) |
| `AZV-09` | As `awbms_app`: `SET ROLE awbms_owner`; `CREATE TABLE`; `ALTER POLICY`; `DROP POLICY`; `ALTER TABLE ... DISABLE ROW LEVEL SECURITY` | Every statement refused (`42501`) | `THR-020`, `AD-10` | new |
| `AZV-10` | Migrator does `SET ROLE awbms_owner` and reads a tenant table with no context | Zero rows: `FORCE` applies to the owner and no policy names it | `THR-020` | spike (flags) to owner |
| `AZV-11` | As app and worker: `TRUNCATE` any application table; read a table in `audit` with no grant | Refused; no privilege to `PUBLIC` (`CK-06`) | `REQ-021`, `PRQ-14` | new |
| `AZV-12` | Tables without row security | Exactly `TBL-018`, `026`, `031`, `039`, `040` (`CK-03`) | `PRQ-14` | new |
| `AZV-13` | A principal of tenant A with no role: read every content table; insert a post | Zero rows; insert refused | `REQ-016`, `AD-10` | spike (viewer vs none) |
| `AZV-14` | Generated matrix from [section 8.4](#84-per-table-registry): for each table, command and actor letter, the allowed cell succeeds and every other cell fails | Zero deviations | `REQ-016`, `VG-07` | new |
| `AZV-15` | Two roles assigned: one allows `post.publish`, the other has a `deny` row for it | Publication denied | validation §13 | new |
| `AZV-16` | Revoke an assignment; expire one at `valid_until`; add one with a future `valid_from` | Denied on the next statement in each case, with no cache | `REQ-006`, `THR-030`, `PD-07` | new |
| `AZV-17` | Disable `newsletter` for tenant A; call the subscribe path as anonymous | Denied; enabling it makes the same call succeed | `REQ-019` | new |
| `AZV-18` | Actor lacking key `K` assigns a role that carries `K`, and adds `K` to a role | Both refused | `PRQ-19`, `THR-029` | new |
| `AZV-19` | Attach a platform-scope key to a tenant role; scope a machine credential to a privileged or platform-scope key | Both refused by trigger | `THR-017`, `THR-029` | new |
| `AZV-20` | Edit or delete an `is_system` role; delete a custom role with a live assignment | Refused | `REQ-017` | new |
| `AZV-21` | Author edits own draft and another author's draft; changes `author_principal_id` | Own succeeds; other's affects zero rows; the column change is refused (`42501`) | `THR-024`, spike (owner immutability) | spike (pattern) |
| `AZV-22` | Machine credential with `published.read` reads posts of every state; unpublish a post; soft-delete another | Only published and live rows, and the unpublished one disappears on the next statement | `REQ-056`, `REQ-057`, `THR-002` | new |
| `AZV-23` | Author updates own post to `published` | Refused by `WITH CHECK` | `REQ-055` | new |
| `AZV-24` | Read a class `R` setting without the restricted key; `SELECT payload` from `TBL-032` as app | Row hidden; privilege error on the column | `PPRQ-01`, `THR-035` | new |
| `AZV-25` | Worker inserts a search copy for a draft; anonymous reads search; unpublish a post under a row hold | Insert refused; anonymous sees published rows only; the copy is removed although the source is held | `THR-046`, `REQ-057`, `REQ-041` | new |
| `AZV-26` | `SELECT password_hash` in mode `human`; in mode `authenticating` with matching and non-matching `ACT` or `LK` | Zero rows in `human`; only the matching row in `authenticating` | `THR-014`, `PRQ-32` | new |
| `AZV-27` | As worker: `SELECT` an `S` column of each credential table; `DELETE` a due row | The select is refused on the column; the due delete succeeds | `THR-053`, ERD §3.5 | new |
| `AZV-28` | Present a tenant-A session token and machine credential in tenant-B context; assert tenant B with an A credential | Nothing found; denial audited, no content | `REQ-014`, `THR-017` | new |
| `AZV-29` | Principal B reads and replays principal A's idempotency key | Not visible, no replay | `THR-037` | new |
| `AZV-30` | `SELECT * FROM recipient_send_guard` with and without `LK` | Zero rows without `LK`; one row with it | `PRQ-27`, `THR-044` | new |
| `AZV-31` | As app: `UPDATE` and `DELETE` an audit row; as worker: `UPDATE`; `INSERT` with a mismatched `actor_kind` | All refused; the refused attempt is itself audited | `REQ-021`, `THR-033` | new |
| `AZV-32` | Worker deletes due audit rows: one due and held by row, one due and held through its parent, one due and free | Only the free row is deleted | `REQ-042`, `VG-14` | new |
| `AZV-33` | A content editor with no lifecycle permission deletes a held term (`TBL-057`, a delete the app role holds) | Refused: the hold lookup sees holds for every actor (a fail-open check) | `REQ-042`, `THR-048` | new |
| `AZV-34` | Release a hold as its placer; release as another principal | Placer refused; other succeeds | `SOD-03` | new |
| `AZV-35` | Purge 10 000 due rows with one held row; time the statement | Exactly the held row remains; the elapsed time is recorded for `VG-09` | `REQ-041`, `VG-09` | new |
| `AZV-36` | Host lookup: verified, pending, failed, deactivated and unknown hostnames; select any other column | Verified returns exactly the four columns; the rest return zero rows indistinguishably; other columns raise a privilege error | `REQ-045`, `THR-022`, `PRQ-15` | new |
| `AZV-37` | Worker: `SELECT id, status FROM tenants`; `SELECT *`; claim in tenant A context while B has pending jobs | Two columns of all rows; `SELECT *` refused; only A's jobs claimed | `PRQ-17`, `THR-026` | new |
| `AZV-38` | Request tenant B's resource as a principal of A | Denied, one audit row under A's tenant with `target_tenant_id` of B, no payload | `REQ-022`, `REQ-001` | new |
| `AZV-39` | Operator login with no grant: every tenant table, every command | Everything denied | `PRQ-21`, `PPRQ-16` | new |
| `AZV-40` | Operator with an expired, revoked, other-tenant, other-class, unapproved high-impact grant; and `SET ROLE` to another login | Each denied; `session_user` is unchanged by `SET ROLE` | `PRQ-21`, `THR-063` | new |
| `AZV-41` | Operator approves own grant; a non-operator approves | Both refused; a different operator approves | `SOD-06` | new |
| `AZV-42` | Provisioning grant with a `NULL` tenant used against an `active` tenant | Refused; allowed only while `provisioning` | `REQ-003`, `THR-063` | new |
| `AZV-43` | One principal requests and approves (or rejects) a privileged grant; executes a request about themselves; verifier executes | Refused at the application and, where a database check exists, at the database; each refusal audited | `SOD-01`, `SOD-04`, `SOD-05`, `REQ-018` | new |
| `AZV-44` | Tenant administrator edits or disables a seeded `sod_rules` row; assigns `audit.export` together with `role.manage` | Both refused | `SOD-08`, `THR-029` | new |
| `AZV-45` | As an importer login: with no `OA-09` grant, `INSERT` into every target table; with an approved grant for tenant A, `INSERT` for tenant B; `INSERT` after the capability's `runtime_ownership.owner` becomes `awbms`; `SELECT password_hash`; `UPDATE`, `DELETE`, `TRUNCATE` on any table; the same batch twice with a grant | Everything refused except the insert for tenant A inside the grant and before ownership moves; the second run inserts nothing; the secret column is refused with `42501` | `REQ-078`, `REQ-079`, `THR-058` | new (`ALG-22.V1`…`V4`) |
| `AZV-46` | As app: `SELECT * FROM rate_counters` with and without `LK`; `UPDATE` of any column but `count`; as worker: `UPDATE`, and `DELETE` of a live and an expired row | Zero rows without `LK`, one with it; the update is refused; only the expired row is deleted | `PRQ-07`, `PPRQ-08` | new (as `AZV-30`) |
| `AZV-47` | Scope a credential to `session.broker` together with another key, or with `allowed_cidrs` null; present `MC-B` from outside its CIDR; as `MC-B` read content or assert an address from a non-broker credential | Each refused by the trigger or denied; zero content rows; a forged address header without `MC-B` is bucketed by the TCP peer | `REQ-012`, `THR-017`, `PRQ-03` | new (`ALG-08.V1`…`V3`) |
| `AZV-48` | As `awbms_app` with `message.read`, as an operator under `OA-08`, and as an importer login: `SELECT variables` from `email_messages`; as the worker: select it for a `queued` row and try to `UPDATE` a `sent`, `failed` or `suppressed` row to a non-`NULL` value | Refused for the first three; the worker reads the sealed value of a `queued` row only; the update is refused by the `CHECK`; no token appears in clear in any column | `REQ-070`, `THR-012`, `THR-035`, `PRQ-10` | new (`ALG-18.V8`) |
| `AZV-49` | As a principal holding `template.manage` only, edit a template whose `template_key` is `password_reset`; as a holder of both keys without a fresh step-up; edit a non-security template with `template.manage` only | The first is refused at the application and at the `UPDATE` policy; the second answers `STEP_UP_REQUIRED` with no effect; the third succeeds without step-up | `REQ-008`, `REQ-070`, `THR-012` | new (`ALG-18.V9`) |
| `AZV-50` | Present a session issued under `MC-B` number 1 with no broker credential, with `MC-B` number 2, with number 1 from outside its CIDR and after number 1 is revoked; call `signIn` and `verifySecondFactor` with no credential; `UPDATE issuing_credential_id` of a live session | Every request is the one stable `AUTHENTICATION_REQUIRED` denial; the update is refused; only number 1 inside its CIDR is accepted | `REQ-005`, `REQ-012`, `THR-011`, `THR-017`, `PRQ-09` | new (`ALG-08.V4`, `ALG-08.V5`) |
| `AZV-51` | Insert a `tenant_domains`, a `machine_credentials` and a `tenant_modules` row of `CAP-09` to `CAP-16` for the tenant of `kind = 'platform'`; drop one of the triggers in a throwaway migration and run the catalogue | Each insert is refused by its trigger; `CK-13` fails when a trigger is missing | `REQ-001`, `THR-034` | new |
| `AZV-52` | As the worker, `UPDATE outbox_events SET payload` to remove `tokenCiphertext`, then to change any other key, to add a key, and to replace the whole value; as the app role, `SELECT payload` | Only the removal of `tokenCiphertext` is accepted; the other three are refused by the trigger; the app role reads nothing | `REQ-033`, `THR-035`, `PRQ-16` | new (`CK-14`) |
| `AZV-53` | As an importer login inside an approved `OA-09` grant, insert the batch audit row with `actor_kind = 'operator'`, then with `'importer'` and an `actor_ref` other than the `operator_ref` of the grant, then with `'importer'` and that `operator_ref` | The first two are refused by the audit `INSERT` policy; the third is accepted | `REQ-078`, `THR-034`, `PRQ-21` | new (`ALG-22.V5`) |

Reading the table `[R]`: vectors `AZV-01`, `02`, `13`, `21` and `31` are the nearest descendants of what already runs; the rest need the product schema and therefore cannot run before gate 9. Implementation must not weaken a vector to make it pass; a vector a design cannot pass is a finding, not an exemption.

## 11. Traceability

Only identifiers that exist in the cited documents are used: `REQ-`, `PD-`, `CAP-`, personas `P-` in the [PRD](../product/AWBMS-PRD.md); `THR-`, `PRQ-` in the [threat model](AWBMS-THREAT-MODEL.md); `PPRQ-`, `DPR-` in the [privacy analysis](AWBMS-PRIVACY-ANALYSIS.md). `PRQ-` and `PPRQ-` are proposals, not requirements. Table-level traceability to `CAP-`, `PDI-` and `THR-` is already in [ERD §7](../data/AWBMS-ERD-DATA-DICTIONARY.md#7-traceability) and is not repeated.

| Item | `REQ-` | `THR-` | `PRQ-` | `PPRQ-` and `DPR-` |
|---|---|---|---|---|
| `RB-01`…`RB-03` settings | `REQ-003`, `REQ-040` | `THR-025` | `PRQ-16` | `PPRQ-01` |
| `RB-04` tenant lifecycle | `REQ-003`, `REQ-004`, `REQ-083` | `THR-063` | `PRQ-21` | `PPRQ-17` |
| `RB-05`…`RB-07` profiles | `REQ-015`, `REQ-016` | `THR-024` | none | `PPRQ-01`, `DPR-09` |
| `RB-08`…`RB-10` principals, sessions | `REQ-006`, `REQ-009`, `REQ-017` | `THR-029`, `THR-030` | `PRQ-08`, `PRQ-19` | `DPR-08` |
| `RB-11`…`RB-15` roles, rules | `REQ-016`, `REQ-017`, `REQ-018` | `THR-028`, `THR-029` | `PRQ-19` | none |
| `RB-16`…`RB-18` credentials, providers | `REQ-012`, `REQ-013`, `REQ-014`, `REQ-084` | `THR-016`, `THR-017`, `THR-018`, `THR-019` | `PRQ-13`, `PRQ-23` | none |
| `RB-19` administrator unlock | `REQ-009` | `THR-008` | `PRQ-08`, `PRQ-21` | `PPRQ-16` |
| `RB-20`, `RB-21` modules | `REQ-019`, `REQ-026` | `THR-028` | none | none |
| `RB-22`…`RB-24` audit read, export, decisions | `REQ-022`, `REQ-023`, `REQ-024` | `THR-035`, `THR-036` | `PRQ-20`, `PRQ-22` | `PPRQ-11`, `DPR-10` |
| `RB-25`…`RB-27` audit write, immutability | `REQ-020`, `REQ-021`, `REQ-022` | `THR-033`, `THR-034` | `PRQ-20` | `PPRQ-11` |
| `RB-28`…`RB-31` runtime, ownership, idempotency | `REQ-035`, `REQ-038`, `REQ-039`, `REQ-079`, `REQ-082`, `REQ-083` | `THR-037`, `THR-038`, `THR-039`, `THR-061`, `THR-063` | `PRQ-16`, `PRQ-17`, `PRQ-21` | none |
| `RB-32`…`RB-37` lifecycle | `REQ-040`…`REQ-043`, `REQ-085` | `THR-048` | `PRQ-29` | `PPRQ-03`, `PPRQ-04`, `PPRQ-05`, `DPR-15`, `DPR-16` |
| `RB-38`…`RB-40` email | `REQ-069`, `REQ-070`, `REQ-071` | `THR-035`, `THR-042` | `PRQ-25` | `PPRQ-07` |
| `RB-41`, `RB-42` domains | `REQ-045`, `REQ-046` | `THR-022`, `THR-023` | `PRQ-15` | none |
| `RB-43`…`RB-48` media and blog | `REQ-052`…`REQ-057` | `THR-002`, `THR-024`, `THR-041`, `THR-047` | `PRQ-02`, `PRQ-24` | `PPRQ-18`, `DPR-23` |
| `RB-49`…`RB-51` SEO | `REQ-061` | `THR-001`, `THR-045` | `PRQ-01` | `PPRQ-19` |
| `RB-52`, `RB-53` search | `REQ-027`, `REQ-058`, `REQ-059` | `THR-046` | `PRQ-28` | `PPRQ-19`, `DPR-22` |
| `RB-54`, `RB-55` newsletter | `REQ-065`…`REQ-069` | `THR-043`, `THR-044` | `PRQ-26`, `PRQ-27` | `PPRQ-06`, `PPRQ-07`, `DPR-01`, `DPR-02` |
| `RB-56`, `RB-57` analytics | `REQ-062`, `REQ-063`, `REQ-064` | `THR-045` | none | `PPRQ-09`, `PPRQ-10`, `DPR-05` |
| `RB-58` anonymous operations | `REQ-028`, `REQ-045`, `REQ-058`, `REQ-062`, `REQ-065`, `REQ-066`, `REQ-068` | `THR-022`, `THR-043`…`THR-046` | `PRQ-26`, `PRQ-28` | `PPRQ-08` |
| `RB-59` broker session | `REQ-005`, `REQ-012`, `REQ-014` | `THR-003`, `THR-011`, `THR-017` | `PRQ-03`, `PRQ-09` | none |
| `RB-61` security templates | `REQ-008`, `REQ-070` | `THR-012`, `THR-035` | `PRQ-10` | none |
| `RB-60` AWCMS data import | `REQ-011`, `REQ-013`, `REQ-078`, `REQ-079`, `REQ-081`, `REQ-084` | `THR-058`, `THR-059`, `THR-062` | `PRQ-21`, `PRQ-33` | `PPRQ-12`, `PPRQ-13` |
| `SOD-01` | `REQ-018` | `THR-029` | `PRQ-19` | none |
| `SOD-02` | `REQ-012` | `THR-017`, `THR-018` | `PRQ-13` | none |
| `SOD-03`, `SOD-04`, `SOD-05` | `REQ-042`, `REQ-043`, `REQ-085` | `THR-048` | `PRQ-29` | `PPRQ-03` |
| `SOD-06`, `SOD-07` | `REQ-083` | `THR-034`, `THR-063` | `PRQ-21` | `PPRQ-16`, `DPR-19` |
| `SOD-08` | `REQ-021`, `REQ-024` | `THR-033`, `THR-034` | `PRQ-20` | none |
| `AT-01`…`AT-04`, `AT-12` (tenant, state, validity, module) | `REQ-001`, `REQ-004`, `REQ-006`, `REQ-019`, `REQ-030` | `THR-021`, `THR-030` | `PRQ-14` | none |
| `AT-05`…`AT-08` (ownership, status, deletion, classification) | `REQ-055`, `REQ-056`, `REQ-057` | `THR-024`, `THR-046` | none | `PPRQ-01` |
| `AT-09`, `AT-10`, `AT-13`, `AT-14` | `REQ-008`, `REQ-012`, `REQ-014`, `REQ-016` | `THR-017`, `THR-028` | `PRQ-03` | none |
| `AT-11` and the hold policy | `REQ-042` | `THR-048` | none | `PPRQ-05` |
| Operator and importer model (`OA-01`…`OA-09`, `OPT-01`) | `REQ-003`, `REQ-035`, `REQ-082`, `REQ-083` | `THR-061`, `THR-063` | `PRQ-08`, `PRQ-21` | `PPRQ-16`, `PPRQ-17`, `DPR-19` |
| Fence, `FS`, catalogue (`CK-01`…`CK-14`) | `REQ-001`, `REQ-004` | `THR-020`, `THR-021`, `THR-026` | `PRQ-14`, `PRQ-17`, `PRQ-32` | none |
| Credential-table patterns (`RP-04`) | `REQ-005`, `REQ-008`, `REQ-010`, `REQ-012` | `THR-012`, `THR-014`, `THR-043`, `THR-053` | `PRQ-10`, `PRQ-12`, `PRQ-26`, `PRQ-32` | none |
| `AZV-01`…`AZV-12` | `REQ-001`, `REQ-004`, `REQ-021` | `THR-020`, `THR-021`, `THR-024`, `THR-025` | `PRQ-14` | none |
| `AZV-13`…`AZV-25` | `REQ-016`, `REQ-017`, `REQ-019`, `REQ-056`, `REQ-057` | `THR-024`, `THR-029`, `THR-030`, `THR-046` | `PRQ-19` | `PPRQ-01` |
| `AZV-26`…`AZV-30` | `REQ-014` | `THR-014`, `THR-017`, `THR-037`, `THR-044`, `THR-053` | `PRQ-27`, `PRQ-32` | none |
| `AZV-31`…`AZV-35` | `REQ-021`, `REQ-041`, `REQ-042` | `THR-033`, `THR-048` | none | `PPRQ-05` |
| `AZV-36`…`AZV-38` | `REQ-001`, `REQ-022`, `REQ-045` | `THR-022`, `THR-026` | `PRQ-15`, `PRQ-17` | none |
| `AZV-39`…`AZV-44` | `REQ-003`, `REQ-018` | `THR-029`, `THR-063` | `PRQ-21` | `PPRQ-16` |
| `AZV-45`…`AZV-47` | `REQ-012`, `REQ-078`, `REQ-079` | `THR-017`, `THR-058` | `PRQ-03`, `PRQ-07` | `PPRQ-08` |
| `AZV-48`, `AZV-49` | `REQ-008`, `REQ-070` | `THR-012`, `THR-035` | `PRQ-10` | none |
| `AZV-50` | `REQ-005`, `REQ-012` | `THR-011`, `THR-017` | `PRQ-03`, `PRQ-09` | none |
| `AZV-51`, `AZV-53` | `REQ-001`, `REQ-078` | `THR-034` | `PRQ-21` | `PPRQ-11` |
| `AZV-52` | `REQ-033` | `THR-035` | `PRQ-16` | none |

## 12. Points where the step 5 draft needs correction

`[R]` Found while writing the policies. Each is a proposal for the ERD's next revision; **this document does not edit the ERD** and the policies above are written as if the correction is made. None contradicts [ADR-0014](../adr/0014-step-5-data-model-decisions.md); items marked **(ADR)** touch wording the ADR also uses and need the owner's attention.

| # | Where | Observation | Proposed correction |
|---|---|---|---|
| `F-01` | ERD §3.3 and §3.9, `TBL-051` | A `RESTRICTIVE` fence for all commands is combined with `AND`, so it denies the host lookup that runs before any tenant context exists; a permissive "verified" policy cannot widen it | Declare the fence on `TBL-051` for `INSERT`, `UPDATE`, `DELETE` only ([section 8.5](#85-the-two-cross-tenant-read-paths)) |
| `F-02` | ERD §3.9, `TBL-051` | Column grants are per role, not per policy. `awbms_app` must read more columns for its own tenant than the four of the lookup, so the second policy would expose those columns of every tenant's verified domains | Move non-lookup columns (`verification_challenge`, `verification_method`, `last_checked_at`, `is_primary`) to a fenced child table; keep C1 **(ADR)** |
| `F-03` | ERD §3.2, `awbms_operator` | "Through named functions only; no standing table access" conflicts with "no definer functions": an invoker function needs the caller's table rights | The operator holds narrow grants plus grant-tested policies and no functions ([section 8.7](#87-operator-policies)); reword §3.2 **(ADR)** |
| `F-04` | ERD §3.3 | The fence covers `awbms_app` and `awbms_worker` only; an operator with no fence has no tenant limit | Add `awbms_operator` to the fence roles ([section 8.2](#82-predicates)) |
| `F-05` | ERD §3.8 | The allow-list is "exactly" eight tables; the operator grants table is a ninth global table; the platform audit needs a marker on `tenants` | Add `OPT-01` and a `tenants.kind` marker (`customer`, `platform`) if group B is accepted |
| `F-06` | ERD `TBL-018` | No `high_impact` flag, but `PRQ-21` lists high-impact operations in "the permission catalogue" | Add `permissions.high_impact boolean` |
| `F-07` | ERD `TBL-003` | States that `awbms_app` has `INSERT` on the status ledger; status changes are operator-only (§3.8) | The writer is the operator in the same transaction as the status change |
| `F-08` | ERD §3.2 and §3.5 | §3.2 says no grant at all to the worker on credential tables; §3.5 has the worker delete through the retention policy, which needs `DELETE` and `SELECT` of `purge_after` | Worker: `DELETE` plus column-listed `SELECT` of non-secret columns; word `CK-06`, `CK-07` accordingly |
| `F-09` | `TBL-041`, `TBL-042`, `TBL-025`, `TBL-012` | Missing columns for separation of duties: who verified a request, who released a hold, whether a `sod_rules` row is seeded, and an approval row for write-scope credentials | `verified_by_principal_id`, `released_by_principal_id`, `sod_rules.is_system`, and an approval record for `SOD-02` (or accept `SOD-02` as application-only) |
| `F-10` | ERD §3.7, `TBL-042` | The hold lookup runs with the caller's rights, so every actor must read holds; a hold by keyed subject cannot be tested row by row; natural-key tables cannot be addressed by `row_id uuid` | State the visibility consequence; hold by table and row, expanded from the subject; hold natural-key tables through their parent ([section 8.6](#86-the-hold-policy)) |
| `F-11` | `TBL-036` | Marked append-only (`S0-ro`), but `finished_at`, `outcome` and `error_code` are null at start and written at the end | Allow a single `UPDATE` of those columns, or write the row at completion only |
| `F-12` | `TBL-052`, `TBL-055`, `TBL-056` | `uploaded_by_principal_id` and `author_principal_id` are `NOT NULL` references to principals, so a machine credential cannot author media or posts | If a write-capable consumer is ever needed, decide the author for machine writes; until then `MC-W` is limited to keys without ownership ([section 3.3](#33-machine-principals)) |
| `F-13` | `TBL-050`, ERD §3.9 | A provider callback carries no tenant context either; a third read before the tenant is known | Per-tenant callback address with an opaque path segment bound to the tenant, verified with the signature, or a worker-side inbox; `[O]` **Answered in v0.2.0:** [ADR-0016](../adr/0016-step-7-algorithm-decisions.md) group C-1; a stateless per-tenant callback path segment with a MAC, no table ([section 8.5](#85-the-two-cross-tenant-read-paths), `ALG-20`) |
| `F-14` | Roles | The database role that imports AWCMS data (`REQ-078`) is neither one of the five roles nor an operator action class | Decide at step 7 or 8 whether import runs under an `OA-` class, a dedicated role, or the migrator `[O]` **Answered in v0.2.0:** [ADR-0016](../adr/0016-step-7-algorithm-decisions.md) group C-2; the dedicated role `awbms_importer` and class `OA-09` ([section 8.8](#88-importer-policies), `ALG-22`) |
| `F-15` | ERD §3.3, spike | The illustration casts the setting to `uuid`; the spike probes text identifiers, so its fixture does not exercise the cast | Revise the spike fixture to uuid before relying on it (`AZV-01`) |
| `F-16` | ERD §3.9, `FS` | A suspended or offboarding tenant is denied to the app role; the export window of `PPRQ-17` and the reactivation path need an explicit reader | Name the worker or operator path used for offboarding export `[O]` **Answered in v0.2.0:** [ADR-0016](../adr/0016-step-7-algorithm-decisions.md) group C-3; the worker, with the export grants of the registry and no change to `FS` ([section 3.4](#34-worker-workloads), `ALG-21`) |

## 13. Assumptions

| # | Assumption `[A]` | If false |
|---|---|---|
| 1 | PostgreSQL rejects a policy that, when expanded, refers to its own table (recursion), so the access-control tables need a tier-2 read | A `PERM`-based read can be used on every table; `RP-03` simplifies (`AZV-05`) |
| 2 | An uncorrelated `EXISTS` or scalar subquery in a policy is evaluated once per statement, so `PERM` and `FS` are cheap | Policy cost scales with row count; use a per-transaction snapshot or reduce to tier 1 (`VG-09`) |
| 3 | Referential-integrity checks are not filtered by row security, so the composite foreign key is the cross-tenant reference defence (as the ERD assumes) | Foreign keys need read policies on parents (`AZV-04`) |
| 4 | The kernel modules (`tenant_admin`, `identity_access`, `logging`, `module_management`) cannot be disabled | `PERM` would deny the administrator the means to re-enable a module |
| 5 | Anonymous callers read only search copies, search settings, enabled-module and host-lookup data; all other consumer reads are machine reads. To be checked against the route classes at step 8 | `A` gains policies on `TBL-055`, `TBL-062` and others |
| 6 | `session_user` cannot be changed by an unprivileged session (`SET ROLE` does not change it) | Operator attribution falls back to a context setting and loses its integrity (`AZV-40`) |
| 7 | Operations can create and retire per-person operator logins without `CREATEROLE` on a runtime role | Operator logins become a manual DBA task; group B option B2 |
| 8 | Custom `app.*` settings are writable by any session role; they are a context carrier, not a credential (spike) | None; this is why `RLS` is not defence against arbitrary SQL as `awbms_app` |
| 9 | One `awbms_worker` role with union grants is acceptable; per-workload roles are a grant split only | Roles per workload add rows to `CK-01` and to the ERD roles table |
| 10 | The role and permission counts per principal are small (PRD §8: at most 25 concurrent users per tenant at S1) so `PERM` joins are cheap | Cache a per-transaction permission set (still read from rows, never trusted from the client) |
| 11 | Anonymous idempotency is not needed in v1 | An anonymous actor key and a rate-limited store are added |
| 12 | The high-impact set of [section 3.5](#35-platform-operators) is right; it is reference data | Update `permissions.high_impact`; no schema change |
| 13 | The content author template (`TR-03`) is useful; the PRD has one editor role only | Drop the template (group D) |
| 14 | Region and clearance are not v1 attributes (no requirement) | `AT-13` and `AT-08` carry them |
| 15 | At most 8 conditions per tenant-defined rule is enough | Raise the bound; no shape change |
| 16 | Per-wave importer logins can be created and dropped without `CREATEROLE` on a runtime role, as for operator logins (assumption 7) | Import logins become a manual DBA task; the wave plan allows for it |
| 17 | The importer files its own `OA-09` request row (`db_login = session_user`) and an operator login approves it; the importer cannot approve (`SOD-06`) | The request is made by an operator on the importer's behalf, which needs an `INSERT` policy that does not compare `db_login` with `session_user` |
| 18 | An unlogged `rate_counters` is acceptable: counters are lost on a crash and short windows bound that loss (step 7 specification `SA-06`) | A logged table, with its write cost (`VG-09`) |

## 14. Open items and owner decisions

These are options with a recommendation `[R]`; the owner decides through the orchestrator's standard dialog (AGENTS.md, item 15). **Nothing below is decided, and no row above is approved by being listed.** Criteria are the eleven of the execution standard. Accessibility, SEO and UI/UX are `n/a` where a choice is invisible to every consumer ([ADR-0013](../adr/0013-pd-03-v1-slices-are-contract-only.md)).

### 14.1 Group A — Depth of authorization enforced in the database

| Option | Description |
|---|---|
| **A1 (recommended)** | **Tiered.** `F` and `FS` on every tenant-scoped table; permission-keyed policies on the writes of the sensitive tables (access control, credential issue and revoke, lifecycle, publication, audit read); status, ownership and classification predicates on content; tier-2 reads for authorization inputs and the hold lookup, as in [section 8](#8-row-level-security-per-table) |
| A2 | **Fence only** at the database (`F` and `FS`, plus the structural `CHECK`s of the step 5 draft); all RBAC and ABAC in the application, as the spike's `PERM`-free tables |
| A3 | **Full**: a permission test on every command of every table. Not possible for the tables that `PERM` itself reads (recursion), so those stay tier 2 |

| Criterion | A1 | A2 | A3 |
|---|---|---|---|
| Pros and cons | A defect in the application cannot grant a role, issue a credential, release a hold or publish; reads stay cheap | Simplest policies; one layer decides | Strongest on paper; every row check joins the role tables |
| Security | Backstops the escalation paths (`THR-029`) that matter; tier-2 reads expose role structure and hold existence to every human of the tenant | An application defect can alter any row of the own tenant | Same exposure as A1 for the unavoidable tier-2 tables, no more protection on reads of low-value data |
| Performance | Joins on writes only; an uncorrelated `PERM` once per statement `[A]` | Lowest | Highest cost on bulk reads and purges |
| Maintainability | Two policy shapes to keep in sync with the application; `CK-10` drift check needed | One shape | Largest policy set to review |
| Scalability | Adequate at S1 and S2 `[A]` | Best | Weakest |
| Accessibility, SEO, UI/UX | n/a | n/a | n/a |
| Compatibility | None | None | None |
| Operational complexity | Medium | Low | High |
| Long-term | Easy to move a table between tiers | Hard to add backstops later without behavioural change | Hard to relax |

Also in this group: whether a **single `awbms_worker` role** (recommended; the workload split of [section 9.1](#91-grants) remains a grant split) or **one role per workload** is used (more roles, narrower blast radius, more `CK-01` rows); and the accepted visibility consequence of tier-2 reads (an actor can see that a hold or a rule exists).

### 14.2 Group B — The operator access model (`PRQ-21`)

| Option | Description |
|---|---|
| **B1 (recommended)** | One global table `operator_access_grants`; identity is an individual PostgreSQL login checked with `session_user`; second-person approval for the high-impact set; platform-scope audit in a reserved platform tenant ([section 3.5](#35-platform-operators)) |
| B2 | Two global tables (operator identities and grants); identity carried by a context setting set by the command line after its own authentication; no per-person database login |
| B3 | No operator table: per-person database logins with `VALID UNTIL` and group membership as the time box; approval and justification only in the application |

| Criterion | B1 | B2 | B3 |
|---|---|---|---|
| Pros and cons | Attribution that the database enforces; one table, smaller than B2 | No per-person database login to manage | Smallest schema |
| Security | `session_user` cannot be spoofed by SQL; a grant is time-boxed, justified and approved in the database | A compromised operator machine or session can set any identity | Time box and approval live in the application only |
| Performance | One indexed lookup per operator statement | Same | None |
| Maintainability | One table; logins are operations data | Two tables to keep in sync | Least code, least evidence |
| Scalability | Dozens of operators | Same | Same |
| Accessibility, SEO, UI/UX | n/a | n/a | n/a |
| Compatibility | Command line of `REQ-083` unchanged | Same | Same |
| Operational complexity | Login lifecycle (create, revoke) needs a procedure `[A]` | Lower | Lowest |
| Long-term | Matches `PPRQ-16` "no standing access" | Weaker evidence for the audit | Does not meet `PRQ-21` on its own |

Also in this group: whether the platform-scope audit lives in a reserved platform tenant (recommended; needs `tenants.kind`) or in a separate global audit table (an eleventh global table after `rate_counters`); and which classes are high-impact (data, `permissions.high_impact`).

### 14.3 Group C — Separation-of-duties catalogue and approval scope (`PD-17`)

| Option | Description |
|---|---|
| **C1 (recommended)** | **Core catalogue** `SOD-01`…`SOD-08`, seeded and immutable per tenant; `SOD-01` applies when the target role carries a privileged key, so ordinary role assignments need no second person |
| C2 | **`PD-17` minimum**: `SOD-01` for every grant plus the existing `CHECK`; the other pairs by process, not by the system |
| C3 | **Full**: C1 plus approval for every grant, assignment-time checks for every pair and tenant-configurable additional pairs |

| Criterion | C1 | C2 | C3 |
|---|---|---|---|
| Pros and cons | Covers the abuse paths named in `THR-029`, `THR-048`, `THR-063`; small tenants can still operate | Meets the PRD literally; leaves lifecycle and operator abuse to process | Strongest control; many deadlocks |
| Security | Seeded rules cannot be disabled by the tenant they bind | A missing pair is `THR-029` itself | Highest |
| Performance | One rule lookup per sensitive action | Lowest | Highest |
| Maintainability | Eight rules, one reference | One rule | Rule set grows per tenant |
| Scalability | n/a | n/a | n/a |
| Accessibility, SEO, UI/UX | n/a | n/a | n/a |
| Compatibility | None | None | None |
| Operational complexity | A tenant with one `role.approve` holder waits for a second approver for privileged grants | Lower | A one-administrator tenant cannot grant any role |
| Long-term | Rules are data; add one without schema change | Easy to extend later | Hard to relax |

Also in this group: the **minimum number of holders** of `role.approve` and `subject-request.execute` in a tenant, and how a tenant with a single holder proceeds (second approver onboarding task recommended; an operator cannot approve a tenant's grant on its behalf); and whether `SOD-02` waits for an approval record (`F-09`).

### 14.4 Group D — Role templates, custom roles and attribute set

| Option | Description |
|---|---|
| **D1 (recommended)** | Six seeded templates (`TR-01`…`TR-06`), **plus** custom roles composed under the grantor rule (`PRQ-19`); attributes limited to `AT-01`…`AT-14`; no region or clearance |
| D2 | Seeded templates only; no custom role in v1 |
| D3 | No template beyond the initial administrator: tenants compose every role from permissions |

| Criterion | D1 | D2 | D3 |
|---|---|---|---|
| Pros and cons | Usable on day one and adaptable | Smallest permission surface | Most flexible, least guidance |
| Security | Custom roles are bounded by `PRQ-19` and `SOD-08` | Least privilege drift | Highest risk of over-broad roles |
| Performance | n/a | n/a | n/a |
| Maintainability | System roles are data seeded at provisioning; custom roles are tenant data | Fewest cases to test | Most cases to test |
| Scalability | n/a | n/a | n/a |
| Accessibility, SEO, UI/UX | n/a | n/a | n/a |
| Compatibility | The structure of `TBL-019`, `TBL-020` already allows it | Leaves `TBL-019` mostly unused | Same as D1 |
| Operational complexity | Medium | Low | High |
| Long-term | Easy to add templates later | A custom-role need forces a PRD change | Hard to retrofit defaults |

Also in this group: whether to keep `TR-03` (`content_author`), which no `REQ-` evidences (`REQ-055` names one editor); and the key vocabulary, which is a step 7 or 8 matter.

### 14.5 Items outside the four groups

- `OQ-01` (is federated sign-in in v1?) decides whether `RB-18`, `TBL-016` and `TBL-017` stay; this document keeps them provisional.
- The review of `PRQ-27` in `#63` decides whether `TBL-071` and its lookup-bound policy stay.
- The ERD corrections of [section 12](#12-points-where-the-step-5-draft-needs-correction) are for the ERD owner; `F-13`, `F-14` and `F-16` were open questions and are answered by [ADR-0016](../adr/0016-step-7-algorithm-decisions.md) (v0.2.0, [section 15](#15-changes-in-v020)).
- `[D]` The rotation of a broker credential ends the sessions it issued, and the purposes `newsletter` and `system` do not need `template.manage-security`; the single `CK-07` exception for `TBL-047.variables` is confirmed ([ADR-0022](../adr/0022-school-domain-admission-path-and-adr-0021-open-items.md) points 4 to 6) ([ERD §10.6](../data/AWBMS-ERD-DATA-DICTIONARY.md#106-questions-carried-to-step-7-and-deferred-corrections) items 13 and 14; v0.3.0, `RR-02`, `RR-03`).
- No requirement is promoted by this document: the `PRQ-` and `PPRQ-` items it cites remain proposals until the owner accepts them.

## 15. Changes in v0.2.0

`[R]` The owner chose on 2026-12-08 to apply the findings `X-01`…`X-22` of [§10 of the step 7 algorithm specification](../specs/AWBMS-ALGORITHM-SPECIFICATION.md#10-findings-on-other-documents) in one alignment change, and [ADR-0016](../adr/0016-step-7-algorithm-decisions.md) records the new objects. No `RB-`, `TBL-`, `CK-` or `AZV-` identifier was renumbered; new ones were appended. Changes to the PRD, the Master Blueprint and the threat model are **not** made here; they are collected in the [revision proposals](../product/AWBMS-REVISION-PROPOSALS-2026-12-08.md). A finding that targets only another document is listed as "no matrix change".

| Finding | Status | What changed | Where |
|---|---|---|---|
| `X-01` | No matrix change | Concerns Blueprint §12 and validation §11.3; the pipeline of section 4 is unaffected | revision proposals |
| `X-02` | Applied | `TBL-077` `rate_counters` in the registry (`RP-17`), the grants table and `AZV-46`; the lookup key setting `app.current_lookup_key` also bounds it | [8.1](#81-context-carriers), [8.3](#83-policy-patterns), [8.4](#84-per-table-registry), [9.1](#91-grants), [10.2](#102-vectors) |
| `X-03` | Applied as a note | `clock_timestamp()` and the identity `seq` are noted in the registry rows of `TBL-029` and `TBL-032` | [8.4](#84-per-table-registry) |
| `X-04` | No matrix change | Concerns PRD `REQ-020` and `REQ-022`; the `INSERT` policy of `audit_events` is unchanged | revision proposals |
| `X-05` | Applied as a note | `locked` against `locked_until` in the registry row of `TBL-004` | [8.4](#84-per-table-registry) |
| `X-06` | Applied as a note | Credential epoch: no column, noted in the registry row of `TBL-011` | [8.4](#84-per-table-registry) |
| `X-07` | Applied | Column-level `UPDATE` of `token_hash`, `hash_alg`, `assurance_level`, `step_up_at` and `idle_expires_at` by mode `X` in the registry row of `TBL-011` | [8.4](#84-per-table-registry) |
| `X-08` | Applied | Machine class `MC-B`, key `session.broker`, matrix column `MB`, row `RB-59`, grant rule 9, vector `AZV-47` | [3.3](#33-machine-principals), [5.1](#51-permission-catalogue-proposed), [5.2](#52-matrix), [5.3](#53-grant-rules), [10.2](#102-vectors) |
| `X-09` | Applied | A tenant mismatch is audited under the asserted tenant (`MC-R`, registry row of `TBL-012`) | [3.3](#33-machine-principals), [8.4](#84-per-table-registry) |
| `X-10` | Not applied | Open item `SO-12` (new-network detection); no network address is stored. The matrix has no network-address attribute either | none |
| `X-11` | Applied | Direct grants of roles without a privileged key carry no request row | [5.3](#53-grant-rules), [8.4](#84-per-table-registry) |
| `X-12` | Applied | `SOD-01` also refuses an approver who is the target; the `CHECK` of `TBL-022` and its `UPDATE` policy | [7](#7-separation-of-duties), [8.4](#84-per-table-registry) |
| `X-13` to `X-16` | No matrix change | ERD `TBL-035`, `TBL-032` and the PRD; the registry rows of `TBL-032` and `TBL-035` note the index and the `failed` state | [8.4](#84-per-table-registry) |
| `X-17` | Applied as a note | `subject_verify` tokens (`TBL-070`), `verification_method` and the restriction columns (`TBL-041`) in the registry notes | [8.4](#84-per-table-registry) |
| `X-18` | Applied as a note | `hostname` unique among verified rows, in the registry row of `TBL-051` | [8.4](#84-per-table-registry) |
| `X-19` | Applied | `OA-01`…`OA-04` list `TBL-032` and, for `OA-04`, `TBL-035`; the registry `INSERT` cells and the operator grants of the runtime tables | [3.5](#35-platform-operators), [8.4](#84-per-table-registry), [9.1](#91-grants) |
| `X-20` | Applied | `SOD-08` is stored expanded, one `sod_rules` row per pair | [7](#7-separation-of-duties), [8.4](#84-per-table-registry) |
| `X-21` | Applied | Sixth role `awbms_importer`, actor `IM` and context kind `importer`, operator class `OA-09` with key `tenant-data.import`, row `RB-60`, section 8.8, the importer grant column, `CK-01`, `CK-04`, `CK-06`, `CK-07`, `CK-12`, `AZV-08`, `AZV-45` | [2.3](#23-actor-letters-in-the-rls-tables), [3.1](#31-actor-classes), [3.5](#35-platform-operators), [3.6](#36-database-roles), [8.8](#88-importer-policies), [9](#9-grants-per-database-role-and-catalogue-checks), [10.2](#102-vectors) |
| `X-22` | No matrix change | Concerns threat-model `PRQ-09`; the broker (`MC-B`) is the matrix side of the same decision | revision proposals |
| ADR-0016 group C-1 | Applied | The provider callback is not a cross-tenant read; `F-13` answered | [8.4](#84-per-table-registry) (`TBL-050`), [8.5](#85-the-two-cross-tenant-read-paths), [12](#12-points-where-the-step-5-draft-needs-correction) |
| ADR-0016 group C-3 | Applied | The export reader is the worker (`WK-RET` with the export grants); `F-16` answered | [3.4](#34-worker-workloads), [9.1](#91-grants), [12](#12-points-where-the-step-5-draft-needs-correction) |
| ADR-0016 group D | Applied | Layered guard for subject holds; the worker may insert expanded holds and run rows | [8.4](#84-per-table-registry) (`TBL-042`, `TBL-043`), [8.6](#86-the-hold-policy), [9.1](#91-grants) |
| (consequence) | Applied | Counts: 7 actor classes, 3 machine classes, 9 operator classes, 6 database roles, 91 permission keys, 60 RBAC rows over 12 columns, 77 tables, 47 vectors; `AZV-07` now names 67 tenant-scoped tables | [1](#1-purpose-scope-and-limits), [10.2](#102-vectors) |

## 16. Changes in v0.2.1

`[R]` The owner chose on 2026-12-08 to apply the findings `F8-01`…`F8-14` of [§13 of the step 8 contracts document](../specs/AWBMS-CONTRACTS-STEP-8.md#13-findings-on-other-documents) in one alignment change ([ADR-0018](../adr/0018-step-8-contract-decisions.md)). No `RB-`, `TBL-`, `CK-`, `RP-` or `AZV-` identifier was renumbered or added, no permission key was added, and the counts are those of v0.2.0: 7 actor classes, 3 machine classes, 9 operator classes, 6 database roles, 91 permission keys, 60 RBAC rows over 12 columns, 77 tables, 47 vectors. Every `TBL-` of the registry is still a row of ERD v0.4.0 (77 headings), and every table keeps its `RP-` pattern (no table was added, so no registry row was added).

| Finding | Status | What changed | Where |
|---|---|---|---|
| `F8-01` | No matrix change | Concerns validation §21 | none |
| `F8-02` | Re-read, no change | `MC-R` says the tenant comes from the credential, which the legacy format satisfies (the token carries the tenant); the legacy rule of `MC-R` is unchanged. A note was added to the registry row of `TBL-012` | [3.3](#33-machine-principals), [8.4](#84-per-table-registry) |
| `F8-03` | Applied as notes | `TBL-055`: `review` and `scheduled` states with the publish key; `visibility` and `PUB` left open (ERD §10.6 item 12) | [8.4](#84-per-table-registry) |
| `F8-04` | Applied | `TBL-012`: `allowed_write_actions` is set at issue with `credential.issue-write` and never updated; `TBL-013` trigger checks both directions; `tenantUserId` is the issuing principal | [8.4](#84-per-table-registry) |
| `F8-05` | Applied as notes | Registry notes of `TBL-052` (`width`, `height` by the worker), `TBL-054` (nullable origin), `TBL-057`, `TBL-061` (`M` sees active widgets), `TBL-062`, `TBL-065`, `TBL-072` | [8.4](#84-per-table-registry) |
| `F8-06`, `F8-07`, `F8-09` | No matrix change | PRD | revision proposals |
| `F8-08` | Applied as a note | `TBL-011`: values 0, 1, 2 and the contract names | [8.4](#84-per-table-registry) |
| `F8-10` | Applied | `RB-14` reads "approve or reject"; `SOD-01` and `AZV-43` cover the rejection; the registry row of `TBL-022` already said "approve or reject" | [5.2](#52-matrix), [7](#7-separation-of-duties), [10.2](#102-vectors) |
| `F8-11` | Applied | The two anonymous data-subject routes are named in the anonymous action set of [5.1](#51-permission-catalogue-proposed) and in `RB-58`; they carry no key and the matrix cells of `RB-58` are unchanged | [5.1](#51-permission-catalogue-proposed), [5.2](#52-matrix), specification `ALG-17` |
| `F8-12`, `F8-13`, `F8-14` | No matrix change | Events, export link, migration statement | specification |

## 17. Changes in v0.3.0

`[R]` The owner decided on 2026-12-10 ([ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md)) to apply its points 1 to 8, and the findings of the [security and privacy re-review](AWBMS-SECURITY-PRIVACY-REREVIEW.md) with no decision pending, in one alignment change (`#134`). No `RB-`, `TBL-`, `CK-`, `RP-` or `AZV-` identifier was renumbered; new ones were appended. `[D]` marks a change that an ADR point decides, `[R]` a change that applies a proposed disposition.

| Item | Status | What changed | Where |
|---|---|---|---|
| `RR-01` | Applied `[D]` (point 2) | `TBL-047.variables` is class `S`, sealed and readable only by `WK-MAIL`; the worker's one `S` column is named in `CK-07`; the payload of `TBL-032` may be changed only by removing the sealed key; `CK-14` and `AZV-48`, `AZV-52` | [3.4](#34-worker-workloads), [3.6](#36-database-roles), [8.4](#84-per-table-registry), [9](#9-grants-per-database-role-and-catalogue-checks), [10.2](#102-vectors) |
| `RR-02` | Applied `[D]` (point 3); mechanism `[R]` | New key `email:template.manage-security`^P with step-up, required beside `template.manage` for a security-purpose template; `RB-61`; the `TBL-046` policy; `AZV-49`. Chosen over an attribute per purpose (reasons in [5.1](#51-permission-catalogue-proposed)) | [5.1](#51-permission-catalogue-proposed), [5.2](#52-matrix), [8.3](#83-policy-patterns), [8.4](#84-per-table-registry), [10.2](#102-vectors) |
| `RR-03` | Applied `[D]` (point 4) | The session records `issuing_credential_id`; `RB-59`, `MC-B` and the actor class `H` state the binding; `AZV-50`. The rotation consequence is open | [3.1](#31-actor-classes), [3.3](#33-machine-principals), [5.2](#52-matrix), [8.4](#84-per-table-registry), [14.5](#145-items-outside-the-four-groups) |
| `RR-13` | Applied `[R]` | `SOD-08` is declared on `createRole`, `updateRole` and `approveRoleGrant` in the contract; the matrix text already enforces it on `TBL-020` and `TBL-021` and is unchanged | contract |
| `RR-15` | Applied `[D]` (point 7) | Operator login authentication and the suspension alert | [3.5](#35-platform-operators) |
| `RR-19` | Applied `[R]` | The platform tenant is fenced from tenant features; `CK-13`, `AZV-51` | [3.5](#35-platform-operators), [8.4](#84-per-table-registry), [9.2](#92-catalogue-checks), [10.2](#102-vectors) |
| `RR-22` | Applied `[R]` | The import batch audit row uses `actor_kind = 'importer'` and the opaque `operator_ref` of the grant; `AZV-53` | [8.4](#84-per-table-registry), [8.8](#88-importer-policies), [10.2](#102-vectors) |
| `RR-09` | Applied `[R]` | `TBL-078` in the registry (pattern `RP-04`), the credential-table grants and the note of `TBL-070` | [8.4](#84-per-table-registry), [9.1](#91-grants) |
| `RR-07` | Applied `[R]` | The registry row of `TBL-047` names `terminal_at` | [8.4](#84-per-table-registry) |
| `RR-04`, `RR-05`, `RR-06`, `RR-08`, `RR-10`, `RR-11`, `RR-12`, `RR-18` | No matrix change | Concern the algorithm specification, the contract, the contracts document or the ERD | specification, contracts, ERD |
| (consequence) | Applied | Counts: 92 permission keys, 61 RBAC rows over 12 columns, 78 tables, 68 tenant-scoped, 14 catalogue checks, 53 vectors; `AZV-07` now names 68 tenant-scoped tables | [1](#1-purpose-scope-and-limits), [10.2](#102-vectors) |
