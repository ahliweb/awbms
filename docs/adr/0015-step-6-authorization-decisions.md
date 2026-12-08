# ADR-0015 — Step 6 authorization: tiered database enforcement, attributable operators, core SoD catalogue, templates plus custom roles

| Field | Value |
|---|---|
| Status | Accepted |
| Date | 2026-12-08 |
| Deciders | Repository owner. Recorded choices, 2026-12-08, in the orchestrator's standard decision dialogs for issue `#105`: Group A *"A1 Bertingkat (Disarankan)"*; Group B *"B1 Tabel grant + login PG (Disarankan)"*; Group C *"C1 Katalog inti (Disarankan)"*; Group D *"D1 Templat + kustom (Disarankan)"*; `content_author` template *"Pertahankan (Disarankan)"*; correction of ADR-0014 group C *"ADR baru koreksi mekanisme (Disarankan)"*; step 5 draft corrections *"Terapkan F-01…F-12, F-15 (Disarankan)"* |
| Supersedes | [ADR-0014](0014-step-5-data-model-decisions.md), **the mechanism of group C only** (host resolution through a second column-limited `SELECT` policy on `tenant_domains`). The direction of group C (no definer functions, per-tenant worker claims, `recipient_send_guard` kept) and groups A, B and D of ADR-0014 stay in force |
| Superseded by | none |
| Related registers | `VG-06`, `VG-07`, `VG-14`; PRD `PD-17`, `REQ-045`, `REQ-055`; threat model `PRQ-14`, `PRQ-19`, `PRQ-21`, `THR-022`, `THR-029`, `THR-063`; privacy `PPRQ-16` |

## Context

The [step 6 authorization matrix](../security/AWBMS-AUTHORIZATION-MATRIX.md)
draft (v0.1.0, `#105`, PR #111) proposes:

- the roles, the RBAC matrix, the ABAC attributes and the SoD catalogue;
- row-level security for every table of the
  [step 5 ERD draft](../data/AWBMS-ERD-DATA-DICTIONARY.md);
- four groups of owner choices (§14);
- sixteen points where the step 5 draft needs correction (§12, `F-01`…`F-16`).

The full option analysis is in the draft and is not repeated here.

`[F]` Two of those points contradict the mechanism that ADR-0014 recorded for
host resolution. The orchestrator checked them on 2026-12-08 against
PostgreSQL 18 (official `postgres:18` image, disposable container without
network, run through `ci-lokal`), using a synthetic `tenant_domains` table:

- With a `RESTRICTIVE` tenant fence declared `FOR ALL`, a host lookup made
  without tenant context returned **0 rows**, even with an additional permissive
  `SELECT` policy. Restrictive policies are combined with `AND`, so a second
  policy cannot widen the fence (`F-01`).
- Column privileges belong to the role, not to a policy. After the role was
  granted a non-lookup column for its own tenant's use, the lookup policy
  returned that column **for another tenant's row** (`F-02`).
- A policy whose subquery reads its own table failed with `infinite recursion
  detected in policy`. This confirms the draft's assumption that authorization
  inputs need tier-2 reads.

These are probe results on synthetic data, not a test of AWBMS code, which does
not exist yet.

## Decision

| Group | Decision |
|---|---|
| A — depth of database enforcement | **Tiered.** Every tenant-scoped table carries the tenant fence. On top of it, the database also enforces: permission-keyed policies on writes to sensitive tables (access control, credential issue and revoke, lifecycle, publication, audit read); status, ownership and classification predicates on content; tier-2 reads for authorization inputs and the legal-hold lookup. The visibility consequence is accepted: an actor can see that a hold or rule exists. A single `awbms_worker` role is used, with workloads separated by grants |
| B — operator access (`PRQ-21`) | One global table `operator_access_grants` (the global allow-list grows from eight to nine tables). Operator identity is an individual PostgreSQL login checked with `session_user`. High-impact actions need second-person approval. Platform-scope audit lives in a reserved platform tenant, which needs `tenants.kind` |
| C — separation of duties (`PD-17`) | The core catalogue `SOD-01`…`SOD-08` is seeded and cannot be changed per tenant. Second-person approval applies to grants of roles that carry a privileged key. A tenant with a single holder of an approving permission gets an onboarding task for a second approver. An operator MUST NOT approve on a tenant's behalf |
| D — roles and attributes | Six seeded templates, including `content_author`, plus custom roles composed under the grantor rule (`PRQ-19`). Attributes are limited to `AT-01`…`AT-14`, with no region or clearance attribute. A requirement supporting `content_author` is added when the PRD is next revised (no current `REQ-` evidences it; `REQ-055` names an editor) |
| Host resolution (replaces ADR-0014 group C mechanism) | On `tenant_domains` (`TBL-051`) the tenant fence is declared for `INSERT`, `UPDATE` and `DELETE` only. A permissive `SELECT` policy exposes verified host-to-tenant rows. Non-lookup columns move to a fenced child table, so the lookup grant reaches only lookup columns. Still no definer functions (`PRQ-14`) |
| Step 5 draft | Corrections `F-01`…`F-12` and `F-15` are applied to the ERD draft. `F-13`, `F-14` and `F-16` stay open questions for step 7 |

## Alternatives considered

| Alternative | Why not chosen |
|---|---|
| A2 — tenant fence only | Any application authorization bug becomes an in-tenant escalation with no database backstop |
| A3 — permission test on every command | Highest policy cost; impossible for tables the policies themselves read (recursion confirmed) |
| B2 — operator identity carried by a context setting | Arbitrary SQL under the same role can change the setting (the trust boundary recorded by spike #92) |
| B3 — no operator table | Approval and justification would exist only in the application |
| C2 — `PD-17` minimum only | Subject requests and legal holds would lack enforced separation |
| C3 — approval for every grant | High friction for tenants with one to three administrators |
| D2 / D3 — templates only, or custom roles only | No tenant adaptation in v1, or a high risk of misconfiguration |
| Keep ADR-0014's group C mechanism and note the flaw only in the draft | A binding ADR would keep a mechanism shown to deny the lookup or leak columns |

## Consequences

### Accepted costs

- More policies to review and test. The negative vectors `AZV-01`…`AZV-44` and
  the catalogue checks `CK-01`…`CK-12` become step 8 and `VG-06` work.
- Per-person PostgreSQL logins for operators must be provisioned and expired.
- `tenant_domains` is split into lookup and child tables.

### Benefits

- A defect in application authorization is bounded by the database on
  sensitive writes.
- Operator access is attributable by a credential that a session cannot forge.
- Host resolution works before tenant context exists, without exposing
  non-lookup columns of other tenants.

### Follow-on work

- The ERD draft moves to v0.2.0 with the corrections above (`#104`).
- Step 7 (`#106`): algorithms for the authorization pipeline, step-up,
  approvals and the open questions `F-13`, `F-14`, `F-16`.
- Step 8 (`#107`): the vectors become contract and test obligations.
- The next PRD revision adds a requirement for `content_author`.

## Verification

- `[F]` The PostgreSQL 18 probe is described above. It can be re-run from the
  SQL in this ADR's PR description.
- `[G]` `VG-06` (tenant isolation evidence) and `VG-07` (authorization
  chokepoint) are discharged by the negative vectors once code exists.

## Revisit when

- `VG-09` shows the tiered policies or the tier-2 reads miss the PRD latency
  targets.
- Operator login provisioning proves unworkable for the operating team.
- Counsel's answers in `#63` change the legal-hold or subject-request duties.
