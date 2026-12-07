# ADR-0011 — Rate-limit failure posture is decided per endpoint class

| Field | Value |
|---|---|
| Status | Accepted |
| Date | 2026-12-08 |
| Deciders | Repository owner. Recorded choice, 2026-12-08, in the orchestrator's standard decision dialog for issue `#72`: *"Per kelas endpoint (Disarankan)"* ("Per endpoint class (Recommended)"), chosen over "Fail-open semua (paritas AWCMS)" and "Fail-closed semua" |
| Supersedes | none |
| Superseded by | none |
| Related registers | Threat model `THR-009`, `THR-010`, `PRQ-07`; PRD `REQ-009`, `REQ-028`, `REQ-064`, `REQ-065`, `REQ-066`; research gap `RLP-G05` |

## Context

`[C]` AWCMS lets a request through when its shared counter store (a Redis-like
service) errors or times out, and relies on a database-enforced account lockout
as the compensating control. The
[native rate-limit research](../research/native-rate-limit-parity-2026-11-29.md)
(§9, parity row `RLP-P04`) records this at an upstream commit. The finding is
read from source and has not been verified at runtime.

`[F]` The step-3 [threat model](../security/AWBMS-THREAT-MODEL.md) records the
opposite requirement for AWBMS. `THR-009` names "limiter fails open" as a
denial-of-service threat. Proposal `PRQ-07` says the system SHALL refuse
sign-in, reset and mail-triggering requests when counter state is unavailable.

The two positions conflict. The research note calls the choice the largest
design disagreement between AWCMS and the recorded AWBMS requirements, and
treats it as an owner decision (`RLP-G05`).

What is **not** known:

- no AWBMS limiter, counter store or HTTP runtime exists yet (`RLP-G02`);
- the counter storage choice is still open (`RLP-G04`);
- effective deployment values are unknown (`RLP-G07`).

This decision therefore fixes intended behaviour, not a measured one.

## Decision

When counter state is unavailable, AWBMS decides admission by **endpoint
class**, not with one global posture:

| Class | Behaviour when counter state is unavailable |
|---|---|
| Sign-in, password reset, step-up, mail-triggering endpoints, invitation accept | **Fail closed:** refuse with `429` or `503` and `Retry-After` |
| Public read, search, suggest | **Fail open with a degraded per-process limit**, and emit a metric |
| Anonymous telemetry | Drop the event (soft budget, `REQ-064`) |
| Provider webhooks | Decided per endpoint; unauthenticated webhooks fail closed by default |

Every admission-controlled endpoint MUST belong to exactly one class before it
ships. An endpoint with no class is treated as fail closed.

## Alternatives considered

| Alternative | Why not chosen |
|---|---|
| Fail open everywhere (AWCMS parity) | Contradicts `THR-009` and `PRQ-07`. One counter-store outage or degradation removes every limit at once, and account lockout does not cover password spraying or mail-bombing |
| Fail closed everywhere | Public read and search, which the AWCMS-Astro consumer depends on, become unavailable whenever the counter store is down, for little security gain |

## Consequences

### Accepted costs

- For the sensitive classes, the counter store becomes an availability lever an
  attacker can reach: degrading it blocks sign-in. This is a deliberate
  non-parity with AWCMS (`RLP-P04`, "Extend (reverse)").
- Each endpoint needs a class assignment, and parity fixtures must expect
  different behaviour from AWCMS for the sensitive classes.

### Benefits

- Brings the recorded threat requirements (`THR-009`, `PRQ-07`) and the parity
  plan into agreement.
- Public consumer availability stays bounded rather than all-or-nothing.

### Follow-on work

- The step 7 algorithm specification defines:
  - mitigations for the availability lever: a short in-process emergency
    allowance per source, an authenticated-session bypass, and alerting;
  - the degraded per-process limits.
- The step 8 contract defines the `429`/`503` response and the `Retry-After`
  envelope (`RLP-G03`).
- The failover tests in research §9 (counter-store restart, partition, pool
  exhaustion, slow responses, replica restart) assert the class table above.
- Product implementation stays blocked by Gate 9 ([ADR-0004](0004-adopt-product-development-flow-v2.md)).

## Verification

- `[G]` Once a limiter exists, the synthetic failover tests planned in the
  research note (§10) MUST show a refusal for every sensitive-class endpoint
  and a bounded pass for public-read endpoints while the counter store is
  unavailable.
- Until then, no runtime evidence exists. The decision is verifiable only as a
  requirement traced from `PRQ-07`.

## Revisit when

- The counter storage ADR (research §13, item 2) selects a store whose failure
  mode makes the availability lever materially worse or better.
- A measured incident or test shows that fail closed on sign-in causes an
  outage that the emergency allowance does not bound.
- A new endpoint class appears that fits none of the four classes.
