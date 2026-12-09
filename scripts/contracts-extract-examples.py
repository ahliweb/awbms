#!/usr/bin/env python3
"""Extract the OpenAPI response examples into the committed mock fixture.

The example-replay mock in crates/verification (ADR-0018 group A2) reads
contracts/awbms/mock/examples.json. This script generates that file from
contracts/awbms/openapi/awbms-api.openapi.yaml so the fixture can never be
edited by hand without the documentation gate noticing.

Usage (run with isolated mode, like the other repository scripts):

    python3 -I scripts/contracts-extract-examples.py           # rewrite fixture
    python3 -I scripts/contracts-extract-examples.py --check   # fail if stale

Every example also carries the response headers the contract declares for its
response (`headers`, name -> text). A header takes its value from, in order, the
header's `example`, the first of its `examples`, `schema.example`, `schema.const`
and `schema.enum[0]`; a value is never invented. A declared header without any
such value is listed in the top-level `headerGaps` (one "METHOD path status
Header" string each) and is absent from the example. A response without a body
(for example the `204` of a CORS preflight) becomes a body-less example: no
`body` and no `contentType`, named `no_body_<status>`.

Requires python3 with PyYAML and the standard library only. The output is
deterministic: sorted keys, two-space indentation, UTF-8, one trailing newline.
"""

import json
import os
import sys

try:
    import yaml
except ImportError:
    sys.stderr.write("contracts-extract-examples: PyYAML is required (python3-yaml)\n")
    sys.exit(2)

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE = "contracts/awbms/openapi/awbms-api.openapi.yaml"
FIXTURE = "contracts/awbms/mock/examples.json"
METHODS = ("get", "put", "post", "delete", "options", "head", "patch", "trace")


class Loader(yaml.SafeLoader):
    """SafeLoader that keeps unquoted timestamps as strings (JSON has no date type)."""


Loader.yaml_implicit_resolvers = {
    key: [(tag, regexp) for tag, regexp in resolvers if tag != "tag:yaml.org,2002:timestamp"]
    for key, resolvers in yaml.SafeLoader.yaml_implicit_resolvers.items()
}


def fail(message):
    sys.stderr.write("contracts-extract-examples: %s\n" % message)
    sys.exit(1)


def resolve(doc, node):
    """Follow a local $ref chain (only '#/...' references are used by the contract)."""
    seen = 0
    while isinstance(node, dict) and "$ref" in node:
        ref = node["$ref"]
        if not ref.startswith("#/"):
            fail("non-local $ref is not supported: %s" % ref)
        target = doc
        for part in ref[2:].split("/"):
            target = target[part.replace("~1", "/").replace("~0", "~")]
        node = target
        seen += 1
        if seen > 16:
            fail("$ref chain too deep at %s" % ref)
    return node


def media_examples(doc, where, media):
    """Return [(name, value)] for one media type object, in document order."""
    found = []
    examples = media.get("examples")
    if examples:
        for name, ex in examples.items():
            ex = resolve(doc, ex)
            if "value" not in ex:
                fail("%s: example '%s' has no inline value" % (where, name))
            found.append((name, ex["value"]))
    if "example" in media:
        found.append(("default", media["example"]))
    names = [n for n, _ in found]
    if len(set(names)) != len(names):
        fail("%s: duplicate example names %s" % (where, names))
    return found


_MISSING = object()


def header_value(doc, header):
    """The documented value of one response header object, or _MISSING."""
    header = resolve(doc, header)
    schema = resolve(doc, header.get("schema", {}))
    if "example" in header:
        return header["example"]
    examples = header.get("examples")
    if examples:
        first = resolve(doc, next(iter(examples.values())))
        if "value" in first:
            return first["value"]
    if "example" in schema:
        return schema["example"]
    if "const" in schema:
        return schema["const"]
    if schema.get("enum"):
        return schema["enum"][0]
    return _MISSING


