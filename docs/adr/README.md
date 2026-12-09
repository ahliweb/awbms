# Architecture Decision Records

An ADR records one decision, the forces that produced it, and what it costs.
It is written when the decision is made and never rewritten afterwards — a
decision that changes gets a **new** ADR that supersedes the old one, so the
reasoning history stays readable.

## Numbering

`NNNN-kebab-case-title.md`, allocated sequentially from `0001`. Numbers are
never reused, and an ADR is never deleted.

## Status vocabulary

| Status | Meaning |
|---|---|
| `Proposed` | written, not yet accepted |
| `Accepted` | binding |
| `Superseded by ADR-NNNN` | no longer binding; the successor says why |
| `Deprecated` | no longer binding, with no successor |
| `Rejected` | considered and declined; kept because the reasoning is useful |

## Relationship to the `AD-` register

The [architecture validation](../architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md)
carries a decision register (Appendix C) using identifiers `AD-01`…`AD-32`.
Those two systems are **not** duplicates, and keeping them distinct is
deliberate:

| | `AD-` register | ADR |
|---|---|---|
| Scope | the pre-Blueprint architecture selections made by the validation | any decision, at any time, by anyone |
| Form | one table row: status, rationale, consequence, gate | one document: full context and alternatives |
| Lifecycle | frozen when the Master Blueprint is signed off | continuous |

An `AD-` entry may be *expanded* into an ADR when its context outgrows a table
row. When that happens the register row gains an `ADR-NNNN` reference and the
ADR becomes the authoritative text. Until then the register row is
authoritative and no ADR should restate it — §2.1 of the validation is the
project's own argument against maintaining the same statement in two places.

## Index

| ADR | Title | Status |
|---|---|---|
| [0001](0001-record-architecture-decisions.md) | Record architecture decisions | Accepted |
| [0002](0002-semantic-versioning-and-changesets.md) | Semantic versioning with `vX.Y.Z` and changesets | Accepted |
| [0003](0003-executable-documentation-gate.md) | Documentation correctness is an executable gate | Accepted |
| [0004](0004-adopt-product-development-flow-v2.md) | Adopt product development flow v2.0.0 | Accepted |
| [0005](0005-licence-mit-and-dependency-licence-allow-list.md) | License AWBMS under MIT and enforce a dependency licence allow-list | Accepted |
| [0006](0006-accept-blueprint-dispositions-od-01-02-04-09.md) | Accept the Master Blueprint dispositions of OD-01, OD-02, OD-04 and OD-09 | Accepted |
| [0007](0007-keep-vg-01-legacy-baseline-pinned-for-stage-1.md) | Keep the VG-01 legacy baseline pinned for Stage 1 | Accepted; revisit outcome in 0012 |
| [0008](0008-close-od-03-05-06-resolve-assumptions-sign-off-stage-1.md) | Close OD-03, OD-05 and OD-06, resolve the assumption register, and sign off Stage 1 | Accepted |
| [0009](0009-accept-stage-2-prd-owner-decisions-pd-01-22.md) | Accept the Stage 2 PRD and its owner decisions PD-01 to PD-22 | Accepted; `PD-12` superseded by 0010 |
| [0010](0010-data-subject-request-deadlines-follow-uu-pdp.md) | Data-subject request deadlines follow UU PDP (supersedes PD-12 of ADR-0009) | Accepted |
| [0011](0011-rate-limit-failure-posture-per-endpoint-class.md) | Rate-limit failure posture is decided per endpoint class | Accepted |
| [0012](0012-keep-vg-01-pin-and-refresh-to-release-tag-before-vg-05.md) | Keep the VG-01 pin through Stage 2 and refresh to a release tag before VG-05 | Accepted |
| [0013](0013-pd-03-v1-slices-are-contract-only.md) | PD-03: v1 slices are contract-only, with no AWBMS-owned screen | Accepted |
| [0014](0014-step-5-data-model-decisions.md) | Step 5 data model: tenant-scoped principals, hybrid retention, fenced cross-tenant reads, minimal personal data | Accepted; group C mechanism superseded by 0015 |
| [0015](0015-step-6-authorization-decisions.md) | Step 6 authorization: tiered database enforcement, attributable operators, core SoD catalogue, templates plus custom roles | Accepted |
| [0016](0016-step-7-algorithm-decisions.md) | Step 7 algorithms: session broker, PostgreSQL abuse counters, three out-of-band paths, layered subject holds | Accepted |
| [0017](0017-revisions-after-steps-5-to-7.md) | Revisions after steps 5 to 7: PRD `REQ-014`, `REQ-020`, `REQ-022`, `REQ-036` and new `REQ-086`; Blueprint and validation aligned; threat model deferred to #63 | Accepted |
| [0018](0018-step-8-contract-decisions.md) | Step 8 contracts: example-replay mock, contracts/awbms/ layout, legacy-superset errors, standard limits | Accepted |
| [0019](0019-prd-revisions-after-step-8.md) | Revise PRD REQ-045, REQ-047 and REQ-056 after step 8 | Accepted |
| [0020](0020-accept-step-5-to-8-artifacts.md) | Accept the step 5 to 8 artifacts as the specification inputs to gate 9 | Accepted |
| [0021](0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) | Decisions on the SC-2, re-review and test strategy findings | Accepted |
| [0022](0022-school-domain-admission-path-and-adr-0021-open-items.md) | School-domain admission as a post-v1 candidate, and the open items of the ADR-0021 alignment | Accepted |

## Writing one

Copy [`TEMPLATE.md`](TEMPLATE.md), fill every section, and add a `minor` /
`added` / `adr` changeset. Add the row to the index above in the same change.
