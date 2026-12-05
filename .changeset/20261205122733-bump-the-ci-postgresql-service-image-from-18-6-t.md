---
bump: patch
type: security
component: dependencies
---

Bump the CI PostgreSQL service image from 18.6 to 18.7 (security release with index-corruption fixes)

PostgreSQL 18.7 (2026-11-12) fixes dozens of CVEs and index corruption. The `postgres` service image of `verification.yml` (two jobs) and `vg01-freeze.yml`, and the `postgres` field written into the provenance heredoc of the next VG-01 freeze, move to 18.7. Same major; no dump/restore. The committed VG-01 evidence is not refreshed: `contracts/legacy/awcms/frozen/**` (including `provenance.json`), `manifest.json` `verifiedLiveSummary.postgres` and the dated VG-03/VG-04 evidence keep recording the 18.6 server that produced them. Release notes: https://www.postgresql.org/docs/release/18.7/
