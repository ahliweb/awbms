#!/usr/bin/env python3
"""Extract the OpenAPI response examples into the committed mock fixture.

The example-replay mock in crates/verification (ADR-0018 group A2) reads
contracts/awbms/mock/examples.json. This script generates that file from
contracts/awbms/openapi/awbms-api.openapi.yaml so the fixture can never be
edited by hand without the documentation gate noticing.

Usage (run with isolated mode, like the other repository scripts):

    python3 -I scripts/contracts-extract-examples.py           # rewrite fixture
    python3 -I scripts/contracts-extract-examples.py --check   # fail if stale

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


def extract(doc):
    operations = []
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
                for content_type, media in response.get("content", {}).items():
                    for name, value in media_examples(doc, "%s %s" % (where, status), media):
                        examples.append(
                            {
                                "body": value,
                                "contentType": content_type,
                                "name": name,
                                "status": int(status),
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
    return {
        "notFound": {"body": fallback[0][1], "status": 404},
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
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
