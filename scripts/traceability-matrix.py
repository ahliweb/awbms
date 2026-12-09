#!/usr/bin/env python3
"""Generate the AWBMS traceability matrix and the gate 9 queries (issue #125).

Gate 9 (cross-spec review, Definition of Ready, issue #124) is meant to run as
a query, not as a reading of eight documents. This script is that query: it
reads the PRD, the ERD, the authorisation matrix, the algorithm specification,
the threat model, the OpenAPI and AsyncAPI contracts and (when it exists) the
test strategy, and writes docs/specs/AWBMS-TRACEABILITY-MATRIX.md.

Usage (run with isolated mode, like the other repository scripts):

    python3 -I scripts/traceability-matrix.py           # rewrite the document
    python3 -I scripts/traceability-matrix.py --check   # fail if stale

Requires python3 with PyYAML and the standard library only. No network, no git
call, no clock: the output depends only on the source files and is
deterministic (stable order, UTF-8, one trailing newline). The script reports
the absence of a trace in the sources it reads; it never judges whether an
absence is legitimate.

It fails hard (exit 1, message on stderr) when a table or section it expects is
missing or malformed, instead of writing empty columns. The only legitimate
absence is the test strategy file, which is written by a separate issue.
"""

import os
import re
import sys

try:
    import yaml
except ImportError:
    sys.stderr.write("traceability-matrix: PyYAML is required (python3-yaml)\n")
    sys.exit(2)

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT = "docs/specs/AWBMS-TRACEABILITY-MATRIX.md"
REGEN = "python3 -I scripts/traceability-matrix.py"

PRD = "docs/product/AWBMS-PRD.md"
ERD = "docs/data/AWBMS-ERD-DATA-DICTIONARY.md"
AUTHZ = "docs/security/AWBMS-AUTHORIZATION-MATRIX.md"
ALGS = "docs/specs/AWBMS-ALGORITHM-SPECIFICATION.md"
THREATS = "docs/security/AWBMS-THREAT-MODEL.md"
OPENAPI = "contracts/awbms/openapi/awbms-api.openapi.yaml"
ASYNCAPI = "contracts/awbms/asyncapi/awbms-events.asyncapi.yaml"
TESTS = "docs/specs/AWBMS-TEST-STRATEGY.md"

METHODS = ("get", "put", "post", "delete", "options", "head", "patch", "trace")
CELL_LIMIT = 300

# Identifier prefixes and their digit widths. RC (retention class) is the ERD's
# own register and is checked as well, because the retention query depends on it.
WIDTH = {"REQ": 3, "CAP": 2, "TBL": 3, "ALG": 2, "THR": 3, "AZV": 2, "TST": 3, "RB": 2, "RC": 2}
DANGLING_PREFIXES = ("REQ", "CAP", "TBL", "ALG", "THR", "AZV", "RC")

KEY_RE = re.compile(r"^[a-z][a-z0-9_]*:[a-z][a-z0-9-]*\.[a-z0-9][a-z0-9.-]*$")
BARE_KEY_RE = re.compile(r"^[a-z][a-z0-9-]*\.[a-z0-9*][a-z0-9.*-]*$")


class Loader(yaml.SafeLoader):
    """SafeLoader that keeps unquoted timestamps as strings."""


Loader.yaml_implicit_resolvers = {
    key: [(tag, regexp) for tag, regexp in resolvers if tag != "tag:yaml.org,2002:timestamp"]
    for key, resolvers in yaml.SafeLoader.yaml_implicit_resolvers.items()
}


def fail(message):
    sys.stderr.write("traceability-matrix: %s\n" % message)
    sys.exit(1)


def expect(condition, message):
    if not condition:
        fail(message)


# --------------------------------------------------------------------- reading


def read_text(path):
    try:
        with open(os.path.join(REPO_ROOT, path), encoding="utf-8", newline="") as handle:
            return handle.read()
    except OSError:
        fail("cannot read %s" % path)


def exists(path):
    return os.path.isfile(os.path.join(REPO_ROOT, path))


HEADING_RE = re.compile(r"^(#{1,6})[ \t]+(.*?)[ \t]*#*[ \t]*$")


class Doc:
    """A Markdown file as numbered lines with fenced code blocks marked."""

    def __init__(self, path, text):
        self.path = path
        self.text = text
        self.lines = []  # (number, text)
        self.headings = []  # (index into lines, level, title)
        fence = False
        for number, line in enumerate(text.split("\n"), 1):
            if line.lstrip().startswith("```"):
                fence = not fence
                continue
            if fence:
                continue
            match = HEADING_RE.match(line)
            if match:
                self.headings.append((len(self.lines), len(match.group(1)), match.group(2)))
            self.lines.append((number, line))

    def section(self, title_re):
        """Lines of the first heading matching title_re, up to the next heading
        of the same or a higher level (sub-sections are included)."""
        pattern = re.compile(title_re)
        for position, (index, level, title) in enumerate(self.headings):
            if pattern.match(title):
                end = len(self.lines)
                for later_index, later_level, _ in self.headings[position + 1:]:
                    if later_level <= level:
                        end = later_index
                        break
                return self.lines[index + 1:end]
        fail("%s: section matching %r not found" % (self.path, title_re))

    def version(self):
        """The value of the header row 'Document version', or None."""
        for _, line in self.lines[:25]:
            match = re.match(r"^\|\s*Document version\s*\|\s*(.+?)\s*\|\s*$", line)
            if match:
                return match.group(1)
        return None


def split_row(line):
    """Cells of a Markdown table row, or None. A pipe inside a code span or
    escaped with a backslash does not split."""
    stripped = line.strip()
    if not stripped.startswith("|"):
        return None
    cells, current, tick, previous = [], [], False, ""
    for char in stripped[1:]:
        if char == "`":
            tick = not tick
        if char == "|" and not tick and previous != "\\":
            cells.append("".join(current).strip())
            current = []
        else:
            current.append(char)
        previous = char
    if "".join(current).strip():
        cells.append("".join(current).strip())
    return cells


def table_rows(lines):
    """Yield (number, cells) for every table row of the lines."""
    for number, line in lines:
        cells = split_row(line)
        if cells is not None:
            yield number, cells


def unquote(cell):
    return cell.strip().strip("`").strip()


# ----------------------------------------------------------------- identifiers


def ids_in(text, prefix):
    """Every identifier of the prefix in the text, in order, with ranges written
    as `X-001` to `X-004`, `X-001`…`X-004` or an en dash expanded."""
    width = WIDTH[prefix]
    pattern = re.compile(
        r"\b%s-(\d{%d})(?!\d)(?:[`\s]*(?:to|…|–)[`\s]*%s-(\d{%d})(?!\d))?" % (prefix, width, prefix, width)
    )
    found = []
    for match in pattern.finditer(text):
        first = int(match.group(1))
        last = int(match.group(2)) if match.group(2) else first
        expect(last >= first, "descending range %s in: %s" % (match.group(0), text[:80]))
        for number in range(first, last + 1):
            found.append("%s-%0*d" % (prefix, width, number))
    return found


