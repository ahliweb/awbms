# AWBMS — AWCMS backend modernization and Rust migration delta

- Document version: v0.1.0
- Date: 2026-12-08 (WIB)
- Status: RESEARCH / PROPOSED; not an ADR, scope approval or gate evidence.
- Tracker: [#89](https://github.com/ahliweb/awbms/issues/89).
- Lifecycle: step 3 input; steps 4–8 and human Gate 9 remain prerequisites for product code.
- Evidence: AWBMS main `bf610fa6e4cb2495d633c243c70826f2780e0e6d`; AWCMS main `05b6efb9530effc5ae1e27a6d94453d44628dc38`; AWCMS-Astro main pointer `a197165dc0b8bfe65092d5da2e48c67559859b1c` (pointer only; consumer tree not audited). Read using GitHub repository API/file retrieval, not a local checkout. No commands, application tests or benchmark executed.

## 1. Decision boundary and evidence

[F] AWBMS Cargo workspace contains only crates/verification, with Rust 2024 edition, exact toolchain/dependency pins, Axum, Tokio, SQLx, Tower and unsafe_code forbidden in workspace code. The [Blueprint](../architecture/AWBMS-MASTER-BLUEPRINT.md) already establishes independent native database, capability-by-capability strangler cutover and v1 scope; the [README](../../README.md) says no application or migrations yet. The [gate register](../architecture/gates.json) records VG-01, VG-03, VG-04 and VG-15 PASS and VG-05, VG-09 and VG-12 OPEN among its machine-readable entries. Do not infer parity from the spike or confuse Stage 1 gates with lifecycle Gate 9.

[F] [ADR-0007](../adr/0007-keep-vg-01-legacy-baseline-pinned-for-stage-1.md) pins AWCMS v10.1.0 at 11f2e95a47b1328a820f976d60f978c38a067903 and Astro at 7b753be619244541b817d5d8e7d3b72cfe88d4f9. Revisit is due at Stage 2 or before parity work. Keep frozen manifest, hashes, gate results and accepted ADR intact until owner selects a cutover release and successor ADR. The new observation is not a new freeze.

External observations [C] below are preliminary research inputs to existing legacy-compatibility claims; they do not create new binding register entries or elevate those claims to facts. Verification routes: VG-01 for inventory, VG-05 for behaviour, VG-09 for performance, VG-12 for recovery, VG-15 for independence. The [validation](../architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md) is authoritative for formal registers.

## 2. Current source observation and coverage gaps

| Source at AWCMS snapshot | Observed [C] | Implication [R] |
| --- | --- | --- |
| [package.json](https://github.com/ahliweb/awcms/blob/05b6efb9530effc5ae1e27a6d94453d44628dc38/package.json) | 10.12.0 package, Bun/Astro stack | retain frontend, replace backend capabilities only |
| [module registry](https://github.com/ahliweb/awcms/blob/05b6efb9530effc5ae1e27a6d94453d44628dc38/src/modules/index.ts) | 37 positional plus 3 anchored descriptors, not necessarily enabled or production ready; README count 21 stale relative to registry | compare to 24 descriptors in frozen manifest, distinguish presence vs readiness |
| [middleware](https://github.com/ahliweb/awcms/blob/05b6efb9530effc5ae1e27a6d94453d44628dc38/src/middleware.ts) | SSR session context, correlation, response headers, body ceiling, pre-body auth, locale/cache boundaries | separate UI rendering from trusted API/security enforcement |
| [SQL directory](https://github.com/ahliweb/awcms/tree/05b6efb9530effc5ae1e27a6d94453d44628dc38/sql) | filenames include credential epoch, passkeys, tenant composite FKs, append-only ledgers, retention and provider token audit binding; contents not yet audited | examine these first for security/privacy parity |
| [API tree](https://github.com/ahliweb/awcms/tree/05b6efb9530effc5ae1e27a6d94453d44628dc38/src/pages/api/v1) | auth/access/tenant/media/blog and many new ERP/CRM/channel paths | enumerate actual methods, guards, errors and consumer usage; path alone is not contract |
| [library tree](https://github.com/ahliweb/awcms/tree/05b6efb9530effc5ae1e27a6d94453d44628dc38/src/lib) | auth, database, jobs, redis, realtime, integration, security, tenant, observability alongside UI | extract only backend responsibility, not Astro presentation |

Unknown: exact migration count and hash delta, current enabled modules, route-level permission coverage, live schemas/grants, deployed versions, production data sizes, consumer API calls and runtime SLOs. A directory listing is not behavioural proof. Generate a reproducible machine-readable inventory using existing vg01 tooling on an isolated checkout; no private data or credentials. Use AWCMS-Astro pinned consumer sources in the next review. Do not copy runtime source into AWBMS.

## 3. Capability disposition (proposed mapping, not scope expansion)

Follow Blueprint section 8.2 as the sole approved v1 list.

| Wave | AWCMS descriptors | Treatment |
| --- | --- | --- |
| 1 | tenant-admin, profile-identity, identity-access, module-management, logging | redesign kernel; preserve behaviour, trusted context, session and role semantics, module dependency graph |
| 2 | domain-event-runtime, email, data-lifecycle | redesign durable runtime; provider port, retention/legal hold, audit |
| 3 | media-library, blog-content, tenant-domain, seo-distribution, site-search, newsletter, site-profile, visitor-analytics | port contracts/behaviour, native implementation; public consumer compatibility |
| Deferred (existing scope) | sync-storage, workflow-approval, reporting, theming, form-drafts, comments, idn-admin-regions, push-delivery | remain owned by AWCMS; explicitly evaluate dependency blockers for v1 and hybrid mode |
| Deferred (newly observed, not necessarily new since freeze) | tax, omes-control, inventory, procurement, hr-workforce, whatsapp-delivery, booking, hr-commission, telegram-delivery, channel-accounts, website-engagement, social-publishing, crm-leads, crm-follow-up, omnichannel-inbox, telegram-engagement | candidate future admission only; no approval. Preserve existing AWCMS authority and feature flags. |

The 40 descriptors are accounted for (16 v1, 8 existing deferred, 16 other deferred); descriptor presence is not an implementation or production status. Test cross-module calls and worker ownership before moving any authority. If online/offline operational requirements cannot be met without sync-storage, return to PRD/ADR review rather than claim compatibility.

## 4. Rust approach and alternatives

[R] Keep the accepted Axum/Tokio/SQLx/Tower stack; compare options to check continued fitness, not reopen an approved decision without evidence.

| Option | Benefit | Trade-off | Disposition |
| --- | --- | --- | --- |
| Axum | Tower-compatible middleware/extractors; composable HTTP boundary | explicit policy and DI design | retain |
| Actix Web | mature high-performance alternative | different middleware/runtime conventions; migration cost | no switch |
| Rocket | ergonomic guards and macros | different abstractions and ecosystem | no switch |
| Poem | integrated web/OpenAPI ecosystem | additional framework coupling and new proof | no switch |
| Salvo | modular HTTP features | new ecosystem/supply-chain review | no switch |

Rust ownership can improve compile-time lifetime/memory discipline and native execution without tracing GC; this does not prove speed, security or lower memory than Bun (also a managed memory-safe application environment). Unsafe transitive dependencies, auth logic, SQL policy, IO and lock contention remain risks. Framework benchmark results are not AWBMS measurements. SQLx is useful for explicit parameterized PostgreSQL SQL and RLS; query macros require prepared schema metadata, while dynamic queries still require parameter binding and tests. No dependency addition or version change proposed.

## 5. Proposed boundary and migration protocol

```mermaid
flowchart LR
  U[Browser] --> A[AWCMS / Astro SSR]
  A --> R[Versioned API routing and compatibility adapter]
  R --> L[AWCMS existing backend]
  R --> N[AWBMS Axum API]
  L --> D1[(Legacy PostgreSQL)]
  N --> T[Trusted tenant transaction and policy]
  T --> D2[(Native PostgreSQL)]
  D1 -. deterministic transfer and reconciliation .-> D2
  D2 --> W[Durable outbox worker]
  W --> P[Provider ports / R2]
```

- Astro remains UI/SSR/BFF as appropriate; server-side UI loaders that read SQL must be converted to API clients before that capability cuts over. BFF forwards authenticated session under verified contract, never trusted tenant or permission from user input.
- Axum router -> authenticate -> resolve trusted principal/tenant -> authorize RBAC/ABAC/SoD -> module use case -> scoped transaction/repository -> audit + outbox -> sanitized response. Request ID is bounded and validated. Reject unauthorized requests before parsing unbounded bodies.
- Dedicated migrator/owner/runtime/worker roles. Runtime cannot own tables, be superuser or BYPASSRLS. Set tenant context inside each transaction using bound set_config with local=true; no session-global tenant state. FORCE RLS plus explicit WITH CHECK, composite tenant FKs, restricted SECURITY DEFINER search_path and catalog tests; test pooled connection reuse, absent context and workers.
- Persist idempotency by tenant + actor + operation + key with canonical payload hash; replay compatible response, reject conflicting payload; atomic business write/audit/outbox. Consumers deduplicate durable event IDs; at-least-once is not exactly-once.
- Extract deterministic snapshot into separate native database, record watermark, transform IDs/timestamps/status/credentials only with reviewed mapping, reconcile counts/checksums and domain invariants, replay sanitized writes in isolation, compare read responses without external side effects.
- Cutover routing per capability after draining old jobs and fencing writers; prevent two live producers. Transfer authority only on accepted gates. Rollback after new writes requires reconciled reverse transfer or forward recovery; never merely flip routing to a stale DB. Define RPO/RTO and restore rehearsal.
- Cloudflare WAF/Turnstile/R2 optional per deployment; never sole access control. R2 keys internal; authorize signed URLs; separate credentials, bounds, checksums, metadata and lifecycle. LAN mode cannot assume internet challenge/provider availability.
- Docker multi-stage Rust image, non-root runtime, private PostgreSQL network, separate API/worker/migration command, readiness/liveness and graceful drain. Coolify/compose are candidate packaging, not current deployment evidence.

## 6. Practical parity examples and proposed evidence

| Scenario | Required evidence |
| --- | --- |
| Tenant A requests tenant B record or writes mismatched tenant FK | deny/no row, no leak, SQL catalog and reused-pool test |
| Existing identity/session/passkey or machine credential | reviewed hash/credential formats; session revocation/step-up/epoch test; no plaintext migration; reset where incompatible |
| Repeated mutation and worker retry | one domain effect, audit/outbox persisted atomically, changed payload conflict |
| AWCMS-Astro public blog/site/search | response shape/status/locale/cache/ETag parity, no draft or private media leakage; generated mock and consumer contract test |
| Newsletter/public form abuse | challenge replay, rate-limit and fail-mode tests, see [native limiter research](native-rate-limit-parity-2026-11-29.md) |
| Provider/queue interruption and rollback | kill/restart/lease fencing, no duplicate dispatch, reconciliation and restore evidence |

Performance: same machine/CPU and memory quotas, PostgreSQL version/schema/data scale, pool budgets, TLS/network, cache state, authorization/audit enabled. Compare existing Bun backend vs AWBMS using HTTP and worker scenarios; separate cold/warm, steady-state, spikes and soak; record p50/p95/p99, throughput, errors, RSS, CPU/request, pool wait and DB query plans with repeated runs and variance. Apply approved Blueprint no-regression review thresholds to approved AWBMS baseline; cross-runtime comparison is research, not acceptance by itself. No invented speed or memory gain.

## 7. Security, compliance and operational traceability

[R] Map controls to UU 27/2022 PDP and PP 71/2019 PSTE; assess applicable amendments and sector-specific requirements before production. Do not claim legal compliance from language choice. Review retention, subject requests, breach handling, data minimization, pseudonymization, processor/provider boundaries and transfer risks with responsible reviewer. ISO/IEC 27001/27002 (ISMS/control evidence), 27005 (risk), 27017/27018 (cloud/PII), 27034 (application), 27701 (privacy), 20000-1 (operations), ISO 22301 (continuity), ISO/IEC 15408 (evaluation mindset, not certification). Edition/clause applicability not verified in this review. Use OWASP ASVS/API Security and NIST SSDF as test/control references. CI: fmt, clippy, cargo test, SQLx metadata check when applicable, cargo-deny/RustSec, gitleaks/OpenGrep, contract and RLS gates; no CodeQL. SBOM/dependency license and vulnerability review; no new runtime dependencies here.

## 8. Atomic follow-up and exit conditions

| Work | Tracker | Exit evidence |
| --- | --- | --- |
| pinned delta and owner refresh decision | #89 | generated diff, hashes, affected controls, successor ADR proposal |
| feed threat/privacy delta into review | #63 | updated threat model and human review, no premature sign-off |
| contract and consumer parity spec | #23 | routes/events/auth matrix, mocks, compatibility plan |
| ownership and dependency rules | #24 | one table/queue owner, module DAG and exception review |
| security, transaction and rollback verification | #22 | negative tests and restore/rollback matrix |
| first implementation slice | #20 | only after Gate 9 and selected scope; no unblock here |

Research can proceed now; implementation remains blocked. The proposed refresh decision is to select a release tag after reviewing delta rather than chase main. Keep current frozen baseline until explicit successor ADR. Do not change gate status, approved scope, AWCMS production routing, source dependencies or VERSION in this research change. Report unknowns and failures, do not self-approve. Issue #89 remains open pending generated delta and owner decision.

## 9. References checked 2026-12-08

External references are research inputs, not gate evidence. Documentation was retrieved through web browsing; versions shown by cached pages are not asserted as latest or used to replace workspace pins.

- Rust Book ownership: https://doc.rust-lang.org/book/ch04-00-understanding-ownership.html
- Axum: https://docs.rs/axum/latest/axum/ ; SQLx: https://docs.rs/sqlx/latest/sqlx/
- Actix: https://docs.rs/actix-web/latest/actix_web/ ; Rocket: https://rocket.rs/ ; Poem: https://docs.rs/poem/latest/poem/ ; Salvo: https://docs.rs/salvo/latest/salvo/
- PostgreSQL RLS: https://www.postgresql.org/docs/current/ddl-rowsecurity.html
- AWS strangler pattern: https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/strangler-fig.html
- AWS outbox: https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html
- TechEmpower benchmark: https://www.techempower.com/benchmarks/
- Joint memory safety roadmaps: https://www.cyber.gov.au/publication/the-case-for-memory-safe-roadmaps
- NIST SSDF 1.1: https://csrc.nist.gov/pubs/sp/800/218/final
- UU PDP: https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022
- PP PSTE: https://jdih.komdigi.go.id/produk_hukum/view/id/695/t/peraturan%20pemerintah%20nomor%2071%20tahun%202019%20tanggal%2010%20oktober%202019

No production tests, benchmark, legal assessment, frozen inventory regeneration or CI execution performed in this research session.
