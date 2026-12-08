# ADR-0016 — Step 7 algorithms: session broker, PostgreSQL abuse counters, three out-of-band paths, layered subject holds

| Field | Value |
|---|---|
| Status | Accepted |
| Date | 2026-12-08 |
| Deciders | Repository owner. Recorded choices, 2026-12-08, in the orchestrator's standard decision dialogs for issue `#106`: Group A *"A1 Broker (Disarankan)"*; Group B *"B1 PG + in-process (Disarankan)"*; Group C-1 *"C-1a Path per tenant + MAC (Disarankan)"*; Group C-2 *"C-2a awbms_importer (Disarankan)"*; Group C-3 *"C-3a Worker + tautan (Disarankan)"*; Group D *"D1 Guard berlapis (Disarankan)"*; findings `X-01`…`X-22` *"Satu PR penyelarasan (Disarankan)"* |
| Supersedes | none. Refines [ADR-0011](0011-rate-limit-failure-posture-per-endpoint-class.md) (counter storage, which ADR-0011 left open) without changing its class table; adds to the database roles of Blueprint §12 as [ADR-0014](0014-step-5-data-model-decisions.md) did |
| Superseded by | none |
| Related registers | `AD-23`; PRD `REQ-036`, `REQ-079`; threat model `PRQ-07`, `PRQ-09`, `THR-011`; privacy `PPRQ-16` |

## Context

The [step 7 algorithm specification](../specs/AWBMS-ALGORITHM-SPECIFICATION.md)
draft (v0.1.0, `#106`, PR #114) specifies `ALG-01`…`ALG-22`. It leaves to the
owner (§9):

- four groups of choices;
- proposed answers to the step 5 open questions `F-13`, `F-14` and `F-16`.

It also records 22 findings on other documents (§10). The full option analysis
is in the draft and is not repeated here.

`[A]` The PostgreSQL behaviour the algorithms rely on is untested and marked as
assumptions `SA-01`… in the draft: blocking `ON CONFLICT`, `SKIP LOCKED`,
`session_user` after `SET ROLE`, advisory locks and unlogged tables. These are
verified when code exists, under the gates named in the draft.

## Decision

| Group | Decision |
|---|---|
| A — session handoff (`ALG-08`) | **Broker.** The consumer's server holds the AWBMS session token; the browser holds only the consumer's own cookie. A new machine credential class `MC-B` lets the broker assert the end user's address, and it is bound to network ranges. `PRQ-09` (browser session in a cookie) is to be read, or revised at the next threat-model review, as applying to the consumer's cookie |
| B — abuse counters (`ALG-02`) | Counters for sensitive, webhook and authenticated-quota classes live in PostgreSQL: an unlogged global table `rate_counters`, the tenth table on the global allow-list. Public-read and telemetry classes use in-process token buckets. When counters fail, the authenticated-quota class fails open with a per-actor, per-process limit and a metric. The emergency allowance applies to sign-in and invitation accept only. The class table of ADR-0011 is unchanged |
| C-1 — provider callbacks (`F-13`, `ALG-20`) | Each tenant gets a stateless callback path segment protected by a MAC. The application verifies the MAC before it opens the tenant transaction, then verifies the provider's signature and timestamp. No new table and no third cross-tenant read path |
| C-2 — AWCMS data import (`F-14`, `ALG-22`) | A dedicated database role `awbms_importer`, the sixth role. It uses a per-wave individual login, has `INSERT` only on registered columns, works under the tenant fence and needs an operator grant of a new high-impact class `OA-09` with second-person approval. An import is refused once AWBMS owns writes for that capability (`REQ-079`) |
| C-3 — offboarding export (`F-16`, `ALG-21`) | The worker exports under the tenant fence, and tenant administrators receive a single-use link. Operators do not read content (`PPRQ-16`). The status policy of `awbms_app` is unchanged |
| D — subject holds (`ALG-15`) | **Layered guard:** every lifecycle path checks subject holds before deleting; expansion to `(table, row)` makes the database policy effective; a refresh job covers rows created later; a purge refuses a table whose expansion is stale |
| Findings `X-01`…`X-22` | Applied in one alignment change to the ERD and the authorization matrix. Changes to the PRD and the Master Blueprint are collected as revision proposals awaiting a separate owner decision |

## Alternatives considered

| Alternative | Why not chosen |
|---|---|
| A2 — AWBMS session cookie on the API host | Moves the CSRF and CORS surface into AWBMS (`THR-011`) |
| A3 — legacy-style handoff code | Needs a redirect endpoint and two more tables, for no security gain over A1 |
| B2 — PostgreSQL counters for every class | High database write load on public read and telemetry paths |
| B3 — in-process counters only | Valid only with a single replica; limits horizontal scale |
| C-1b / C-1c — global callback index, or tenant from a header | An extra global table, or a tenant chosen by spoofable input |
| C-2b / C-2c — operator action class, or migrator writes data | Widens operator rights to bulk writes, or mixes DDL with data outside the tenant fence |
| C-3b / C-3c — app reads while offboarding, or operator export | Loosens a status policy in the database, or gives operators content access |
| D2 / D3 — row holds only, or whole-table holds | Rows created later for the subject escape the hold, or retention stops for the whole tenant |

## Consequences

### Accepted costs

- New objects are added: the credential class `MC-B`, the role
  `awbms_importer` (six database roles in all), the global table
  `rate_counters` (ten global tables) and the operator class `OA-09`.
- Consumers must run the broker on their server side.
- Holds need a refresh job, and a purge can be refused until the expansion is
  current.

### Benefits

- No AWBMS session cookie in browsers, and no CSRF surface in AWBMS.
- Abuse counters are correct across replicas where `PRQ-07` requires it.
- Import, callbacks and offboarding are covered without definer functions and
  without operator content access.

### Follow-on work

- One alignment change applies `X-01`…`X-22`, plus the new objects above, to
  the ERD and the authorization matrix.
- Revision proposals for the PRD (`REQ-020`/`REQ-022` audit volume, `REQ-036`
  wording, a `content_author` requirement) and for Blueprint §12 (transaction
  split, roles) await the owner.
- Step 8 (`#107`): contracts for the broker credential, the callback path, the
  `429`/`503` envelope and the operator command line.

## Verification

- `[G]` The test obligations `ALG-nn.Vk` of the draft become step 8 contract
  tests and `VG-06`/`VG-07`/`VG-09`/`VG-12` evidence once code exists.
- The ERD and the matrix, once aligned, list `rate_counters`, `awbms_importer`
  and `OA-09`.

## Revisit when

- An assumption `SA-nn` fails when tested on PostgreSQL.
- A consumer cannot run a server-side broker.
- `VG-09` shows the PostgreSQL counters miss the latency budget of the
  sensitive classes.
