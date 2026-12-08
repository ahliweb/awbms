# AWBMS Revision Proposals — PRD, Master Blueprint, validation and threat model (2026-12-08)

| Field | Value |
|---|---|
| Document version | v0.1.0 |
| Date | 2026-12-08 |
| Status | **PROPOSED — awaits an owner decision.** Nothing in this document is accepted, and no document it names has been edited. Each proposal below becomes effective only when the owner decides it through the orchestrator's standard decision dialog (AGENTS.md, item 15) and the target document is revised with its own version and changeset |
| Tracker | [#106](https://github.com/ahliweb/awbms/issues/106) |
| Origin | The alignment change that applied the findings `X-01`…`X-22` of [§10 of the step 7 algorithm specification](../specs/AWBMS-ALGORITHM-SPECIFICATION.md#10-findings-on-other-documents) to the ERD ([v0.3.0](../data/AWBMS-ERD-DATA-DICTIONARY.md)) and the authorization matrix ([v0.2.0](../security/AWBMS-AUTHORIZATION-MATRIX.md)). [ADR-0016](../adr/0016-step-7-algorithm-decisions.md) records that changes to the PRD and the Master Blueprint are "collected as revision proposals awaiting a separate owner decision"; the proposals for the validation document and the threat model are collected here for the same reason |
| Decides | **Nothing.** The PRD ([accepted by ADR-0009](../adr/0009-accept-stage-2-prd-owner-decisions-pd-01-22.md)), the [Master Blueprint](../architecture/AWBMS-MASTER-BLUEPRINT.md), the [architecture validation](../architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md) and the [threat model](../security/AWBMS-THREAT-MODEL.md) are unchanged |

## Contents

1. [How to read this document](#1-how-to-read-this-document)
2. [Summary](#2-summary)
3. [PRD proposals](#3-prd-proposals)
4. [Master Blueprint proposals](#4-master-blueprint-proposals)
5. [Architecture validation proposals](#5-architecture-validation-proposals)
6. [Threat model proposals](#6-threat-model-proposals)
7. [Not proposed here](#7-not-proposed-here)

## 1. How to read this document

Each proposal `RVP-nn` names the target document and row, quotes the **current text** exactly as it stands at `main` `05f087b`, gives the **proposed text**, the **reason** (the finding or ADR it comes from) and the **impact** (what else would have to change). Quoted text is copied; where a quotation is cut, the cut is marked with an ellipsis. Claim labels are those of [validation §0.2](../architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md#02-claim-labels): everything here is `[R]`, a proposal, except where it cites a decision `[D]`.

An identifier written `RVP-` belongs to this document only. It is deliberately different from the `RP-` row-security patterns of the authorization matrix.

## 2. Summary

| RVP | Target | Row | Source | Kind |
|---|---|---|---|---|
| `RVP-01` | PRD | `REQ-020` | `X-04` | Clarify scope |
| `RVP-02` | PRD | `REQ-022` | `X-04` | Clarify scope |
| `RVP-03` | PRD | `REQ-014` acceptance scenario | `X-09` | Clarify wording |
| `RVP-04` | PRD | `REQ-036` | `X-15` | Reword |
| `RVP-05` | PRD | new `REQ-086` (`content_author`) | [ADR-0015](../adr/0015-step-6-authorization-decisions.md) group D | New requirement |
| `RVP-06` | Master Blueprint | §12 Tenant request flow | `X-01` | Reword |
| `RVP-07` | Master Blueprint | §12 Roles | `X-21`, [ADR-0014](../adr/0014-step-5-data-model-decisions.md) group A, [ADR-0016](../adr/0016-step-7-algorithm-decisions.md) group C-2 | Add roles |
| `RVP-08` | Master Blueprint | §13 Machine credentials | `X-08`, ADR-0016 group A | Add a class |
| `RVP-09` | Architecture validation | §11.3 | `X-01` | Reword |
| `RVP-10` | Architecture validation | §15 | `X-14` | Clarify ordering |
| `RVP-11` | Threat model | `PRQ-09` | `X-22`, ADR-0016 group A | Reword |
| `RVP-12` | Threat model | `PRQ-13` | `X-10` | Reword, owner choice |
| `RVP-13` | Threat model | `TB-03` | `X-21` | Update a count |

Reading order for the owner: `RVP-05` and `RVP-12` need a choice of substance (a priority, and a stored column or not); the others restate what the accepted ADRs and the aligned ERD and matrix already say.

## 3. PRD proposals

The PRD requirement tables have the columns `ID | Requirement | P | CAP | Pri | Measure | Derived from`.

### `RVP-01` — `REQ-020`, audit volume (`X-04`)

**Target.** [PRD §5](../product/AWBMS-PRD.md#5-requirements), `REQ-020`.

**Current text.**

> The system SHALL record, in the same atomic outcome as the change, an audit record naming actor, tenant, operation, target, outcome and correlation identifier for every security-relevant or privileged operation.

**Proposed text.**

> The system SHALL record, in the same atomic outcome as the change, an audit record naming actor, tenant, operation, target, outcome and correlation identifier for every security-relevant or privileged operation that changes state or identifies an actor. Authentication failures that identify no actor are counted under `REQ-022` and are not recorded one by one.

**Reason.** [`X-04`](../specs/AWBMS-ALGORITHM-SPECIFICATION.md#10-findings-on-other-documents) and [`ALG-05`](../specs/AWBMS-ALGORITHM-SPECIFICATION.md#alg-05-atomic-audit-and-outbox-write): taken literally, "every security-relevant operation" turns a sign-in or unknown-token flood into an audit flood. The capacity assumption of the ERD retention class `RC-04` is up to 5,000,000 audit rows per tenant per year at S1 ([PRD §8](../product/AWBMS-PRD.md#8-capacity-assumptions)); one row per failed attempt would let an anonymous caller fill the audit store.

**Impact.** `MET-06` (audit completeness, target 100 %) counts privileged operations and is unaffected. The ERD and the matrix already apply the behaviour ([ERD §3.4](../data/AWBMS-ERD-DATA-DICTIONARY.md#34-audit-is-append-only)). The acceptance scenario of `REQ-020` is unchanged.

### `RVP-02` — `REQ-022`, authorisation denials (`X-04`)

**Target.** PRD `REQ-022`.

**Current text.**

> The system SHALL audit every authorisation denial, including attempted cross-tenant access, without recording secrets.

**Proposed text.**

> The system SHALL audit every authorisation denial of an identified actor or of a tenant-bound credential, including attempted cross-tenant access, without recording secrets. A failed sign-in and a request that presents an unknown or malformed token SHALL be counted and alerted; the system SHALL write an audit record for an account lock and unlock, a successful sign-in, a sign-out, the result of a step-up, and every credential and role change.

**Reason.** `X-04`, `ALG-05`; same capacity argument as `RVP-01`.

**Impact.** The acceptance scenario ("`ani` of `acme` requests a `beta` resource, when denied, then one denial record exists with actor, target tenant and no token") is unchanged. A new scenario is proposed: *Given* 10,000 failed sign-ins with unknown tokens in one minute, *then* the failure counter and the limiter metrics reflect them and the audit store grows only by the account locks that result. `MET-01` and `MET-05` (denial telemetry) are unaffected. Privacy `PPRQ-11` is unaffected.

### `RVP-03` — `REQ-014`, tenant mismatch (`X-09`)

**Target.** PRD `REQ-014`, the acceptance scenario.

**Current text.**

> **Given** a credential bound to `acme`, **when** a request asserts tenant `beta`, **then** a denial with no content is returned and the mismatch is audited; **when** it asserts `acme`, **then** it proceeds.

**Proposed text.**

> **Given** a credential bound to `acme`, **when** a request asserts tenant `beta`, **then** a denial with no content is returned and one denial is audited under the asserted tenant `beta`, without naming the credential's own tenant; **when** it asserts `acme`, **then** it proceeds.

**Reason.** `X-09` and [`ALG-09`](../specs/AWBMS-ALGORITHM-SPECIFICATION.md#alg-09-machine-credentials): a lookup across tenants is forbidden, so the system cannot read the credential's own tenant to name it in the audit row. The requirement text of `REQ-014` is unchanged.

**Impact.** Test design only (`AZV-28`). No table changes.

### `RVP-04` — `REQ-036`, "once in effect" (`X-15`)

**Target.** PRD `REQ-036`.

**Current text.**

> The system SHALL ensure that each job is processed by exactly one worker at a time and is not processed twice after a worker failure.

**Proposed text.**

> The system SHALL ensure that each job is processed by exactly one worker at a time and takes effect once: a job interrupted by a worker failure is retried, its database effects are applied once, and an effect on an external system carries the job identifier as a provider-side idempotency token.

**Reason.** `X-15` and [`ALG-14`](../specs/AWBMS-ALGORITHM-SPECIFICATION.md#alg-14-job-execution-lease-and-queue-ownership): an external effect cannot be exactly-once. A worker that dies after a provider call and before completion causes a second attempt; the guarantee that holds is once in effect.

**Impact.** The acceptance scenario of `REQ-036` already says "every job completes exactly once in effect" and needs no change. `MET-11` (double-claim count, target 0) is unaffected. [`REQ-037`](../product/AWBMS-PRD.md#5-requirements) (no provider call inside a business transaction) is unaffected.

### `RVP-05` — new requirement for the `content_author` role (ADR-0015 group D)

**Target.** PRD [§5.8 Media and blog content](../product/AWBMS-PRD.md#58-media-and-blog-content), after `REQ-057`; and the traceability of PRD §12.

**Current text.** There is none. [`REQ-055`](../product/AWBMS-PRD.md#5-requirements) names one editor role:

> The system SHALL let an editor create, edit, publish and unpublish blog posts of their own tenant, and SHALL record each change in the audit log.

ADR-0015 group D keeps the seeded template `content_author` (matrix `TR-03`) and states: "A requirement supporting `content_author` is added when the PRD is next revised (no current `REQ-` evidences it; `REQ-055` names an editor)."

**Proposed text.** A new requirement with the next free identifier, `REQ-086` (provisional until the owner revises the PRD; the highest identifier today is `REQ-085`):

| ID | Requirement | P | CAP | Pri | Measure | Derived from |
|---|---|---|---|---|---|---|
| `REQ-086` | The system SHALL provide a content-author role that lets a principal create and edit their own draft posts and register and edit their own media in their own tenant, and SHALL NOT let that role publish, unpublish, delete or change content that another principal created. | P-03 | CAP-11 | Should | MET-27, MET-06 | `AD-10`, `REQ-055` |

and an acceptance scenario:

> **Given** author `bo` with the content-author role, **when** `bo` creates draft `p2` and edits it, **then** both succeed and are audited; **when** `bo` publishes `p2` or edits `p1` created by `ani`, **then** each is denied and audited; the authorization matrix shows the author's reads limited to own rows.

**Reason.** ADR-0015 group D (kept by the owner on 2026-12-08, "Pertahankan"), matrix [`TR-03`](../security/AWBMS-AUTHORIZATION-MATRIX.md#32-tenant-roles-seeded-templates) and assumption 13. The matrix cells `RB-43`…`RB-46` for the `AU` column already describe the behaviour.

**Impact.** The priority `Should` is a proposal: the PRD names one editor persona and no requirement evidences a split, so `Must` would overstate the evidence; the owner chooses. `MET-27` and `MET-06` are reused, not extended. [User research](AWBMS-USER-RESEARCH.md) `P-03` is "partially evidenced" and has no role data (an assumption `UA-` may be added). The PRD traceability table of §12 gains one row.

## 4. Master Blueprint proposals

### `RVP-06` — §12 Tenant request flow, two transactions (`X-01`)

**Target.** [Master Blueprint §12](../architecture/AWBMS-MASTER-BLUEPRINT.md#12-database-and-tenant-architecture), "Tenant request flow".

**Current text.**

```text
BEGIN
  ↓
set transaction-local tenant context
  ↓
authenticate/resolve principal
  ↓
authorize
  ↓
execute owned-domain SQL with explicit tenant predicate
  ↓
write audit
  ↓
write outbox when applicable
  ↓
COMMIT
```

**Proposed text.**

```text
identify (short transaction, tenant-bound, authenticating mode)
  resolve tenant, authenticate the principal or credential
  at most one throttled last_seen_at write
COMMIT
  ↓
post-authentication admission (limiter counters, outside any business transaction)
  ↓
BEGIN   (business transaction)
  set transaction-local tenant context
  re-check the actor (session still unrevoked, credential still valid)
  authorize
  execute owned-domain SQL with explicit tenant predicate
  write audit
  write outbox when applicable
COMMIT
```

and one sentence after the diagram: "For an authenticated request the identify step is a separate short transaction; an anonymous request has no identify transaction. The business transaction is the single atomic unit for mutation, audit and outbox."

**Reason.** `X-01` and [`ALG-01`](../specs/AWBMS-ALGORITHM-SPECIFICATION.md#alg-01-request-pipeline): a post-authentication counter write inside the business transaction would roll back with it, so a refused or failed request would not count, and it would hold a hot counter row until commit. The specification offers two readings: reword the Blueprint, or accept two transactions for authenticated requests. This proposal takes the second and keeps the first as the alternative.

**Impact.** Validation §11.3 (`RVP-09`). ERD §3.10 already carries a note (v0.3.0). `REQ-020` and `REQ-033` (atomicity of change, audit and outbox) are unaffected because they concern the business transaction. Cost: one extra short transaction on authenticated requests (a `VG-09` measurement).

### `RVP-07` — §12 Roles (`X-21`, ADR-0014 group A, ADR-0016 group C-2)

**Target.** Master Blueprint §12, "Roles".

**Current text.**

> Minimum native roles:
>
> - `awbms_migrator`
> - `awbms_app`
> - `awbms_worker`
> - `awbms_operator`
>
> Application/worker roles SHALL be:
>
> - non-superuser;
> - `NOBYPASSRLS`;
> - not schema/table owner;
> - no ordinary DDL;
> - minimum DML only.

**Proposed text.** The list gains two roles and the second list covers them:

> Native roles:
>
> - `awbms_owner` (`NOLOGIN`; owns every table, function and policy; [ADR-0014](../adr/0014-step-5-data-model-decisions.md) group A)
> - `awbms_migrator`
> - `awbms_app`
> - `awbms_worker`
> - `awbms_operator`
> - `awbms_importer` (`NOLOGIN` group role; one individual login per migration wave; `INSERT` only; [ADR-0016](../adr/0016-step-7-algorithm-decisions.md) group C-2)
>
> Application, worker and importer roles SHALL be: non-superuser; `NOBYPASSRLS`; not schema/table owner; no ordinary DDL; minimum DML only (the importer: `INSERT` only, no read of any secret column).

**Reason.** `X-21`: the Blueprint lists four roles; ADR-0014 added the fifth and ADR-0016 adds the sixth. The word "Minimum" in "Minimum native roles" is kept in the proposal if the owner prefers; the list is what matters.

**Impact.** Threat model `TB-03` (`RVP-13`). ERD §3.2 and matrix §3.6 already list six roles. `CK-01` already checks six.

### `RVP-08` — §13 Machine credentials, the broker class (`X-08`, ADR-0016 group A)

**Target.** Master Blueprint [§13 Authentication and Authorization](../architecture/AWBMS-MASTER-BLUEPRINT.md#13-authentication-and-authorization), "Machine credentials".

**Current text.**

> - tenant-bound;
> - scope-limited;
> - purpose-specific;
> - revocable;
> - expiry bounded;
> - optional network restrictions for high-risk writes;
> - raw secret shown once.

**Proposed text.** Add one bullet and one sentence:

> - network restrictions required for the session-broker class and optional for high-risk writes;
>
> "A session-broker credential (class `MC-B`, the single scope `session.broker`) lets a consumer's server hold the end user's AWBMS session and assert the end user's address from inside its network range; AWBMS sets no browser cookie."

**Reason.** [ADR-0016](../adr/0016-step-7-algorithm-decisions.md) group A (broker), `X-08`, [`ALG-08`](../specs/AWBMS-ALGORITHM-SPECIFICATION.md#alg-08-consumer-session-handoff).

**Impact.** Matrix `MC-B`, `RB-59` and `AZV-47` already exist (v0.2.0). `PRQ-09` (`RVP-11`) changes with it.

## 5. Architecture validation proposals

### `RVP-09` — §11.3 Tenant transaction wrapper (`X-01`)

**Target.** [Architecture validation §11.3](../architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md#113-tenant-transaction-wrapper).

**Current text.**

> The expected transactional order is:
>
> ```text
> BEGIN
>   ↓
> set tenant context
>   ↓
> authorization
>   ↓
> domain mutation/query
>   ↓
> audit
>   ↓
> outbox
>   ↓
> COMMIT
> ```

**Proposed text.** Reword to "context, authenticate, authorise, mutate, audit, outbox, commit **within** the business transaction" and precede it with: "For an authenticated request, identification is a separate short transaction before this one; the order below is the business transaction." The diagram of `RVP-06` may be reused.

**Reason.** `X-01`. **Impact.** `RVP-06`; no gate changes (`VG-06` tests the fence, not the number of transactions).

### `RVP-10` — §15 Transactional events, ordering (`X-14`)

**Target.** [Architecture validation §15](../architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md#15-transactional-events), "Required properties", and §16 as the consumer of the same rule.

**Current text.**

> - deterministic ordering key where ordering matters;

**Proposed text.**

> - an aggregate key on each event, so that order **within an aggregate** is the insertion order under the aggregate's row lock; job **execution** is unordered, and a consumer that needs order compares the aggregate version carried in the payload and ignores a stale event;

**Reason.** `X-14` and [`ALG-13`](../specs/AWBMS-ALGORITHM-SPECIFICATION.md#alg-13-outbox-dispatch-and-consumer-deduplication): `jobs` has no execution-order support, and per-aggregate head-of-line blocking behind a dead letter is avoided on purpose. The alternative is a job ordering key, a schema change.

**Impact.** ERD `TBL-032` (v0.3.0) states the rule. If a consumer is later found to need strict order, a job ordering key is added by a new decision.

## 6. Threat model proposals

### `RVP-11` — `PRQ-09`, who holds the browser session (`X-22`)

**Target.** [Threat model](../security/AWBMS-THREAT-MODEL.md), `PRQ-09`.

**Current text.**

> The system SHALL issue a new session token at authentication and at every privilege change, deliver a browser session only in a cookie that script cannot read and other sites cannot send, and reject a state-changing request that lacks a cross-site request proof.

**Proposed text.**

> The system SHALL issue a new session token at authentication and at every privilege change, and SHALL return it only once, to the party that holds the browser session. Where that party is the consumer's server (the broker of [ADR-0016](../adr/0016-step-7-algorithm-decisions.md) group A), AWBMS sets no browser cookie and the consumer SHALL keep the token server-side, set its own cookie so that script cannot read it and other sites cannot send it, and reject a state-changing request that lacks a cross-site request proof; where AWBMS itself holds the browser session, the original obligation applies to AWBMS.

**Reason.** `X-22` and ADR-0016 group A: "`PRQ-09` (browser session in a cookie) is to be read, or revised at the next threat-model review, as applying to the consumer's cookie." The current wording assumes that AWBMS holds the browser session.

**Impact.** `THR-011` (session theft or cross-site request) keeps its mitigation, now an obligation on the consumer, to be made normative in the step 8 contract ([ADR-0013](../adr/0013-pd-03-v1-slices-are-contract-only.md) group B). Matrix `RB-59`, `MC-B` and `AZV-47`.

### `RVP-12` — `PRQ-13`, use from a new network (`X-10`)

**Target.** Threat model `PRQ-13`.

**Current text.**

> The system SHALL give machine credentials a recognisable prefix with a checksum for secret scanning, record the last use of each credential, and alert on use from a new network or at an abnormal rate.

**Proposed text, option 1 (recommended, metrics only).**

> The system SHALL give machine credentials a recognisable prefix with a checksum for secret scanning, record the last use of each credential, and alert at an abnormal request rate. Use from a network range outside the credential's `allowed_cidrs` SHALL be refused where that restriction is set.

**Proposed text, option 2 (a bounded stored set).** Keep the current wording and add a bounded column to `machine_credentials` that holds the set of networks seen (for example the last _n_ distinct ranges), classified and retained under `RC-15`.

**Reason.** `X-10`, open item `SO-12` of the specification: alerting on a new network needs stored sources, and the ERD keeps no network address (`TBL-004` and `TBL-011` state that none is stored). Option 1 costs the alert; option 2 stores personal data of low sensitivity and needs a privacy decision.

**Impact.** This is a choice of substance for the owner, and the alignment change did **not** apply `X-10` to the ERD (it notes the open item at `TBL-012`). Option 2 would add a column to `TBL-012`, a privacy-analysis row and an update of `PDI-` and `RC-15`.

### `RVP-13` — `TB-03`, role count (`X-21`)

**Target.** Threat model, trust boundary `TB-03`.

**Current text.**

> Four roles; `NOBYPASSRLS`, non-owner, minimum DML for `awbms_app` and `awbms_worker` (Blueprint section 12)

**Proposed text.**

> Six roles; `NOBYPASSRLS`, non-owner, minimum DML for `awbms_app`, `awbms_worker` and `awbms_importer` (`INSERT` only), with `awbms_owner` as the only owner role and `awbms_operator` limited by individual, time-boxed grants (Blueprint section 12, [ADR-0014](../adr/0014-step-5-data-model-decisions.md), [ADR-0016](../adr/0016-step-7-algorithm-decisions.md))

**Reason.** `X-21`; the boundary lists four roles while ADR-0014 and ADR-0016 give six. **Impact.** The `THR-` identifiers attached to `TB-03` are unchanged.

## 7. Not proposed here

- **ADR-0011 and `EC-A`.** [`X-02`](../specs/AWBMS-ALGORITHM-SPECIFICATION.md#10-findings-on-other-documents) asks for an amendment of ADR-0011 for the authenticated class `EC-A`. [ADR-0016](../adr/0016-step-7-algorithm-decisions.md) group B already records the decision ("the authenticated-quota class fails open with a per-actor, per-process limit"; "the class table of ADR-0011 is unchanged") and states that it refines ADR-0011. An ADR is not edited, so no proposal is made.
- **Privacy analysis.** The retention schedule row "Abuse-control counters" already says "No longer than the limiter window", which `RC-29` of the ERD follows; `OQP-13` stays open.
- **Gates, registers and the Stage 1 documents.** No gate or register row changes.
- **PRD traceability.** The `TBL-` column of [PRD §12](../product/AWBMS-PRD.md#12-traceability) is to be filled from [ERD §7](../data/AWBMS-ERD-DATA-DICTIONARY.md#7-traceability) when the PRD is next revised; the ERD has 77 tables.