def plain_ids(text, prefix):
    """Identifiers written out, without range expansion (for dangling checks)."""
    width = WIDTH[prefix]
    return re.findall(r"\b%s-\d{%d}(?!\d)" % (prefix, width), text)


def id_number(identifier):
    return int(identifier.rsplit("-", 1)[1])


def id_prefix(identifier):
    return identifier.rsplit("-", 1)[0]


# ----------------------------------------------------------------- PRD parsing


def parse_prd(doc):
    caps = {}
    for _, cells in table_rows(doc.section(r"^4\. Business capabilities$")):
        if re.fullmatch(r"`CAP-\d\d`", cells[0]):
            expect(len(cells) == 6, "%s: capability row has %d cells, expected 6: %s" % (PRD, len(cells), cells[0]))
            cap = unquote(cells[0])
            expect(cap not in caps, "%s: duplicate %s" % (PRD, cap))
            caps[cap] = {"name": unquote(cells[1]), "wave": cells[3], "tier": cells[4]}
    expect(caps, "%s: no CAP rows parsed from section 4" % PRD)

    reqs = {}
    scenarios = set()
    for _, cells in table_rows(doc.section(r"^5\. Requirements$")):
        if not re.fullmatch(r"`REQ-\d{3}`", cells[0]):
            continue
        req = unquote(cells[0])
        if len(cells) == 7:
            expect(req not in reqs, "%s: duplicate requirement %s" % (PRD, req))
            priority = cells[4]
            expect(
                priority in ("Must", "Should", "Could", "Won't"),
                "%s: %s has an unexpected priority %r" % (PRD, req, priority),
            )
            cap_cell = cells[3]
            reqs[req] = {
                "statement": cells[1],
                "persona": cells[2],
                "cap_cell": cap_cell,
                "caps": re.findall(r"CAP-\d\d", cap_cell),
                "platform": bool(re.search(r"\bPLT\b", cap_cell)),
                "priority": priority,
            }
        elif len(cells) == 2:
            scenarios.add(req)
        else:
            fail("%s: %s row has %d cells, expected 7 or 2" % (PRD, req, len(cells)))
    expect(reqs, "%s: no requirement rows parsed from section 5" % PRD)
    missing = sorted(set(reqs) - scenarios)
    expect(not missing, "%s: requirements without an acceptance row: %s" % (PRD, ", ".join(missing)))
    return caps, reqs


# ----------------------------------------------------------------- ERD parsing


def classification_state(cell):
    """('R', 'R?' or '') for one Cl cell: definite personal data, conditional or
    dynamic (may hold personal data), or none."""
    plain = cell.replace("`", "")
    tokens = re.findall(r"(?<![A-Za-z0-9_])([PICRS])\*?(?![A-Za-z0-9_])", plain)
    if not tokens and re.search(r"^\s*by\s|\bclass\b", plain):
        # The class follows the content: "by `value_class`", "highest content class".
        return "R?"
    expect(tokens, "%s: unreadable classification cell %r" % (ERD, cell))
    if "R" in tokens:
        return "R" if set(tokens) == {"R"} else "R?"
    return ""


def parse_erd(doc):
    rc_defs = set()
    for _, cells in table_rows(doc.section(r"^2\.3 Retention classes$")):
        if re.fullmatch(r"`RC-\d\d`", cells[0]):
            rc_defs.add(unquote(cells[0]))
    expect(rc_defs, "%s: no RC rows parsed from section 2.3" % ERD)

    summary = {}
    columns = {}
    current = None
    in_columns = False
    for number, line in doc.section(r"^5\. Data dictionary$"):
        heading = re.match(r"^####\s+`(TBL-\d{3})`\s+(\S+)", line)
        if heading:
            current = heading.group(1)
            expect(current not in columns, "%s: duplicate table block %s" % (ERD, current))
            columns[current] = {"name": heading.group(2), "cl": []}
            in_columns = False
            continue
        cells = split_row(line)
        if cells is None:
            in_columns = False
            continue
        if re.fullmatch(r"`TBL-\d{3}`", cells[0]):
            expect(len(cells) == 6, "%s:%d: summary row has %d cells, expected 6" % (ERD, number, len(cells)))
            tbl = unquote(cells[0])
            expect(tbl not in summary, "%s: %s listed twice in the section 5 summaries" % (ERD, tbl))
            summary[tbl] = {
                "name": unquote(cells[1]),
                "scope": unquote(cells[2]),
                "owner": unquote(cells[3]),
                "rc": re.findall(r"RC-\d\d", cells[4]),
            }
        elif current is not None and cells[0] == "Column":
            expect(cells[-1] == "Cl", "%s: column table of %s has no Cl column" % (ERD, current))
            in_columns = True
        elif current is not None and in_columns:
            if set("".join(cells)) <= set("-: "):
                continue
            expect(len(cells) == 5, "%s:%d: column row of %s has %d cells, expected 5" % (ERD, number, current, len(cells)))
            columns[current]["cl"].append((cells[0], classification_state(cells[4])))
    expect(summary, "%s: no table summary rows parsed from section 5" % ERD)
    expect(
        set(summary) == set(columns),
        "%s: summary rows and table blocks disagree: %s"
        % (ERD, ", ".join(sorted(set(summary) ^ set(columns)))),
    )
    for tbl, info in columns.items():
        expect(info["cl"], "%s: no classified column parsed for %s" % (ERD, tbl))
        expect(info["name"] == summary[tbl]["name"], "%s: name of %s differs between summary and block" % (ERD, tbl))

    # Section 7: table to CAP, REQ, PDI, THR.
    trace = []
    header_seen = False
    for _, cells in table_rows(doc.section(r"^7\. Traceability$")):
        if cells[0] == "TBL":
            expect(
                len(cells) == 6 and cells[1] == "CAP" and cells[2] == "REQ" and cells[3] == "PDI" and cells[4] == "THR",
                "%s: section 7 header is not TBL | CAP | REQ | PDI | THR | PRQ" % ERD,
            )
            header_seen = True
            continue
        if header_seen and re.search(r"TBL-\d{3}", cells[0]):
            expect(len(cells) == 6, "%s: section 7 row has %d cells, expected 6: %s" % (ERD, len(cells), cells[0]))
            trace.append(
                {
                    "tbl": ids_in(cells[0], "TBL"),
                    "req": ids_in(cells[2], "REQ"),
                    "pdi": re.findall(r"PDI-\d\d", cells[3]),
                    "thr": ids_in(cells[4], "THR"),
                }
            )
    expect(header_seen and trace, "%s: section 7 traceability table not parsed" % ERD)
    return rc_defs, summary, columns, trace


# -------------------------------------------------------------- matrix parsing


