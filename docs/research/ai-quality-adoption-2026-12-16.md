# AI output quality and external concept adoption

## Document control

- **Version:** v1.0.1
- **Updated:** 2026-12-16
- **Status:** RESEARCH / PROPOSED. Not an ADR, verification gate, requirement or implementation approval.
- **Tracker:** [#147](https://github.com/ahliweb/awbms/issues/147)
- **Claim labels:** `[F]` is verified against this repository; `[C]` is an assertion about an external source, checked 2026-12-16. No decision or gate relies on the `[C]` claims below, so no register entry is created for them (maintainer to confirm this reading of CONTRIBUTING).

## Scope and status

AWBMS is a Rust-native backend platform at the architecture-specification stage; there is no application code, HTTP surface or migration yet `[F]`. This profile applies to specifications, contracts and documents, and to the Rust verification spike. It is a documentation proposal only: it adopts nothing and imports no upstream code, dependency, script or runtime behavior. Follow repository AGENTS.md and existing ADRs. This document is self-contained: it neither depends on nor grants any procedure or permission outside this repository.

## Applicable checks

Apply API and security review to the specifications and contracts (OpenAPI, AsyncAPI, ERD, ALG- algorithms): tenant isolation with FORCE RLS, authorization, idempotency, input validation, and the negative tests the test strategy already lists. Use anti-slop concepts only for public docs or comments, not backend styling.

- Before work: identify task, evidence, existing design/architecture and authorization. For UI without approved direction, label as draft; do not impose generic visual rules or introduce an alternate stack.
- For applicable UI/copy: verify actual behavior, truthful content, meaningful visual hierarchy, keyboard and accessibility, responsive layouts, permission/error/loading states. For code comments preserve rationale, invariants, legal notices and safety constraints; do not edit executable code in comment-only reviews.
- For applicable API/cloud: verify contract, input validation, authorization, data isolation, retries/timeouts, secret handling and negative tests using approved tools. No new runtime or provider without approval.
- For reference analysis, use abstract patterns and original assets; no cloning protected expression. No unapproved external data, paid compute or vendor installers.

## Evidence gate

Report PASS / FAIL / NOT RUN / N/A per applicable check with requirement, command or artifact, environment, severity and remediation. N/A requires rationale. Required FAIL/NOT RUN blocks readiness. Run repo-native lint/build/tests and relevant visual, accessibility, security or contract tests; never weaken existing checks. Independent review and required CI precede merge; no auto-approval or production deployment.

Future implementation remains subject to this repository's Gate 9 (Definition of Ready) and Gate 15 (Go/No-Go) of product development flow v2.0.0 (ADR-0004), the VG-nn register in `docs/architecture/AWBMS-STAGE-1-GATES.md`, and CODEOWNERS review. This document approves no gate and records no UAT or legal authorization.

## Public references and licensing

Concept-only adoption; nothing imported.

- [C] Anti-Slop (https://github.com/miqdadbadjuber/anti-slop), MIT, Copyright (c) 2026 Miqdad Badjuber, checked 2026-12-16: its seven skills were read as concepts only. No file, rule text, prompt or asset was copied or imported.
- [C] Repositories of the public account davidalfasunarna (list: https://github.com/davidalfasunarna?tab=repositories, checked 2026-12-16) were read as concepts only; nothing was imported. 3d-engineering-video-claude-skills is GPL-3.0: no code, prompt or skill text may be copied here. Repositories with no declared licence grant no right to copy. social-media (MIT) is cited only as a concept reference. http-deep-linking is an empty repository and is not evidence of any implementation.
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/) and [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) are used where applicable. ISO/IEC 25010 and ISO/IEC 27001/27002/27005 are named only as vocabulary. This document claims no mapping, conformance or certification and reproduces no ISO text.
- Before any vendor import: pin the revision, audit dependencies and licence, retain notices and record provenance.

## Changelog

### 2026-12-16 - v1.0.1

- Moved to `docs/research/`, corrected scope, added claim labels, gate wording per ADR-0004 and licence wording; indexed in `docs/README.md`.

### 2026-12-16 - v1.0.0

- Add task-specific evidence-first quality guidance.
