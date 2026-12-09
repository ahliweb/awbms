# Contract mock fixture

`examples.json` is the input of the example-replay mock in
`crates/verification` (`src/contract_mock.rs`, ADR-0018 group A2). It is
**generated**, never edited by hand: it holds every response example of
`../openapi/awbms-api.openapi.yaml`, grouped by operation, plus the `NotFound`
example used for unknown routes.

## Fixture format

Every operation lists its examples, success statuses first. An example is:

| Key | Meaning |
|---|---|
| `name`, `status` | The example name (scenario selector) and the HTTP status |
| `body`, `contentType` | The documented body and its media type. **Absent** when the contract declares no body for that response |
| `headers` | The response headers the contract declares for that response, with the documented example value of each (`example`, the first of `examples`, `schema.example`, `schema.const` or `schema.enum[0]`) |

A response without a body (the `204` of a CORS preflight, of a delete or of
sign-out) is an example named `no_body_<status>`: the mock answers the status
and the headers and nothing else. The top-level `headerGaps` lists every
declared header that has no documented value ("METHOD path status Header"); a
value is never invented, so such a header is not replayed. The list is empty
today; a contract change that adds a header without an example makes it grow,
and the fix is an `example` on the header in the contract.

## Regenerate

After changing an example, a header, or any response that carries one in the
OpenAPI file:

```sh
python3 -I scripts/contracts-extract-examples.py
```

The script needs `python3` with PyYAML (`python3-yaml`) and nothing else. The
output is deterministic (sorted keys, two-space indentation, trailing newline).
Commit the regenerated file with the contract change.

`scripts/check-docs.sh` runs the same script with `--check` and fails when the
committed fixture differs from what the contract produces, or when python3 or
PyYAML is missing.

## Use

The mock matches the request method and the OpenAPI path template, then replays
the first example of the operation, or the one named in `Prefer: example=<name>`,
with its declared headers and the name in the `x-mock-example` response header.
The verification tests drive it in-process
(`crates/verification/tests/contract_mock.rs`); no network port is needed.

A browser-facing consumer path (`/api/v1/analytics/collect` and the three
`/api/v1/newsletter/*` writes) answers its preflight `OPTIONS` with `204`, no
body, `Access-Control-Allow-Origin` and `Vary`, as the contract declares them.

## What the mock is not (`RR-16`)

The mock replays documented examples. It is **not an authentication oracle**
and not a simulation of the service:

- It never reads `Authorization` or another credential, and does not check
  that a request is well formed. A request with no credential, or with a
  meaningless one, still receives the success example of an operation that the
  contract protects. A consumer developed against the mock alone has not
  exercised `401`, `403`, `429` or `503`.
- A refusal or an error is chosen by the caller with `Prefer: example=<name>`
  (the names are in the fixture). The `SC-2` harness selects the error examples
  it needs; each carries its declared headers (`WWW-Authenticate` on `401`,
  `Retry-After` on `429` and `503`, `Cache-Control: no-store`).
- Header values are the fixed examples of the contract. In particular
  `Access-Control-Allow-Origin` is `https://news.example.test` whatever the
  request `Origin` is, and `X-Correlation-ID` is the example value, not an echo
  of the request. The preflight carries the two headers the contract declares
  and no others.
- Idempotency, rate limits, authorization and the neutral-outcome timing are
  not enforced (`REQ-047`, `VG-05`).

The library only returns a router and has no listener. When a harness serves it
on a port, bind it to loopback (`127.0.0.1` or `::1`) and never to a public
address: it answers every request, synthetic data only, without any check.
