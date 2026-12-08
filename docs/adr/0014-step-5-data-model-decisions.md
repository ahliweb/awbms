# ADR-0014 — Step 5 data model: tenant-scoped principals, hybrid retention, fenced cross-tenant reads, minimal personal data

| Field | Value |
|---|---|
| Status | Accepted; group C mechanism superseded by [ADR-0015](0015-step-6-authorization-decisions.md) |
| Date | 2026-12-08 |
| Deciders | Repository owner. Recorded choices, 2026-12-08, in the orchestrator's standard decision dialog for issue `#104`: Group A *"A1 Principal per tenant (Disarankan)"*; Group B *"B1 Hibrida (Disarankan)"*; Group C *"C1 Kebijakan terbatas (Disarankan)"*; Group D *"D1 Minimal (Disarankan)"* |
| Supersedes | none |
| Superseded by | [ADR-0015](0015-step-6-authorization-decisions.md) for the group C host-resolution mechanism only |
| Related registers | `AS-05`, `OD-05` (closed by ADR-0008), `VG-09`; threat model `PRQ-14`, `PRQ-20`, `PRQ-21`, `PRQ-27`, `THR-044`, `OQ-01`; privacy `PPRQ-06`, `PPRQ-09`, `OQP-06`; PRD `REQ-001`, `REQ-063`, `PD-11` |

## Context

The [step 5 ERD and data dictionary](../data/AWBMS-ERD-DATA-DICTIONARY.md)
draft (v0.1.0, `#104`, PR #109) proposes 74 tables and leaves four groups of
choices to the owner (§10). This ADR records those choices. The full option
analysis against the eleven criteria is in the draft's §10 and is not repeated
here.

`[A]` The draft is a design input, not evidence. Several of its choices depend
on measurements that do not exist yet: purge cost, partition behaviour and
claim-loop scale are deferred to `VG-09`. It is also subject to revision after
the human review of the threat model and privacy analysis (`#63`).

## Decision

| Group | Decision |
|---|---|
| A — identity model | A principal belongs to **one tenant**. A person working in two tenants has two principals, and there is no global identity table. Identity data is split into `principals`, `principal_logins` and `profiles`. Database objects are owned by a separate `NOLOGIN` role `awbms_owner`, not by `awbms_migrator` (an addition to the minimum roles of Blueprint §12). Identifiers are time-ordered UUIDs, subject to `VG-09`. A minimal global operator table for attributable operator access (`PRQ-21`) is designed at step 6 |
| B — retention and audit store | **Hybrid retention:** a global retention-class registry, an indexed `purge_after` column on rows that expire, and a restrictive row-level policy on `DELETE` that enforces legal hold in the database. `audit_events` and `visit_events` are partitioned by month; a partition that holds rows under legal hold is kept until the hold is released. An erasure-ledger copy is kept outside the restorable database, so that erasures survive a restore. The audit hash chain and export (`PRQ-20`) are decided with the audit export design, not here |
| C — cross-tenant reads and global tables | Host resolution uses a second, column-limited `SELECT` policy on `tenant_domains`; workers claim work tenant by tenant; **no definer functions** (`PRQ-14`). `recipient_send_guard` stays in v1 as the only global table holding personal data, to cap confirmation mail per address across tenants (`PRQ-27`, `THR-044`) |
| D — personal data and scope | **Minimal personal data:** no consent address hash; analytics events use an allow-list with no visitor key; raw search query text is kept only for its retention class period; the provisional federation tables (`TBL-016`, `TBL-017`) are kept until `OQ-01` (is federated sign-in in v1?) is answered, and `recipient_send_guard` (`TBL-071`) is kept by group C while `PRQ-27` awaits review in `#63`; legacy families the draft lists as not modelled stay unmodelled until a later decision; the legacy-to-native identifier map lives in migration tooling and is destroyed after each wave |

The draft remains a draft document. This ADR fixes these four design
directions for steps 6 to 8. It does not approve every table or column.

## Alternatives considered

| Alternative | Why not chosen |
|---|---|
| A2 — global person with per-tenant accounts (AWCMS parity) | Needs a global identity table and the cross-tenant MFA exemption fix seen upstream; hard to narrow to A1 later |
| B2 — policy-only retention | Hold would be enforced only in the purge job, not the database; heavier purges on the two large stores |
| B3 — retention class column on every row | Highest storage and operational cost; duplicates the registry |
| C2 — global projection tables | Two more global tables that must stay in sync with their sources and need their own fence |
| C3 — definer functions | Moves the privilege boundary into code; contradicts `PRQ-14` unless each function is reviewed |
| D2 — keep legacy personal-data fields | Pseudonymous data persists: a consent address hash needs `OQP-06` answered by counsel, and a visitor session key conflicts with `PPRQ-09` and `REQ-063` |
| D3 — drop the provisional tables now | Smallest model, but likely rework once `OQ-01` is answered |

## Consequences

### Accepted costs

- Staff who work in several tenants enrol credentials and second factors once
  per tenant. Data migration maps one legacy person to several principals.
- The `purge_after` column must be recomputed when a retention period changes.
- The per-tenant claim loop is assumed adequate to about 100 tenants `[A]`. It
  must be revisited if sharding or dedicated deployments become the norm, which
  would reopen the shared-deployment answer recorded when `OD-05` was closed
  (ADR-0008).
- A fifth database role (`awbms_owner`) is added to the four minimum roles of
  Blueprint §12.

### Benefits

- No global identity data; tenant isolation (`REQ-001`, `AS-05`) holds by
  construction.
- Legal hold is enforced by the database, not by application code.
- No privilege-escalating functions to review.
- Least personal data stored (`PPRQ-06`, `PPRQ-09`, `REQ-063`).

### Follow-on work

- Step 6 (`#105`): the RBAC/ABAC/RLS matrix uses these tables and the operator
  table of group A.
- `VG-09`: measure purge cost, partition handling under hold, UUID ordering
  and the claim loop.
- The audit export design decides the `PRQ-20` hash chain.
- `OQ-01`, the review of `PRQ-27` and the counsel questions in `#63` may revise
  group D and the provisional tables.

## Verification

- The ERD document's status references this ADR, and its tables follow the
  four directions above.
- `[G]` Gate 9 review checks that the step 6 matrix and the step 8 contracts
  are consistent with this ADR.

## Revisit when

- `VG-09` shows that hybrid retention, partitioning or the claim loop misses
  the PRD capacity targets.
- A product need for one identity across tenants is recorded.
- Counsel's answers in `#63` require personal data the minimal model omits, or
  forbid data it keeps.
