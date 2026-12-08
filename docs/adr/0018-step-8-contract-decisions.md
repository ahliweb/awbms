# ADR-0018 — Step 8 contracts: example-replay mock, `contracts/awbms/` layout, legacy-superset errors, standard limits

| Field | Value |
|---|---|
| Status | Accepted |
| Date | 2026-12-08 |
| Deciders | Repository owner. Recorded choices, 2026-12-08, in the orchestrator's standard decision dialogs for issue `#107`: Group A *"A2 Mock replay sendiri (Disarankan)"*; Group B *"B1 contracts/awbms/, jaminan 15 path (Disarankan)"*; Group C *"C1 Superset legacy (Disarankan)"*; Group D *"D1 Standar (Disarankan)"*; findings *"Satu PR penyelarasan + RVP (Disarankan)"*; mock timing *"Kerjakan sekarang (Disarankan)"*; mock input *"Fixture JSON + serde_json (Disarankan)"* |
| Supersedes | none |
| Superseded by | none |
| Related registers | `AD-19`, `AD-21`, `AD-23`, `OD-03` (closed by ADR-0008; its boundary is kept), `VG-05`, `VG-09`; PRD `PD-19`, `REQ-047`, `REQ-056` |

## Context

The [step 8 contracts](../specs/AWBMS-CONTRACTS-STEP-8.md) draft (v0.1.0,
`#107`, PR #118) adds the first AWBMS contracts under `contracts/awbms/`:

- an OpenAPI 3.1 document with 91 paths;
- an AsyncAPI 3.0 document with 17 channels;
- synthetic examples for an example-based mock.

It leaves four groups of choices to the owner (§14) and records fourteen
findings on other documents (§13, `F8-01`…`F8-14`).

`[F]` The orchestrator verified the draft on 2026-12-08:

- both files parse;
- every internal `$ref` resolves (1,498 and 129);
- all 15 AWCMS-Astro consumer paths are present;
- the frozen consumer contract test carries legacy machine tokens of the form
  `awcmsm_${TENANT_HEX}_${secret}`, so legacy tokens carry a tenant locator
  (`F8-02`).

`[A]` No standard OpenAPI or AsyncAPI validator has run on these files.

The Rust workspace has no YAML parser. `serde` and `serde_json` are already in
`Cargo.lock` as transitive dependencies.

## Decision

| Group | Decision |
|---|---|
| A — mock (`SC-2`) | An **example-replay mock written in Rust** in `crates/verification`, first for the 15 consumer paths. Its input is a JSON fixture of the contract examples, generated from the OpenAPI file by a repository script and committed. `scripts/check-docs.sh` fails when the fixture and the contract disagree. The mock uses `serde` and `serde_json` as direct dependencies; no new crate is added. It is built now, as verification tooling like spike #92, not product code |
| B — layout and compatibility | Contracts live in `contracts/awbms/openapi/` and `contracts/awbms/asyncapi/`, and validation §21.1/§21.2 is aligned to that layout. The additive-superset compatibility guarantee covers **only the 15 consumer paths**, the boundary set when `OD-03` was closed. Other paths change by contract version and changeset, announced to the consumer |
| C — error envelope | One `ApiError` envelope on every route, a superset of the legacy envelope (`success`, `error{code,message,category,details}`, `meta`), with the 16 stable codes and the outcome-to-status mapping of the draft's §4 (`AD-21`) |
| D — limits and tenant carriers | Authenticated standard body 128 KiB; content upload 1 MiB; anonymous body stays 16 KiB (`PD-19`); deadlines of 5, 10 and 15 seconds by class. The tenant header is an optional cross-check, and the legacy header is an accepted alias on legacy credentials. The numbers are confirmed or revised under `VG-09` |
| Findings `F8-01`…`F8-14` | Applied in one alignment change to the ERD, the algorithm specification, the authorization matrix and validation §21. Changes to the PRD (`REQ-047`, `REQ-056`, `F8-07`) are collected as revision proposals for a separate owner decision |

## Alternatives considered

| Alternative | Why not chosen |
|---|---|
| A1 — external Node mock in CI | Adds a Node supply chain to a Rust repository |
| A3 — no mock until gate 9 | Contradicts the consumer commitment `SC-6` (mock as development target) and the 11.1 → 11.2 → 11.3 order |
| A YAML parser crate for the mock | A new crate in the supply chain, when a generated fixture with a sync check gives the same result |
| B2 — compatibility guarantee for every released wave | Needs a versioning ADR and heavier change discipline before any consumer of those waves exists |
| B3 — the literal §21.1 layout | Mixes AWBMS contracts with the level of the legacy corpus |
| C2 / C3 — Problem Details outside the 15 paths, or a new envelope | Clients would handle two error shapes, or consumers would break without migration |
| D2 / D3 — stricter limits, or numbers deferred to `VG-09` | Could break consumers that send the legacy header, or would leave the contract too open to freeze for the mock |

## Consequences

### Accepted costs

- A generated fixture must be regenerated when examples change; the
  documentation gate enforces it.
- Paths outside the 15 can still change before release, so consumers of
  later waves rely on version announcements.
- Limits are provisional until `VG-09`.

### Benefits

- Consumers can develop against the mock now (`SC-2`), with no new crate or
  language toolchain.
- One error shape for all clients, compatible with existing consumers.

### Follow-on work

- Mock: a new issue and PR in `crates/verification` and `scripts/`, tested in
  the existing verification workflow.
- Alignment: one PR applying `F8-01`…`F8-14`, plus revision proposals for the
  PRD.
- Gate 9 review: steps 4 to 8 now each have a draft. Human review of `#63` and
  the consumer walk-throughs of `#101` remain outstanding.

## Verification

- `scripts/check-docs.sh` checks the fixture against the contract once the
  mock lands.
- `[G]` `SC-2`: the AWCMS-Astro harness passes against the mock. `VG-05`
  parity is checked against the frozen corpus once a runtime exists.

## Revisit when

- A standard validator rejects the contract files.
- The fixture approach proves brittle.
- `VG-09` contradicts the limits.
