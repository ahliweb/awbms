# ADR-0021 — Decisions on the SC-2, re-review and test strategy findings

| Field | Value |
|---|---|
| Status | Accepted |
| Date | 2026-12-10 |
| Deciders | Repository owner. Recorded choices, 2026-12-10T03:56:31+07:00, in the orchestrator's standard decision dialog: `U1` *"Pertahankan kunci lain apa adanya (Disarankan)"*; `RR-01`/`RR-02` *"Segel token + tautan dari sistem (Disarankan)"*; `RR-03`/`RR-06`/`RR-10`/`RR-15` *"Terima keempat usulan (Disarankan)"*; test strategy *"B–E sekarang, A setelah #63 (Disarankan)"* |
| Supersedes | none. It narrows [ADR-0018](0018-step-8-contract-decisions.md) group D for credential-free routes (point 5) and adds to it; ADR-0018 stays in force |
| Superseded by | none |
| Related registers | `AD-19`, `AD-21`, `AD-22`, `AD-28`; `VG-05`, `VG-06`, `VG-07`, `VG-08`, `VG-13`, `VG-14` |

## Context

`[F]` Three inputs to gate 9 (`#124`) produced findings on the artifacts
that [ADR-0020](0020-accept-step-5-to-8-artifacts.md) accepted; ADR-0020
requires a change to them to go through an ADR:

- **`SC-2` (`#101`).** A run of the AWCMS-Astro consumer code at the pinned
  SHA against the example-replay mock (evidence in `#101`) found an
  unexplained difference `U1`. `[F]` The contract schema `BlogContentJson`
  allows only `blocks` (`additionalProperties: false`). `[C]` The legacy
  contract preserves every other envelope key, "notably `awcmsAstro`", and the
  consumer reads that sidecar for section placement, ordering and service
  article blocks. The 15 consumer paths carry an additive-superset guarantee
  (ADR-0018 group B), which `U1` breaks.
- **Security and privacy re-review** ([`AWBMS-SECURITY-PRIVACY-REREVIEW.md`](../security/AWBMS-SECURITY-PRIVACY-REREVIEW.md),
  `#127`; AI-prepared, human confirmation pending). Six findings were routed
  to the owner: `RR-01` and `RR-02` (High), `RR-03`, `RR-06`, `RR-10` and
  `RR-15`. `[F]` For `RR-01` the orchestrator checked the sources: `ALG-18`
  step *Send* puts the unsealed token into `email_messages.variables`
  (`TBL-047`, class `R`), which `message.read` (`RB-39`) can read.
- **Test strategy** ([`AWBMS-TEST-STRATEGY.md`](../specs/AWBMS-TEST-STRATEGY.md),
  `#126`) §9 owner decisions A to E.

Not known: the human review of `#63` (security and law) has not ended, and
the counsel questions of the re-review (`RR-17`, `RR-20`, `RR-21`, `RR-23`)
are not decided here.

## Decision

1. **`U1` — the content envelope keeps unknown keys.** `contentJson` of a
   post stores and returns every key other than `blocks` unchanged, as the
   legacy contract does. `blocks` keeps its schema. The extra keys are bounded
   by the request body limit, carry the data class of content, and are
   untrusted on output (the consumer validates them, `THR-047`). AWBMS does not
   model any consumer's sidecar.
2. **`RR-01` — one-time tokens stay sealed.** A reset, invitation or
   newsletter token is written to the message row only as ciphertext and is
   unsealed in memory at send. The column is class `S`, readable only by the
   mail worker, and cleared at every terminal status; the outbox payload's
   ciphertext is cleared after dispatch.
3. **`RR-02` — security links come from the system.** Templates never receive
   a token or a security link; the system renders the link on the tenant's
   primary verified domain and inserts it. Editing a security template
   (`password_reset`, `invitation` and similar purposes) is a privileged
   permission that requires step-up.
4. **`RR-03` — broker sessions are sender-constrained.** A session records the
   broker credential (`MC-B`) that issued it, and a request on that session is
   accepted only when it also authenticates as the same `MC-B` from inside its
   allowed ranges. `signIn` and `verifySecondFactor` require an `MC-B`; there is
   no credential-free sign-in.
