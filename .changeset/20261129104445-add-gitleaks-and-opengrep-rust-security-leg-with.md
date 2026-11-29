---
bump: minor
type: security
component: ci
---

Add gitleaks and OpenGrep (Rust) security leg without CodeQL (issue 73)

New workflow `keamanan.yml` (check `keamanan / sast-rahasia-dependensi`): gitleaks 8.30.1 over the commit range and OpenGrep v2.1.0 with copied opengrep-rules (`rust/`, `yaml/github-actions/`) plus local rules, gated on new ERROR findings outside `tools/ci/sast/baseline.json` (empty at adoption). No CodeQL, no SARIF. Dependency audit stays in `verification.yml` (`cargo audit`, `cargo deny`). Making the check required in the `main-baseline` ruleset is an owner action. Closes #73
