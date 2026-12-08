# ADR-0013 — PD-03: v1 slices are contract-only, with no AWBMS-owned screen

| Field | Value |
|---|---|
| Status | Accepted |
| Date | 2026-12-08 |
| Deciders | Repository owner. Recorded choices, 2026-12-08, in the orchestrator's standard decision dialog for issue `#101`: Group A *"A1 Contract-only (Disarankan)"*; Group B *"B1 Contract-only + kewajiban (Disarankan)"*; Group C *"C1 CLI + admin yang ada (Disarankan)"*; Group D *"D1 Tetap contract-only (Disarankan)"* |
| Supersedes | none. [ADR-0009](0009-accept-stage-2-prd-owner-decisions-pd-01-22.md) deferred `PD-03` to step 4 ("Decided per slice at step 4; contract-only until then"); this ADR takes that deferred decision |
| Superseded by | none |
| Related registers | PRD `PD-03`, `CAP-01`…`CAP-16`, `REQ-083`; threat model `THR-011`; `OD-03` (closed by ADR-0008; its compatibility boundary is not extended here) |

## Context

`[D]` [ADR-0004](0004-adopt-product-development-flow-v2.md) places UX/UI at
step 4 and leaves to each slice the question of whether it has a screen of its
own. [ADR-0009](0009-accept-stage-2-prd-owner-decisions-pd-01-22.md) accepted
`PD-03` as "decided per slice at step 4".

The
[step 4 consumer interface validation](../product/AWBMS-STEP-4-CONSUMER-INTERFACE-VALIDATION.md)
draft (v0.1.0, `#101`):

- proposes a `PD-03` value for each of the 16 v1 slices;
- identifies their real consumers;
- groups the slices into three decision groups plus one cross-cutting rule
  (§6).

`[C]` The frozen AWCMS corpus (`v10.1.0`, [ADR-0012](0012-keep-vg-01-pin-and-refresh-to-release-tag-before-vg-05.md))
records an existing AWCMS admin page for every slice. The AWCMS-Astro consumer
calls 13 consumption paths and 2 commitment paths.

Not known:

- whether the maintainers of the AWCMS admin surface will commit to calling
  AWBMS, or from which wave;
- how a browser session crosses between the consumer and AWBMS;
- the shape of the operator command line (`REQ-083`, Should);
- whether admin paths should be added to the compatibility boundary set when
  `OD-03` was closed ([ADR-0008](0008-close-od-03-05-06-resolve-assumptions-sign-off-stage-1.md)), which would need a new decision.

No validation with a real consumer has been performed (scenarios `SC-1`…`SC-6`
are *not performed*).

## Decision

For AWBMS v1, `PD-03` is decided as follows. No slice gets an AWBMS-owned
screen.

| Group | Slices | Decision |
|---|---|---|
| A — content and site | `CAP-09`…`CAP-16` | **Contract-only.** Staff screens stay in the existing AWCMS admin surface; public pages are rendered by AWCMS-Astro |
| B — identity, profile, audit, privacy | `CAP-02`, `CAP-03`, `CAP-05`, `CAP-07` | **Contract-only, with obligations on the consumer.** The security and privacy needs in the step 4 document §4 are written into the step 8 contract as obligations the consuming screens MUST honour (examples: once-only secret display, step-up, neutral responses, request deadlines) |
| C — operator plane | `CAP-01`, `CAP-04`, `CAP-06`, `CAP-08` | **No screen.** Operators use a command line (`REQ-083`) plus the existing AWCMS admin pages where they exist |
| D — fallback rule | all | If a consumer declines, cannot be reached or cannot commit to a wave (`SC-6`), the slice **stays contract-only and does not pass step 4**; gate 9 for that slice remains a human decision |

Step 4 for a slice is complete only when its validation scenarios in the step 4
document have been performed with the real consumer and recorded with
evidence. This ADR does not discharge that.

## Alternatives considered

| Alternative | Why not chosen |
|---|---|
| A2 — AWBMS-owned editor and settings screens | Adds a frontend, its accessibility and security work, and a second authoring UI during coexistence, with no evidence that one is needed |
| A3 / leave `PD-03` open | Would hold back the step 4 conclusion, and through it gate 9, without adding information |
| B2 — AWBMS-owned sign-in, step-up and subject-request screens | Adds an authenticated frontend, session and CSRF surface (`THR-011`) and a second identity UI during coexistence |
| B3 — AWBMS-owned screen for `CAP-07` only | Splits the group on unvalidated reasoning about the subject-request persona |
| C2 — AWBMS operator console | A new frontend for a small, technical audience the research says is served by tooling |
| C3 — raise `REQ-083` to Must first | Fixes the requirement before the operators' preference is known; can still be done later by a PRD change |
| D2 — convert to `screen needed` on consumer refusal | Moves frontend cost into AWBMS by default; a later ADR can still make this choice for a specific slice |
| D3 — contract mock as sole consumer | Step 4 would then validate nothing with a person; `#101` explicitly rejects this |

## Consequences

### Accepted costs

- Group B carries the highest risk. Security-critical rendering depends on
  screens AWBMS does not control, so contract obligations and consumer
  evidence (`SC-4`, `SC-6`) replace direct control.
- Every slice depends on a recorded consumer commitment. Under rule D a
  slice whose consumer does not commit cannot pass step 4, which may delay
  its wave.
- The operator command line is an unmet interface until `REQ-083` is
  specified at step 8.

### Benefits

- AWBMS stays headless. There is no frontend attack, accessibility or
  operations surface, and no second admin UI during coexistence.
- The gate 9 blocking defect "a screen with no data source in the contract"
  cannot arise from an AWBMS-owned screen.

### Follow-on work

- Step 8 contracts encode the Group B obligations as normative consumer
  requirements, and specify the `REQ-083` command line.
- The validation scenarios `SC-1`…`SC-6` are performed with the real
  consumers, recorded in `#101`. This is human activity, so the issue stays
  open until it is done.
- No `UI-` identifiers are allocated (PRD §12), since no slice has a screen.

## Verification

- `grep -n "PD-03" docs/product/AWBMS-PRD.md` shows the `PD-03` row pointing to
  this ADR, and the step 4 document status references it.
- `[G]` Gate 9 review for any slice checks that slice's recorded step 4
  validation evidence, or applies rule D.

## Revisit when

- A consumer declines or fails to commit for a slice, and the owner wants to
  reconsider rule D for that slice.
- Step 4 validation shows a consumer cannot honour a Group B obligation.
- A decision adds admin paths to the compatibility boundary that was set when
  `OD-03` was closed, or the operator team states a need the command line does
  not meet.