def parse_authz(doc):
    catalogue = {}  # full key -> flags
    header_seen = False
    for _, cells in table_rows(doc.section(r"^5\.1 Permission catalogue")):
        if cells[0].startswith("Module"):
            expect(len(cells) == 2 and cells[1] == "Keys", "%s: section 5.1 header is not Module | Keys" % AUTHZ)
            header_seen = True
            continue
        if header_seen and re.fullmatch(r"`[a-z_]+`", cells[0]):
            module = unquote(cells[0])
            # Parenthesised notes, for example (provisional, `OQ-01`), are not keys.
            found = re.findall(r"`([^`]+)`((?:\^[A-Z])*)", re.sub(r"\([^)]*\)", "", cells[1]))
            expect(found, "%s: no permission keys in the row of module %s" % (AUTHZ, module))
            for name, flags in found:
                expect(BARE_KEY_RE.match(name) is not None, "%s: malformed permission key %r" % (AUTHZ, name))
                full = "%s:%s" % (module, name)
                expect(full not in catalogue, "%s: duplicate permission key %s" % (AUTHZ, full))
                catalogue[full] = "".join(sorted(flags.replace("^", "")))
    expect(catalogue, "%s: no permission keys parsed from section 5.1" % AUTHZ)

    bare = {}
    for full in catalogue:
        bare.setdefault(full.split(":", 1)[1], []).append(full)

    def resolve(token):
        if "*" in token:
            pattern = re.compile("^" + re.escape(token).replace("\\*", ".*") + "$")
            return sorted(f for f in catalogue if pattern.match(f.split(":", 1)[1]))
        return sorted(bare.get(token, []))

    rb_keys = {}
    rb_unknown = {}
    header_seen = False
    for _, cells in table_rows(doc.section(r"^5\.2 Matrix$")):
        if cells[0] == "RB":
            header_seen = True
            continue
        if header_seen and re.fullmatch(r"`RB-\d\d`", cells[0]):
            rb = unquote(cells[0])
            expect(rb not in rb_keys, "%s: duplicate %s" % (AUTHZ, rb))
            keys, unknown = set(), []
            for token in re.findall(r"`([^`]+)`", cells[1]):
                if not BARE_KEY_RE.match(token):
                    continue
                resolved = resolve(token)
                if resolved:
                    keys.update(resolved)
                else:
                    unknown.append(token)
            rb_keys[rb] = sorted(keys)
            if unknown:
                rb_unknown[rb] = sorted(unknown)
    expect(rb_keys, "%s: no RB rows parsed from section 5.2" % AUTHZ)

    azv = {}
    header_seen = False
    for _, cells in table_rows(doc.section(r"^10\. Proposed negative test vectors$")):
        if cells[0] == "AZV":
            expect(len(cells) == 5 and cells[3] == "Traces to", "%s: section 10.2 header is not the expected vector table" % AUTHZ)
            header_seen = True
            continue
        if header_seen and re.fullmatch(r"`AZV-\d\d`", cells[0]):
            expect(len(cells) == 5, "%s: vector row has %d cells, expected 5: %s" % (AUTHZ, len(cells), cells[0]))
            vector = unquote(cells[0])
            expect(vector not in azv, "%s: duplicate %s" % (AUTHZ, vector))
            azv[vector] = {"req": ids_in(cells[3], "REQ"), "thr": ids_in(cells[3], "THR")}
    expect(azv, "%s: no AZV rows parsed from section 10.2" % AUTHZ)

    bundles = []
    rb_req = {}
    header_seen = False
    for _, cells in table_rows(doc.section(r"^11\. Traceability$")):
        if cells[0] == "Item":
            expect(
                len(cells) == 5 and cells[1] == "`REQ-`" and cells[2] == "`THR-`",
                "%s: section 11 header is not Item | REQ- | THR- | PRQ- | PPRQ-" % AUTHZ,
            )
            header_seen = True
            continue
        if header_seen:
            expect(len(cells) == 5, "%s: section 11 row has %d cells, expected 5: %s" % (AUTHZ, len(cells), cells[0]))
            reqs, thrs = ids_in(cells[1], "REQ"), ids_in(cells[2], "THR")
            bundles.append({"req": reqs, "thr": thrs})
            for rb in ids_in(cells[0], "RB"):
                rb_req.setdefault(rb, set()).update(reqs)
    expect(header_seen and bundles, "%s: section 11 traceability table not parsed" % AUTHZ)
    return catalogue, rb_keys, rb_unknown, azv, bundles, rb_req


# ------------------------------------------------------------ algorithm parsing


def parse_algs(doc):
    algs = {}
    lines = doc.section(r"^5\. Algorithms$")
    starts = [
        (index, re.match(r"^###\s+(ALG-\d\d)\s+(.*)$", line))
        for index, (_, line) in enumerate(lines)
    ]
    starts = [(index, match) for index, match in starts if match]
    expect(starts, "%s: no ALG headings found in section 5" % ALGS)
    for position, (index, match) in enumerate(starts):
        end = starts[position + 1][0] if position + 1 < len(starts) else len(lines)
        alg = match.group(1)
        expect(alg not in algs, "%s: duplicate %s" % (ALGS, alg))
        body = lines[index + 1:end]
        trace = [line for _, line in body if line.startswith("**Traceability.**")]
        expect(len(trace) == 1, "%s: %s has %d Traceability lines, expected 1" % (ALGS, alg, len(trace)))
        text = "\n".join(line for _, line in body)
        verification = sorted(set(re.findall(r"\b%s\.V\d+\b" % re.escape(alg), text)))
        algs[alg] = {
            "title": match.group(2).strip(),
            "req": ids_in(trace[0], "REQ"),
            "thr": ids_in(trace[0], "THR"),
            "tbl": ids_in(trace[0], "TBL"),
            "azv": ids_in(trace[0], "AZV"),
            "verification": verification,
        }
    return algs


# ----------------------------------------------------------- threat-model parsing


def parse_threats(doc):
    threats = {}
    header_seen = False
    for _, cells in table_rows(doc.section(r"^4\. Threat register$")):
        if cells[0] == "ID":
            expect(len(cells) == 10 and cells[7] == "Mitigation", "%s: threat register header changed" % THREATS)
            header_seen = True
            continue
        if re.fullmatch(r"`THR-\d{3}`", cells[0]):
            expect(header_seen, "%s: threat row before the register header" % THREATS)
            expect(len(cells) == 10, "%s: threat row has %d cells, expected 10: %s" % (THREATS, len(cells), cells[0]))
            thr = unquote(cells[0])
            expect(thr not in threats, "%s: duplicate %s" % (THREATS, thr))
            threats[thr] = {"mitigation_req": ids_in(cells[7], "REQ")}
    expect(threats, "%s: no THR rows parsed from section 4" % THREATS)
    return threats


# --------------------------------------------------------------- contract parsing


def load_yaml(path):
    try:
        return yaml.load(read_text(path), Loader=Loader)
    except yaml.YAMLError as error:
        fail("%s is not valid YAML: %s" % (path, error))


def as_list(value):
    return list(value) if isinstance(value, list) else []


def permission_values(raw):
    """The permission strings of an x-awbms-required-permission value."""
    if isinstance(raw, str):
        return [raw]
    if isinstance(raw, dict):
        return [value for value in raw.values() if isinstance(value, str)]
    if isinstance(raw, list):
        return [value for value in raw if isinstance(value, str)]
    return []


