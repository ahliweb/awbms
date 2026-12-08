# Contract mock fixture

`examples.json` is the input of the example-replay mock in
`crates/verification` (`src/contract_mock.rs`, ADR-0018 group A2). It is
**generated**, never edited by hand: it holds every response example of
`../openapi/awbms-api.openapi.yaml`, grouped by operation, plus the `NotFound`
example used for unknown routes.

## Regenerate

After changing an example (or any response that carries one) in the OpenAPI
file:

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
the first example of the operation, or the one named in `Prefer: example=<name>`.
The verification tests drive it in-process
(`crates/verification/tests/contract_mock.rs`); no network port is needed.