def header_text(where, name, value):
    """HTTP header values are text: render the scalars the contract may hold."""
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, int):
        return str(value)
    if isinstance(value, str):
        return value
    fail("%s: header %s has a non-scalar example value" % (where, name))


def response_headers(doc, where, response, gaps):
    """Return {name: text} for the declared headers of one response.

    A declared header with no documented value is recorded in `gaps` as
    "<where> <name>" instead of being invented. `Content-Type` is skipped: the
    OpenAPI specification ignores it in `headers`, the media type key carries it.
    """
    found = {}
    for name, header in (response.get("headers") or {}).items():
        if name.lower() == "content-type":
            continue
        value = header_value(doc, header)
        if value is _MISSING:
            gaps.add("%s %s" % (where, name))
        else:
            found[name] = header_text(where, name, value)
    return found


def status_code(where, status):
    try:
        return int(status)
    except ValueError:
        fail("%s: response key '%s' is not a status code" % (where, status))


def extract(doc):
    operations = []
    gaps = set()
    for path in sorted(doc["paths"]):
        item = doc["paths"][path]
        for method in METHODS:
            op = item.get(method)
            if not isinstance(op, dict):
                continue
            where = "%s %s" % (method.upper(), path)
            examples = []
            for status, response in op.get("responses", {}).items():
                response = resolve(doc, response)
                code = status_code(where, status)
                headers = response_headers(doc, "%s %s" % (where, status), response, gaps)
                content = response.get("content") or {}
                if not content:
                    examples.append({"headers": headers, "name": "no_body_%d" % code, "status": code})
                    continue
                for content_type, media in content.items():
                    for name, value in media_examples(doc, "%s %s" % (where, status), media):
                        examples.append(
                            {
                                "body": value,
                                "contentType": content_type,
                                "headers": headers,
                                "name": name,
                                "status": code,
                            }
                        )
            if not examples:
                continue
            # Success responses first, then ascending status. The sort is stable,
            # so examples keep their declaration order inside one status.
            examples.sort(key=lambda e: e["status"])
            names = [e["name"] for e in examples]
            if len(set(names)) != len(names):
                fail("%s: example names are not unique across statuses: %s" % (where, names))
            operations.append(
                {
                    "examples": examples,
                    "method": method.upper(),
                    "operationId": op.get("operationId", ""),
                    "path": path,
                }
            )
    not_found = resolve(doc, doc["components"]["responses"]["NotFound"])
    fallback = media_examples(doc, "components.responses.NotFound", not_found["content"]["application/json"])
    if not fallback:
        fail("components.responses.NotFound has no example for the mock fallback")
    fallback_headers = response_headers(doc, "components.responses.NotFound", not_found, gaps)
    return {
        "headerGaps": sorted(gaps),
        "notFound": {"body": fallback[0][1], "headers": fallback_headers, "status": 404},
        "openapi": doc["openapi"],
        "operations": operations,
        "source": SOURCE,
    }


def render():
    with open(os.path.join(REPO_ROOT, SOURCE), encoding="utf-8") as handle:
        doc = yaml.load(handle, Loader=Loader)
    return json.dumps(extract(doc), sort_keys=True, indent=2, ensure_ascii=False) + "\n"


def main(argv):
    check = argv[1:] == ["--check"]
    if argv[1:] and not check:
        fail("usage: contracts-extract-examples.py [--check]")
    text = render()
    target = os.path.join(REPO_ROOT, FIXTURE)
    if check:
        try:
            with open(target, encoding="utf-8", newline="") as handle:
                current = handle.read()
        except OSError:
            fail("%s is missing; run scripts/contracts-extract-examples.py" % FIXTURE)
        if current != text:
            fail("%s is out of sync with %s; run scripts/contracts-extract-examples.py" % (FIXTURE, SOURCE))
        return 0
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    gaps = json.loads(text)["headerGaps"]
    if gaps:
        sys.stderr.write(
            "contracts-extract-examples: %d declared response header(s) have no example value "
            "(see headerGaps in %s)\n" % (len(gaps), FIXTURE)
        )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