5. **`RR-10` — anonymous bodies stay at 16 KiB.** A route callable without a
   credential applies the anonymous body limit (16 KiB, `PD-19`, `REQ-028`)
   when no `MC-B` is presented; the 128 KiB standard limit of ADR-0018 group D
   applies only with a credential.
6. **`RR-06` — export archives are short-lived.** A subject or offboarding
   export archive is deleted after its first successful retrieval and in any
   case at most 7 days after creation; retrieval is authenticated where the
   subject has a session.
7. **`RR-15` — operator logins are individual and strong.** Each operator
   connects with an individual database login authenticated by a certificate
   or a short-lived credential, through a bastion; every tenant suspension
   (`OA-02`) raises an alert.
8. **Test strategy.** B1 (light levels per pull request; resilience at scale,
   performance, migration and operational levels scheduled on a CI server),
   C1 (one decision record choosing the test tools before the first slice,
   with versions and supply-chain checks), D1 (gate 9 requires every `REQ-`,
   every `ALG-nn.Vk` and every `AZV-nn` to have a `TST-`) and E1 (the proposed
   Definition of Done is the checklist of every atomic issue from step 10,
   with the reserved-name scanner as a CI leg, its tool subject to C1).
   **Decision A (masked production-derived data) is deferred** until the
   `#63` review ends, because it rests on privacy items still under review.

The specification changes these points require are applied in one alignment
change to the contract, the ERD, the authorization matrix, the algorithm
specification, the contracts document and the test strategy, and the
re-review records each finding's disposition.

## Alternatives considered

| Alternative | Why not chosen |
|---|---|
| `U1`: a typed `awcmsAstro` schema | Ties AWBMS to one consumer's sidecar; every consumer change would need an AWBMS contract change |
| `U1`: drop the sidecar and migrate the consumer | Breaks the ADR-0018 group B guarantee and needs consumer work before cutover |
| `RR-01` only, leaving template rights unchanged | A tenant administrator could still route another principal's token through an edited template |
| Leave `RR-01`/`RR-02` to the `#63` reviewer | Two High findings would stay open and block gate 9 with no change in the information available |
| `RR-06` and `RR-10` only; `RR-03`, `RR-15` after `#63` | Offered; the owner accepted all four now |
| Test strategy A now, or all five deferred | A rests on privacy items under review; deferring B–E would keep gate 9 items 11 and 12 open |

## Consequences

### Accepted costs

- AWBMS stores opaque consumer data in `contentJson`; its size and content
  are bounded only by the body limit and the consumer's own validation.
- Every human request through a consumer needs the consumer's server to hold
  and present its `MC-B`; a consumer without a broker cannot sign users in.
- Operators need a bastion and per-person certificates or short-lived
  credentials before the first production operation.
- Test levels that run on a scheduled CI server need an environment that does
  not exist yet.

### Benefits

- The 15 consumer paths keep their compatibility guarantee.
- Neither the message log nor template editing can expose a one-time token.
- A stolen session token cannot be used outside its broker.
- Gate 9 items 11 and 12 (test strategy and Definition of Done) have decisions.

### Follow-on work

- One alignment change applying points 1 to 8, including the regenerated mock
  fixture and traceability matrix.
- The Definition of Done of point 8 recorded on `#11`–`#24`.
- The test-tool decision record of C1 before the first slice.
- Decision A after the `#63` review.

## Verification

- `BlogContentJson` no longer forbids extra keys, and the mock fixture and
  traceability matrix are in sync (`scripts/check-docs.sh` checks 11 and 12).
- `ALG-18`, the ERD row of `TBL-047`, the matrix permission catalogue and the
  contract operations `signIn` and `verifySecondFactor` state points 2 to 5.
- `SC-2` is re-run against the corrected mock and records no `U1` difference.

## Revisit when

- A consumer needs AWBMS to validate its sidecar, or the sidecar grows beyond
  the body limit.
- A consumer cannot run a broker server, or the `#63` review rejects a point
  of this ADR.
- The C1 tool record shows a tool cannot run under the supply-chain gate.
