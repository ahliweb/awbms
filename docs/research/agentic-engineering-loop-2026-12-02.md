# Agentic Engineering Loop — AWBMS: strategic specification before Rust implementation

## Document control

- **Version:** v0.1.1
- **Updated:** 2026-12-02
- **Status:** RESEARCH / PROPOSED. Not an ADR, verification gate, requirement or implementation approval. No Gate 9 or Gate 15 decision, no installation, no deployment.
- **Tracker:** [#80](https://github.com/ahliweb/awbms/issues/80)
- **Evidence snapshot (AWBMS):** `origin/main` commit `88389b1cf2b1cd3a262da79958d26ecd80a0c159` (committer date 2026-11-29), read with `git` on 2026-12-02. Files read: `README.md`, `AGENTS.md`, `docs/README.md`, `docs/adr/0004-adopt-product-development-flow-v2.md`, `docs/security/AWBMS-THREAT-MODEL.md`, `docs/security/AWBMS-PRIVACY-ANALYSIS.md`, `docs/versioning/CHANGESETS.md`. This is not a code or CI audit.
- **Authority:** repository ADRs and the approved internal cross-portfolio standard take precedence over this note.

## Repository-specific disposition
Checked against `main` at the snapshot above:

- The Master Blueprint is signed off (Stage 1, ADR-0008) and the Stage 2 PRD is accepted (ADR-0009, with `PD-12` superseded by ADR-0010).
- The frozen AWCMS contract corpus is `contracts/legacy/awcms/frozen/`, and the only crate is `crates/verification` (verification spike, `VG-01`, `VG-03`, `VG-04` PASS per the Stage 1 gate register). There is no product code.
- The step 3 threat model and privacy analysis exist as drafts awaiting human security and legal review; an AI agent prepared them and does not approve them.
- `README.md` states that implementation waits for Gate 9; no product code before Gate 9.
- No transfer of AWCMS authority to AWBMS until parity, benchmarks and recovery are proven.
- No grilling practice or glossary exists in the repository (a search of the `main` tree for "grill" finds nothing). This note maps grilling onto existing lifecycle steps and does not add a competing process. The related earlier research is [AI-assisted design and specification evidence](ai-assisted-design-evidence-2026-11-28.md) (#23).

## Candidate pilot (not run)
Grill one synthetic domain boundary against legacy frozen contract; record alternative, decision owner and proof gaps; assess PostgreSQL/RLS parity and rollback as planned. Only approved isolated spike, not product feature. No claim of deployment or behavior gate pass.

Pilot rollback: the pilot is a synthetic, read-only spike with no production mutation. Rollback is to stop the pilot run and discard the pilot artifacts and branch; no state needs restoring. Reverting this documentation PR alone does not stop a pilot that has started.

Pilot pass/fail criteria:

- Pass: each run produces a handoff note with the commit SHA and evidence; an independent reviewer finds no skipped gate; the decision owner and proof gaps are recorded for the grilled boundary; no rule, ADR or code changes as a result of the pilot.
- Fail: evidence is missing, a gate is bypassed, or a claim has no source. On failure the pilot stops and the findings are recorded in the tracker.

## Evidence and decision status
- VERIFIED (source content, article read 2026-12-02): Dosen Ngoding describes a loop from requirements interview (grilling) to retrospective; the stack selection step is the article's own addition, not from the video. It executes one ticket per session and runs unblocked tickets in parallel in sub-agents ("task graph" is this note's paraphrase, not the article's term). It also describes fresh-context spec and standards review, risk-based human review, stacked diffs and deterministic feedback.
- VERIFIED (source metadata): Matt Pocock skills repository inspected at `fe3b143d813e0d9f0b22531e4e4c5f239745d643` (GitHub API, 2026-11-30 commit); root LICENSE is MIT. AI Hero lists the main-flow skills; its v1.3 changelog entry dated 2026-10-05 records the rename of the `CONTEXT.md` convention to `GLOSSARY.md`, while the git commit that renamed the repository's own file (006a52b) is dated 2026-09-17. No external source code copied or installed. Pin provenance and review third-party notices before any later adoption.
- VERIFIED (research findings, abstracts and metadata read; the INFORMS publisher page refused automated access, so Cui et al. is verified through Crossref and the DOI redirect only):
  - Cui et al. (2026): three field experiments, 4,867 developers, +26.08% completed tasks (standard error 10.3%); the abstract states that each experiment is noisy and results vary across experiments.
  - METR (2025): 16 developers with moderate AI experience, 246 tasks in mature projects, 19% longer completion time. Different outcomes and settings; effect sizes are not comparable.
  - METR (2026-02-24): the experiment design is changing; evidence for the size of the effect is very weak, and selection bias likely biases the estimated speed-up downward.
  - Liu et al. (2024): performance is best when information is at the start or end of the context and drops in the middle.
  - Anthropic: describes compaction, structured note-taking and sub-agent architectures.
  - DORA 2025: AI's primary role is an amplifier that magnifies the strengths of high-performing organizations.
- AUTHOR STATEMENT (not from a source): no universal 120–150k token threshold is asserted; Liu et al. set no such threshold.
- PROPOSED: adaptive context budget calibrated by model, issue and evidence, independent review dimensions, retrospective-to-guardrail workflow. No policy, benchmark result or production capability asserted.
- DEFERRED: installation, product code, dependency changes, model routing change, global rollout, automatic merge/deploy and policy changes pending applicable review.

## Lifecycle mapping and operational method
| Loop | Existing lifecycle mapping | Artifact |
| --- | --- | --- |
| Stack/ownership | 1 | Existing ADR, owner and boundaries |
| Grilling | 1–8 | Open questions, requirements, glossary, ADR, prototype |
| Spec/tickets | 9–10 | DoR record, atomic issue and dependency graph |
| Implement | 11 | TDD vertical slice, diff and tests |
| Review | 12 | Independent spec, standards, security and applicable performance review |
| Release | 13–17 | Applicable staging/UAT, Gate 15, evidence and recovery |
| Retro | 18 and after a session | Root cause, proposed guardrail, follow-up issue |

Small changes use the existing approved short path only when its criteria are met. No code before Gate 9 where applicable. No mega-PR or automatic merge in conflict with repo policy. Risk-based human review does not replace required approvals. Feature flags and stacked diffs are options only if individually testable and approved; no direct production testing as a substitute for mandatory checks. Prototype is a marked disposable spike, not automatically production code. Keep an existing repo's stack and terms; do not create a competing glossary or standard.

## Context, verification and retrospective
Suggested handoff record: schema version, repository, issue, base/head SHA, stage, approved spec/ADR refs, permitted files/actions, changed files, actual test commands/results, failures, unresolved questions, next action and approval status. Store references rather than sensitive session contents; validate live refs and scope at resume. Never infer approval from summary. Use fresh reviewer context pinned to diff and spec. Use deterministic tests, lint and CI for mechanical violations, not growing prompts; shrink-only baselines only if allowed by repo. Retro findings return to the owning lifecycle step and require re-review where relevant.

## Risk and controls
| Risk | Control | Evidence |
| --- | --- | --- |
| Untrusted content or skill | Treat as data; least privilege, pin and review | Provenance and adversarial test |
| Context loss | Adaptive budget, verified handoff | Resume scenario and stale SHA rejection |
| Scope creep | Issue boundary, isolated worktree | Diff and negative test |
| False test claim | Independent verification | Exact command, exit status, commit SHA |
| Security regression | Threat/control trace, deny by default | Negative test and CI |
| Irreversible change | Risk gate, recovery proof | Approved decision and restore/rollback |
| Data exposure | Redaction, purpose limitation and retention | Synthetic privacy test |

## Pilot measurement
Compare matched issue strata (risk, complexity, codebase familiarity, model/tool, date). Record lead time, human review time, first-pass acceptance, rework, escaped defects, security regressions, context resets, handoff failures, token/actual cost and equivalent API cost separately, change failure and recovery. Do not use LOC or issue count alone. Baseline and thresholds require owner decision; no invented gains. Report missing data and confounders. Pilot only when authorized.

## Standards and references
Applicability mapping, not certification. NIST SP 800-218 SSDF 1.1 (Final, February 2022) was verified on the NIST page. The ISO/IEC editions below are reported by secondary sources (search results, IEC webstore, national publishers) and are **not verified against iso.org pages, which refused automated access (HTTP 403)**:

- ISO/IEC 42001:2023 (AI governance; edition 1.0 published 2023-12-18 per IEC webstore).
- ISO/IEC 27001 (ISMS): edition not verified in this review; the 2022 edition is assumed, unconfirmed.
- ISO/IEC 27002:2022 (controls).
- ISO/IEC 27005 (risk): 2022 edition listed, latest edition not confirmed.
- ISO/IEC 27017:2026 (cloud; listings report publication in 2026-07, one cached iso.org page still showed "under publication").
- ISO/IEC 27018:2025 (PII in public clouds; edition 3, August 2025).
- ISO/IEC 27034 (application security): multi-part series, current part editions not verified.
- ISO/IEC 27701:2025 (privacy; edition 2.0, 2025-10-14).
- ISO/IEC 20000-1 (service): 2018 edition with Amd 1:2024 seen; latest edition not confirmed.
- ISO 22301 (continuity): 2019 edition with Amd 1:2024 seen; base edition not confirmed directly.
- ISO/IEC 15408 (assurance, when required): edition not verified.
- ISO/IEC/IEEE 12207:2026 (lifecycle; edition 2, reported 2026-04, catalogue number 90219).

Clause-level mapping is deferred. OWASP: Top 10 for Agentic Applications and the Agent Control Standard, referenced in the OWASP GenAI Security Project announcement of 2026-09-01. Indonesia (JDIH BPK pages found; the UU 27/2022 page shows inconsistent status fields, "Berlaku" and "Belum Tersedia"): UU 27/2022 PDP, PP 71/2019 PSE, and UU 1/2024 (second amendment of UU 11/2008 on ITE). Assess sector rules and later changes before any compliance claim.

1. Dosen Ngoding, *Kuliah AI Engineering pakai mattpocock/skills*: https://dosenngoding.com/blog/ai-engineering (article retrieved 2026-12-02).
2. Video: https://www.youtube.com/watch?v=Zr6_B27mMZc (user-supplied summary/chapters, full transcript not verified).
3. Matt Pocock, skills: https://github.com/mattpocock/skills/tree/fe3b143d813e0d9f0b22531e4e4c5f239745d643 ; https://www.aihero.dev/skills (source read).
4. Cui et al., Management Science (2026): https://doi.org/10.1287/mnsc.2025.00535
5. Becker et al., METR (2025): https://arxiv.org/abs/2507.09089 ; update: https://metr.org/blog/2026-02-24-uplift-update/
6. Liu et al., TACL (2024): https://aclanthology.org/2024.tacl-1.9/
7. Anthropic: https://www.anthropic.com/research/effective-context-engineering-for-ai-agents
8. DORA: https://dora.dev/research/publications/
9. NIST: https://csrc.nist.gov/pubs/sp/800/218/final
10. ISO (pages not opened, HTTP 403; see §Standards): https://www.iso.org/standard/42001 ; https://www.iso.org/standard/27001 ; https://www.iso.org/standard/27017 ; https://www.iso.org/standard/27701 ; https://www.iso.org/committee/45306/x/catalogue/ ; ISO/IEC/IEEE 12207:2026: https://www.iso.org/standard/90219.html (the older `63712` page is the 2017 edition)
11. OWASP official announcement: https://genai.owasp.org/2026/09/01/owasp-genai-security-project-unveils-2026-top-10-for-llm-applications-new-agent-control-standard-and-sponsors-as-community-tops-30000-members/
12. JDIH BPK: https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022 ; https://peraturan.bpk.go.id/Details/122030/pp-no-71-tahun-2019 ; https://peraturan.bpk.go.id/details/274494/uu-no-1-tahun-2024

## Verification and rollback
Documentation-only: reviewer checks source links, claim labels, confidentiality, metadata and repo-specific doc/CI gates. Repository checks (`scripts/check-docs.sh`, the changeset check) are run by CI; see the PR description for results. Revert this documentation PR if inconsistent. Acceptance: evidence for each proposed pilot before normative adoption. No runtime changes, migration, deployment or production evidence.

## Changelog

- v0.1.1 (2026-12-02): added pilot rollback and pass/fail criteria.
- v0.1.0 (2026-12-02): initial non-binding research and pilot proposal.
