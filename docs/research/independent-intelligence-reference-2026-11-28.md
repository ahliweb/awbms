# AWBMS — Independent Intelligence Capability Research and IP Guardrails

## Document control

- **Version:** v1.4.1
- **Updated:** 2026-12-08
- **Status:** RESEARCH / PROPOSED. Not an ADR, verification gate or requirement. No product code, no approved dependency, no Gate 9 or Gate 15 decision. No claim of production readiness.
- **Tracker:** [#70](https://github.com/ahliweb/awbms/issues/70) (closed 2026-12-08 by owner decision; see [§17](#17-acceptance-criteria-status)).
- **Evidence snapshot (pinned):** AWBMS `main` commit `6c373e577542e5c4272c338da11cc78fda3ce3a3` (2026-11-29; `VERSION` 0.4.0). The repository audit of [§9](#9-repository-audit-at-the-pinned-commit) was done against this commit, read-only. The earlier snapshot of v1.3.0 was `264ba70dd57e5318ce0bfac5836edadc930a3177`.
- **Scope:** documentation only. No dependency, CI, contract or gate change. No benchmark, load test or product test was run for this document; the only check run is the repository documentation gate.

All capability IDs (`IND-01`…`IND-06`), controls, thresholds and benchmark ideas below are **proposed and provisional**. They are not requirements and not rules in force.

## 1. Origin, evidence and intellectual property

This research was prompted by the public description of a commercial product family in the area of data fusion and security assessment. That description is vendor self-report: it was not independently tested or certified, and this note makes no assessment of it. The note uses only general functional concepts and open standards.

Guardrails (proposed):

- No code, assets, API, text, rules, templates, indicators, datasets, brand, SDK, UI or structure of any third-party product; no reverse engineering; no use of a third-party product as an oracle; no unauthorised testing of targets.
- Original requirements, specification, design and implementation only, written from public standards and general concepts.
- The Indonesian [copyright law](https://peraturan.bpk.go.id/Details/38690/uu-no-28-tahun-2014) is the starting point for separating protected expression from ideas and methods; the [WIPO Lex entry](https://www.wipo.int/wipolex/en/legislation/details/15600) lists it. Which articles apply was **not verified at takeover**, so no article number is stated. Patent, trademark, trade secret and contract review are separately required.
- No dependency is introduced. Any proposed dependency, model or data source needs version and digest, SPDX licence, commercial and hosted-service rights, notice, transitive SBOM, owner approval and an exit plan before use.
- Do not reproduce the text of licensed standards. Record author provenance and attestation, a source register, an independent requirement author and reviewer, similarity and dependency checks. This is not a formal clean-room claim.

## 2. Repository disposition (proposed)

Research only. A Rust/Axum/Tokio/SQLx/PostgreSQL specification and verification spike may later be planned; this note is not a product application and makes no production-readiness claim. AWCMS remains the approved baseline and there is no transfer of authority.

## 3. Controls, validation and evidence (proposed)

- Benchmark methodology against an equivalent AWCMS workload: p95/p99 latency, throughput, memory, RLS negative cases, durability, failure recovery and cost. Baselines and thresholds are hypotheses until measured.
- Trace requirement and threat → control → versioned contract → reproducible synthetic test → evidence → procedure and monitoring.
- Least privilege; default-deny RBAC/ABAC and FORCE RLS where applicable; no client-supplied tenant trust; no secrets or personal data in logs; audited approvals and recovery.
- No live vendor, customer or public target is tested. Verify purpose, retention, lawful basis and controller/processor roles. No cross-tenant sharing without explicit scoped grants.
- No new product code, graph database, blockchain or migration before the applicable gates.

## 4. Proposed capabilities

Provisional identifiers, not registered in the architecture validation:

| ID | Capability |
| --- | --- |
| `IND-01` | TLS posture observation |
| `IND-02` | Host metadata observation |
| `IND-03` | Normalised event and correlation |
| `IND-04` | Integrity evidence |
| `IND-05` | Mobile posture |
| `IND-06` | Risk, evidence and cases |

No full scanner, SIEM, XDR or forensic parity is intended. Observed TLS 1.2 is not a compliance verdict; unknown is never pass. Use approved TLS runtime APIs, not new cryptography. Explicit, informed, non-coerced consent of the data or device owner remains required for any observation.

### Proposed guardrails

- Explicit asset scope and authorisation, expiry, revocation and recheck; tenant isolation.
- Deny unauthorised destinations, redirects, SSRF and private targets; bounded job budgets and a stop switch.
- No intrusive or destructive scans, arbitrary templates or shell, or credential harvesting. Synthetic fixtures only.
- Restricted evidence with provenance, hash, redaction, retention and deletion; finding lifecycle, risk acceptance and retest; incident notification only with human approval.
- No secrets or private findings in public artifacts or issue trackers. AI output is a draft only, with no self-approval; prompt-injection, egress and tenant-negative tests.
- Severity scores are not risk. Store source, time and version for every score; stale and unknown are distinct from zero; a human decides with asset impact, exposure and controls. No proprietary or uncalibrated production scoring formula. Validate coverage, efficiency, precision, recall and calibration on time-separated authorised or synthetic data against a severity-only baseline.

### Local work (proposed)

Research the workload design only: compare an equivalent AWCMS security finding and evidence ingestion and a bounded event workload using synthetic observation and event records, bounded windows and deduplication; measure throughput, p95/p99, isolation, resource use, RPO/RTO and cost. No scanner, SIEM or agent runtime and no cryptographic library in AWBMS; no product code, dependency admission or authority transfer. A Rust spike would not establish readiness.

### Reference spike (outside this repository)

A local offline spike (Node v22.16.0, no packages, no network, synthetic observations) was reported by the drafting session as passing 19 of 19 synthetic unit tests for scope, TLS posture decision, event counts, digest comparison and consent. It was **not run in this repository and not re-run at takeover**, and it is not evidence of implementation, of Bun compatibility or of any TLS, device, database or CI behaviour.

## 5. Candidate open-source licence register

Licences below were **observed on the default branch of each upstream repository on 2026-11-28; this is not a pinned release** and not an approval. The per-version register with tag commits, observed 2026-11-29, is [§14](#14-source-and-licence-register-by-version) and supersedes it where they differ (notably Wazuh). No tool is installed, linked or approved.

| Tool | Observed licence | Note |
| --- | --- | --- |
| [ZAP](https://github.com/zaproxy/zaproxy/blob/main/LICENSE) | Apache-2.0 | Unapproved candidate |
| [Nuclei](https://github.com/projectdiscovery/nuclei/blob/dev/LICENSE.md) | MIT | Unapproved candidate |
| [Nuclei templates](https://github.com/projectdiscovery/nuclei-templates/blob/main/LICENSE.md) | MIT | Separate provenance, signature and safety review |
| [testssl.sh](https://github.com/testssl/testssl.sh) | GPL-2.0 | Not used in this initiative (see below) |
| [Wazuh](https://github.com/wazuh/wazuh/blob/main/README.md) | Engine AGPL-3.0-or-later; selected shared modules GPL-2.0-only OR AGPL-3.0-or-later; remainder GPLv2 | Not used in this initiative |
| [MVT](https://github.com/mvt-project/mvt/blob/main/LICENSE) | MVT License 1.1, adapted from MPL 2.0, with a consensual-use restriction (Sec. 3.0) that is a condition of the licence grant (Sec. 2.7) | Not used in this initiative |

Proposed approach: build original bounded capabilities from public standards rather than install, link, port, translate or copy these tools or their rules, templates or indicators. This is a design preference, not avoidance of lawful obligations; GPL and AGPL permit commercial use under their terms. Any later adoption needs pinned tag and digest, SBOM, notices, commercial and hosted-service rights, feed and plugin terms, integration and exit plan; running a tool in a separate process does not remove its obligations.

## 6. Standards and professional references

Status of each reference at takeover is in §8.

- RFC [9846](https://www.rfc-editor.org/info/rfc9846/) (July 2026) obsoletes RFC 8446. [BCP 195](https://www.rfc-editor.org/info/bcp195/) comprises RFC 8996, 9325 and 9852; RFC 9325 is also updated by RFC [10015](https://www.rfc-editor.org/rfc/rfc10015.html), which is outside BCP 195. [RFC 9525](https://www.rfc-editor.org/rfc/rfc9525.html) covers service identity. [NIST SP 800-52 Rev. 2](https://csrc.nist.gov/pubs/sp/800/52/r2/final) (August 2019, revision planned).
- Logging and monitoring: [NIST SP 800-92](https://csrc.nist.gov/pubs/sp/800/92/final) (final 2006; a Rev. 1 draft is in progress), [SP 800-137](https://csrc.nist.gov/pubs/sp/800/137/final) (September 2011), [RFC 5424](https://www.rfc-editor.org/info/rfc5424/), the [OpenTelemetry logs data model](https://opentelemetry.io/docs/specs/otel/logs/data-model/) (reference only).
- [NIST SP 800-53](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final) Rev. 5, Release 5.2.0 (27 August 2025) for AU-6, SI-7 and SI-4 as mapping targets.
- Mobile and forensics scope: [SP 800-124 Rev. 2](https://csrc.nist.gov/pubs/sp/800/124/r2/final) (May 2023); [SP 800-101 Rev. 1](https://csrc.nist.gov/pubs/sp/800/101/r1/final) (May 2014) as a forensic scope boundary, not acquisition instructions; [SP 800-115](https://csrc.nist.gov/pubs/sp/800/115/final) (September 2008).
- Incident response and software supply: [SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final) (final April 2025); [SSDF SP 800-218](https://csrc.nist.gov/pubs/sp/800/218/final) v1.1 (final February 2022) and its [Rev. 1 initial public draft](https://csrc.nist.gov/pubs/sp/800/218/r1/ipd) (17 December 2025); [SP 800-218A](https://csrc.nist.gov/pubs/sp/800/218/a/final) (final July 2024); [CSF 2.0](https://www.nist.gov/cyberframework); [NIST AI RMF 1.0](https://doi.org/10.6028/NIST.AI.100-1) (not verified at takeover).
- [OASIS STIX 2.1](https://docs.oasis-open.org/cti/stix/v2.1/os/stix-v2.1-os.html) (OASIS Standard, 10 June 2021); [W3C PROV-O](https://www.w3.org/TR/prov-o/) (Recommendation, 30 April 2013); [OWASP ASVS](https://owasp.org/projects/asvs) 5.0.0 (stable; release date not stated on the page); [WCAG 2.2](https://www.w3.org/TR/WCAG22/) (Recommendation, 12 December 2024).
- Vulnerability prioritisation: [CVSS v4.0 FAQ](https://www.first.org/cvss/faq) ("base scores are not risk"); [EPSS](https://www.first.org/epss/) (probability of exploitation in the wild in the next 30 days, not probability of asset compromise) and its [research page](https://www.first.org/epss/research); CISA [Known Exploited Vulnerabilities catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) and [SSVC](https://www.cisa.gov/ssvc).
- Academic: [Lewis et al., NeurIPS 2020, retrieval-augmented generation](https://papers.nips.cc/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html). **Not verified at takeover:** [Hall and Llinas, data fusion](https://doi.org/10.1109/5.554205), [Denning, intrusion detection](https://doi.org/10.1109/TSE.1987.232894), [Jacobs et al., prediction horizon of exploit scoring](https://doi.org/10.1145/3436242). No year or finding from these three is relied on here.
- ISO catalog **(not verified at takeover; edition years are not stated)**: ISO/IEC 27001, 27002, 27005, 27017, 27018, 27034-1, 27035-1 and -2, 27036-3, 27037, 27701, 15408-1, 20000-1, 42001, 23894, 25010 and ISO 22301, as candidate control and evidence mapping targets. Catalog entry: [ISO/IEC 27000 family](https://www.iso.org/standard/iso-iec-27000-family). No certification, compliance or clause audit is claimed.
- Indonesian law pages that exist at takeover: [UU PDP](https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022), [PP 71/2019](https://jdih.komdigi.go.id/produk_hukum/view/id/695/t/common), [Perpres 82/2022](https://peraturan.bpk.go.id/Details/211029/perpres-no-82-tahun-2022). **Not verified at takeover:** the text of UU PDP Article 46 and any notification period; an unattributed claim about a 2026 regulation (PP 33/2026) is unverified and must not be hard-coded. Any deadline must be configurable and legally reviewed; see ADR-0010 for how this repository treats data-subject deadlines. Review PSE, lawful basis, DPIA, transfer, sector rules and the electronic information and transactions law separately.

## 7. Next gate

Follow the 18-step product development flow adopted by ADR-0004. Discovery and UX, privacy and threat model, data and authorisation, algorithm and contract specifications come before Gate 9; only the research issue is authorised now. Repository-specific CI, index, changeset and project-board coordination are validated during review. Consumer UAT and Gate 15 come before any production use. Rollback is removal of this document (no runtime effect); future features need tested recovery, rollback and monitoring. No CI or test execution is claimed for this document.

## 8. Reference verification at takeover (2026-11-28)

References were opened read-only on 2026-11-28; a page that could not be opened is not treated as correct.

- **Supported as stated:** RFC 9846, BCP 195 and RFC 9852, RFC 9525, SP 800-61r3, SP 800-218 v1.1, its Rev. 1 draft and 800-218A, SP 800-92 and its draft status, SP 800-124r2, SP 800-52r2, SP 800-137, SP 800-115, SP 800-101r1, ASVS 5.0.0, EPSS, CVSS v4.0 FAQ, STIX 2.1, PROV-O, Lewis et al., WCAG 2.2, RFC 5424, OpenTelemetry logs data model, CISA KEV and SSVC, CSF 2.0 (page exists, no date stated), the licence pages in §5, and the existence of the three Indonesian law pages and the WIPO Lex entry.
- **Corrected from the draft:**
  - RFC 10015 updates RFC 9325 but is not a member of BCP 195.
  - SP 800-53 is cited as Rev. 5, Release 5.2.0 (27 August 2025); the page describes Rev. 5 and names 5.2.0 as the latest release.
  - Licence statements are marked as observed on the default branch, not a pinned release.
  - All statements about a commercial vendor's prices, service hours, product catalogue and tooling were removed because they were either not reproducible from the pages or are not needed for this note.
  - The synthetic-test claim is restated as a spike outside this repository.
  - Calling a vendor's own claims "verified" was removed; nothing about vendor claims is asserted here.
- **Not verified at takeover:** the ISO catalog and all edition years (access refused), UU PDP Article 46 (text only in PDF), copyright law article numbers, Hall and Llinas, Denning, Jacobs et al. (DOI redirects gave no content), NIST AI RMF 1.0 (content not confirmed), and the "ISO 27000 family" catalog page (not opened).
- No reference was added.

## 9. Repository audit at the pinned commit

Read-only audit of commit `6c373e577542e5c4272c338da11cc78fda3ce3a3` on 2026-11-29. Labels: **exists** means observed in the tree or on GitHub at that commit; **absent** means searched for and not found; **proposed** means only this note describes it. The audit did not execute any workload.

| Area | Observed | Status |
| --- | --- | --- |
| Product code | One workspace member, `crates/verification` (`awbms-verification`, `publish = false`): `src/lib.rs` (a `/health` router with request-id, 1 MiB body limit and 5 s timeout layers, and a `TenantTransaction` wrapper) and one PostgreSQL integration test, `tests/rls.rs`. `#![forbid(unsafe_code)]` is set. | exists |
| IND capabilities | `IND-01` to `IND-06` appear only in this note and its changeset. No code, table, contract, route, event, job or test names them. | absent (proposed only) |
| Migrations | No `migrations/` directory and no SQL outside `tests/fixtures/vg04_rls.sql` (a probe table with FORCE RLS and a `NOBYPASSRLS` role) and the frozen legacy copies. | absent |
| Contracts | `contracts/` holds only `legacy/awcms`, a frozen, checksum-pinned corpus of AWCMS commit `11f2e95a47b1328a820f976d60f978c38a067903` (24 modules, 148 migrations, 152 tables, 134 with FORCE RLS). No `openapi/` or `asyncapi/` directory for AWBMS. | exists (legacy only) |
| Legacy workload analogues | The frozen table inventory has audit, authorisation-decision, domain-event, event-delivery, job and visitor-event tables (`awcms_audit_events`, `awcms_abac_decision_logs`, `awcms_domain_events`, `awcms_domain_event_deliveries`, `awcms_module_jobs`, `awcms_visit_events`). It has no table, route or module for security findings, assets, scans, posture observations or cases, and `reporting` and `workflow-approval` stay in AWCMS. | exists (analogues); absent (an equivalent security-finding workload) |
| Tests | Two unit tests in `lib.rs` and the RLS integration test, which returns early when `AWBMS_TEST_DATABASE_URL` is unset. CI provides the database, so it runs there; a local run without the variable is a silent skip, which issue #22 lists as unacceptable. There is no benchmark, load, restore or failure-injection test. | exists (narrow); benchmark, restore and failure tests absent |
| CI | Workflows `docs`, `AWBMS verification` (jobs: Rust and PostgreSQL verification, supply chain with `cargo-deny` and RustSec, controlled AWCMS database introspection), `VG-01 baseline delta` and `Freeze VG-01 legacy evidence`. At the pinned commit the `docs` and `AWBMS verification` runs on `main` were `success`. No benchmark, restore-rehearsal, gitleaks or OpenGrep job exists; #73 tracks the security leg. | exists; benchmark and recovery jobs absent |
| Gates | `gates.json` registers seven gates: `VG-01`, `VG-03`, `VG-04`, `VG-15` PASS; `VG-05`, `VG-09`, `VG-12` OPEN. The validation register defines sixteen gates; the others have no executable check yet. No gate has AWBMS behaviour evidence beyond the RLS and toolchain spike. | exists |
| Decisions | ADR-0001 to ADR-0010 exist. ADR-0005 limits crate dependencies to a permissive allow-list (`deny.toml`: MIT, Apache-2.0, Apache-2.0 with LLVM exception, BSD-3-Clause, ISC, Unicode-3.0, Zlib, CDLA-Permissive-2.0). No ADR admits an intelligence capability, an external scanner or a copyleft component. | exists |
| Requirements and threats | PRD v1 scope is 16 capabilities (`CAP-01` to `CAP-16`), 85 requirements (`REQ-001` to `REQ-085`) and 22 owner decisions (`PD-01` to `PD-22`). The threat model has `THR-001` to `THR-063` and proposals `PRQ-01` to `PRQ-37`; the privacy analysis has `PPRQ-01` to `PPRQ-21`. `UI-`, `TBL-`, `PERM-`, `API-`, `EVT-` and `TST-` identifiers are not allocated yet (PRD section 12). The PRD and threat model are drafts or accepted inputs awaiting human security and privacy review, as their own headers say. | exists |
| Issues and pull requests | Open: #11 to #20, #22, #23, #24 (implementation backlog, blocked until Gate 9), #63, #70, #72 (rate-limit research), #73 (security CI leg), #74 and its PR #75 (agent instructions). Merged: PR #71 (this note, v1.3.0) and PR #68 (CBT capacity note). #63 is still open although its pull request #65 merged; closing it is the owner's call. No issue or milestone covers intelligence workloads other than #70. | exists |

Findings from the audit that change what v1.3.0 implied:

1. There is no AWCMS baseline for a security-finding workload, so "parity with AWCMS" cannot be measured for IND capabilities. Only the analogues in the table above can be compared, and only on identical infrastructure and dataset (validation section 23.1).
2. No AWBMS runtime, migration, queue or contract exists, so every performance, isolation and recovery statement about IND is a hypothesis about a future design.
3. The Node spike described in section 4 is still outside this repository and was not re-run. It is not an input to anything in this version.
4. The PRD has no retention category for observation, finding or evidence data (`PD-11` lists audit, operational logs, analytics, suppression lists), and no requirement for authorised-target scope, so IND data lifecycle is unspecified.

Reference re-check on 2026-11-29: only the six licence sources of [§14](#14-source-and-licence-register-by-version) and the vendor page of [§14.2](#142-vendor-concept-claims-unverified) were re-opened. All other references keep the status recorded in section 8; none was re-verified in this version.

## 10. Workload hypotheses

Every figure is an **assumption** derived from the PRD or invented here as a test parameter. None is a measurement or a target. The owner sets targets (`PD-04`, `PD-05`).

| ID | Hypothesis | Basis and arithmetic | How it is falsified |
| --- | --- | --- | --- |
| `H-01` | Event volume of a first IND workload is of the same order as audit volume. | PRD section 8 audit ceiling: 5,000,000 rows per tenant per year at S1 is about 0.16 rows/s; with 25 tenants about 4 rows/s. S2: 20,000,000 per tenant per year, 100 tenants, about 63 rows/s on average. | Measure ingest at 1x, 10x and 100x of the S2 average (about 63, 630 and 6,300 rows/s) and find the throughput at which `REQ-073` or `REQ-034` is breached. |
| `H-02` | Peak is at most ten times the average in a bounded window. | Assumed burst factor, not derived from data. | Replay a seeded bursty arrival profile and compare p95/p99 with the smooth profile. |
| `H-03` | Deduplication by tenant-scoped key collapses repeated observations enough to keep storage and correlation work bounded. | Test at 0 %, 50 % and 90 % duplicate ratio. | Storage growth, lock wait and p99 do not improve with duplicate ratio, or dedup crosses tenants (a defect, `THR-025`). |
| `H-04` | Read paths (case and finding lists) can meet the existing authenticated read p95 of 500 ms and write p95 of 900 ms without a separate target. | `REQ-073`, PRD section 6. A p99 target does not exist in the PRD and is an open owner decision. | p95 above 500 ms or 900 ms at the agreed concurrency, or the owner sets a tighter target. |
| `H-05` | Storage of IND rows stays inside the PRD database budget under a stated retention. | Illustration only: at an assumed 2 KiB per row and the S2 average of 63 rows/s, one day is about 10 GiB and 90 days about 940 GiB, which exceeds the PRD S2 database ceiling of 500 GB. Retention, row size and aggregation are therefore decisions, not defaults. | Measure real row size, index overhead and aggregation; compare with section 8 of the PRD. |
| `H-06` | Forced RLS adds bounded overhead and no cross-tenant leak on ingest and correlation reads, and one tenant at 10x load does not push other tenants past the thresholds. | `REQ-001`, `THR-020`, `THR-021`, `THR-027`; `PRQ-18` (per-tenant quotas) is a proposal. | Any cross-tenant row visible with the real application role, or another tenant's p95 above its threshold during the noisy-neighbour run. |
| `H-07` | Correlation consumers keep p95 dispatch lag at most 30 s and move a poison payload to dead letter after 8 attempts without blocking the queue. | `REQ-034`, `REQ-035`, `REQ-036`, `THR-039`. | Lag above 30 s at the tested rate, a stalled queue head, or a payload processed twice. |

## 11. Benchmark and parity methodology

This extends the evidence shape of the pre-production evidence specification (`VG-09`, section 4.2) and the corpus of validation section 23.1; it adds no number the PRD or Blueprint has not already set.

1. **Precondition.** A run counts only if the correctness, authorisation, isolation and concurrency checks of the same commit pass for the scenarios measured (`VG-05`, `VG-06`, `VG-07`, `VG-11`). Today none of them can: `VG-05` is OPEN and the others have no executable check. This is why no measurement can be taken now.
2. **Environment manifest.** Machine-generated: host class, topology of load generator, application and PostgreSQL, image digests, PostgreSQL version and non-default settings, every pool and concurrency limit, load generator and version. No load generator is selected or installed by this note.
3. **Dataset.** Synthetic, seeded, no personal data, bit-identically regenerable, with tenant count and size distribution and a dataset digest. No real tenant, device, vendor or public target is observed.
4. **Scenarios** (mapped to the section 23.1 corpus):
   - `S-1` tenant-scoped ingest with audit and outbox in one transaction (corpus item 3);
   - `S-2` windowed deduplication and normalisation upsert;
   - `S-3` correlation worker dispatch (item 5);
   - `S-4` authenticated list and read of findings and cases (item 1);
   - `S-5` isolation: cross-tenant negative requests with the real application role, plus noisy neighbour (`H-06`);
   - `S-6` failure: worker killed mid-claim, database restart, poison payload, restore from backup, replay of a duplicate batch.
5. **Measurements.** Per scenario and concurrency level: throughput, p50, p95 and p99 from recorded per-request latencies in an open-loop model (so coordinated omission is not hidden), error rate by class, CPU per request, resident memory time series, database connections and pool wait, query time and lock wait, event lag, dead-letter count, and per-tenant fairness. Repetition count and acceptable variance are `<owner-set>`.
6. **Comparison rules.** Against the last approved AWBMS baseline: p95, p99 and throughput regression above 10 % and CPU or memory regression above 15 % need review; a pool-wait regression that threatens capacity blocks (Blueprint section 11). AWCMS is compared only on the analogue workloads of [§9](#9-repository-audit-at-the-pinned-commit), only on identical infrastructure and dataset, and not at all otherwise.
7. **Verdict wording.** A run yields "measured on this manifest and dataset", never "production ready". A benchmark does not replace Gate 9, UAT or Gate 15.
8. **Decision outputs.** For each IND capability: reuse, extend or defer ([§13](#13-decision-criteria-and-dispositions)), with the measured knee, the first failing hypothesis and the cost of the next tier.

## 12. Backup, rollback and monitoring

- **This document.** Rollback is reverting the pull request; there is no runtime effect.
- **Tier placement (assumed).** If an IND capability were admitted, observation and finding processing would sit with the asynchronous tier T3 (RTO 240 minutes, RPO 15 minutes, `PD-01`), and any audit-grade evidence write with T1. The owner has not decided either.
- **Backups.** The existing proposals apply unchanged: encrypted, separate failure domain, one copy production credentials cannot delete (`PRQ-34`), rehearsed on a production-like snapshot before each wave (`REQ-075`, `VG-12`). IND data enters that rehearsal only if it exists.
- **Restore invariants.** After a restore, the erasure ledger and a revocation ledger are re-applied before serving traffic (`PRQ-35`, `PPRQ-02`). Evidence with a hash must not be silently rewritten by erasure: keep a person-free opaque identifier in evidence so erasure removes the mapping, not the record (`PPRQ-11`).
- **Capability rollback.** Disable the module for tenants (`REQ-019`, `REQ-026`), stop claims, drain, transfer or stop queue ownership (`REQ-082`), keep schema changes expand-contract (validation sections 40 to 42). Any observation job has a stop switch and a bounded budget.
- **Monitoring (proposed).** The platform telemetry of `REQ-076` and `REQ-077` with IND-specific series: ingest rate, duplicate ratio, dispatch lag, dead-letter depth, per-tenant quota rejections, authorisation and RLS denials, and job budget exhaustion. None exists.

## 13. Decision criteria and dispositions

A capability moves from deferred to planned only when all of these hold: an owner decision adds it to the PRD with a `CAP-` row, tier and persona; the threat model and privacy analysis cover its data and have had human review; the legal basis, retention and consent model are decided with counsel; the contract and data model exist (lifecycle steps 5 to 8); a synthetic benchmark under [§11](#11-benchmark-and-parity-methodology) has a recorded baseline; and Gate 9 passes. Production use additionally needs UAT and Gate 15.

| ID | Disposition | Reason (verified at the pinned commit unless marked) |
| --- | --- | --- |
| `IND-03` event normalisation and correlation | **Extend** `CAP-06` and `CAP-05` (proposed) | The outbox, job, idempotency and audit requirements already exist (`REQ-020` to `REQ-023`, `REQ-033` to `REQ-039`); the capability would add schemas and consumers, not a new runtime. No code exists. |
| `IND-04` integrity evidence | **Extend** `CAP-05` (proposed) | `REQ-021` (no alteration of audit) and `PRQ-20` (tamper evidence, external export) cover most of it; conflict with erasure must be resolved by design. |
| `IND-06` risk, evidence and cases | **Defer** | Workflow and reporting remain in AWCMS (`OD-09`); no capability, persona or SoD catalogue entry exists; AI output as draft only has no requirement yet. |
| `IND-01` TLS posture | **Defer** | Needs an authorised-target model and SSRF controls (`THR-040`, `PRQ-23`, proposals only) and domain proof of control (`REQ-046`); no gate covers SSRF. |
| `IND-02` host metadata | **Defer** | Needs a device or agent consent model, a machine-credential scope and a privacy impact assessment; `PPRQ-20` is a proposal. |
| `IND-05` mobile posture | **Defer** | May involve specific personal data and forensic scope; `PPRQ-20`, `THR-048`; consent of the device owner is mandatory; the licence-restricted tool of [§14](#14-source-and-licence-register-by-version) is not used. |

## 14. Source and licence register by version

Accessed 2026-11-29 through public repository pages and the public GitHub API, read-only. "Observed" means what the file or API said at the named tag, not legal advice and not an approval. No tool was installed, run, linked, copied or ported, and no SBOM was produced. A tag commit is the commit the tag peels to.

### 14.1 Open-source candidates

| Tool | Release observed (published) | Tag commit | SPDX or licence text observed at the tag | Disposition |
| --- | --- | --- | --- | --- |
| [ZAP](https://github.com/zaproxy/zaproxy) | v2.17.0 (2025-12-15) | `8a1bff313f4d183dba5aa154ecbe89ad751c9153` | `Apache-2.0` (licence text and API agree) | Not approved; deferred |
| [Nuclei](https://github.com/projectdiscovery/nuclei) | v3.11.1 (2026-08-08) | `a8c88feb4a1c8e961b7902534ce3af97e9d524a4` | `MIT` | Not approved; deferred |
| [Nuclei templates](https://github.com/projectdiscovery/nuclei-templates) | v10.5.3 (2026-11-27) | `06e2a782a9a17331248f1d5b970e155b825213df` | `MIT` for the repository; per-template terms and authorship not audited | Not approved; deferred |
| [testssl.sh](https://github.com/testssl/testssl.sh) | v3.2.5 (2026-11-04) | `4f17be931a9d60f3f987975aea8221f1a8eaf7aa` | `GPL-2.0` (text is GPL version 2) | Not used (owner directive, issue #70, 2026-11-28) |
| [Wazuh](https://github.com/wazuh/wazuh) | v4.14.11 (2026-11-25) | `8305693956b88042917970c8d22b1277d41865cf` | At this tag the README states GPL version 2 and the tree has no `src/engine` directory; GitHub reports `NOASSERTION`. On `main` (observed 2026-11-29, commit `1520ce2710350d4a2af6197ec72595f7a85fbda3`) the README states the engine is `AGPL-3.0-or-later`, listed shared libraries are `GPL-2.0-only OR AGPL-3.0-or-later`, and the rest GPLv2 | Not used (owner directive) |
| [MVT](https://github.com/mvt-project/mvt) | v2026.11.23 (2026-11-23) | `6ef66048ac345067747c6d7009ee207468a317e0` | No SPDX identifier (GitHub reports `NOASSERTION`); the licence file titles itself "MVT License 1.1" and its Section 3.0 restricts use to cases where the data owner has explicitly consented, fully informed and free of coercion | Not used (owner directive) |

Observations that matter:

- Licence differs by version for Wazuh, so "the licence of Wazuh" is meaningless without a tag; any future review is per tag and per component.
- None of the copyleft or restricted licences is on the ADR-0005 allow-list. The allow-list governs crate dependencies; a standalone external tool would need its own recorded decision (ADR), pinned digest, SBOM, notices, hosted-service and distribution analysis, and an exit plan. Running it as a separate process does not remove its obligations.
- ZAP and Nuclei are permissively licensed but unapproved; they are active scanners, so adoption would also need the authorised-target, rate and stop controls of section 4 and legal review of scanning other parties' systems.
- No vendor code, UI, assets, SDK, rules, templates, indicators or data of any tool above or of the commercial vendor is used by this repository.

### 14.2 Vendor concept claims (unverified)

The commercial product family (FOINIKS company site and its PHYLEX offering) is proprietary and used only as a prompt for general functional concepts. Its page `https://phylex.foiniks.com/` was read on 2026-11-29. The following is what the page said on that date. It is **vendor self-report, not verified, not audited and not used as evidence, as a price benchmark or as a requirement**:

- Product tiers named on the page include scan, watch, comply, pentest, mobile pentest, takedown and respond offerings.
- The page lists "Mulai Rp490 ribu/bulan" (scan), "Mulai Rp2,79 jt/bulan" (watch) and "Cek Kesiapan PDP mulai Rp4,9 jt" (comply). These are vendor-stated list prices on one date, in one currency, and may differ from other pages of the vendor; no other price is stated for the remaining offerings.
- The respond FAQ says the vendor responds in working hours, Monday to Friday 08.00 to 17.00 WIB.
- The page makes no open-source or licensing statement.

No copyright, contract or terms review of the vendor's site was done; none of its text is reproduced beyond the short quoted price strings above.

### 14.3 Standards and own-repository sources

Standards and legal texts in section 6 are cited by identifier, not copied; their verification status is in section 8 and is unchanged. ISO texts are not reproduced. Repository documents used here are cited at the pinned commit of [§9](#9-repository-audit-at-the-pinned-commit). The provenance and attestation of contributors, the similarity checks and the independent requirement author and reviewer that section 1 calls for are human activities and have not been done.

## 15. Recommendation register

Status: **verified** (checked at the pinned commit or source), **assumed** (depends on an unmeasured or undecided premise), **planned** (intended, unblocked order known, not started), **deferred** (needs an owner decision or human work first). Identifiers `R-01` to `R-13` are local to this note and not registered anywhere. "Owner" is the accountable role; owner decisions are the repository owner's.

| ID | Recommendation | Status | Owner | Depends on | Rollback | Monitoring |
| --- | --- | --- | --- | --- | --- | --- |
| `R-01` | Keep `IND-01` to `IND-06` provisional and outside PRD v1 scope until the owner adds a capability. | verified (PRD lists 16 capabilities, none intelligence) | Repository owner | none | none needed | docs gate and review |
| `R-02` | Design any IND ingest on the existing outbox, audit and tenant-transaction contracts instead of a new runtime. | planned | Repository owner, then developer | #12, #19, #23, ADR for any change | not adopted, no effect | Gate 9 Definition of Ready |
| `R-03` | Write a seeded synthetic workload generator specification (no personal data, no real targets). | planned | Developer | `VG-09` corpus, an HTTP runtime | delete the specification | dataset digest in the run bundle |
| `R-04` | Take no measurement until correctness, isolation and concurrency checks pass on the same commit. | verified (current state: they cannot) | Developer | `VG-05`, `VG-06`, `VG-07`, `VG-11`, #22 | n/a | run validity rule |
| `R-05` | Enforce per-tenant quotas on ingest and queue work. | planned | Repository owner (accept `PRQ-18`) | #72 research | feature flag off, quota defaults deny | quota-rejection counter |
| `R-06` | Include IND data and the erasure and revocation ledgers in each restore rehearsal. | planned | Repository owner, operator | `VG-12`, `REQ-075`, `PRQ-35` | n/a (rehearsal only) | rehearsal record |
| `R-07` | Decide retention and row-size policy for IND data categories. | deferred (no category in `PD-11`) | Repository owner with counsel | `H-05`, privacy analysis | n/a | storage growth series |
| `R-08` | Do not use testssl.sh, Wazuh or MVT in this initiative. | verified (owner directive in issue #70) | Repository owner | none | n/a | dependency and source review |
| `R-09` | Treat ZAP and Nuclei as unapproved; any adoption needs an ADR, pinned digest, SBOM and scope authorisation. | deferred | Repository owner | ADR-0005 extension, legal review | do not install | supply-chain gate |
| `R-10` | Specify authorised-target scope, SSRF controls and a stop switch before any `IND-01` work. | deferred | Repository owner, security reviewer | `THR-040`, `PRQ-23`, `REQ-046` | no observation job runs | job-budget and denial counters |
| `R-11` | Store source, time and version for every severity or exploit score and require human decision with asset context; validate on time-separated synthetic or authorised data against a severity-only baseline. | assumed | Repository owner, security reviewer | `IND-06` decision | n/a | calibration report |
| `R-12` | Use vendor material as concept prompts only; quote no vendor price as fact. | verified (see [§14.2](#142-vendor-concept-claims-unverified)) | Document author | none | revert this note | review |
| `R-13` | Have counsel confirm UU PDP notification duties and any 2026 regulation before any deadline is configured. | deferred | Repository owner with counsel | privacy analysis open questions | n/a | legal review record |

## 16. Traceability and backlog synchronisation

### 16.1 Trace from capability to evidence

Only identifiers that exist in this repository are used. `UI-`, `TBL-`, `PERM-`, `API-`, `EVT-` and `TST-` are not allocated (PRD section 12), so those columns state what the later step must supply. A gate listed is the one expected to evidence the control, not a passed gate.

| IND | CAP and REQ it would reuse | Threats and controls (proposals marked) | API, data and UX | Test and evidence |
| --- | --- | --- | --- | --- |
| `IND-01` | `CAP-09`: `REQ-046`; platform: `REQ-028`, `REQ-027` | `THR-040`, `THR-023`, `THR-005`; `PRQ-23` (proposal), `PRQ-15` (proposal) | contract, schema and screens unallocated | no gate covers SSRF today (threat model section 8, group I) |
| `IND-02` | `CAP-03`: `REQ-012`, `REQ-014`; `CAP-01`: `REQ-001` | `THR-016`, `THR-017`, `THR-024`, `THR-025`; `PRQ-13`, `PRQ-16` (proposals); `PPRQ-01`, `PPRQ-20` (proposals) | unallocated; machine-credential scope for observations | `VG-06` for isolation; tests unallocated |
| `IND-03` | `CAP-06`: `REQ-033` to `REQ-039`; `CAP-05`: `REQ-020`, `REQ-023` | `THR-037`, `THR-038`, `THR-039`, `THR-027`; `PRQ-18` (proposal) | AsyncAPI event schema unallocated (#23) | `VG-11`, `VG-09`; scenarios `S-1` to `S-3`, `S-6` of [§11](#11-benchmark-and-parity-methodology) |
| `IND-04` | `CAP-05`: `REQ-021`, `REQ-022`; `CAP-07`: `REQ-044` | `THR-033`; `PRQ-20` (proposal); `PPRQ-11` (proposal) | unallocated | `VG-06`; restore check under `VG-12` |
| `IND-05` | `CAP-07`: `REQ-043`, `REQ-085` | `THR-048`; `PPRQ-20` (proposal) | unallocated | privacy review, not a gate today |
| `IND-06` | `CAP-05`: `REQ-024`; `CAP-03`: `REQ-018` | `THR-029`, `THR-036`; `PPRQ-15`, `PPRQ-16` (proposals) | unallocated | `VG-07`; tests unallocated |

### 16.2 Existing backlog

No new issue was created; related work already has a home. Dependency edges are informational and grant no authority.

| Issue | Relation to this note |
| --- | --- |
| #11, #12, #13, #15, #16, #18, #20 | Implementation foundations any IND design would reuse (tenant transaction, authorisation context, request middleware, error taxonomy, first vertical slice); blocked until Gate 9 |
| #19 | Audit events and outbox: the main reuse target for `IND-03` and `IND-04` |
| #22 | Security, RLS and rollback test matrix: where `S-5` and `S-6` negative tests would live; its no-silent-skip rule matches the audit finding |
| #23 | OpenAPI and AsyncAPI boundaries: where an IND event contract would be reviewed |
| #63 | Threat model and privacy analysis; open although merged, and any IND capability would need its addenda |
| #72 | Rate limit and distributed admission research; feeds `R-05` |
| #73 | Security CI leg (gitleaks, OpenGrep); no IND dependency, but its supply-chain baseline applies to any future tool |
| #74, #75 | Agent instructions; unrelated except for the rules this work follows |

A new tracker is warranted only after the owner decides to add an intelligence capability (a PRD revision issue, then the lifecycle steps). That is an owner decision and is not taken here.

## 17. Acceptance criteria status

Status of the acceptance criteria of issue #70 against this version. "Met as a document" means the written artefact exists and passes the documentation gate; it does not mean the research outcome is validated by measurement.

| Criterion | Status | Evidence in this note |
| --- | --- | --- |
| Workload hypotheses, parity and benchmark methodology (p95/p99, isolation, memory, failure), backup and rollback, decision criteria, no production-readiness claim | Met as a document | [§10](#10-workload-hypotheses), [§11](#11-benchmark-and-parity-methodology), [§12](#12-backup-rollback-and-monitoring), [§13](#13-decision-criteria-and-dispositions) |
| Source and licence register per version and SPDX; no vendor code, UI, assets, SDK, new dependency, real data or unauthorised access | Met as a document for the six candidate tools and the vendor page | [§14](#14-source-and-licence-register-by-version); no tool installed, no dependency or vendor material added |
| Each recommendation has status, owner, dependencies, rollback and monitoring | Met as a document | [§15](#15-recommendation-register) |
| Addendum: security workload parity with AWCMS, synthetic ingest, p95/p99, resource cost, RLS and recovery; no tool installation, product code, authority transfer or gate change | Methodology met; measurement not possible | No AWCMS equivalent workload exists ([§9](#9-repository-audit-at-the-pinned-commit)) and no AWBMS runtime exists, so nothing was measured |
| Addendum: review of PR #71, reference validation per version and ownership, docs checks, index, changeset, milestone and Projects coordination | Partly met | PR #71 is merged; licence references re-checked per tag; docs gate, index and changeset done; no issue carries a milestone, and board placement beyond issue #70 appearing in project "AhliWeb Engineering" was not verified; most standards references were not re-verified |
| Addendum (v1.2.0): reconcile CAP/REQ and ADR, provenance, validated contracts, threat and privacy analysis, tests; Gate 9 before implementation, Gate 15 before release | Reconciliation met; the rest cannot yet be | [§16](#16-traceability-and-backlog-synchronisation); contracts, tests and contributor provenance do not exist and are human or later-lifecycle work |

Remaining items need owner decisions (adding any capability, retention, targets, counsel review), human work (provenance attestation, security and privacy review) or an AWBMS runtime that does not exist.

**Owner decision, 2026-12-08** (standard decision dialog): *"Tunda, tutup #70 (Disarankan)"*. The intelligence capability stays outside the v1 PRD, and issue #70 is closed. Retention (`R-07`), row size and the other deferred items are reconsidered only if a PRD revision admits the capability under a new tracker. The unmet rows above are no longer tracked in #70. This decision does not record any human review of this note.

## Changelog

### 2026-12-08 - v1.4.1

- Record the owner decision to keep the capability deferred and close #70. Tracker line and §17 closing paragraph updated; no other content change.

### 2026-11-29 - v1.4.0

- Audit of code, migrations, contracts, tests, CI, gates and issues against `main` `6c373e5`; added workload hypotheses, benchmark and parity methodology, backup, rollback and monitoring, decision criteria, a licence register per tag, an unverified-vendor-claims section, a recommendation register, traceability to existing identifiers, backlog synchronisation and acceptance status. Pinned snapshot updated. Issue #70 stays open.

### 2026-11-28 - v1.3.0

- Takeover: adopted the repository's document-control layout, replaced vendor-specific content with a neutral origin statement, corrected the TLS and SP 800-53 references, marked unverifiable references and the external spike, labelled every item proposed, added §8, the index entry and a changeset.

### 2026-11-28 - v1.2.0

- Independent reconstruction replacing unapproved components; proposed local acceptance.

### 2026-11-28 - v1.1.0

- Follow-up research, local acceptance and licence register.

### 2026-11-28 - v1.0.0

- Initial research, local ownership and controls.
