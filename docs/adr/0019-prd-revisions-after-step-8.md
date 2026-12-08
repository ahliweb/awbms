# ADR-0019 — Revise PRD REQ-045, REQ-047 and REQ-056 after step 8

| Field | Value |
|---|---|
| Status | Accepted |
| Date | 2026-12-08 |
| Deciders | Repository owner. Recorded choices, 2026-12-08, in the orchestrator's standard decision dialog on the [revision proposals](../product/AWBMS-REVISION-PROPOSALS-2026-12-08.md): `RVP-14` *"Published + widget aktif (Disarankan)"*; `RVP-15` *"tenantCode tidak memilih tenant (Disarankan)"*; `RVP-16` *"Empat kelas + kelas komitmen (Disarankan)"* |
| Supersedes | none. The PRD rows `REQ-045`, `REQ-047` and `REQ-056`, accepted in [ADR-0009](0009-accept-stage-2-prd-owner-decisions-pd-01-22.md), are revised in place, and each cites this ADR, as for [ADR-0017](0017-revisions-after-steps-5-to-7.md) |
| Superseded by | none |
| Related registers | PRD `REQ-045`, `REQ-047`, `REQ-056`, `REQ-064`; threat model `THR-022`; `VG-05` |

## Context

Aligning the step 8 contracts with the other documents (PR #122, findings
`F8-06`, `F8-07` and `F8-09` of the
[step 8 contracts](../specs/AWBMS-CONTRACTS-STEP-8.md)) found three PRD
requirements that disagree with the frozen consumer corpus or with the
contract.

`[C]` In AWCMS:

- the widgets read returns inactive widgets, and the consumer filters them;
- the `analytics/collect` beacon resolves the tenant from a `tenantCode` in
  its body;
- the 13 consumed paths fall into four execution classes, and the 2 committed
  paths into a fifth (`astro-consumer.json`).

## Decision

1. **`REQ-056`** (`RVP-14`, option 1): consumer reads return only published
   posts and the terms, menus and **active** widgets of the credential-bound
   tenant. A widget scenario is added.
2. **`REQ-045`** (`RVP-15`, option 1): a tenant identifier or code carried in
   the body or query of a request does not select the tenant.
   - A legacy-compatible `tenantCode` is accepted for shape compatibility.
   - A value that differs from the verified origin's tenant gets the neutral
     response, and no event is recorded.
   - A negative scenario is added.
3. **`REQ-047`** (`RVP-16`): the 13 consumed paths are served in their four
   execution classes. The two committed future paths are specified in the class
   `future-consumer-contract`.

## Alternatives considered

| Alternative | Why not chosen |
|---|---|
| Keep `REQ-056`, reading "published" as "active" | Leaves the requirement ambiguous for a widget, which has no published state |
| Return inactive widgets as the legacy read does | Content an editor switched off would leave the tenant's control |
| Keep `REQ-045` and record the difference only in the contract | The parity difference would not be a requirement |
| Resolve the telemetry tenant from `tenantCode` | Contradicts `REQ-045` and `THR-022`: one site could write telemetry into another tenant |
| Keep "all five execution classes" in `REQ-047` | True only when the committed class is counted, which is not a class of the 13 paths |

## Consequences

### Accepted costs

- `VG-05` parity records two explained differences from the legacy behaviour:
  inactive widgets, and the tenant of the beacon.

### Benefits

- The PRD, the step 8 contract, the ERD and the authorization matrix agree on
  the consumer surface.

### Follow-on work

- None beyond `VG-05` evidence once a runtime exists.

## Verification

- The three PRD rows cite this ADR, and their scenarios include the added
  cases.
- `scripts/check-docs.sh` passes.

## Revisit when

- The consumer needs inactive widgets, or a consumer cannot send requests from
  a verified origin.
