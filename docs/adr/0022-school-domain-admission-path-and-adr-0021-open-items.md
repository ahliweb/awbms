# ADR-0022 — School-domain admission as a post-v1 candidate, and the open items of the ADR-0021 alignment

| Field | Value |
|---|---|
| Status | Accepted |
| Date | 2026-12-10 |
| Deciders | Repository owner. Recorded choices, 2026-12-10T04:39:50+07:00, in the orchestrator's standard decision dialog: `#136` admission path *"Kandidat, dibuka setelah Gate 9 (Disarankan)"*; `#136` prerequisite triage *"Semua kandidat, dinilai di PRD delta (Disarankan)"*; broker rotation *"Sesi berakhir bersama kredensial (Disarankan)"*; security templates and `CK-07` *"Tiga purpose + terima CK-07 (Disarankan)"* |
| Supersedes | none |
| Superseded by | none |
| Related registers | `AD-08`, `AD-09`; `VG-14` |

## Context

Two sets of questions reached the owner on 2026-12-10.

**`#136`.** `[C]` The orchestrating agent of the AWSS repository (AhliWeb
Smart School, a specification and coordination repository) asked AWBMS for
three dispositions: whether school-domain modules may enter AWBMS as
internal modules after v1, at which milestone, and a triage of AWSS
prerequisites (`BLK-ADM-02` … `BLK-ADM-20`). The request asks for no change
to v1. `[F]` [ADR-0009](0009-accept-stage-2-prd-owner-decisions-pd-01-22.md)
`PD-22` keeps module admission internal and names the revisit trigger "when a
derived product needs AWBMS"; AWSS is such a product. `[F]` No AWBMS
capability, persona, table or path concerns schools (PRD §4, ERD, matrix,
contracts).

**Open items of the [ADR-0021](0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md)
alignment (#134).** The alignment left two items `[O]` and one consequence
to confirm:

- ERD §10.6 item 13: whether the rotation of a broker credential (`MC-B`,
  `ALG-09`) re-binds the sessions it issued or ends them (`RR-03`).
- ERD §10.6 item 14: whether the purposes `newsletter` and `system` also need
  `email:template.manage-security` (`RR-02`).
- `CK-07`: ADR-0021 point 2 requires the mail worker to read the sealed
  token column `TBL-047.variables`, a column of class `S`, which `CK-07`
  otherwise forbids to `awbms_worker`.

Not known: the shape of any school module, the children's-data duties under
UU 27/2022 (a counsel question, `#63`), and when gate 9 will pass.

## Decision

1. **Admission path (`#136`, disposition 1).** Internal admission of
   school-domain modules is **accepted as a candidate path**. It is opened
   only after the v1 gate 9 decision is recorded in `#124`, through a post-v1
   PRD delta and an ADR, and the modules would be owned by AWBMS maintainers
   (`PD-22`, `AD-08`, `AD-09`). Children's data, health data and safeguarding
   data need their own threat-model and data-protection impact assessment pass
   before any admission. Nothing is admitted, created or scheduled by this
   decision, and v1 does not change.
2. **Milestone (`#136`, disposition 2).** The earliest milestone is the
   recorded v1 gate 9 outcome in `#124`; no later date or wave is named.
3. **Prerequisite triage (`#136`, disposition 3).** Every AWSS prerequisite
   that asks a question (`BLK-ADM-02`, `-04` to `-11`, `-15` to `-18`) is a
   **candidate for later admission**, assessed one by one in the post-v1 PRD
   delta; no wave is promised. `BLK-ADM-03`, `-14` and `-20` are tracking
   only, already covered by `#124`, `#101` and `#98`.
4. **Broker rotation (ERD §10.6 item 13).** A session ends with the broker
   credential that issued it. Rotation keeps its overlap window
   (`ALG-09`), so a user signs in again at the latest when the predecessor is
   revoked. The issuing-credential column stays write-once.
5. **Security templates (ERD §10.6 item 14).** The set of security purposes
   that need `email:template.manage-security` stays the three purposes whose
   message carries a one-time token or a sign-in, invitation or consent link
   (`password_reset`, `invitation`, `newsletter_confirmation`); `newsletter`
   and `system` do not need it.
6. **`CK-07` exception.** The mail worker (`WK-MAIL` under `awbms_worker`) is
   the only role that may `SELECT` the class `S` column `TBL-047.variables`,
   which holds sealed ciphertext only; every other worker or importer read of
   an `S` column stays forbidden, and the catalogue check verifies both.

## Alternatives considered

| Alternative | Why not chosen |
|---|---|
| Defer school-domain admission until the first production cutover (1.0.0) | Leaves AWSS without a plannable path although the `PD-22` revisit trigger has occurred |
| Decline school-domain admission | Contradicts the AWSS direction that AWBMS is its only system of record; AWSS would need another backend |
| Triage each prerequisite now | Needs the post-v1 PRD delta's evidence; answering now would promise waves on no basis |
| Re-bind live sessions to the successor broker credential | Makes the issuing-credential column mutable and needs a new rule, audit and tests for little gain inside an overlap window |
| Five security purposes (`newsletter`, `system` included) | Adds step-up friction to routine content templates that carry no one-time token |
| Keep tokens out of the message row entirely (no `CK-07` exception) | Changes ADR-0021 point 2 and makes a retried send impossible without re-issuing the token |

## Consequences

### Accepted costs

- A school delta adds a domain with children's data to AWBMS once admitted;
  the threat model and DPIA grow accordingly.
- Rotating a broker credential signs every user of that consumer out by the
  end of the overlap window.
- `CK-07` has one listed exception that the catalogue check must keep exact.

### Benefits

- AWSS can plan against a named milestone without any change to v1.
- The rotation and template rules are simple and testable.

### Follow-on work

- Orchestrator: record the dispositions on `#136`; mark ERD §10.6 items 13 and
  14, the algorithm specification and the matrix as decided by this ADR.
- After the v1 gate 9 decision: a post-v1 PRD delta and ADR for the school
  domain, with its own step 3 pass.

## Verification

- `#136` carries a comment with the three dispositions and links this ADR.
- ERD §10.6 items 13 and 14 cite this ADR and are no longer `[O]`.
- `scripts/check-docs.sh` passes.

## Revisit when

- The v1 gate 9 decision is recorded (opens the admission path), or a
  consumer needs live sessions to survive a broker rotation.
- A template purpose other than the three starts to carry a one-time token.
