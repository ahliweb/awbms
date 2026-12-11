---
bump: minor
type: added
component: contracts
---

Replay declared response headers and body-less responses in the contract mock and state its limits (#135)

`scripts/contracts-extract-examples.py` now writes the response headers that the OpenAPI file declares (value from the header's `example`, `examples`, `schema.example`, `schema.const` or `schema.enum[0]`, never invented) into every example of `contracts/awbms/mock/examples.json`, adds the 13 body-less responses (the four preflight `204`) as `no_body_<status>` examples, and lists declared headers without a value in `headerGaps` (empty). The only contract edit is an `example` on the shared header `CorrelationId`. `crates/verification` replays the headers and answers a preflight `204` without a body; its tests cover the CORS headers of the four browser-facing consumer paths, the preflights, and the error examples with their headers. The mock README and §8 of the step 8 contracts document (v0.2.1) state that the mock is not an authentication oracle (`RR-16`) and must be bound to loopback. Verification tooling only (ADR-0018 group A2), no product code.
