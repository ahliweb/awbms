# ADR-0012 — Keep the VG-01 pin through Stage 2 and refresh to a release tag before VG-05

| Field | Value |
|---|---|
| Status | Accepted |
| Date | 2026-12-08 |
| Deciders | Repository owner. Recorded choice, 2026-12-08, in the orchestrator's standard decision dialog for issue `#89`: *"Pertahankan pin; refresh sebelum VG-05 (Disarankan)"* ("Keep the pin; refresh before VG-05 (Recommended)"), chosen over "Refresh sekarang ke v10.12.0" and "Pertahankan pin sampai v1" |
| Supersedes | none ([ADR-0007](0007-keep-vg-01-legacy-baseline-pinned-for-stage-1.md) stays in force; this ADR records the outcome of its "Revisit when" review) |
| Superseded by | none |
| Related registers | `VG-01`, `VG-05` |

## Context

`[D]` [ADR-0007](0007-keep-vg-01-legacy-baseline-pinned-for-stage-1.md) pins
the `VG-01` legacy baseline to AWCMS `v10.1.0`
(`11f2e95a47b1328a820f976d60f978c38a067903`) and AWCMS-Astro
`7b753be619244541b817d5d8e7d3b72cfe88d4f9`. It asks for a revisit when Stage 2
is entered or before `VG-05` parity-corpus work, whichever comes first. Stage 2
has been entered: the PRD was accepted in
[ADR-0009](0009-accept-stage-2-prd-owner-decisions-pd-01-22.md).

`[C]` The pinned delta generated for issue `#89` compares the frozen pins with
AWCMS tag `v10.12.0` (`765e52c7aca35e91a57ed24fc04a035176a32c95`) and AWCMS-Astro
tag `v0.7.2` (`e0f34134d257553079e2431274bd911365f2f4e1`). It is recorded in the
[delta research](../research/awcms-rust-backend-delta-2026-12-08.md) §9 and
reports:

- alert-class changes (exit 2): 140 added migrations (148 → 288, none changed or
  removed);
- 24 → 40 module descriptors;
- OpenAPI operations 399 → 742, with 93 operation blocks changed in text;
- security-relevant migrations among the additions: append-only audit and
  ledger tables, revoked worker access to credential columns, per-actor
  idempotency keys, MFA factors.

The orchestrator independently confirmed the migration counts and the tag SHA
against a read-only AWCMS checkout.

Not known:

- whether the 93 changed operations are breaking;
- the full behaviour of the 140 migrations;
- route-level guards at the tag;
- the content of the unclassified paths.

The delta classifies changes; it does not review them line by line.

## Decision

The `VG-01` baseline stays pinned to AWCMS `v10.1.0` and AWCMS-Astro
`7b753be…` for the rest of Stage 2 research and specification work. Before
`VG-05` parity-corpus work begins, a successor ADR MUST select an AWCMS and
AWCMS-Astro **release tag** (not `main`) as the new frozen baseline. Current
candidates are `v10.12.0` and `v0.7.2`, or a later tag current at that time.
The successor ADR is accompanied by:

- a corpus regenerated through `vg01-freeze`;
- updated provenance and hashes;
- a parity review of the changed v1 operations and migrations;
- a re-run of `VG-01`.

No parity claim against `v10.1.0` behaviour that upstream has since changed is
accepted as `VG-05` evidence.

## Alternatives considered

| Alternative | Why not chosen |
|---|---|
| Refresh to `v10.12.0` now | Regenerating the corpus and reviewing 2,791 AWCMS and 464 Astro paths before Gate 9 is large work with no consumer yet. Upstream keeps moving (AWCMS `main` is already past the tag), so a refresh now would likely be repeated before parity |
| Keep the pin through all of v1 | Parity would lock in behaviour upstream has already fixed (append-only audit, credential-column access). The Rust platform would have to close those gaps on its own, against an outdated target |

## Consequences

### Accepted costs

- Stage 1 and Stage 2 evidence keeps describing AWCMS as of `v10.1.0`.
  Requirements derived from it may need re-checking at refresh time.
- The weekly baseline-delta job keeps alerting until the refresh.

### Benefits

- Existing `VG-01` evidence stays valid and comparable.
- The refresh happens once, at the point where parity evidence starts to
  depend on it, and against a reproducible tag.

### Follow-on work

- A tracker issue for the pre-`VG-05` refresh (successor ADR, corpus
  regeneration, parity review, `VG-01` re-run). It is opened when this ADR is
  merged.
- Before Gate 9 review, the step-3 threat model and privacy review (`#63`)
  considers the security-relevant migrations listed in the delta research.
  Human review remains required.

## Verification

- `contracts/legacy/awcms/frozen/provenance.json` still records the
  `v10.1.0`/`7b753be…` SHAs, and `scripts/check-docs.sh` with the `VG-01`
  checks passes unchanged.
- `[G]` `VG-05` parity-corpus work does not start until a successor ADR
  naming the release tag is accepted.

## Revisit when

- `VG-05` parity-corpus work is about to begin; this is the trigger for the
  successor ADR.
- An AWCMS release changes authentication, session or credential formats in a
  way that invalidates Stage 2 requirements derived from `v10.1.0`.
