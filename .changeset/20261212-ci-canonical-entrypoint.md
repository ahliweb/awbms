---
bump: patch
type: changed
component: ci
---

Add canonical CI entrypoint scripts/ci.sh shared by local runs and verification.yml

The Rust, PostgreSQL, cargo-deny and cargo-audit steps now live in one script that the workflow calls, so local and hosted runs use a single path. Toolchain pin, --locked flags, tool version pins and the PostgreSQL service are unchanged; no check is weakened. Refs #141.