def parse_openapi(doc):
    expect(isinstance(doc, dict) and isinstance(doc.get("paths"), dict), "%s: no paths object" % OPENAPI)
    operations = {}
    for path in sorted(doc["paths"]):
        item = doc["paths"][path]
        expect(isinstance(item, dict), "%s: path %s is not an object" % (OPENAPI, path))
        for method in METHODS:
            op = item.get(method)
            if not isinstance(op, dict):
                continue
            where = "%s %s" % (method.upper(), path)
            op_id = op.get("operationId")
            expect(isinstance(op_id, str) and op_id, "%s: %s has no operationId" % (OPENAPI, where))
            expect(op_id not in operations, "%s: duplicate operationId %s" % (OPENAPI, op_id))
            trace = op.get("x-awbms-trace")
            expect(isinstance(trace, dict), "%s: %s has no x-awbms-trace" % (OPENAPI, where))
            for field in ("req", "alg", "cap"):
                expect(isinstance(trace.get(field), list), "%s: %s trace lacks the list %s" % (OPENAPI, where, field))
            raw_permission = op.get("x-awbms-required-permission")
            public = op.get("x-awbms-public")
            operations[op_id] = {
                "method": method.upper(),
                "path": path,
                "actor": str(op.get("x-awbms-actor", "")),
                "permission_raw": raw_permission,
                "permissions": permission_values(raw_permission),
                "public": public if isinstance(public, str) else None,
                "status": str(op.get("x-awbms-status", "")),
                "wave": str(op.get("x-awbms-wave", "")),
                "req": [str(v) for v in trace["req"]],
                "alg": [str(v) for v in trace["alg"]],
                "cap": [str(v) for v in trace["cap"]],
                "thr": [str(v) for v in as_list(trace.get("thr"))],
            }
    expect(operations, "%s: no operations parsed" % OPENAPI)
    return operations


def parse_asyncapi(doc):
    expect(isinstance(doc, dict), "%s: not a mapping" % ASYNCAPI)
    channels_raw, operations_raw = doc.get("channels"), doc.get("operations")
    expect(isinstance(channels_raw, dict) and channels_raw, "%s: no channels" % ASYNCAPI)
    expect(isinstance(operations_raw, dict) and operations_raw, "%s: no operations" % ASYNCAPI)
    channels = {}
    for name in sorted(channels_raw):
        channel = channels_raw[name]
        expect(isinstance(channel, dict) and isinstance(channel.get("address"), str), "%s: channel %s has no address" % (ASYNCAPI, name))
        trace = channel.get("x-awbms-trace")
        expect(isinstance(trace, dict), "%s: channel %s has no x-awbms-trace" % (ASYNCAPI, name))
        version = channel.get("x-awbms-schema-version")
        channels[name] = {
            "address": channel["address"],
            "version": version if isinstance(version, int) and not isinstance(version, bool) else None,
            "origin": str(channel.get("x-awbms-origin", "")),
            "req": [str(v) for v in as_list(trace.get("req"))],
            "alg": [str(v) for v in as_list(trace.get("alg"))],
            "producers": [],
            "consumers": [],
        }
    for name in sorted(operations_raw):
        op = operations_raw[name]
        expect(isinstance(op, dict), "%s: operation %s is not an object" % (ASYNCAPI, name))
        action = op.get("action")
        expect(action in ("send", "receive"), "%s: operation %s has action %r" % (ASYNCAPI, name, action))
        ref = (op.get("channel") or {}).get("$ref", "")
        match = re.fullmatch(r"#/channels/([A-Za-z0-9_]+)", ref)
        expect(match is not None and match.group(1) in channels, "%s: operation %s has an unresolved channel %r" % (ASYNCAPI, name, ref))
        channel = channels[match.group(1)]
        (channel["producers"] if action == "send" else channel["consumers"]).append(name)
        trace = op.get("x-awbms-trace")
        if isinstance(trace, dict):
            channel["req"] = channel["req"] + [str(v) for v in as_list(trace.get("req"))]
            channel["alg"] = channel["alg"] + [str(v) for v in as_list(trace.get("alg"))]
    return channels, len(operations_raw)


# ----------------------------------------------------------- test strategy parsing


def parse_tests():
    """TST rows of the test strategy, or None when the file does not exist."""
    if not exists(TESTS):
        return None, None
    doc = Doc(TESTS, read_text(TESTS))
    tests = {}
    for number, line in doc.lines:
        cells = split_row(line)
        if cells and len(cells) >= 2 and re.fullmatch(r"`TST-\d{3}`", cells[0]):
            tst = unquote(cells[0])
            expect(tst not in tests, "%s:%d: duplicate %s" % (TESTS, number, tst))
            tests[tst] = {"req": ids_in(cells[1], "REQ")}
    expect(tests, "%s exists but no TST row could be parsed (first cell `TST-nnn`, second cell the `REQ-nnn` list)" % TESTS)
    return doc, tests


# ------------------------------------------------------------------- collection


class Model:
    pass


def collect():
    model = Model()
    prd = Doc(PRD, read_text(PRD))
    erd = Doc(ERD, read_text(ERD))
    authz = Doc(AUTHZ, read_text(AUTHZ))
    algs = Doc(ALGS, read_text(ALGS))
    threats = Doc(THREATS, read_text(THREATS))
    openapi_raw = load_yaml(OPENAPI)
    asyncapi_raw = load_yaml(ASYNCAPI)
    tests_doc, tests = parse_tests()

    model.caps, model.reqs = parse_prd(prd)
    model.rc_defs, model.tables, model.columns, erd_trace = parse_erd(erd)
    model.erd_trace = erd_trace
    (model.catalogue, model.rb_keys, model.rb_unknown, model.azv, authz_bundles, rb_req) = parse_authz(authz)
    model.algs = parse_algs(algs)
    model.threats = parse_threats(threats)
    model.operations = parse_openapi(openapi_raw)
    model.channels, model.async_operation_count = parse_asyncapi(asyncapi_raw)
    model.tests = tests
    model.tests_present = tests is not None

    model.sources = [
        (PRD, prd.version() or "no version row in the header", "requirements, capabilities"),
        (ERD, erd.version() or "no version row in the header", "tables, classification, retention classes, table traces"),
        (AUTHZ, authz.version() or "no version row in the header", "permission catalogue, test vectors, traces"),
        (ALGS, algs.version() or "no version row in the header", "algorithms, verification obligations, traces"),
        (THREATS, threats.version() or "no version row in the header", "threat register and mitigation traces"),
        (OPENAPI, "info.version %s" % openapi_raw["info"]["version"], "operations"),
        (ASYNCAPI, "info.version %s" % asyncapi_raw["info"]["version"], "channels and operations"),
    ]
    if tests_doc is not None:
        model.sources.append((TESTS, tests_doc.version() or "no version row in the header", "test cases"))
    else:
        model.sources.append((TESTS, "not present", "test cases (the file is written by issue #126)"))

    texts = [prd.text, erd.text, authz.text, algs.text, threats.text, read_text(OPENAPI), read_text(ASYNCAPI)]
    paths = [PRD, ERD, AUTHZ, ALGS, THREATS, OPENAPI, ASYNCAPI]
    if tests_doc is not None:
        texts.append(tests_doc.text)
        paths.append(TESTS)
    model.scanned = list(zip(paths, texts))

    link_requirements(model, erd_trace, authz_bundles, rb_req)
    return model


