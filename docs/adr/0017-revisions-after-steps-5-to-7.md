# ADR-0017 — Revise the PRD, Master Blueprint and architecture validation after steps 5 to 7

| Field | Value |
|---|---|
| Status | Accepted |
| Date | 2026-12-08 |
| Deciders | Repository owner. Recorded choices, 2026-12-08, in the orchestrator's standard decision dialog on the [revision proposals](../product/AWBMS-REVISION-PROPOSALS-2026-12-08.md): `RVP-01`…`RVP-04` *"Terima semua (Disarankan)"*; `RVP-05` *"Should (Disarankan)"*; `RVP-06`…`RVP-13` *"Blueprint+validasi kini, TM via #63 (Disarankan)"*; `RVP-12` *"Opsi 1: metrik saja (Disarankan)"* |
| Supersedes | none. The PRD rows `REQ-014`, `REQ-020`, `REQ-022` and `REQ-036` accepted in [ADR-0009](0009-accept-stage-2-prd-owner-decisions-pd-01-22.md) are revised in place, and each revised row cites this ADR, as [ADR-0010](0010-data-subject-request-deadlines-follow-uu-pdp.md) did for `PD-12` |
| Superseded by | none |
| Related registers | PRD `REQ-014`, `REQ-020`, `REQ-022`, `REQ-036`, new `REQ-086`; threat model `PRQ-09`, `PRQ-13`, `TB-03` |

## Context

Steps 5 to 7 produced drafts and three ADRs:

- [ADR-0014](0014-step-5-data-model-decisions.md);
- [ADR-0015](0015-step-6-authorization-decisions.md);
- [ADR-0016](0016-step-7-algorithm-decisions.md).

They also found places where the accepted PRD, the Master Blueprint, the
architecture validation and the draft threat model disagree with those
decisions (`X-01`…`X-22` of the
[algorithm specification](../specs/AWBMS-ALGORITHM-SPECIFICATION.md)). The
alignment change (PR #116) collected the edits to those documents as
`RVP-01`…`RVP-13`, with current and proposed text.

Two proposals were choices of substance:

- `RVP-05`: the priority of a requirement for the `content_author` role;
- `RVP-12`: whether to store networks seen per machine credential.

The others restate decisions already accepted.

The threat model is a draft under human review (`#63`). Editing it during that
review would give the reviewers a moving target.

## Decision

1. **PRD.** `RVP-01`…`RVP-04` are applied:
   - `REQ-020` and `REQ-022`: authentication failures that identify no actor
     are counted, not recorded one by one; every state change or identified
     actor is still audited;
   - `REQ-014`: a denial is audited under the asserted tenant;
   - `REQ-036`: "once in effect".

   `RVP-05` adds `REQ-086` for the content-author role with priority
   **Should**.
2. **Master Blueprint and architecture validation.** `RVP-06`…`RVP-10` are
   applied:
   - Blueprint §12: two transactions in the request flow, and six database
     roles (`awbms_owner`, `awbms_importer`);
   - Blueprint §13: the broker credential class `MC-B`;
   - validation §11.3 and §15.
3. **Threat model.** `RVP-11` (`PRQ-09`, broker instead of a browser cookie),
   `RVP-12` and `RVP-13` (`TB-03`, role count) are **not** applied now. They are
   added to the review package of `#63` and applied after that review.
4. **`RVP-12`, option 1:** machine-credential alerts use the request rate only.
   A credential with `allowed_cidrs` refuses use from outside those ranges. No
   set of seen networks is stored, so the ERD keeps storing no network address.

## Alternatives considered

| Alternative | Why not chosen |
|---|---|
| Keep `REQ-020`/`REQ-022` literal (audit every authentication failure) | A sign-in or unknown-token flood becomes an audit flood and threatens the audit capacity assumption of retention class `RC-04` |
| `REQ-086` as Must, or as Could | Must overstates the evidence (one editor persona, `P-03` partially evidenced); Could would let the seeded template of ADR-0015 lapse |
| Edit the threat model now | Reviewers in `#63` would review a changing draft |
| `RVP-12` option 2 (store a bounded set of networks) | Adds personal data and a privacy decision for a detection that `allowed_cidrs` and rate alerts largely cover |
| Defer every revision | The accepted documents would keep contradicting accepted ADRs |

## Consequences

### Accepted costs

- Anonymous authentication failures are visible as counts, not as individual
  audit rows.
- Credentials without `allowed_cidrs` get no new-network alert.
- The threat model stays out of step with ADR-0016 until `#63` is reviewed.

### Benefits

- The PRD, Blueprint and validation agree with ADR-0014 to ADR-0016 before the
  step 8 contracts are written against them.

### Follow-on work

- Apply the edits of points 1 and 2 (this ADR's change).
- Add `RVP-11`…`RVP-13` to the `#63` review package.
- Step 8 (`#107`) writes contracts against the revised PRD.

## Verification

- The PRD rows `REQ-014`, `REQ-020`, `REQ-022`, `REQ-036` and the new row
  `REQ-086` cite this ADR.
- Blueprint §12 lists six roles.
- `scripts/check-docs.sh` passes.

## Revisit when

- Audit counts prove insufficient for an investigation that needed individual
  failed-authentication records.
- Leaked machine credentials are used from new networks without detection.
- The `#63` review changes `PRQ-09`, `PRQ-13` or `TB-03` differently from
  `RVP-11`…`RVP-13`.
