---
bump: patch
type: changed
component: dependencies
---

Bump Bun in the keamanan CI leg from 1.4.4 to 1.4.5

Bun is only the runtime of the SAST tooling in `.github/workflows/keamanan.yml`; this repository has no `package.json` or `bun.lock`. The Bun 1.3.14 pins in `verification.yml` (VG-01 live-DB job) and `vg01-freeze.yml` are intentionally unchanged: they install the pinned AWCMS baseline (`packageManager: bun@1.3.14`) with `--frozen-lockfile` and are recorded in the frozen VG-01 provenance (`contracts/legacy/awcms/frozen/provenance.json`, ADR-0007).
