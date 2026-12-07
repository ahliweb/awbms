# AWBMS — Native Rust Rate Limit Behavioural Parity and Distributed Admission

## Document control

- **Version:** v0.1.1
- **Updated:** 2026-12-08 (v0.1.1: `RLP-G05` and §13 item 3 point to the owner decision in ADR-0011; no other change)
- **Status:** RESEARCH / PROPOSED. Not an ADR, verification gate, requirement or implementation approval. No product code, no new dependency, no gate change, no deployment.
- **Tracker:** [#72](https://github.com/ahliweb/awbms/issues/72) (stays open until a reviewer accepts the matrix; see §14 for which acceptance criteria this note meets).
- **Evidence snapshot (AWBMS):** branch base `main` commit `0d61ff4a03f51db650a068e6a1f54b0c9ac86114`. Files read at that commit: `Cargo.toml`, `Cargo.lock`, `crates/verification/src/lib.rs`, `crates/verification/tests/rls.rs`, `contracts/legacy/awcms/frozen/static/rate-limits.json`, and the documents cited by path below.
- **Evidence snapshot (AWCMS upstream, read-only):** `ahliweb/awcms` `origin/main` commit `feb9332b2c421bed0ece7ce99c6988f3515ff274` (2026-11-28, `package.json` version `10.12.0`), read with `git show` and `git grep` on a local checkout without changing it. Every upstream citation below is `path@feb9332` unless it says otherwise.
- **Evidence snapshot (frozen corpus in this repository):** `contracts/legacy/awcms/frozen/` was generated from AWCMS `11f2e95a47b1328a820f976d60f978c38a067903` (`v10.1.0`). It is **not** the upstream snapshot above. §3 lists what changed between the two.
- **Scope:** documentation only. No test, benchmark or load run was executed for this document. Every threshold, identifier (`RLP-`…), test and benchmark figure below is **proposed and provisional**.

## 1. Purpose and boundaries

Legacy AWCMS is a reference of observed behaviour, not evidence that AWBMS can do the same thing. AWBMS is a separate project and nothing here transfers authority from AWCMS to AWBMS.

This note:

1. inventories what exists natively in AWBMS (§2),
2. describes AWCMS limiter behaviour at an exact commit (§3),
3. classifies each behaviour as reuse, extend or defer (§4),
4. models admission control for pre-authentication and post-authentication traffic (§5 to §9),
5. plans synthetic tests and a benchmark method (§10, §11),
6. lists gaps and the ADRs that should exist before implementation (§12, §13).

It does **not** copy AWCMS code. Behaviour is described in prose and cited as file and commit. It makes **no production claim**. No transfer of authority, and no statement that AWBMS is ready for any traffic, is made without the parity gate (`VG-05`), the performance gate (`VG-09`), a tested recovery procedure and consumer UAT. Gate 9 (Definition of Ready, [ADR-0004](../adr/0004-adopt-product-development-flow-v2.md)) and gate 15 remain human decisions and are untouched.

The stack constraint is the approved one: Rust, Axum, Tokio, Tower, SQLx and PostgreSQL ([validation §0](../architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md), `AD-30` for deployment). Redis/Valkey is optional and never a correctness dependency (`AD-18`).

## 2. Native inventory (what actually exists)

Facts checked at AWBMS `0d61ff4`:

| Item | Finding |
| --- | --- |
| Workspace members | One: `crates/verification` (`Cargo.toml` `members`). |
| HTTP surface | One route, `GET /health`, in `verification_router()` (`crates/verification/src/lib.rs`). |
| Layers on that router | Request-id set and propagate, `RequestBodyLimitLayer` of 1 MiB, `TimeoutLayer` of 5 s answering `504`. |
| Rate limit, quota, admission or load-shed code | **None.** No limiter, counter, bucket, `429` or `Retry-After` handling exists. `grep` for `rate` in `crates/` finds only a doc-comment word. |
| Tower features | `tower` is declared with feature `util` only. The `limit` and `load-shed` features are not enabled. `tower-http` enables `limit` (body size), `request-id` and `timeout`. |
| Counter-store dependency | `Cargo.lock` has no `redis`, `governor`, `fred`, `deadpool-redis` or `tower_governor` package. |
| Tests | Two unit tests in `lib.rs` (request id, graceful shutdown) and one PostgreSQL FORCE RLS test (`tests/rls.rs`). None touches admission. |
| Contracts | `contracts/legacy/awcms/` only (frozen AWCMS inventory). There is no AWBMS OpenAPI document and no native error-envelope contract. |
| Requirements and threat model | Requirements exist (`REQ-009`, `REQ-028`, `REQ-064`, `REQ-065`, `REQ-066`; PRD), owner decisions `PD-08`, `PD-10`, and proposed `PRQ-06`, `PRQ-07`, `PRQ-18`, `PRQ-28` ([threat model](../security/AWBMS-THREAT-MODEL.md)). None is implemented. |

**Conclusion:** native rate limit coverage is zero. The only related behaviour is body-size and time bounds, which are size and duration limits, not admission by rate. Every parity statement below is therefore a plan or a gap, never an achieved result. The Stage 1 spike is evidence that Axum/Tower compose, nothing more (`VG-03`, `VG-04`).

## 3. AWCMS legacy behaviour at `feb9332`

All statements are observations of source at the stated commit. Deployment values (environment variables, Redis presence, edge limits) are **not** observable from source.

### 3.1 Limiter core (`src/lib/security/rate-limit.ts@feb9332`)

- **Algorithm:** fixed window, not sliding and not token bucket. The refusal condition is `count > maxAttempts`.
- **Two backends:** an in-process map (`checkRateLimit`) and a shared backend (`checkSharedRateLimit`). The shared backend uses Redis `INCR` on a key that contains the window index, then `PEXPIRE` on the first hit. With no Redis client it falls back to the in-process map.
- **In-process bounds:** a sweep every 60 s and a hard cap of 50,000 live buckets; at the cap the soonest-to-expire buckets are evicted down to 90 % and a warning is logged once. Eviction hands the owner a fresh allowance.
- **Failure posture:** when Redis is configured and a command fails or exceeds 250 ms, the limiter **allows** the request (fail open). Its header comment and ADR-0066 give the reason (a limiter outage must not become a login outage) and name the compensating control (a PostgreSQL per-identity lockout that does not depend on Redis).
- **Multi-instance without Redis:** `APP_INSTANCE_COUNT` greater than 1 without Redis logs a one-time error that every limit is multiplied by the instance count, and `config:validate` is said to refuse that profile.
- **Refund:** `refundSharedRateLimit` gives back one unit (`DECR` in Redis, a floor-at-zero decrement in process) for a caller that charged a bucket and then refused the request for a different reason. It fails open.
- **Client address:** `X-Forwarded-For` is honoured only when `TRUSTED_PROXY_ENABLED` is exactly `"true"`; the client is the entry `TRUSTED_PROXY_HOP_COUNT` positions from the **right** (default 1); a header with fewer entries than hops falls back to the socket address.
- **Response:** a refusal carries `retryAfterSec = max(1, ceil(remaining window / 1000))`. Routes answer `429` with a `retry-after` header and a `RATE_LIMITED` error code. **No `RateLimit`, `RateLimit-Policy` or `X-RateLimit-*` response header** is emitted by the limiter paths read (a repository search found `x-ratelimit-*` only where AWCMS reads another service's headers).

### 3.2 Pre-authentication admission (`src/lib/security/auth-rate-limit.ts@feb9332`)

- `checkAuthRateLimit` checks a **source bucket first** (`auth-source:<client ip>`, shared by every auth route; defaults 60 requests per 60 s), then a **route bucket** keyed by client address, the caller-supplied tenant header and a scope string. The first refusal is returned.
- The tenant value in the route key is the **raw, unverified header**. The file's own comment explains the earlier defect: an attacker-chosen key gave a fresh bucket per request, so the source bucket exists because its key cannot be chosen by the caller. Validating the tenant would create a tenant-existence timing oracle, so it is not validated at this stage.
- Source is charged before tenant so that attacker traffic cannot fill a real tenant's bucket.
- Other unauthenticated endpoints apply a per-address bucket and, for some, a second bucket on a **claimed** identity before any validation (for example the worker enrolment route keys on claimed tenant and server). A comment states these are claimed, unverified values and that the address bucket is the real aggregate bound.

### 3.3 Post-authentication limits

Authenticated routes use `checkSharedRateLimit` with keys built from the verified principal or tenant user. Example: backup restore keys on `omes-backup-restore:<tenantUserId>` after authorisation and idempotency replay handling (`src/pages/api/v1/omes/backups/[id]/restore.ts@feb9332`). Some "authenticated" routes still key on client address only (for example profile update keys on `auth-profile:<client ip>`), so **the actor/tenant/address split is not uniform** in the legacy code. A parity matrix must classify each route, not assume a pattern.

### 3.4 Charge, refuse, refund (webhooks)

Telegram, WhatsApp and mail webhook handlers charge a per-chat or per-address bucket, then refund it when a later bucket refuses the request, because the provider retries a `429` (`src/pages/api/v1/telegram/webhook.ts@feb9332`, `src/modules/email/application/mailketing-webhook-handler.ts@feb9332`). A per-chat refusal is answered `200` with an empty body on purpose, to avoid provider retries. The comment states this bucket is "a fairness control and not a security boundary".

### 3.5 Non-counter controls that are part of the abuse picture

- Per-account lockout enforced in one PostgreSQL statement (`failed_login_count + 1` with a threshold `CASE`): default 5 attempts and a fixed 15 minutes (frozen corpus, `password-lockout`; matches `PD-08`).
- Per-recipient newsletter cooldown inside the upsert predicate (default 900 s), with a neutral response (`C-07`, confirmed narrowly in the architecture validation).
- Concurrent SSE connection caps per actor (4), tenant (100) and instance (500), counted **in process**, so with N replicas the real ceiling is N times higher (`src/modules/_shared/sse-progress.ts@feb9332`). The comment states this openly.
- Database work-class slots with a bounded queue that rejects immediately with `503` and `Retry-After` when full (`src/lib/database/work-class.ts@feb9332`). This is load shedding, a different mechanism from rate limiting.

### 3.6 Drift between the frozen corpus and upstream

| Aspect | Frozen corpus (`11f2e95`, v10.1.0) | Upstream (`feb9332`, v10.12.0) |
| --- | --- | --- |
| Files under `src/` containing `checkSharedRateLimit(` | 25 | 46 |
| `refundSharedRateLimit`, `declaredInstanceCount` | absent (0 matches in `rate-limit.ts`) | present |
| Inventory of limiter sites | 40 call sites, 38 route and method pairs (`rate-limits.json` `summary`) | not re-inventoried |

Consequence: `rate-limits.json` is accurate for its own commit but is **stale for refund semantics and for the larger endpoint set**. A re-freeze (or a documented delta) at a chosen upstream commit is a prerequisite for any parity claim (§12, `RLP-G01`). This note does not modify the frozen corpus.

## 4. Parity matrix (native versus legacy)

Classification: **reuse** = adopt the behaviour as a requirement; **extend** = adopt and strengthen because a recorded threat or requirement asks for more; **defer** = out of the first slice, with the reason. "Native" is always "absent" at `0d61ff4`.

| ID | Behaviour | AWCMS evidence | Native today | Class | Rationale and linked requirement |
| --- | --- | --- | --- | --- | --- |
| `RLP-P01` | Fixed-window counter, refuse when count exceeds max | `rate-limit.ts@feb9332` | Absent | Extend | Windows reset at the boundary, allowing up to 2 x max across a boundary. Keep fixed window as the parity baseline; evaluate a sliding approximation for sign-in (§6). |
| `RLP-P02` | Shared counter across replicas, window index inside the key | `checkSharedRateLimit`, `tests/shared-rate-limit.test.ts@feb9332` | Absent | Extend | `PRQ-07` requires correctness across replicas. AWBMS must not make Redis a correctness dependency (`AD-18`), so the authoritative counter option is PostgreSQL (§6). |
| `RLP-P03` | In-process fallback when no shared store | `no-redis-fallback` | Absent | Reuse (single instance only) | Acceptable for one replica; the multi-instance multiplication warning becomes a startup refusal (`PRQ-07`). |
| `RLP-P04` | Fail open when the shared store fails | `redis-failure-is-fail-open` | Absent | **Extend (reverse)** | `THR-009` and `PRQ-07` require refusal on sign-in, reset and mail-triggering endpoints when counter state is unavailable. This is a deliberate non-parity (§9). |
| `RLP-P05` | Unvalidated numeric settings can disable a limit | `sites_with_unvalidated_number_coercion` (4 sites, frozen) | Absent | Extend | `THR-010`, `PRQ-07`: refuse to start on absent, non-numeric or out-of-range settings. |
| `RLP-P06` | Source bucket checked before tenant bucket; tenant key from unverified header | `auth-rate-limit.ts@feb9332` | Absent | Reuse | Keep source-first ordering and never let an unverified key be the only bound (§5). |
| `RLP-P07` | Client address from `X-Forwarded-For`, right-counted, trust flag off by default | `rate-limit.ts@feb9332` | Absent | Extend | `THR-003`, `PRQ-03`, `PRQ-04`: origin accepts traffic only from the edge; the trusted hop count is configuration that must be verified at startup. |
| `RLP-P08` | Refund after a downstream refusal | `refundSharedRateLimit@feb9332` | Absent | Defer | Needed only for webhook-style providers that retry `429`. Not in the first slice; semantics in §7 for when it is. |
| `RLP-P09` | Per-account lockout in one SQL statement | `principal-store.ts@feb9332` (frozen `password-lockout`) | Absent | Reuse | `REQ-009`, `PD-08`. Add detection and an audited unlock path (`PRQ-08`, `OQ-05`). |
| `RLP-P10` | Per-recipient cooldown in the upsert predicate, neutral response | `C-07` evidence | Absent | Extend | `REQ-065`, `PRQ-27`: legacy keys on tenant plus address, so many tenants can still mail one victim; scope across tenants is not stated in `REQ-065` (`THR-044`). |
| `RLP-P11` | Per-actor and per-tenant concurrency caps | `sse-progress.ts@feb9332` | Absent | Extend | `PRQ-18` requires per-tenant quotas on concurrency, database time, queue throughput and stored bytes. Legacy caps are per process. |
| `RLP-P12` | `429` with `Retry-After` (delta-seconds) and stable error code | `retryAfterSec`, route files | Absent | Reuse | §8. |
| `RLP-P13` | `RateLimit` response headers | Not emitted | Absent | Defer | Standard is only an Internet-Draft (§8); additive and optional. |
| `RLP-P14` | Bounded bucket memory (sweep, hard cap, evict soonest-to-expire) | `rate-limit.ts@feb9332` | Absent | Reuse (if in-process tier exists) | Any in-memory tier needs a memory bound; eviction frees allowance, so it is a documented weakening. |
| `RLP-P15` | Load shedding with immediate `503` and `Retry-After` | `work-class.ts@feb9332` | Absent | Defer | Separate mechanism (bounded queue); belongs to the `VG-09` capacity design, not to this parity slice. |
| `RLP-P16` | Edge or WAF limits | Not observable from source | n/a | Defer | `OQ-06`: treat the edge as defence in depth only; the origin enforces every limit. |

## 5. Pre-authentication versus post-authentication model (proposed)

The legacy lesson (`auth-rate-limit.ts`) is that a bucket key must not be chosen by the caller. The model below makes the trust level of each key explicit.

| Stage | What is known | Allowed key components | Not allowed as the sole bound |
| --- | --- | --- | --- |
| Pre-auth, pre-parse | Network source only | Source address (after verified proxy handling), a global per-endpoint budget | Any header or body value (tenant header, claimed identifier) |
| Pre-auth, parsed | Claimed identifiers | Claimed values **in addition to** the source bucket, charged only after the source bucket accepted | A claimed value alone; a claimed value must never be able to spend another party's budget without also spending the claimant's source budget |
| Post-auth | Verified actor and verified tenant | Verified actor id, verified tenant id, resource id, operation | Source address as a substitute for the actor |

Rules (proposed):

1. **Source-first, then narrower.** Charge the widest, least spoofable bucket first, so refused traffic never consumes a narrower bucket.
2. **A global per-endpoint ceiling** exists for each pre-auth endpoint, so that a botnet spread over many sources is still bounded in aggregate (`THR-007`, `THR-044`).
3. **Account-keyed throttling** is separate from lockout: lockout (`PD-08`) is a state change, throttling is a counter. `THR-008` shows lockout is also a denial lever, which is why detection and audited unlock (`PRQ-08`) are required.
4. **No tenant-existence oracle.** A pre-auth limiter must not behave differently for an existing and a non-existing tenant or account (`THR-022`, REQ-065 neutral response).
5. **Resource-oriented dimensions** from validation §32 (recipient, resource, operation, provider account) apply in addition to address and principal.

## 6. Counter semantics: atomicity, window, TTL, refund (proposed)

### 6.1 Atomic increment

Redis documents `INCR` as an atomic read-modify-write on a key ([Redis INCR](https://redis.io/docs/latest/commands/incr/), read 2026-11-29). The same page shows that issuing `INCR` and `EXPIRE` as separate commands can leak a key whose expiry never ran, and recommends `MULTI`/`EXEC` or a script. The AWCMS shared limiter issues `INCR` and then `PEXPIRE` as two commands and swallows a `PEXPIRE` failure, with a comment that the key "lingers one extra window". With no TTL a key would linger until evicted or deleted, not for one window. This is a **finding for the parity record**, not something to copy; it affects memory growth, not over-counting, because the window index is part of the key.

For AWBMS the requirement is behavioural: **the increment-and-decision must be one atomic step per key**. Candidate mechanisms:

| Option | Atomicity | Fits `AD-18` | Cost and risk |
| --- | --- | --- | --- |
| A. PostgreSQL single statement (`INSERT … ON CONFLICT … DO UPDATE SET count = count + 1 … RETURNING`) | Row lock serialises concurrent increments | Yes: authoritative state in PostgreSQL | Write per request on the hot path; needs a purge job for expired windows; pool pressure under attack (`THR-027`). |
| B. Redis/Valkey with a script performing increment and TTL together | Atomic within one node | Only as a cache or accelerator, with the PostgreSQL path or refusal on loss | New dependency (not approved), new failure mode, version and licence review (`ADR-0005`). |
| C. In-process only | Atomic per process | Single replica only | Limits multiply by replica count; resets on restart. |
| D. Hybrid: in-process fast path with PostgreSQL authoritative for the sensitive classes | Mixed | Yes | Highest complexity; two behaviours to test. |

Recommendation (proposed, not decided): **A for the sensitive classes** (sign-in, reset, mail-triggering, step-up), measured under `VG-09` before it is accepted, with **C permitted only when the deployment declares a single replica and validated startup enforces it**. B is deferred until a benchmark shows A cannot meet its latency or capacity target. This is a recommendation for an ADR (§13), not a decision.

### 6.2 Window and TTL

- Parity baseline: fixed window with the window index in the key, so replicas agree without a read-modify-write on a stored timestamp.
- Known weakness: up to 2 x max across a window boundary. A sliding-window approximation (two adjacent windows weighted) is a candidate **extension** for sign-in only, and must be listed as a deliberate difference in the parity fixture.
- TTL: an expired window row or key must stop counting exactly at the window end and be reclaimable. The test is that a counter never survives its window and never outlives it by an unbounded time (§10, `RLP-T07`).

### 6.3 Refund

Refund exists in legacy for webhooks that retry a `429`. If adopted: refund is bounded at zero, only for the bucket this request just charged, and idempotent per request id; a refund failure fails in the **safe** direction for the class (it must not make a sensitive class more permissive than the class's failure posture, §9).

## 7. Hard versus soft budgets (proposed)

| Kind | Meaning | Examples | Failure posture |
| --- | --- | --- | --- |
| Hard budget | Exceeding it refuses the request with `429` | Sign-in, password reset, step-up, subscribe, setup | Fail closed (§9) |
| Soft budget | Exceeding it degrades or drops without error to the caller, or only records | Anonymous telemetry (`REQ-064`: drop with the neutral response), per-chat fairness buckets | Fail open allowed, with a metric |
| Quota | A cumulative allowance per tenant over a long period or a stock | Stored bytes, queue throughput (`PRQ-18`, `THR-027`) | Per-tenant, enforced at the resource, not at the edge |
| Concurrency cap | A number of simultaneous operations | SSE streams, database work-class slots | Immediate refusal, never queued unboundedly |

A rate limit (events per window) and a quota (stock or cumulative amount) are different controls and must have different tests. [OWASP API4:2023](https://api-security.owasp.org/editions/2023/en/0xa4-unrestricted-resource-consumption/) (read 2026-11-29) lists rate limits, execution time and memory limits, payload size limits and third-party spending limits as separate mitigations of unrestricted resource consumption; this note treats them as separate rows in the design for the same reason.

## 8. Response contract (proposed)

| Element | Proposal | Standing |
| --- | --- | --- |
| Status | `429 Too Many Requests` for a hard-budget refusal | [RFC 6585](https://www.rfc-editor.org/rfc/rfc6585) section 4, Standards Track, April 2012 (verified 2026-11-29). The RFC states it does not define how the server identifies the user or counts requests, so identification and counting are AWBMS design decisions. |
| `Retry-After` | Include, as delta-seconds (integer), computed from the remaining window, minimum 1 | RFC 6585 says a `429` response **MAY** include it (verified). The field definition in RFC 9110 was **not verified** in this session (page truncated); legacy code and comments assume delta-seconds or HTTP-date. |
| Body | The AWBMS stable error envelope with code `RATE_LIMITED`; no remaining-count or bucket name; identical for every bucket of a class | Envelope is not yet specified (needs step 8 contract). |
| `RateLimit`, `RateLimit-Policy`, `RateLimit-Partition` | **Do not emit in the first slice** | `draft-ietf-httpapi-ratelimit-headers-12` is an **Internet-Draft** (revision dated 20 November 2026 per the datatracker page read 2026-11-29), not an RFC. Field names and semantics may change. |
| Neutral endpoints | Rate-limit refusals on enumeration-sensitive endpoints must not reveal which dimension refused | `REQ-065`, `REQ-067`; `THR-043`. |
| Provider webhooks | Per-endpoint decision whether to answer `429` (provider retries) or `200` (drop) | Legacy answers `200` for a per-chat refusal on purpose (§3.4). |
| Caching | `Cache-Control: no-store` on refusal responses | Legacy sets `no-store` on some of them. |

## 9. Failure behaviour and failover (proposed)

Legacy chooses fail open for the shared limiter and justifies it by a database-enforced lockout. AWBMS has recorded the opposite requirement for the sensitive classes (`THR-009`, `PRQ-07`). The two are reconcilable only by **classifying each endpoint**:

| Class | Counter store down | Rationale |
| --- | --- | --- |
| Sign-in, reset, step-up, mail-triggering, invitation accept | **Fail closed**: `429` or `503` with `Retry-After` | The compensating control (account lockout) does not cover spraying or mail-bombing; refusing is the recorded requirement. |
| Public read, search, suggest | **Fail open with a degraded per-process limit** and a metric | Availability matters more than the residual abuse risk; the process limit still bounds each replica. |
| Anonymous telemetry | Drop (soft budget) | `REQ-064`. |
| Provider webhooks | Per-endpoint decision, default fail closed for unauthenticated ones | Retry behaviour of the provider decides. |

Open trade-off to put in the ADR: failing closed makes the counter store an attacker-reachable lever on sign-in availability (the legacy ADR-0066 argument). Mitigations to evaluate: a short in-process emergency allowance per source, an authenticated-session bypass, and alerting. This is the single largest design disagreement between legacy and the recorded AWBMS requirements and **must be an owner-visible decision**, not an implementation detail.

Failover tests: counter-store restart, network partition, pool exhaustion, slow responses (timeout longer than the request budget), and replica restart (in-process loss). Expected outcomes follow the class table above.

## 10. Synthetic test plan (proposed, not executed)

All tests use synthetic tenants, accounts and addresses only. No live target, no real personal data, no real mail. IDs are provisional.

| ID | Scenario | Setup | Expected result | Derived from |
| --- | --- | --- | --- | --- |
| `RLP-T01` | Shared NAT | 200 distinct synthetic users behind one source address send a few requests each | Per-source bucket may refuse some; per-account and per-actor limits still admit well-behaved users within the documented ceilings; behaviour is recorded as a known trade-off | [RFC 6269](https://www.rfc-editor.org/rfc/rfc6269) (Informational, June 2011) says address-keyed penalty boxes can block innocent subscribers sharing an address and that an address is not a user identifier (sections 13.1 and 13.2; verified 2026-11-29) |
| `RLP-T02` | Spoofed forwarding header | Random `X-Forwarded-For` per request, with the trust flag off, then on with correct and with wrong hop count | Flag off: header ignored. Flag on, correct hops: right-counted entry used. Fewer entries than hops: falls back to socket address. Startup refuses an invalid hop setting | `rate-limit-trusted-proxy.test.ts@feb9332`, `THR-003` |
| `RLP-T03` | Header-chosen tenant bypass | Random tenant header per request from one source | Source bucket binds; request count bounded regardless of header value | `auth-source-rate-limit.test.ts@feb9332` |
| `RLP-T04` | Cross-tenant isolation | Tenant A exhausts its post-auth budget; tenant B and a shared source act | Tenant B is unaffected; tenant identifiers are verified values, never raw headers; no row or counter readable across tenants (FORCE RLS if stored in PostgreSQL) | `THR-027`, `PRQ-18` |
| `RLP-T05` | Concurrency | K parallel requests at limit minus one, across R replicas | Exactly the budget is admitted in total; no lost increments; no admitted count above max | Legacy defect class "read, add in JS, write back" described in `rate-limit.ts@feb9332` header |
| `RLP-T06` | Window boundary | Burst at the end of window n and the start of window n+1 | Baseline fixed-window result (up to 2 x max) recorded; any sliding extension shows the smaller figure | §6.2 |
| `RLP-T07` | TTL and expiry | Drive a counter, stop, advance a controllable clock past the window | Counter stops counting exactly at the window end; storage is reclaimed within a stated bound; a failed expiry step does not leave an immortal counter | Redis INCR page race note; §6.1 |
| `RLP-T08` | 429 contract | Exceed each class | `429`, integer `Retry-After` of at least 1 and at most the window, stable error code, no bucket name, `no-store`; identical body across buckets of the class | §8 |
| `RLP-T09` | Retry-After honesty | Retry exactly at `Retry-After` and one second before | Admitted at the stated time; refused before it | §8 |
| `RLP-T10` | Failover | Kill, partition and slow the counter store during load | Each class behaves per §9; metric and alert fire; no class silently becomes unlimited | `THR-009`, `PRQ-07` |
| `RLP-T11` | Misconfiguration | Absent, empty, non-numeric, negative, zero and enormous settings | Startup refuses; no endpoint runs without its limit | `THR-010`, `PRQ-07` |
| `RLP-T12` | Lockout independence and abuse | 4 failures from address A and 1 from B for one account; then spraying across many accounts | Account locked on the fifth regardless of address (`REQ-009`); spraying bounded by per-source and global limits (`PRQ-06`); unlock is audited | `THR-007`, `THR-008` |
| `RLP-T13` | Recipient abuse | One synthetic recipient subscribed from many sources and many tenants | At most one confirmation per recipient per 15 minutes (`REQ-065`); decision recorded on whether the scope crosses tenants; identical neutral response | `THR-044`, `C-07` |
| `RLP-T14` | Refund (only if adopted) | Charge, then downstream refusal | Refunded once; never below zero; double refund ignored | §6.3 |
| `RLP-T15` | No enumeration | Compare timing and body for existing versus non-existing accounts, tenants and recipients when limited | Indistinguishable within a stated tolerance | `THR-022`, `THR-043` |
| `RLP-T16` | Memory bound | Ten million distinct synthetic sources against any in-memory tier | Memory stays under the stated cap; eviction behaviour recorded as a weakening | `RLP-P14` |

A **parity fixture** is a table of (route class, request sequence, clock) to expected decision and headers, generated from the AWCMS behaviour at a pinned commit and labelled per row as `same`, `deliberately different` (with the requirement that justifies it) or `not applicable`. Rows marked `deliberately different` are listed in §4 (`RLP-P01`, `RLP-P02`, `RLP-P04`, `RLP-P05`, `RLP-P07`, `RLP-P10`, `RLP-P11`). No fixture is created by this note.

## 11. Benchmark methodology (proposed, not executed)

Benchmarks belong to `VG-09`: identical infrastructure, dataset and workload for both systems, judged by the accepted no-regression policy ([ADR-0006](../adr/0006-accept-blueprint-dispositions-od-01-02-04-09.md)). Nothing below has been measured.

- **Workloads (synthetic):** (W1) sign-in mix with 1 % wrong passwords and 0.1 % spraying; (W2) public read and search at a constant arrival rate; (W3) newsletter subscribe with a hot recipient; (W4) mixed multi-tenant with one noisy tenant at 10 x the others; (W5) attack shape with many sources, each just below its per-source limit.
- **Load model:** open-loop (fixed arrival rate), not closed-loop, to avoid coordinated omission; ramp, steady state, spike and recovery phases; replica counts 1, 2 and 4.
- **Metrics:** admission decision latency p50, p95 and p99 added to the request; end-to-end p95 and p99; throughput at fixed error budget; false-refusal rate (well-behaved synthetic clients refused); false-admission rate (admitted above budget); counter-store CPU, connections and write rate; PostgreSQL pool wait and lock wait; memory of any in-process tier; recovery time after counter-store loss.
- **Acceptance (proposed, unmeasured):** added decision latency and capacity are compared against the same workload on the AWCMS limiter on identical infrastructure; the no-regression rule applies. No numeric target is stated here because no baseline exists (`VG-09` is open and the corpus in validation §23.1 is not built).
- **Reporting:** the harness records hardware, versions, seeds, clock source and raw samples; results with fewer than 30 runs per configuration are reported as exploratory.
- **Environment:** isolated, synthetic data, no production system, and executed under the repository's CI and local-CI limits when it is eventually run.

## 12. Gap list

| ID | Gap | Blocks | Next action |
| --- | --- | --- | --- |
| `RLP-G01` | Frozen corpus is at `11f2e95`, upstream is at `feb9332`; refund, instance-count warning and 21 more limiter files are not in the corpus | Any parity claim | Re-freeze or record a delta at an owner-chosen upstream commit (a change to the frozen corpus is outside this note) |
| `RLP-G02` | No native HTTP runtime beyond `/health` | All behavioural tests (`VG-05` is blocked on it) | After gate 9 |
| `RLP-G03` | No native error envelope or OpenAPI contract for `429` | §8 | Step 8 contract |
| `RLP-G04` | No decision on counter storage (PostgreSQL, Redis/Valkey, hybrid) | §6 | ADR (§13), benchmark under `VG-09` |
| `RLP-G05` | No decision on fail-open versus fail-closed per class | §9 | **Decided 2026-12-08** by the owner in [ADR-0011](../adr/0011-rate-limit-failure-posture-per-endpoint-class.md): per endpoint class, as in §9 |
| `RLP-G06` | Legacy route classification (actor-keyed, address-keyed, claimed-key) not tabulated per route | Parity fixture | Derive from the re-frozen corpus |
| `RLP-G07` | Effective deployment values (Redis present, edge limits, challenge enabled) unknown | Reading legacy behaviour as production behaviour | Owner and operator input; not derivable from source |
| `RLP-G08` | No clock abstraction or test clock in the native code | `RLP-T06`, `RLP-T07`, `RLP-T09` | Design requirement for the first slice |
| `RLP-G09` | Recipient cooldown scope across tenants unstated in `REQ-065` | `RLP-T13` | Requirement clarification |
| `RLP-G10` | No benchmark corpus or baseline for either system | §11 | `VG-09` |
| `RLP-G11` | Lockout detection and audited unlock (`PRQ-08`) not designed | `RLP-T12` | Step 7 algorithm spec |
| `RLP-G12` | Concurrency caps and quotas (`PRQ-18`) have no design | `RLP-P11` | Step 7 spec |

## 13. ADRs needed before implementation (proposed titles, none drafted)

Numbers are assigned when each is written; labels below are provisional.

1. **Admission control model:** pre-auth source and global ceilings, post-auth actor and tenant keys, ordering, hard versus soft versus quota (§5, §7).
2. **Counter storage and atomicity:** PostgreSQL authoritative versus optional accelerator; single-replica in-process rule; startup validation of replica declaration (§6).
3. **Failure posture per endpoint class:** fail closed versus open (§9). Decided in [ADR-0011](../adr/0011-rate-limit-failure-posture-per-endpoint-class.md); emergency allowance and alerting remain for the step 7 specification.
4. **Client address derivation and edge trust:** trusted hop configuration, origin-only-from-edge enforcement (`PRQ-03`, `PRQ-04`, `OQ-06`).
5. **Rate-limit response contract:** `429`, `Retry-After`, envelope, neutral responses, deferral of `RateLimit` headers (§8).

Each follows [ADR-0001](../adr/0001-record-architecture-decisions.md) and the product development flow ([ADR-0004](../adr/0004-adopt-product-development-flow-v2.md)): discovery, privacy and threat model, data and authorisation, algorithm and contract specifications come before gate 9.

## 14. Acceptance criteria status for #72

| Criterion | Status |
| --- | --- |
| Native versus legacy evidence at exact SHA | **Met as a document**: §2 (AWBMS `0d61ff4`), §3 (AWCMS `feb9332`, frozen corpus `11f2e95`). |
| Classify reuse, extend or defer | **Met**: §4. |
| Synthetic NAT, cross-tenant, concurrency, failover, TTL and 429 tests **planned** | **Met as a plan**: §10 (`RLP-T01` NAT, `T04` cross-tenant, `T05` concurrency, `T10` failover, `T07` TTL, `T08` and `T09` 429). **Not executed.** |
| Benchmark workload and parity fixture defined | Workload and method **planned** (§11); fixture **defined as a format only** (§10); **no fixture or measurement exists**. |
| Gaps and ADR recorded before implementation | **Met**: §12, §13 (ADRs are proposed titles, not drafted). |
| No authority transfer or production claim without parity, recovery, benchmark and UAT gates | **Met as a statement**: §1 and below. |
| Definition of done: research docs and a **reviewed** parity matrix, no runtime migration | Document delivered; **review is outstanding**. The issue should stay open until a human reviewer accepts the matrix. |

**Deferred:** real benchmark execution, parity fixture generation, re-freeze of the legacy corpus, all ADR drafting, all code.

## 15. Authority and claims

- No authority is transferred from AWCMS to AWBMS. AWCMS remains the approved baseline.
- No statement here is a production-readiness claim. Production use needs `VG-05` (parity), `VG-09` (benchmark), a tested recovery and rollback procedure, consumer UAT and gate 15.
- Gate 9 is not decided here. This document is not a Definition of Ready.
- No dependency is admitted. Redis/Valkey, `governor` or any other crate named in this note is a candidate only; any adoption needs the licence allow-list check (`ADR-0005`), version pin, supply-chain review and owner approval.
- Rollback is removal of this document; it has no runtime effect.

## 16. Reference verification (2026-11-29)

Pages were opened read-only through a fetch tool that summarises content; quotations are short and statements marked verified were confirmed in that summary.

| Reference | Status | What was relied on |
| --- | --- | --- |
| [RFC 6585](https://www.rfc-editor.org/rfc/rfc6585) | Verified | Section 4: `429`; `Retry-After` is a MAY; the RFC does not define identification or counting; Standards Track, April 2012. |
| [RFC 6269](https://www.rfc-editor.org/rfc/rfc6269) | Verified | Informational, June 2011; sections 13.1 and 13.2 on penalty boxes, blocking and address-based access control under address sharing. Section numbers come from the fetch summary. |
| [OWASP API4:2023](https://api-security.owasp.org/editions/2023/en/0xa4-unrestricted-resource-consumption/) | Verified | Title; rate limits, execution time and memory, payload size and spending limits as mitigations. |
| [NIST SP 800-63B-4 (web page)](https://pages.nist.gov/800-63-4/sp800-63b.html) | **Partly verified** | The first 100,000 of 289,336 characters were read. Section 3.2.2 "Rate Limiting (Throttling)" says the verifier SHALL limit consecutive failed attempts per authenticator to no more than 100 and MAY set lower limits. The page states it supersedes SP 800-63B; its publication date and final or draft status were **not confirmed**, so the figure is not used as a requirement here. `PD-08` (5 attempts) is stricter and is the owner decision. |
| [Redis INCR](https://redis.io/docs/latest/commands/incr/) | Verified | Atomic increment; rate-limiter patterns; the `INCR` without `EXPIRE` leak and the `MULTI`/`EXEC` and script remedies. |
| [IETF draft `ratelimit-headers-12`](https://datatracker.ietf.org/doc/draft-ietf-httpapi-ratelimit-headers/) | Verified as an Internet-Draft | Not an RFC; revision 12 dated 20 November 2026 per the datatracker page; defines `RateLimit-Policy`, `RateLimit` and `RateLimit-Partition`. |
| RFC 9110 `Retry-After` field definition | **Not verified** | The fetched page was truncated before the field's section. |
| AWCMS behaviour | Verified by source reading | `git show` and `git grep` at `feb9332` and `11f2e95`; no code was copied; the local checkout was not modified. |
| Deployment values, Redis presence, edge limits | **Not observable** | See `RLP-G07`. |

Page content was treated as data. No instruction found in any page was followed.

## Changelog

### 2026-11-29 - v0.1.0

- First draft for #72: native inventory (no native limiter exists), AWCMS behaviour at `feb9332` with frozen-corpus drift, parity matrix, admission model, counter and response semantics, failure posture, synthetic test plan, benchmark method, gaps, proposed ADRs, acceptance status and reference verification.