def link_requirements(model, erd_trace, authz_bundles, rb_req):
    """Build, for every REQ, the set of items of each kind that a source row
    lists together with it. A link is a co-listing in one trace unit (a table
    row, an algorithm section, an operation, a channel, a vector); the
    threat register's Mitigation column is the one direct mitigation claim."""
    kinds = ("tbl", "perm", "permx", "op", "evt", "thr", "alg", "azv", "tst")
    links = {req: {kind: set() for kind in kinds} for req in model.reqs}
    direct_thr = {req: set() for req in model.reqs}

    def link(reqs, kind, items):
        for req in reqs:
            if req in links:
                links[req][kind].update(items)

    for row in erd_trace:
        link(row["req"], "tbl", row["tbl"])
        link(row["req"], "thr", row["thr"])
    for alg, info in model.algs.items():
        link(info["req"], "alg", [alg])
        link(info["req"], "tbl", info["tbl"])
        link(info["req"], "thr", info["thr"])
        link(info["req"], "azv", info["azv"])
    for vector, info in model.azv.items():
        link(info["req"], "azv", [vector])
        link(info["req"], "thr", info["thr"])
    for bundle in authz_bundles:
        link(bundle["req"], "thr", bundle["thr"])
    for rb, reqs in rb_req.items():
        link(reqs, "permx", model.rb_keys.get(rb, []))
    for thr, info in model.threats.items():
        link(info["mitigation_req"], "thr", [thr])
        for req in info["mitigation_req"]:
            if req in direct_thr:
                direct_thr[req].add(thr)
    for op_id, op in model.operations.items():
        link(op["req"], "op", [op_id])
        link(op["req"], "perm", [p for p in op["permissions"] if p != "self"])
        link(op["req"], "alg", op["alg"])
        link(op["req"], "thr", op["thr"])
    for channel in model.channels.values():
        link(channel["req"], "evt", [channel["address"]])
        link(channel["req"], "alg", channel["alg"])
    if model.tests_present:
        for tst, info in model.tests.items():
            link(info["req"], "tst", [tst])
    model.links = links
    model.direct_thr = direct_thr


# --------------------------------------------------------------------- rendering


def code(item):
    return "`%s`" % item


def compress(items):
    """Backticked, sorted identifiers; runs of three or more of one prefix with
    consecutive numbers are written as `X-001` to `X-004`."""
    items = sorted(set(items))
    out, index = [], 0
    while index < len(items):
        end = index
        while (
            end + 1 < len(items)
            and re.fullmatch(r"[A-Z]+-\d+", items[end + 1])
            and re.fullmatch(r"[A-Z]+-\d+", items[end])
            and id_prefix(items[end + 1]) == id_prefix(items[end])
            and id_number(items[end + 1]) == id_number(items[end]) + 1
        ):
            end += 1
        if end - index >= 2:
            out.append("%s to %s" % (code(items[index]), code(items[end])))
        else:
            out.extend(code(item) for item in items[index:end + 1])
        index = end + 1
    return ", ".join(out)


def count_and_list(items):
    items = sorted(set(items))
    if not items:
        return "**0** — none"
    return "**%d** — %s" % (len(items), compress(items))


def examples(items, limit=3):
    """Cell text: the count and the first few items (the complete list lives in
    the reverse index)."""
    items = sorted(set(items))
    if not items:
        return "—"
    shown = items[:limit]
    text = "%d: %s%s" % (len(items), ", ".join(code(i) for i in shown), ", …" if len(items) > limit else "")
    while len(text) > CELL_LIMIT - 20 and len(shown) > 1:
        shown = shown[:-1]
        text = "%d: %s, …" % (len(items), ", ".join(code(i) for i in shown))
    return text


def slug(title):
    text = re.sub(r"[^a-z0-9 _-]", "", title.lower())
    return text.replace(" ", "-")


