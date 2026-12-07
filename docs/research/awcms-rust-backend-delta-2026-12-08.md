# AWBMS — AWCMS backend modernization and Rust migration delta

- Document version: v0.2.1
- Date: 2026-12-08 (WIB)
- Status: RESEARCH / PROPOSED; not an ADR, scope approval or gate evidence. v0.2.0 adds the generated pinned delta against tag `v10.12.0` (§9); the keep-pin versus refresh decision is the owner's and is not made here. v0.2.1 records only that the owner decided on 2026-12-08 in [ADR-0012](../adr/0012-keep-vg-01-pin-and-refresh-to-release-tag-before-vg-05.md): keep the pin through Stage 2 and refresh to a release tag before `VG-05`.
- Tracker: [#89](https://github.com/ahliweb/awbms/issues/89).
- Lifecycle: step 3 input; steps 4–8 and human Gate 9 remain prerequisites for product code.
- Evidence: AWBMS main `bf610fa6e4cb2495d633c243c70826f2780e0e6d`; AWCMS main `05b6efb9530effc5ae1e27a6d94453d44628dc38`; AWCMS-Astro main pointer `a197165dc0b8bfe65092d5da2e48c67559859b1c` (pointer only; consumer tree not audited). Read using GitHub repository API/file retrieval, not a local checkout. No commands, application tests or benchmark executed for the §1–§8 observations (v0.1.0). The §9 pinned delta (v0.2.0) was generated with the commands recorded there; still no application test or benchmark executed.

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

Unknown at v0.1.0 (migration count and hash delta, descriptor count and consumer paths are now answered for tag `v10.12.0` in §9): exact migration count and hash delta, current enabled modules, route-level permission coverage, live schemas/grants, deployed versions, production data sizes, consumer API calls and runtime SLOs. A directory listing is not behavioural proof. Generate a reproducible machine-readable inventory using existing vg01 tooling on an isolated checkout; no private data or credentials. Use AWCMS-Astro pinned consumer sources in the next review. Do not copy runtime source into AWBMS.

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
| pinned delta and owner refresh decision | #89 | generated diff, hashes, affected controls, successor ADR proposal; the generated diff and hashes are in §9 (v0.2.0); owner decision recorded in [ADR-0012](../adr/0012-keep-vg-01-pin-and-refresh-to-release-tag-before-vg-05.md) |
| feed threat/privacy delta into review | #63 | updated threat model and human review, no premature sign-off |
| contract and consumer parity spec | #23 | routes/events/auth matrix, mocks, compatibility plan |
| ownership and dependency rules | #24 | one table/queue owner, module DAG and exception review |
| security, transaction and rollback verification | #22 | negative tests and restore/rollback matrix |
| first implementation slice | #20 | only after Gate 9 and selected scope; no unblock here |

Research can proceed now; implementation remains blocked. The proposed refresh decision is to select a release tag after reviewing delta rather than chase main. Keep current frozen baseline until explicit successor ADR. Do not change gate status, approved scope, AWCMS production routing, source dependencies or VERSION in this research change. Report unknowns and failures, do not self-approve. Issue #89 remains open pending the owner decision; the pinned delta against `v10.12.0` is generated in §9 (v0.2.0).

## 9. Generated pinned delta (v10.12.0)

Added in v0.2.0. This section answers acceptance criteria 1 and 2 of #89. It is a research observation: it does not refresh the frozen baseline, change `gates.json`, approve scope or decide keep-pin versus refresh. Claim labels follow the repository convention: [F] was produced by a command listed here; [C] is a claim read from file names or counts without reading behaviour; [R] is reasoning; Unknown is stated as such.

### 9.1 Pinned inputs

| Input | SHA | How resolved |
| --- | --- | --- |
| AWCMS frozen (v10.1.0, ADR-0007) | `11f2e95a47b1328a820f976d60f978c38a067903` | `contracts/legacy/awcms/frozen/provenance.json` |
| AWCMS observed, tag `v10.12.0` | `765e52c7aca35e91a57ed24fc04a035176a32c95` | `gh api repos/ahliweb/awcms/commits/v10.12.0 --jq .sha`; the tag is annotated (tag object `afe8766b34a58b63e33930e348bf75dedfb57fba`), so the commit SHA is the dereferenced one; `package.json` version `10.12.0` |
| AWCMS-Astro frozen | `7b753be619244541b817d5d8e7d3b72cfe88d4f9` | `provenance.json` (`package.json` version `0.4.0`) |
| AWCMS-Astro observed, tag `v0.7.2` | `e0f34134d257553079e2431274bd911365f2f4e1` | `gh api repos/ahliweb/awcms-astro/commits/v0.7.2 --jq .sha` (`package.json` version `0.7.2`; latest of tags `v0.7.2`, `v0.7.1`, `v0.7.0`, `v0.6.4` at 2026-12-08) |

[F] AWCMS `main` resolved to `125148e0e76d45e6db3e885568af9183fa81d458` on 2026-12-08, which differs from the `05b6efb…` snapshot cited in §2: `main` keeps moving, which is the reason to pin a release tag.

### 9.2 Command, exit code and reproducibility

```bash
tools/vg01_baseline_delta.sh --out <scratch-dir> \
  --awcms-head 765e52c7aca35e91a57ed24fc04a035176a32c95 \
  --astro-head e0f34134d257553079e2431274bd911365f2f4e1
```

[F] Exit code 2 (ALERT: contract, schema, security or consumer-surface change), verdict `alert`, `baselineRefreshed: false`. AWCMS compare: status `ahead`, 399 commits ahead, 0 behind, file-list method `git-diff` (the compare API list is capped at 300 files, so the tool fell back to a shallow blobless fetch). AWCMS-Astro compare: `ahead`, 207 commits ahead, 0 behind, method `git-diff`.

Raw output was written outside `contracts/legacy` and is not committed: the JSON report is about 295 KB, over the 50 KB threshold for committing generated output, and no repository directory holds such reports. SHA-256 of the raw outputs from the run recorded here:

| File | SHA-256 |
| --- | --- |
| `baseline-delta.json` | `30811f5b04e67a7968823a9fda4a8cabb35b361465168d14103d7f497f354fc8` |
| `baseline-delta.md` | `326d11b6a54744e6ce64259e914f0401350ac788ee960119409f87aebe0d57eb` |

The result depends only on the pinned SHAs and the committed rules file `tools/vg01_baseline_delta.rules`, so a re-run with the same arguments should reproduce the counts; the output hashes above are the check. Network access to GitHub and `gh` authentication are required.

### 9.3 Class counts

[F] Counts of changed paths per class, from the tool report:

| Class | AWCMS (frozen to `v10.12.0`) | AWCMS-Astro (frozen to `v0.7.2`) |
| --- | ---: | ---: |
| api-contract | 424 | 0 |
| migration-schema | 151 | 0 |
| authorization-security | 78 | 0 |
| astro-consumer | 0 | 7 |
| behaviour-parity | 1575 | 24 |
| ci-docs | 504 | 160 |
| unclassified | 59 | 273 |
| **Total changed paths** | **2791** | **464** |

[F] Frozen-corpus pinned files that changed: AWCMS `src/modules/index.ts`, `docs/awcms/repo-inventory.md`, `openapi/awcms-public-api.openapi.yaml`, `asyncapi/awcms-domain-events.asyncapi.yaml`, `package.json`, `.github/workflows/ci.yml`; AWCMS-Astro `tests/kontrak-awcms.test.mjs`, `package.json`. `scripts/api-consumer-contract.ts` is unchanged (identical blob content at both SHAs, SHA-256 `b191cb19c1a86e4889c4011eadc36c92788487f0e2b3cb688aeae822ca6ad0f1`).

[C] Unclassified paths are mostly UI and assets (`src/components`, `src/styles`, `public/*`, `design/*`, `loadtest/*`; for Astro, 273 paths including design assets and fonts), plus `.env.example` and `Dockerfile.production`. Tool rules were not changed; whether any of them need a class is a human review item.

### 9.4 Additional reproducible evidence

[F] Migrations (`sql/*.sql`, top level), compared by Git tree blob SHA between the two AWCMS commits (GitHub trees API, `recursive=1`, not truncated), SHA-256 computed on the blob content:

| | Count |
| --- | ---: |
| Frozen (v10.1.0) | 148 |
| `v10.12.0` | 288 |
| Added | 140 |
| Modified | 0 |
| Removed | 0 |

Existing migrations are byte-identical at both SHAs (append-only history in this range). Added migration numbers run from `149` to `414` with gaps (140 files in 266 numbers); whether the gaps are intentional is Unknown. The full per-file list (status, path, SHA-256) was written to a scratch TSV with SHA-256 `888498f20ae72d184e93dfe5d2979e4ea2325341fd7da52fb1a5d283ab436628`. The migration-schema class count of 151 is larger than 140 because it also includes `scripts/db-*` and `src/lib/database/*` paths.

Content of sampled security-relevant added migrations (header comments read; the SQL bodies were not executed or reviewed line by line):

| Migration | SHA-256 | Header summary [C] |
| --- | --- | --- |
| `sql/256_awcms_idempotency_actor_scope.sql` | `ab7546080dd4a4ee74146f0875adad6ac9cb0f885eb968351e63a28acd4e3090` | idempotency key becomes `(tenant_id, request_scope, actor_key, idempotency_key)`; fixes cross-actor 409 and response disclosure |
| `sql/261_awcms_principal_other_tenant_identity.sql` | `4458b7459a97e5fca3fbc666bc22d0a19d82fc4bf0cef74518a2e079450e62d6` | SSO exemption for TOTP enrolment only when the principal has no identity in another tenant (MFA factor is principal-global) |
| `sql/260_awcms_mfa_pending_factor_binding.sql` | `c16273c853e7070cd84cf391212b9f539f7fefedf2569273b433024732da70e4` | MFA pending-factor binding (name-level only) |
| `sql/262_awcms_mfa_enrollment_grant_origin.sql` | `6dbdbc48db2042389db56dbfb3bb2b579b5145e648d9a3039c43111085f9a840` | MFA enrolment grant origin (name-level only) |
| `sql/296_awcms_trigger_function_search_path_pin.sql` | `3302acf8a20f4a45c6328fb2ddcb768ca269121bc0afe219185ff34d9e03aa85` | pins `search_path` on trigger functions to stop temp-table shadowing by roles holding TEMP |
| `sql/304_awcms_worker_credential_column_revoke.sql` | `358448e283a5d1c9ddb53e1ff9701ad42318e448a772599e8723ddefdb781462` | worker role must not read `awcms_identities.password_hash` (table-level grant had leaked new columns) |
| `sql/310_awcms_setup_role_credential_column_revoke.sql` | `ef6a7334338713a406e6651140fceb2bd2c4c02c4e38b9cae84fa73f07f9972d` | same class of fix for the setup role (name-level only) |
| `sql/408_awcms_audit_events_append_only_for_app_role.sql` | `f254ce422d048a0b472b3e8fa232f918b4ee2c3b88eaf256ae8267dab818f586` | `awcms_audit_events` becomes append-only for the runtime role (UPDATE and DELETE had been granted) |
| `sql/409_awcms_append_only_ledgers_for_app_role.sql` | `719751c465892d0d03302be963aacb1e7caab50150fe4aab111cf6f740f1f8af` | other ledgers append-only for the runtime role (name-level only) |
| `sql/276_awcms_idempotency_keys_worker_purge_grant.sql` | `6c05712dc48cf7bbf4dde4d652411d5992c62a32e2936234682617eda1fd9947` | worker purge grant on idempotency keys (name-level only) |
| `sql/224_awcms_sensitive_read_windows.sql` | `b28f57eabccb0f6516f375049826d3da49b4c20768abb425c54a09dbc97f16ad` | sensitive read windows (name-level only) |
| `sql/252_awcms_workflow_approval_immutability.sql` | `609783c8b8fa1866daa8fb4fc32b2e430bd14ce8e4fd5431fd811d7f7d882330` | workflow approval immutability (workflow is deferred, §8.3) |

[F] Module descriptors in `src/modules/index.ts`: 24 imported modules at the frozen SHA (matches `modules.json`, count 24), 40 at `v10.12.0`; 16 added, 0 removed. The 16 added are exactly the "newly observed deferred" set in §3: `tax`, `omes-control`, `inventory`, `procurement`, `hr-workforce`, `whatsapp-delivery`, `booking`, `hr-commission`, `telegram-delivery`, `channel-accounts`, `website-engagement`, `social-publishing`, `crm-leads`, `telegram-engagement`, `crm-follow-up`, `omnichannel-inbox`. The 24 frozen descriptors all remain. Registry SHA-256: frozen `6ace450a85e0181bedc661feae945c84dc333cf3144c1d8d22b6f8e8a1270ef6`, `v10.12.0` `762f57ca705f1bd2096ec59be20d19e2826b8075f0674edafc18588939b19dd4`. Descriptor presence is not enablement or production readiness (Unknown).

[F] OpenAPI `openapi/awcms-public-api.openapi.yaml` (info version `0.1.0` at both SHAs): 308 paths and 399 operations at the frozen SHA (25,052 lines), 570 paths and 742 operations at `v10.12.0` (52,582 lines). No path or operation removed; 262 paths and 343 operations added (all under `/api/v1/`; 255 in the 16 added modules and 7 in the v1 module `email`; prefixes: `omes`, `booking`, `hr-workforce`, `channel-accounts`, `crm-leads`, `procurement`, `inventory`, `whatsapp`, `hr-commission`, `omnichannel-inbox`, `crm-follow-up`, `telegram`, `social-publishing`, `telegram-engagement`, `tax`, `website-engagement`, `email`). 93 operations that exist at both SHAs have different text in their operation block (a textual comparison of the YAML block; it can include description-only edits, so it is not a count of breaking changes). Included are mutating operations of v1 modules, for example `/api/v1/auth/password/change`, `/api/v1/auth/mfa/totp/enroll/*`, `/api/v1/access/*`, blog publish/archive/purge/restore, `/api/v1/comments/*`, `/api/v1/data-lifecycle/*` and `/api/v1/identity/business-scope/assignments`. SHA-256: frozen `d72f3eb7298168274a9b8f037d905aa6261381751be7e9079935d7a5615676cf`, `v10.12.0` `db5c9fdf0ac3724d1f53b3c79e275b7104312618018d58320c4c74053c0e5fbb`. The frozen `routes.json` has 483 routes (derived from page files, not from OpenAPI), so route and operation counts are not directly comparable; a route-level regeneration is Unknown (not performed).

[F] AsyncAPI `asyncapi/awcms-domain-events.asyncapi.yaml`: 769 lines at the frozen SHA, 2,052 at `v10.12.0`. SHA-256: frozen `b661cbe711a38eb17c2db555c00a897779dbd96d1c36c2336604baed8548275a`, `v10.12.0` `a8d26ba5c929796c512ae164348e0973208fa046fabd8d859791c6f6ee346276`. A per-event diff was not produced; it is Unknown which existing v1 events changed shape. A provisional cross-domain AsyncAPI file also changed (`asyncapi/provisional/awcms-cross-domain-events.provisional.asyncapi.yaml`).

[F] AWCMS-Astro consumer paths: the set of `/api/v1/...` path strings found in `src/`, `server/`, `tests/kontrak-awcms.test.mjs` and `package.json` is identical at `7b753be…` and `e0f3413…` (access/machine-credentials, analytics/collect, auth/profile, auth/session, blog menus/posts/terms/widgets, media objects and public-origin, newsletter confirm/subscribe/unsubscribe, site-profile/composed, site-search query/suggest). The frozen `astro-consumer.json` lists 13 consumed and 2 committed paths. The 7 `astro-consumer` class paths include `tests/kontrak-awcms.test.mjs` (adds an optional `seoTitle` field expectation for blog posts, "G-05", described there as a 2026-11-20 owner decision on the Astro side), `server/penyaji.mjs`, `server/purge-cdn.mjs` (new Cloudflare cache purge script, 212 lines), `src/config/site.ts`, `.env.example` and `package.json` (Bun `1.3.14` to `1.4.5`, Astro `^7.2.4` to `^7.4.12`). Whether `seoTitle` is returned by the frozen API is Unknown; if not, it is a response-field addition that the Rust side would have to emit or deliberately omit.

### 9.5 Review of each delta class against approved v1 scope

Scope reference: Blueprint §8.2 (16 capabilities in v1) and §8.3 (8 capabilities that remain in AWCMS). Issue references: #63 threat model and privacy review, #22 security/transaction/rollback verification, #23 contract and consumer parity, #24 ownership and dependency rules, #72 native rate limit parity. This review is [R] based on counts, names and sampled headers, not on a line-by-line reading of changed code.

| Class (AWCMS / Astro count) | Relation to v1 scope | Missing evidence | Security risk | Backward-compatibility risk | Issues |
| --- | --- | --- | --- | --- | --- |
| api-contract (424 / 0) | 380 changed paths are under `src/pages/api`. Of the 262 added OpenAPI paths, 255 belong to modules outside §8.2 and §8.3 and 7 (`/api/v1/email`) to the v1 module `email`; changed operations of v1 modules (identity, access, MFA, blog, data-lifecycle, email) are in v1 | route-level method, guard and error matrix at `v10.12.0`; per-operation diff of the 93 changed blocks; per-event AsyncAPI diff; which v1 responses changed shape | new mutating routes in deferred modules widen what a shared tenant database exposes; changed auth and MFA operations may change required step-up or error codes | the frozen contract fixtures (483 routes) describe v10.1.0; a native API built to them could diverge on the 93 changed operations. Added routes alone are additive | #23 (primary), #24, #63 |
| migration-schema (151 / 0) | 140 new migrations, none modifying earlier ones. By name, 12 or more touch v1 areas (idempotency, MFA, audit, grants, search_path); most others add tables and grants for modules outside v1 | full read of the 140 migrations; which touch v1 tables, columns, roles or FORCE RLS; resulting grant and RLS catalog at `v10.12.0` (the `live` frozen evidence is for v10.1.0) | high relevance: audit append-only (408, 409), credential column revokes (304, 310), search_path pinning (296), actor-scoped idempotency (256) and principal-global MFA (261) all change security invariants the Rust schema must match or exceed; an unfixed baseline would carry the earlier weaker grants | native schema and any data transfer mapping built from v10.1.0 would miss the new columns, constraints and idempotency key shape; scope dependency on `awcms_audit_events` semantics | #22 (primary), #63, #23, #24 |
| authorization-security (78 / 0) | 40 paths in `identity-access`, 9 in `edge-cache`, 8 in `lib/security`, 4 in `tenant-admin`, 3 in `lib/auth`, plus checks and `middleware.ts`. All map to v1 capabilities | behaviour of changed authorization, session, edge-cache and tenant-resolution code; updated ABAC and access fixtures; which behaviours are tested | highest: these are the invariants of tenancy, sessions, RBAC/ABAC/SoD and cache keys; a cross-tenant or stale-credential defect found in v10.1.0 may already be fixed upstream | parity tests derived from v10.1.0 may encode behaviour that upstream has since corrected on purpose | #63 and #22 (primary), #23, #72 |
| astro-consumer (0 / 7) | direct consumer of v1 `site-profile`, `blog_content`, `media_library`, `newsletter`, `site_search`, `visitor_analytics` | contract test results against a native mock; `seoTitle` presence; CDN purge expectations from `server/purge-cdn.mjs` | the public anonymous write surface (newsletter, analytics collect) is unchanged in path set; headers and CORS are not diffed | consumed path set unchanged; the added optional `seoTitle` is the only identified response-shape change; build tooling moved to Bun 1.4.5 and Astro 7.4 | #23 (primary), #72 |
| behaviour-parity (1575 / 24) | mixed: tests and fixtures for all modules including those outside v1; AWCMS-Astro tests | which changed tests and fixtures concern v1 capabilities; whether fixtures contain real data (not assumed) | not assessed beyond the class definition | frozen behaviour fixtures reflect v10.1.0 and are the main parity inputs; upstream behaviour changes since then are not reflected | #23, #72 |
| ci-docs (504 / 160) | informational | none for scope; `.github/workflows/ci.yml` is a frozen-pinned file that changed | CI changes upstream could alter which security checks the legacy enforces; not assessed | none for the Rust API; the pinned manifest hashes no longer match upstream for six pinned AWCMS files and two Astro files | #63 (reference only) |
| unclassified (59 / 273) | UI, assets, load-test and deployment files (`Dockerfile.production`, `.env.example`) | human classification; whether any `.env.example` or Dockerfile change adds a new runtime configuration relevant to a Rust deployment | `.env.example` and `Dockerfile.production` were not read for new secrets handling | low for the API contract | #24 (deployment ownership), #22 |

Capability-level reading [R]: all of the 24 frozen descriptors remain, so the §8.2 and §8.3 lists still map one-to-one to existing descriptors. The 16 added descriptors are outside both lists; they do not enlarge v1. A refresh to `v10.12.0` would still need an owner decision on whether those 16 stay explicitly out of scope, because they share the tenant database, roles and `awcms_audit_events` with v1 modules and add worker roles and queue grants (names such as `*_worker_grants`, `*_dispatch_role`) that bear on #24 ownership rules and on blind dual writes.

### 9.6 What could not be established

- Route-level methods, guards and error shapes at `v10.12.0` (only OpenAPI text and path names were compared).
- Per-event AsyncAPI differences and worker ownership changes (not read).
- Content of the 140 migrations beyond the header comments of the twelve listed; RLS, FORCE RLS and grant state of a database migrated to `v10.12.0` (no database was run).
- Credential and session formats at `v10.12.0` (`credential-formats.json` is for v10.1.0; no format diff done).
- Whether the 59 AWCMS and 273 AWCMS-Astro unclassified paths contain relevant files beyond UI and assets; whether the 93 changed operation blocks are breaking.
- Deployed or enabled module set, production data size and runtime behaviour (no access, none requested).
- The raw JSON and TSV outputs are kept outside the repository; their hashes are given above, but a reviewer must re-run the command to inspect them.

### 9.7 Recommendation for the owner (not a decision)

[R] Preliminary reading: keep the current pin until the owner decides, then consider a successor ADR that selects `v10.12.0` and `v0.7.2` as a new observed baseline only together with a regenerated frozen corpus, updated provenance, parity review of the changed v1 operations and migrations, and re-execution of the affected checks (VG-01 inventory, then VG-05 for behaviour). The security-relevant migrations and changed identity-access code (§9.4, §9.5) are the main reason to prefer a release tag over the v10.1.0 pin, and the moving `main` (§9.1) is the reason not to track `main`. The cost is a rerun of the VG-01 freeze and review of 2,791 AWCMS and 464 AWCMS-Astro changed paths. The decision, its timing and any ADR remain with the owner; this document records no decision, changes no gate and unblocks no implementation before Gate 9.

## 10. References checked 2026-12-08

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

No production tests, benchmark, legal assessment, frozen inventory regeneration or CI execution performed in this research session. The §9 delta tool is read-only and wrote its raw output outside the repository.
