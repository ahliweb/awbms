# ADR-0020 — Accept the step 5 to 8 artifacts as the specification inputs to gate 9

| Field | Value |
|---|---|
| Status | Accepted |
| Date | 2026-12-09 |
| Deciders | Repository owner. Recorded choice, 2026-12-09T19:51:15+07:00, in the orchestrator's standard decision dialog for issues `#104`, `#105`, `#106` and `#107`: *"Setujui keempatnya (Disarankan)"* ("Approve all four (recommended)"). The option stated that the approval is recorded in this ADR, that the four issues are closed, that the artifacts can still be revised by ADR after the review of `#63`, and that gate 9 remains a separate decision |
| Supersedes | none |
| Superseded by | none |
| Related registers | `AD-19`; `VG-05`, `VG-06`, `VG-07`, `VG-08`, `VG-09`, `VG-11`, `VG-14` |

## Context

`[F]` Lifecycle v2 ([ADR-0004](0004-adopt-product-development-flow-v2.md))
steps 5 to 8 each produced a draft on 2026-12-08, and every design direction
in them was decided by the owner and recorded:

| Step | Artifact (version accepted) | Directions | Tracker |
|---|---|---|---|
| 5 — ERD and data dictionary | [ERD and data dictionary](../data/AWBMS-ERD-DATA-DICTIONARY.md) v0.4.0 (77 tables) | [ADR-0014](0014-step-5-data-model-decisions.md), group C mechanism per [ADR-0015](0015-step-6-authorization-decisions.md) | `#104` |
| 6 — RBAC, ABAC and RLS | [Authorization matrix](../security/AWBMS-AUTHORIZATION-MATRIX.md) v0.2.1 | [ADR-0015](0015-step-6-authorization-decisions.md) | `#105` |
| 7 — Domain and verification algorithms | [Algorithm specification](../specs/AWBMS-ALGORITHM-SPECIFICATION.md) v0.2.0 (`ALG-01`…`ALG-22`) | [ADR-0016](0016-step-7-algorithm-decisions.md), [ADR-0017](0017-revisions-after-steps-5-to-7.md) | `#106` |
| 8 — Contracts and mock | [Step 8 contracts document](../specs/AWBMS-CONTRACTS-STEP-8.md) v0.1.2, `contracts/awbms/openapi/awbms-api.openapi.yaml` and `contracts/awbms/asyncapi/awbms-events.asyncapi.yaml` (both `0.1.0-draft`), and the example-replay mock fixture `contracts/awbms/mock/examples.json` | [ADR-0018](0018-step-8-contract-decisions.md), [ADR-0019](0019-prd-revisions-after-step-8.md) | `#107` |

`[F]` The documents agreed with each other at `main` `63c018a`: the
alignment changes `#116` and `#122` applied the cross-document findings
`X-01`…`X-22` and `F8-01`…`F8-14`, and `scripts/check-docs.sh` (including the
mock fixture sync check) passed there. Each artifact's status line said
"awaits owner approval".

What is **not** known or not done:

- `[O]` The human review of the threat model and the privacy analysis (`#63`,
  including the rate-limit parity matrix of `#72` and the revision proposals
  `RVP-11`…`RVP-13`) is outstanding. The four artifacts may change after it.
- `[O]` The consumer walk-throughs `SC-1`…`SC-5` of `#101` have not been
  held; they may change the contract inputs.
- `[O]` No cross-specification review (gate 9) has run. Approving a step
  artifact is not a finding that the specifications are consistent with each
  other or ready for implementation.

## Decision

The owner accepts the four artifacts above, at the versions stated, as the
outputs of lifecycle steps 5, 6, 7 and 8. Steps 5 to 8 are closed, and the
artifacts are the specification inputs to gate 9 (`#124`).

The acceptance is bounded:

1. It does **not** pass gate 9 and authorises no product code; `#11`–`#24`
   stay blocked until a gate 9 decision is recorded.
2. A later change to an accepted artifact is made by a new ADR, or by an
   alignment change that an ADR records, and a new document version; the
   artifact is not edited into a different decision silently. A change made
   after gate 9 passes sends the affected slice back through gate 9.
3. Findings of the `#63` review, of `SC-1`…`SC-5` and of the gate 9 review
   that require a change are handled under point 2.
4. Individual values that the artifacts mark open (`[O]`) or assumed (`[A]`)
   stay open or assumed; accepting the artifact does not decide them.

## Alternatives considered

| Alternative | Why not chosen |
|---|---|
| Decide after a gate 9 pre-check | Offered; the owner chose to accept now. The pre-check still runs under `#124` and can reopen an artifact through an ADR |
| Defer until the `#63` review ends | Offered; it would leave four issues open while adding no control, since a review finding changes an artifact by ADR either way |
| Accept only steps 5 to 7 and hold step 8 until the consumer walk-throughs | Not chosen; the walk-throughs check consumer screens against the contract, and their findings are handled by point 3 like any other |

## Consequences

### Accepted costs

- The artifacts are accepted before the human security and legal review
  ends, so a review finding may lead to a further ADR and new document
  versions.
- The status of each artifact now depends on this ADR; the documents' own
  "decides nothing" statements remain true, because the decisions are in the
  ADRs they cite.

### Benefits

- Gate 9 has a fixed, versioned set of inputs to check against.
- `#104`–`#107` can close, leaving the open work visible where it belongs:
  `#63`, `#101` and `#124`.

### Follow-on work

- Orchestrator: update the status lines of the four documents and the
  indexes, close `#104`–`#107` with a reference to this ADR.
- Gate 9 preparation under `#124`: traceability matrix (`#125`), test
  strategy (`#126`) and the security and privacy re-review (`#127`).

## Verification

- The status line of each of the four documents cites this ADR, and
  `docs/README.md` and `docs/adr/README.md` list it.
- `#104`, `#105`, `#106` and `#107` are closed with a comment that links this
  ADR.
- `scripts/check-docs.sh` passes.

## Revisit when

- The `#63` review, a consumer walk-through `SC-1`…`SC-5`, or the gate 9
  review finds that an accepted artifact is wrong; the affected artifact is
  then revised by a successor ADR.
- The `VG-01` baseline is refreshed to an AWCMS release tag
  ([ADR-0012](0012-keep-vg-01-pin-and-refresh-to-release-tag-before-vg-05.md),
  `#98`) and the refresh changes a consumed shape.