def render(model):
    reqs = sorted(model.reqs)
    caps = sorted(model.caps)
    tables = sorted(model.tables)
    algs = sorted(model.algs)
    threats = sorted(model.threats)
    azv = sorted(model.azv)
    ops = sorted(model.operations, key=lambda o: (model.operations[o]["path"], METHODS.index(model.operations[o]["method"].lower())))
    channels = sorted(model.channels, key=lambda c: model.channels[c]["address"])
    links = model.links
    out = []
    headings = []

    def h2(title):
        headings.append(title)
        out.append("\n## %s\n" % title)

    # ---- derived facts -------------------------------------------------
    used_perms = {p for op in model.operations.values() for p in op["permissions"] if p != "self"}
    priorities = {}
    for r in reqs:
        priorities[model.reqs[r]["priority"]] = priorities.get(model.reqs[r]["priority"], 0) + 1

    def req_missing(kind):
        return [r for r in reqs if not links[r][kind]]

    # personal data per table
    personal = {}
    for tbl in tables:
        states = {state for _, state in model.columns[tbl]["cl"] if state}
        if states:
            personal[tbl] = "R" if "R" in states else "R?"
    erd_pdi = {tbl: set() for tbl in tables}
    for row in model.erd_trace:
        for tbl in row["tbl"]:
            erd_pdi.setdefault(tbl, set()).update(row["pdi"])

    # ---- header --------------------------------------------------------
    out.append("# AWBMS Traceability Matrix\n")
    out.append("| Field | Value |")
    out.append("|---|---|")
    out.append("| Status | **GENERATED — input to gate 9 (#124); decides nothing.** Never edited by hand |")
    out.append("| Tracker | [#125](https://github.com/ahliweb/awbms/issues/125) |")
    out.append("| Generated by | `%s` (check: `%s --check`, which is check 12 of `scripts/check-docs.sh`) |" % (REGEN, REGEN))
    out.append("| Sources | The files of [section 2](#2-sources), with the version each one states in its header |")
    out.append("| Implementation | **Blocked until gate 9.** This document is a query result over specifications and authorises no code |")
    out.append("")
    out.append("## Contents\n")
    contents_at = len(out)
    out.append("")

    # ---- 1 how to read -------------------------------------------------
    h2("1. How to read this document")
    out.append(
        "This file is the output of one script run over the committed specifications. It is regenerated, never edited: "
        "a change to a source is followed by `%s`, and `scripts/check-docs.sh` fails while the two disagree. "
        "Gate 9 (cross-spec review, Definition of Ready) is meant to be run as a query over a traceability matrix, not as a reading of eight documents; "
        "section 4 is that query and section 5 the matrix it runs over.\n" % REGEN
    )
    out.append("**What the script does and does not do.**\n")
    out.append("- It reports where a trace is **absent from the sources it reads**. It does not judge whether an absence is legitimate: a requirement that is behaviour and owns no table, or an operation that is public, is listed like any other. Judgement stays with the reviewers of gate 9.")
    out.append("- Every number and list below is a mechanical fact about the files of section 2 at the versions stated there. Nothing here is a requirement, a decision or an approval, and no register, ADR or gate is changed by this file.")
    out.append("- A **link** between a requirement and an item exists when one trace unit of a source lists both: a row of the ERD traceability table, one algorithm's Traceability line, one operation or channel of a contract, one test vector row, one row of the authorisation matrix traceability table, or the threat register's Mitigation column. For threats, tables and algorithms the units list several requirements together, so a link means *co-listed by a source*, not *proved sufficient*. The threat register's Mitigation column is the one place that states a threat is mitigated by a requirement; section 4.3 reports that narrower reading separately.")
    out.append("- Permission links come from two places and are kept apart. The matrix column and the first permission list of section 4.3 use the operations of the OpenAPI contract (an operation's trace and its permission keys). The RBAC matrix gives a second, coarser relation: a row's permission keys related to requirements through the matrix traceability table, which groups several rows and several requirements together; it is reported in the second permission list of section 4.3 and in section 6.2. A bare key written in the RBAC matrix that exists in more than one module is related to each module that declares it.")
    out.append("- Event links come from the AsyncAPI channel and its send and receive operations.\n")
    out.append("**Identifiers.** The PRD (section 12) names the derived identifiers `UI-`, `PERM-`, `API-` and `EVT-` as if later steps would allocate them. Steps 4, 6 and 8 did not allocate them, so this matrix uses the **natural keys** the sources actually carry:\n")
    out.append("| PRD placeholder | Natural key used here | Source |")
    out.append("|---|---|---|")
    out.append("| `PERM-` | permission key `module:resource.action` | RBAC matrix section 5.1 and `x-awbms-required-permission` |")
    out.append("| `API-` | `operationId` | OpenAPI contract |")
    out.append("| `EVT-` | event name (the AsyncAPI channel address) | AsyncAPI contract |")
    out.append("| `UI-` | **not applicable**: no AWBMS-owned screen exists in v1, every slice is contract-only | [ADR-0013](../adr/0013-pd-03-v1-slices-are-contract-only.md) |")
    out.append("")
    out.append("`TBL-`, `THR-`, `ALG-`, `AZV-` (authorisation vectors) and `TST-` keep their identifiers. The PRD placeholder table is in [PRD section 12](../product/AWBMS-PRD.md#12-traceability).\n")
    out.append("**Limits.**\n")
    out.append("- Table cells of the matrix show a count and a few examples; the complete lists are in the reverse indexes of section 6.")
    out.append("- Range notation in the sources (`X-001` to `X-004`, `X-001`…`X-004`) is expanded. Shorthand without the prefix on the second identifier (for example `TBL-018`, `026`) is not, and only the first identifier is read.")
    out.append("- The ERD records data classification per column and the retention class per table; its proposed per-table data-subject-right values (ERD section 15) are not parsed (see section 4.6).")
    out.append("- The test strategy is %s." % (
        "read: its `TST-nnn` rows (first cell the identifier, second cell the `REQ-nnn` list) are linked" if model.tests_present
        else "**not present** in the repository at generation: the `TST` column is empty and every requirement is reported as having no test case. That is a legitimate state until issue #126 lands, and it changes the moment the file exists"))
    out.append("")

    # ---- 2 sources -----------------------------------------------------
    h2("2. Sources")
    out.append("| Source | Version stated by the source | Read for |")
    out.append("|---|---|---|")
    for path, version, purpose in model.sources:
        out.append("| `%s` | %s | %s |" % (path, version, purpose))
    out.append("")

    # ---- 3 totals ------------------------------------------------------
    h2("3. Totals")
    perm_keys_all = sorted(set(model.catalogue) | used_perms)
    out.append("| Object | Parsed | From |")
    out.append("|---|---|---|")
    out.append("| Requirements `REQ-` | %d (%s) | PRD section 5; %s |" % (len(reqs), ", ".join("%s %d" % (k, priorities[k]) for k in sorted(priorities)), "range %s to %s" % (code(reqs[0]), code(reqs[-1]))))
    out.append("| Capabilities `CAP-` | %d | PRD section 4 |" % len(caps))
    out.append("| Tables `TBL-` | %d | ERD section 5 |" % len(tables))
    out.append("| Permission keys | %d in the catalogue; %d distinct keys used by operations | RBAC matrix section 5.1; OpenAPI |" % (len(model.catalogue), len(used_perms)))
    out.append("| Authorisation vectors `AZV-` | %d | RBAC matrix section 10.2 |" % len(azv))
    out.append("| Algorithms `ALG-` | %d, with %d verification obligations `ALG-nn.Vk` | Algorithm specification section 5 |" % (len(algs), sum(len(model.algs[a]["verification"]) for a in algs)))
    out.append("| Threats `THR-` | %d | Threat model section 4 |" % len(threats))
    out.append("| HTTP operations | %d (%d with a permission marker, %d public) | OpenAPI |" % (
        len(model.operations),
        sum(1 for o in model.operations.values() if o["permissions"]),
        sum(1 for o in model.operations.values() if o["public"] is not None)))
    out.append("| Event channels | %d, with %d send and %d receive operations | AsyncAPI |" % (
        len(channels),
        sum(len(c["producers"]) for c in model.channels.values()),
        sum(len(c["consumers"]) for c in model.channels.values())))
    out.append("| Test cases `TST-` | %s | Test strategy |" % (str(len(model.tests)) if model.tests_present else "0 (file not present)"))
    out.append("")

    # ---- 4 queries -----------------------------------------------------
    h2("4. Gate 9 queries")
    out.append("Each result gives a count and the explicit list, or `none`.\n")

    def h3(title):
        headings.append("  " + title)
        out.append("\n### %s\n" % title)

    h3("4.1 Capability parentage")
    no_cap = [r for r in reqs if not model.reqs[r]["caps"] and not model.reqs[r]["platform"]]
    plt = [r for r in reqs if model.reqs[r]["platform"]]
    ref_caps = sorted({c for r in reqs for c in model.reqs[r]["caps"]})
    undefined_caps = [c for c in ref_caps if c not in model.caps]
    unused_caps = [c for c in caps if not any(c in model.reqs[r]["caps"] for r in reqs)]
    out.append("- Requirements with no `CAP-` and not marked platform-wide: %s" % count_and_list(no_cap))
    out.append("- Requirements marked platform-wide (`PLT`, declared in PRD section 4 as belonging to no single capability; reported, not counted as missing): %s" % count_and_list(plt))
    out.append("- Capabilities referenced by a requirement but not defined in PRD section 4: %s" % count_and_list(undefined_caps))
    out.append("- Capabilities defined in PRD section 4 that no requirement names: %s" % count_and_list(unused_caps))

    h3("4.2 Test coverage")
    if not model.tests_present:
        out.append("The test strategy is not present, so no requirement has a test case.\n")
    no_tst = req_missing("tst")
    out.append("- `Must` requirements with no `TST-`: %s" % count_and_list([r for r in no_tst if model.reqs[r]["priority"] == "Must"]))
    out.append("- All requirements with no `TST-`: %s" % count_and_list(no_tst))

    h3("4.3 Requirements without a trace")
    out.append("Each list is the requirements with no item of that kind in any source of section 2.\n")
    for label, kind in (
        ("No table (`TBL-`)", "tbl"),
        ("No permission key on any operation of the contract", "perm"),
        ("No operation", "op"),
        ("No event", "evt"),
        ("No algorithm (`ALG-`)", "alg"),
        ("No threat (`THR-`)", "thr"),
    ):
        out.append("- %s: %s" % (label, count_and_list(req_missing(kind))))
    public_only = [
        r
        for r in req_missing("perm")
        if links[r]["op"] and all(model.operations[o]["public"] is not None for o in links[r]["op"])
    ]
    out.append("- Of those, requirements whose operations are all public (`x-awbms-public` replaces the permission key): %s" % count_and_list(public_only))
    no_perm_anywhere = [r for r in reqs if not links[r]["perm"] and not links[r]["permx"]]
    out.append("- No permission key on any operation and none related through the RBAC matrix traceability table either (section 1 explains the two sources): %s" % count_and_list(no_perm_anywhere))
    no_direct = [r for r in reqs if not model.direct_thr[r]]
    out.append("- Narrower reading of the threat list: no threat names the requirement in its Mitigation column of the threat register: %s" % count_and_list(no_direct))
    out.append("- Information: no authorisation vector (`AZV-`) names the requirement: %s" % count_and_list(req_missing("azv")))

    h3("4.4 Operations and permission keys")
    no_marker = [o for o in ops if not model.operations[o]["permissions"] and model.operations[o]["public"] is None]
    bad_keys = sorted(
        {
            "%s (%s)" % (value, o)
            for o in ops
            for value in model.operations[o]["permissions"]
            if value != "self" and value not in model.catalogue
        }
    )
    unused = [k for k in sorted(model.catalogue) if k not in used_perms]
    out.append("- Operations with neither `x-awbms-required-permission` nor `x-awbms-public`: %s" % count_and_list(no_marker))
    out.append("- Permission keys used by an operation but not defined in the RBAC matrix catalogue (the literal `self` is the own-resource rule, not a key, and is excluded): %s" % ("**%d** — %s" % (len(bad_keys), ", ".join(code(k) for k in bad_keys)) if bad_keys else "**0** — none"))
    flagged = ["%s%s" % (code(k), (" (^%s)" % model.catalogue[k]) if model.catalogue[k] else "") for k in unused]
    out.append("- Permission keys in the RBAC matrix catalogue that no operation uses (flags: P privileged, S platform-scope, H high-impact, M machine-eligible): %s" % ("**%d** — %s" % (len(unused), ", ".join(flagged)) if unused else "**0** — none"))
    unknown_rb = ["%s: %s" % (code(rb), ", ".join(code(t) for t in model.rb_unknown[rb])) for rb in sorted(model.rb_unknown)]
    out.append("- RBAC matrix rows (section 5.2) citing a permission key absent from the catalogue: %s" % ("**%d** — %s" % (len(unknown_rb), "; ".join(unknown_rb)) if unknown_rb else "**0** — none"))
    out.append("- Information: operations whose permission is the literal `self`: %s" % count_and_list([o for o in ops if "self" in model.operations[o]["permissions"]]))
    out.append("- Information: public operations (`x-awbms-public`): **%d**" % sum(1 for o in model.operations.values() if o["public"] is not None))

    h3("4.5 Event channels")
    no_producer = [model.channels[c]["address"] for c in channels if not model.channels[c]["producers"]]
    no_consumer = [model.channels[c]["address"] for c in channels if not model.channels[c]["consumers"]]
    no_version = [model.channels[c]["address"] for c in channels if model.channels[c]["version"] is None]
    for label, items in (
        ("Channels with no producer (`send` operation)", no_producer),
        ("Channels with no consumer (`receive` operation)", no_consumer),
        ("Channels with no `x-awbms-schema-version`", no_version),
    ):
        out.append("- %s: %s" % (label, ("**%d** — %s" % (len(items), ", ".join(code(i) for i in sorted(items)))) if items else "**0** — none"))

    h3("4.6 Personal data, retention and data-subject rights")
    out.append("A table holds personal data when at least one of its columns has the ERD class `R` (restricted-personal). A column whose class is conditional or dynamic (for example `P*` with a note that it is `R` for an individual, or the class chosen by a `value_class` column) makes the table *possible* (`R?`).\n")
    definite = [t for t in tables if personal.get(t) == "R"]
    possible = [t for t in tables if personal.get(t) == "R?"]
    out.append("- Tables with at least one `R` column: %s" % count_and_list(definite))
    out.append("- Tables with a conditional or dynamic class that may hold `R` data and no definite `R` column: %s" % count_and_list(possible))
    both = sorted(set(definite) | set(possible))
    no_rc = [t for t in both if not model.tables[t]["rc"]]
    rc00 = [t for t in both if model.tables[t]["rc"] and set(model.tables[t]["rc"]) <= {"RC-00"}]
    out.append("- Of those, tables with no retention class (`RC-`) in the ERD section 5 summary: %s" % count_and_list(no_rc))
    out.append("- Of those, tables whose only retention class is `RC-00` (no ordinary purge): %s" % count_and_list(rc00))
    undefined_rc = sorted({rc for t in tables for rc in model.tables[t]["rc"] if rc not in model.rc_defs})
    out.append("- Retention classes named by a table but not defined in ERD section 2.3: %s" % count_and_list(undefined_rc))
    no_pdi = [t for t in both if not erd_pdi.get(t)]
    out.append("- Of those, tables with no personal-data inventory row (`PDI-`) in the ERD section 7 trace: %s" % count_and_list(no_pdi))
    out.append("")
    out.append(
        "**Limit.** The data-subject-right values per table (erasure, export, correction, restriction, hold) are proposed in ERD section 15 and become "
        "the `erasure_behaviour`, `export_behaviour` and `legal_hold_behaviour` fields of the runtime rows of `TBL-040` once module descriptors carry them "
        "(`REQ-040`). This query does not parse ERD section 15, so it does not evaluate whether every table above has a row there. "
        "The `PDI-` line above is a different thing (the privacy inventory trace) and is not a rights path. "
        "The tables that need a descriptor row with a rights behaviour are the ones listed in the first two lines of this section."
    )

    h3("4.7 Dangling identifiers")
    out.append("An identifier is dangling when a source reads it but its register has no row: `REQ-` and `CAP-` against the PRD, `TBL-` and `RC-` against the ERD, `ALG-` against the algorithm specification, `THR-` against the threat register and `AZV-` against the RBAC matrix section 10.2. Every source of section 2 is scanned in full; a range is checked at its written ends.\n")
    registers = {
        "REQ": set(model.reqs),
        "CAP": set(model.caps),
        "TBL": set(model.tables),
        "RC": set(model.rc_defs),
        "ALG": set(model.algs),
        "THR": set(model.threats),
        "AZV": set(model.azv),
    }
    dangling_total = 0
    dangling_lines = []
    for path, text in model.scanned:
        found = {}
        for prefix in DANGLING_PREFIXES:
            for identifier in plain_ids(text, prefix):
                if identifier not in registers[prefix]:
                    found[identifier] = found.get(identifier, 0) + 1
        if found:
            dangling_total += len(found)
            dangling_lines.append(
                "  - `%s`: %s" % (path, ", ".join("%s (%d×)" % (code(i), found[i]) for i in sorted(found)))
            )
    out.append("- Dangling identifiers: **%d**%s" % (dangling_total, " — none" if dangling_total == 0 else ""))
    out.extend(dangling_lines)

    h3("4.8 Test cases without a parent requirement")
    if not model.tests_present:
        out.append("Not evaluated: the test strategy is not present.")
    else:
        orphan = [t for t in sorted(model.tests) if not model.tests[t]["req"]]
        unknown = sorted(
            "%s: %s" % (code(t), ", ".join(code(r) for r in sorted(set(model.tests[t]["req"]) - set(model.reqs))))
            for t in model.tests
            if set(model.tests[t]["req"]) - set(model.reqs)
        )
        out.append("- Test cases with no `REQ-`: %s" % count_and_list(orphan))
        out.append("- Test cases naming a `REQ-` that does not exist: %s" % ("**%d** — %s" % (len(unknown), "; ".join(unknown)) if unknown else "**0** — none"))

    # ---- 5 matrix ------------------------------------------------------
    h2("5. Requirement matrix")
    out.append("One row per requirement. Each cell is a count and the first few items; the complete lists are in section 6. `PLT` is a platform-wide requirement.\n")
    out.append("| REQ | Pri | CAP | TBL | Permission | Operation | Event | THR | ALG | AZV | TST |")
    out.append("|---|---|---|---|---|---|---|---|---|---|---|")
    for r in reqs:
        info = model.reqs[r]
        cap_text = ", ".join(code(c) for c in info["caps"]) + (", PLT" if info["platform"] and info["caps"] else ("PLT" if info["platform"] else ""))
        row = [
            code(r),
            info["priority"],
            cap_text or "—",
            examples(links[r]["tbl"]),
            examples(links[r]["perm"]),
            examples(links[r]["op"]),
            examples(links[r]["evt"]),
            examples(links[r]["thr"]),
            examples(links[r]["alg"]),
            examples(links[r]["azv"]),
            examples(links[r]["tst"]),
        ]
        for cell in row:
            expect(len(cell) <= CELL_LIMIT, "matrix cell of %s exceeds %d characters" % (r, CELL_LIMIT))
        out.append("| " + " | ".join(row) + " |")

    # ---- 6 reverse indexes ---------------------------------------------
    h2("6. Reverse indexes")
    out.append("Each entry lists the requirements that the sources link to the item; `none` when there is no link. These are the complete lists behind the matrix cells.\n")

    def reqs_of(kind, item):
        return sorted(r for r in reqs if item in links[r][kind])

    def reverse_line(label, kind, item, extra=""):
        found = reqs_of(kind, item)
        return "- %s%s — %s" % (label, extra, compress(found) if found else "none")

    h3("6.1 Tables")
    for t in tables:
        flag = {"R": "; personal data", "R?": "; may hold personal data"}.get(personal.get(t, ""), "")
        rc = ", ".join(model.tables[t]["rc"]) or "no RC"
        out.append(reverse_line("%s `%s`" % (code(t), model.tables[t]["name"]), "tbl", t, " (%s%s)" % (rc, flag)))

    h3("6.2 Permission keys")
    for k in perm_keys_all:
        flags = model.catalogue.get(k)
        ops_using = sorted(o for o in ops if k in model.operations[o]["permissions"])
        tag = "not in the catalogue" if flags is None else (("flags ^%s" % flags) if flags else "no flags")
        found = reqs_of("perm", k)
        found_matrix = reqs_of("permx", k)
        out.append(
            "- %s (%s; %d operation%s) — via operations: %s; via the RBAC matrix: %s"
            % (code(k), tag, len(ops_using), "" if len(ops_using) == 1 else "s", compress(found) if found else "none", compress(found_matrix) if found_matrix else "none")
        )

    h3("6.3 Operations")
    for o in ops:
        info = model.operations[o]
        if info["public"] is not None:
            access = "public `%s`" % info["public"]
        elif info["permissions"]:
            access = ", ".join(code(p) for p in info["permissions"])
        else:
            access = "no permission marker"
        found = reqs_of("op", o)
        out.append(
            "- %s `%s %s` (%s; status %s, wave %s) — %s"
            % (code(o), info["method"], info["path"], access, info["status"], info["wave"], compress(found) if found else "none")
        )

    h3("6.4 Events")
    for c in channels:
        info = model.channels[c]
        found = reqs_of("evt", info["address"])
        out.append(
            "- %s (schema version %s, origin %s; %d producer%s, %d consumer%s) — %s"
            % (
                code(info["address"]),
                info["version"] if info["version"] is not None else "missing",
                info["origin"] or "unstated",
                len(info["producers"]),
                "" if len(info["producers"]) == 1 else "s",
                len(info["consumers"]),
                "" if len(info["consumers"]) == 1 else "s",
                compress(found) if found else "none",
            )
        )

    h3("6.5 Threats")
    for t in threats:
        found = reqs_of("thr", t)
        direct = sorted(model.threats[t]["mitigation_req"])
        out.append(
            "- %s — %s%s" % (code(t), compress(found) if found else "none", "" if direct else " (no requirement in its Mitigation column)")
        )

    h3("6.6 Algorithms")
    for a in algs:
        found = reqs_of("alg", a)
        count = len(model.algs[a]["verification"])
        out.append("- %s %s (%d verification obligation%s) — %s" % (code(a), model.algs[a]["title"], count, "" if count == 1 else "s", compress(found) if found else "none"))

    h3("6.7 Authorisation vectors")
    for v in azv:
        found = reqs_of("azv", v)
        out.append("- %s — %s" % (code(v), compress(found) if found else "none"))

    h3("6.8 Test cases")
    if not model.tests_present:
        out.append("The test strategy is not present.")
    else:
        for t in sorted(model.tests):
            found = sorted(model.tests[t]["req"])
            out.append("- %s — %s" % (code(t), compress(found) if found else "none"))

    # ---- contents ------------------------------------------------------
    toc = []
    number = 0
    for title in headings:
        if title.startswith("  "):
            continue
        number += 1
        toc.append("%d. [%s](#%s)" % (number, re.sub(r"^\d+\.\s+", "", title), slug(title)))
    out[contents_at:contents_at] = toc

    text = "\n".join(out).replace("\n\n\n", "\n\n")
    return text.rstrip("\n") + "\n"


# -------------------------------------------------------------------------- main


def main(argv):
    check = argv[1:] == ["--check"]
    if argv[1:] and not check:
        fail("usage: traceability-matrix.py [--check]")
    model = collect()
    text = render(model)
    target = os.path.join(REPO_ROOT, OUTPUT)
    if check:
        try:
            with open(target, encoding="utf-8", newline="") as handle:
                current = handle.read()
        except OSError:
            fail("%s is missing; run %s" % (OUTPUT, REGEN))
        if current != text:
            fail("%s is out of sync with its sources; run %s" % (OUTPUT, REGEN))
        return 0
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
