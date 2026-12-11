# AWBMS Step 7 — Domain and Verification Algorithm Specification

| Field | Value |
|---|---|
| Document version | v0.3.1 |
| Date | 2026-12-10 |
| Status | **ACCEPTED as the step 7 output at v0.2.0 by [ADR-0020](../adr/0020-accept-step-5-to-8-artifacts.md) (owner, 2026-12-09) and revised from v0.3.0 under [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) (owner, 2026-12-10); revisable only by ADR, including after the #63 review; not a gate 9 decision and no authorisation of code.** This document decides nothing. Where it relies on an accepted decision it cites the ADR; every other statement is a proposal `[R]`, an assumption `[A]` or an open item `[O]`. v0.1.1: the owner chose A1, B1, C-1a, C-2a, C-3a and D1 of §9 on 2026-12-08, recorded in [ADR-0016](../adr/0016-step-7-algorithm-decisions.md); this document still decides nothing by itself. v0.1.2: the findings `X-01`…`X-22` of [section 10](#10-findings-on-other-documents) were applied, in the one alignment change that the owner chose on 2026-12-08 (recorded in [ADR-0016](../adr/0016-step-7-algorithm-decisions.md)), to the [ERD v0.3.0](../data/AWBMS-ERD-DATA-DICTIONARY.md) and the [authorization matrix v0.2.0](../security/AWBMS-AUTHORIZATION-MATRIX.md) (each has a change map; `X-10` was not applied); the findings that concern the PRD, the Master Blueprint, the architecture validation and the threat model are collected in the [revision proposals](../product/AWBMS-REVISION-PROPOSALS-2026-12-08.md), which await an owner decision. Only this row and the version changed; the text of the specification, including section 10, is kept as written at v0.1.1 v0.1.3: `SO-12` / `X-10` answered by the owner in [ADR-0017](../adr/0017-revisions-after-steps-5-to-7.md) (option 1: rate alerts and `allowed_cidrs`, no networks stored); the body below is unchanged v0.2.0: applies the findings `F8-02`, `F8-10`, `F8-11`, `F8-12` and `F8-13` of [§13 of the step 8 contracts document](AWBMS-CONTRACTS-STEP-8.md#13-findings-on-other-documents), which the owner chose to apply in one alignment change on 2026-12-08 ([ADR-0018](../adr/0018-step-8-contract-decisions.md)): the legacy machine credential carries a tenant locator (§4.3 note A, `ALG-09`, `SO-02`), a reject step in `ALG-10`, the anonymous subject-request routes in `ALG-17` and `ALG-02`, the event catalogue (new §4.7, `ALG-19`), and the delivery of the export link (`ALG-17`, `ALG-21`, new `SO-14`); this document still decides nothing by itself. The change map is in [§12](#12-changes-in-v020) v0.2.1: status line only, recording the acceptance by ADR-0020; the content accepted is v0.2.0 and is unchanged. v0.3.0: applies, in the alignment change of `#134`, the points of [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) that change an algorithm (`RR-01` the token stays sealed from the outbox to the send, `RR-02` the system composes the security link, `RR-03` the broker-bound session, `RR-06` the life of an export archive, `RR-10` the anonymous body limit, `RR-15` operator authentication and the suspension alert) and the findings of the [security and privacy re-review](../security/AWBMS-SECURITY-PRIVACY-REREVIEW.md) with no decision pending (`RR-04`, `RR-05`, `RR-07`, `RR-09`, `RR-11`, `RR-12`, `RR-22`); adds the verification obligations `ALG-01.V6`, `ALG-01.V7`, `ALG-06.V8`, `ALG-08.V4`, `ALG-08.V5`, `ALG-11.V4`, `ALG-17.V6`, `ALG-17.V7`, `ALG-18.V8`…`ALG-18.V10`, `ALG-20.V5`, `ALG-21.V5` and `ALG-22.V5`; this document still decides nothing beyond those ADR points. The change map is in [§13](#13-changes-in-v030) v0.3.1: the rotation consequence of `RR-03` is decided by [ADR-0022](../adr/0022-school-domain-admission-path-and-adr-0021-open-items.md) point 4; the body is otherwise unchanged |
| Tracker | [#106](https://github.com/ahliweb/awbms/issues/106) |
| Lifecycle stage | Step 7 — Domain / Verification Algorithm Specification ([ADR-0004](../adr/0004-adopt-product-development-flow-v2.md), [validation §50](../architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md#50-mandatory-engineering-lifecycle)) |
| Inputs | [AWBMS PRD](../product/AWBMS-PRD.md) (`REQ-`, `PD-`, `CAP-`, `MET-`); [Master Blueprint](../architecture/AWBMS-MASTER-BLUEPRINT.md) §12, §13, §15; [architecture validation](../architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md) §11.3, §12, §15, §16, §30–§33 and the `AD-`, `OD-`, `VG-` registers; [step 5 ERD and data dictionary](../data/AWBMS-ERD-DATA-DICTIONARY.md) v0.2.0 (76 tables, §10.6); [step 6 authorization matrix](../security/AWBMS-AUTHORIZATION-MATRIX.md) v0.1.2; [threat model](../security/AWBMS-THREAT-MODEL.md) (`THR-`, `PRQ-`, `OQ-`); [privacy analysis](../security/AWBMS-PRIVACY-ANALYSIS.md) (`PPRQ-`, `OQP-`); [native rate limit research](../research/native-rate-limit-parity-2026-11-29.md) §4–§9, §12; [RLS spike](../security/authorization-rls-spike-2026-12-08.md); [step 4 draft](../product/AWBMS-STEP-4-CONSUMER-INTERFACE-VALIDATION.md); [ADR-0009](../adr/0009-accept-stage-2-prd-owner-decisions-pd-01-22.md), [ADR-0010](../adr/0010-data-subject-request-deadlines-follow-uu-pdp.md), [ADR-0011](../adr/0011-rate-limit-failure-posture-per-endpoint-class.md), [ADR-0012](../adr/0012-keep-vg-01-pin-and-refresh-to-release-tag-before-vg-05.md), [ADR-0013](../adr/0013-pd-03-v1-slices-are-contract-only.md), [ADR-0014](../adr/0014-step-5-data-model-decisions.md), [ADR-0015](../adr/0015-step-6-authorization-decisions.md); [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md). Repository state read: `main` at `9aa97c8` |
| Decides | **Nothing.** No ADR, requirement, gate, register, ERD table, matrix cell or contract is changed. Points where an earlier draft needs correction are listed in [section 10](#10-findings-on-other-documents) and not edited |
| Implementation | **Blocked until gate 9.** This document contains no product code. Pseudocode is *non-normative in syntax* and *normative in the behaviour it names* only if the owner approves it; SQL fragments are illustrations, not migrations |

## Contents

1. [Purpose, scope and limits](#1-purpose-scope-and-limits)
2. [Conventions](#2-conventions)
3. [Parameters](#3-parameters)
4. [Shared building blocks](#4-shared-building-blocks)
5. [Algorithms](#5-algorithms)
6. [Answers to F-13, F-14 and F-16](#6-answers-to-f-13-f-14-and-f-16)
7. [Traceability](#7-traceability)
8. [Assumptions](#8-assumptions)
9. [Open items and owner decisions](#9-open-items-and-owner-decisions)
10. [Findings on other documents](#10-findings-on-other-documents)
11. [Hand-off to steps 8 and 9](#11-hand-off-to-steps-8-and-9)
12. [Changes in v0.2.0](#12-changes-in-v020)
13. [Changes in v0.3.0](#13-changes-in-v030)

## 1. Purpose, scope and limits

**Purpose.** Steps 5 and 6 fixed what is stored and who may touch it. Step 7 fixes **how the system behaves**: the order of effects in a request, the state machines of sessions, credentials, queues and lifecycle runs, and the exact conditions under which each algorithm refuses. The aim is that every algorithm below can be turned, without further design, into (a) a unit or property test over a pure function, (b) a state-machine test, or (c) a database-backed test that gate 9 and `VG-06`, `VG-07`, `VG-11`, `VG-14` can run.

**What an algorithm entry contains.** Each `ALG-nn` states its trigger and inputs, preconditions, the steps, postconditions, invariants (`ALG-nn.Ik`), failure modes with the safe direction (`ALG-nn.Fk`), limits (as `PRM-nn` parameters), the audit and outbox events written, traceability, and verification obligations (`ALG-nn.Vk`).

**Not in this document.**

- API shapes, HTTP status codes, the error envelope, header names, pagination and the exact request carriers of a tenant assertion (step 8, `AD-19`, `AD-21`). Outcomes are therefore **symbolic** ([section 2.2](#22-symbolic-outcomes)).
- Executable DDL, migrations, index definitions beyond what an algorithm needs to be correct (later, with `VG-09`).
- A screen or a user-interface flow: no v1 slice has an AWBMS-owned screen ([ADR-0013](../adr/0013-pd-03-v1-slices-are-contract-only.md)). Obligations on the consuming screens are written as obligations, not designed.
- Audit tamper-evidence and export (`PRQ-20`, a `Should`), the incident process (`PPRQ-15`), migration wave planning, the edge cache configuration (`PRQ-01`, `PRQ-02` are stated as obligations on responses only), observability dashboards and the key hierarchy (`PRQ-33`; algorithms here use key *purposes* and name no key store).
- Federated sign-in (`OQ-01`; the provisional `TBL-016`, `TBL-017`) and who sanitises editor markup (`OQ-02`): neither is decided, so no algorithm is written for them. If `OQ-01` is answered yes, `ALG-06` gains state, nonce, PKCE, issuer-binding and verified-claim linking steps (`THR-019`).
- Capabilities that remain in AWCMS ([Blueprint §8.3](../architecture/AWBMS-MASTER-BLUEPRINT.md#83-temporarily-remain-in-awcms)).

**Evidence limits.** `[F]` AWBMS has no HTTP runtime beyond `/health`, no limiter, no queue and no schema in code (`RLP-G02`); nothing here has been executed. Every number marked `[A]` is a proposal that a measurement (`VG-09`) may change. AWCMS behaviour is quoted only where an earlier document already records it, and keeps its `[C]` label there ([ADR-0012](../adr/0012-keep-vg-01-pin-and-refresh-to-release-tag-before-vg-05.md): the pin stays at `v10.1.0` until `#98`).

## 2. Conventions

### 2.1 Claim labels

Labels are those of [validation §0.2](../architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md#02-claim-labels).

| Label | Use in this document |
|---|---|
| `[F]` | A fact checked in this repository at `9aa97c8` (for example "`TBL-032` has no lease column"). Never a claim about PostgreSQL or Rust behaviour that was not run |
| `[C]` | A recorded claim from another document or from an external source, not re-checked here. PostgreSQL and Rust behaviours that the spike or an ADR records are `[C]` |
| `[D]` | A decision recorded in an accepted ADR or a register row |
| `[R]` | A proposal of this draft |
| `[A]` | An assumption, collected in [section 8](#8-assumptions) |
| `[O]` | An open item, collected in [section 9](#9-open-items-and-owner-decisions) |

**PostgreSQL behaviour.** `[A]` Where an algorithm relies on a documented PostgreSQL behaviour (`FOR UPDATE SKIP LOCKED`, the blocking of a second `INSERT … ON CONFLICT` on an uncommitted unique entry, transaction-local `set_config`, `session_user` surviving `SET ROLE`, advisory transaction locks, unlogged tables), the behaviour is stated as an assumption to be confirmed by the named verification, not as a fact. The RLS spike records only what its own fixture covers ([spike](../security/authorization-rls-spike-2026-12-08.md)).

### 2.2 Symbolic outcomes

Every algorithm ends in one of these outcomes. Step 8 maps them to a status, an error code and the stable envelope (`REQ-049`). **Neutral** outcomes carry the same body and the same timing class whatever the hidden cause (`PRQ-11`, `REQ-045`, `REQ-065`).

| Outcome | Meaning | Neutral |
|---|---|---|
| `OK` | The operation succeeded and committed | no |
| `OK_REPLAY` | An idempotent replay: the stored response is returned | no |
| `ACCEPTED_NEUTRAL` | Accepted, with no signal whether anything was done (subscribe, reset request, telemetry) | yes |
| `DENY_AUTHN` | Not authenticated (no, expired, revoked or unknown credential) | yes (one outcome for every cause) |
| `DENY_AUTHZ` | Authenticated, not allowed (any layer of `ALG-04`) | no, carries no deciding layer to the caller |
| `STEP_UP_REQUIRED` | A privileged operation needs a fresh step-up; no effect occurred | no |
| `NOT_FOUND_NEUTRAL` | Unknown or unverified tenant, host, token or object, indistinguishable from absence | yes |
| `INVALID` | Input failed validation; carries field-level codes that never echo the value | no |
| `CONFLICT_KEY_REUSED` | An idempotency key was reused with different content | no |
| `CONFLICT_IN_FLIGHT` | The same key is in flight; retry | no |
| `RATE_LIMITED` | A hard budget refused; carries `Retry-After` seconds | yes within a class |
| `OVERLOADED` | A concurrency cap, deadline or pool limit refused; carries `Retry-After` | no |
| `UNAVAILABLE` | A dependency failed in the closed direction (counter state for a sensitive class, key service) | no |
| `TOO_LARGE` | A size limit refused before processing | no |

### 2.3 Pseudocode conventions

- `tx.*` is a statement inside the current tenant-bound transaction ([section 4.1](#41-the-tenant-bound-transaction-tenanttx)); `pool.*` is outside any business transaction.
- `clock.now()` is the injected clock (`RLP-G08`); an algorithm never reads the system clock directly, so every time rule is testable with a fake clock.
- `keyed_hash(purpose, value)` is the keyed-hash port of [section 4.3](#43-secrets-keyed-hashes-and-tokens).
- `deny(outcome, reason_code)` ends the request; `reason_code` is for audit and metrics and never reaches the caller.
- A line `# ADR-0015` or `# REQ-006` names the rule the line implements.
- SQL fragments are written in a `text` fence and are illustrations of the intended statement shape.

### 2.4 Local identifiers

| Prefix | Meaning | Allocated |
|---|---|---|
| `ALG-nn` | An algorithm of [section 5](#5-algorithms) | here |
| `ALG-nn.Ik`, `.Fk`, `.Vk` | Invariant, failure mode, verification obligation of that algorithm | here |
| `PRM-nn` | A parameter of [section 3](#3-parameters) | here |
| `BB-nn` | A shared building block of [section 4](#4-shared-building-blocks) | here |
| `EC-x` | An admission endpoint class ([ALG-02](#alg-02-admission-control-and-rate-limit)) | here |
| `X-nn` | A finding on another document ([section 10](#10-findings-on-other-documents)) | here |

Identifiers of other documents (`REQ-`, `PD-`, `THR-`, `PRQ-`, `PPRQ-`, `OQ-`, `OQP-`, `TBL-`, `RC-`, `RLP-`, `SOD-`, `OA-`, `AZV-`, `CK-`, `F-`) keep their meaning there and are not redefined.

## 3. Parameters

Every number an algorithm uses is a parameter, so that no constant hides in prose. "Owner" means the value was set by the owner in a PRD decision (`PD-`) and is cited, not re-derived. `[A]` values are proposals.

| ID | Parameter | Value | Source |
|---|---|---|---|
| `PRM-01` | Session idle expiry | 30 minutes | `REQ-007`, `PD-06` (owner) |
| `PRM-02` | Session absolute expiry | 12 hours | `REQ-007`, `PD-06` (owner) |
| `PRM-03` | Step-up window | 10 minutes | `REQ-008`, `PD-06` (owner) |
| `PRM-04` | Lockout | 5 consecutive failures, 15 minutes, independent of client address | `REQ-009`, `PD-08` (owner) |
| `PRM-05` | Revocation bound | sessions and machine credentials 5 seconds; tenant suspension 60 seconds | `REQ-006`, `REQ-012`, `REQ-004`, `PD-07` (owner) |
| `PRM-06` | `last_seen_at` write interval | 30 seconds | `[A]` bounds write amplification (ERD `TBL-011`) |
| `PRM-07` | Request body limit | anonymous 16 KiB; a request that presents no credential reads at most 16 KiB whatever the route class (`RR-10`); the standard 128 KiB, content and webhook limits are those of step 8 | `REQ-028`, `PD-19` (owner), [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) point 5 |
| `PRM-08` | Machine credential maximum lifetime | 365 days | `REQ-012`, `PD-09` (owner) |
| `PRM-09` | Idempotency | key retained 24 hours; key length 1 to 128 characters; stored response at most 64 KiB | `REQ-039` (owner); length and size `[A]` |
| `PRM-10` | Retry limit and backoff | 8 attempts; delay `min(900 s, 5 s · 2^(n−1))` with full jitter | `REQ-035`, `PD-18` (owner); delays `[A]` |
| `PRM-11` | Dispatch lag and polling | p95 dispatch lag at most 30 s; poll at most 1 s while busy, at most 5 s while idle | `REQ-034` (owner); intervals `[A]` |
| `PRM-12` | Job lease | lease 60 s, heartbeat every 20 s, reaper every 30 s | `[A]` (`REQ-036`, validation §16) |
| `PRM-13` | Data-subject request deadlines | 72 hours (`access_copy`, `correction`, `stop_after_withdrawal`, `restrict`); 14 days (`erasure`, `portability`, `objection`); shorter legal period wins | `REQ-085`, `REQ-043`, [ADR-0010](../adr/0010-data-subject-request-deadlines-follow-uu-pdp.md) (owner) |
| `PRM-14` | Newsletter abuse limits | one confirmation per recipient per 15 minutes; 5 subscription attempts per client per 5 minutes; telemetry 100 events per client per 10 seconds | `REQ-065`, `REQ-066`, `PD-10` (owner; telemetry limit is new in `PD-10`) |
| `PRM-15` | Unsubscribe effect | mailing stops within 60 seconds | `REQ-069` (owner) |
| `PRM-16` | Unpublish propagation | 60 seconds | `REQ-057`, `PD-21` (owner) |
| `PRM-17` | Host-to-tenant cache | positive entry at most 30 s; negative entry at most 5 s; tenant status is never cached | `[A]`; `REQ-030`, `REQ-004` |
| `PRM-18` | Emergency allowance, sign-in | 5 attempts per source per 5 minutes per process, only for the sign-in and invitation-accept classes | `[A]` ([ADR-0011](../adr/0011-rate-limit-failure-posture-per-endpoint-class.md) follow-on) |
| `PRM-19` | Domain verification | challenge valid 72 h; re-verification every 24 h; deactivate after retry exhaustion (3 attempts) | `[A]` (`PRQ-15`) |
| `PRM-20` | Operator grant | maximum window 8 h; an unapproved high-impact request expires after 1 h | `[A]` (`PRQ-21`; ERD `TBL-076` leaves the window to configuration) |
| `PRM-21` | Purge | batch 1,000 rows; subject-hold refresh at most every 15 minutes; a recompute may not move a `purge_after` earlier than `now() + 24 h` | `[A]` |
| `PRM-22` | Outbox and job payload | at most 64 KiB, schema-validated at write | `[A]` (`THR-039`) |
| `PRM-23` | Password verification | stored cost parameters bounded (Argon2id memory at most 256 MiB, time at most 6, lanes at most 4) and concurrent verifications at most the number of cores | `[A]` bounds; `PRQ-12` requires bounds to exist |
| `PRM-24` | Request deadline | anonymous 5 s; authenticated read 10 s; write 15 s; statement timeout one third of the deadline | `[A]` (`REQ-029`, `REQ-073`; authenticated limits are a step 8 `[O]`, `PD-19`) |
| `PRM-25` | Provider callback | body at most 64 KiB; timestamp skew at most 5 minutes | `[A]` (`PRQ-25`) |
| `PRM-26` | Export archive and link | the archive is deleted after its first successful retrieval and at most 7 days after creation; the link is valid at most as long | [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) point 6 (the period); how the object store realises the first-retrieval deletion is `[A]` (`SO-14`) |
| `PRM-27` | Role-assignment single-holder grace | onboarding task for a second approver raised at once; no deadline | `[R]` (ADR-0015 group C) |

## 4. Shared building blocks

### 4.1 The tenant-bound transaction (`TenantTx`)

`[D]` Tenant repositories receive a tenant-bound transaction, not the pool ([Blueprint §12](../architecture/AWBMS-MASTER-BLUEPRINT.md#12-database-and-tenant-architecture), [validation §11.3](../architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md#113-tenant-transaction-wrapper)). `[R]` `BB-01` is its contract:

```text
fn begin_tenant_tx(pool, tenant: TenantId, mode: ActorMode, deadline: Instant) -> TenantTx
  # mode = Anonymous | Authenticating{lookup_key} | Human{id} | Machine{id} | Worker
  BEGIN                                                # awbms_app or awbms_worker connection, never a session-level SET
  SELECT set_config('app.current_tenant_id',  $tenant,   true)   # true = transaction-local (THR-021)
  SELECT set_config('app.current_actor_kind', $kind,     true)
  SELECT set_config('app.current_actor_id',   $actor_id, true)   # '' when anonymous
  SELECT set_config('app.current_lookup_key', $lookup,   true)   # '' unless Authenticating
  SELECT set_config('statement_timeout',  $ms_stmt, true)        # PRM-24
  SELECT set_config('lock_timeout',       $ms_lock, true)
  return TenantTx
```

- **I1.** A value is bound as data, never interpolated into SQL text.
- **I2.** No code path calls `set_config(…, false)` or `SET` without `LOCAL` on a pooled connection; a test that does so fails the suite (`AZV-03`).
- **I3.** The wrapper owns `COMMIT` and `ROLLBACK`; dropping a `TenantTx` that was not committed rolls back.
- **I4.** Changing the actor mode inside one transaction (`Authenticating` to `Human`) is the only permitted re-binding and is done by the wrapper, not by a handler.
- **I5.** A repository function that is given a pool instead of a `TenantTx` does not compile (type-level rule, `VG-02`).
- **V1.** After `COMMIT` and after `ROLLBACK` the same pooled connection shows an empty context (`current_setting('app.current_tenant_id', true)` is `NULL` or empty). `[C]` The spike records this check for its fixture; the product wrapper must repeat it.

The settings are context carriers, not credentials. A caller able to run arbitrary SQL as the application role can change them; no algorithm here defends against that (spike, [threat boundary](../security/authorization-rls-spike-2026-12-08.md#threat-boundary-and-remaining-work)).

### 4.2 Clock, randomness and the test seam

`BB-02` `[R]`: a `Clock` (now, monotonic elapsed) and a `Csprng` are injected. Time rules (windows, expiry, deadlines) take `Clock`; token generation takes `Csprng`. This closes `RLP-G08` for the algorithms of this document. Database `now()` is used only inside SQL that must be atomic with its predicate (counter windows, lease expiry). Where both exist, the database value is authoritative and the application clock is used for deadlines that never reach SQL.

### 4.3 Secrets, keyed hashes and tokens

`BB-03` `[R]`. The key hierarchy (`PRQ-33`) is not designed here; the algorithms name a **key purpose** and a port.

| Purpose | Used for | Operation |
|---|---|---|
| `kp.token-hash` | Hash of session tokens, machine-credential secrets, reset, invitation, newsletter and subject-verification tokens | `keyed_hash` (HMAC-SHA-256 over the raw token, domain-separated by token kind) |
| `kp.address-hash` | `address_key_hash` of suppression and send-guard rows, source-address counter keys | `keyed_hash` over the normalised value |
| `kp.subject-hash` | `erasure_ledger.subject_key_hash` | `keyed_hash`; the key is held with the ledger policy, not with the data (`TBL-044`) |
| `kp.token-seal` | One-time secrets carried to the email worker: sealed in the outbox payload, copied still sealed into `TBL-047.variables`, unsealed in memory only at send (`RR-01`) | authenticated encryption, associated data `tenant_id ‖ event_id ‖ purpose` |
| `kp.callback-mac` | Per-tenant provider callback path segment ([ALG-20](#alg-20-provider-callback-intake)) | MAC |
| `kp.mfa-seed` | `mfa_factors.secret_ciphertext`, `auth_providers.client_secret_ciphertext` | authenticated encryption, named by `key_id` (`REQ-084`) |

Token grammar `[R]`:

```text
token  = prefix "_" tenant_locator "_" secret "_" checksum
prefix = "awbmss" (session) | "awbmsm" (machine) | "awbmsr" (reset) | "awbmsi" (invitation) | "awbmsn" (newsletter)
tenant_locator = base64url(tenant_uuid)                # 22 characters; a routing hint, never authentication
secret   = base64url(CSPRNG(32 bytes))                 # 256 bits
checksum = base32(CRC32(prefix ‖ locator ‖ secret))    # secret scanning only (PRQ-13); never an authenticator
```

- **I1.** Only `keyed_hash(kp.token-hash, token_kind ‖ secret)` is stored. The raw token is returned once (`REQ-005`, `REQ-012`).
- **I2.** The tenant locator is an assertion used to open the fenced transaction ([ALG-01](#alg-01-request-pipeline), step S08). A token whose locator names tenant B and that was issued by tenant A finds no row in B (`AZV-28`).
- **I3.** A token that fails the prefix or checksum is refused **before** any database access, with the same outcome as an unknown token (`DENY_AUTHN`), so that garbage costs no query (`THR-014`, `THR-005`).
- **I4.** Comparison of a presented secret with stored material is by indexed equality on the keyed hash (the database never sees the raw token) or, where bytes are compared in the application, by a constant-time comparison (`PRQ-26`).
- **A.** `[C]` The legacy machine credential has the form `awcmsm_<32 hexadecimal characters = the tenant UUID>_<43 characters of secret>` (frozen source `machine-credential-token.ts`, finding `F8-02`), so it **does** carry a tenant locator, written in hexadecimal and not in base64url, and has no checksum; `I2` applies to it unchanged, and `I3` applies in the form "prefix, a 32-character hexadecimal locator, a 43-character secret". Until v0.2.0 this note said it had none. The legacy newsletter token (unsalted SHA-256) has no tenant locator `[C]`; its handling is in [ALG-18](#alg-18-newsletter-double-opt-in-and-recipient-send-guard), and the handling of the machine credential is in [ALG-09](#alg-09-machine-credentials).

### 4.4 Canonical request fingerprint

`BB-04` `[R]`. Used by [ALG-12](#alg-12-idempotency). `fingerprint(req) = SHA-256( "awbms-idem-v1" ‖ operation_id ‖ canonical_json(significant_inputs) )`, where `significant_inputs` are the path parameters, the query parameters declared significant in the contract and the JSON body, and `canonical_json` sorts object keys by Unicode code point, emits no insignificant whitespace, writes integers without exponent and rejects duplicate keys, `NaN` and numbers outside the IEEE-754 safe integer range. Headers, credentials and the idempotency key itself are excluded. **V1.** Two requests that differ only in key order, whitespace or header values have the same fingerprint; two that differ in any value do not (property test).

### 4.5 Backoff

`BB-05` `[R]`, a pure function so it is testable without a database:

```text
fn backoff(attempt n >= 1, base = 5 s, cap = 900 s, rng) -> Duration
  ceiling = min(cap, base * 2^(n-1))
  return rng.uniform(0, ceiling)          # full jitter
```

**V1.** For every `n` the result is in `[0, min(cap, base·2^(n−1))]`, and the ceiling is non-decreasing in `n` (property test). `PRM-10`.

### 4.6 Endpoint registry

`BB-06` `[R]`. Every route declares, in the reviewed contract and in the module descriptor (`REQ-025`, `REQ-050`): its **permission key** (or the anonymous action name), its **admission class** (`EC-S`, `EC-R`, `EC-T`, `EC-W`, `EC-A`; [ALG-02](#alg-02-admission-control-and-rate-limit)), its **body limit class**, its **deadline class** (`PRM-24`), whether it is **idempotency-required**, and its **audit operation** name. A route with a missing field fails the build (`VG-07`, `VG-08`); a route with no admission class is treated as `EC-S` (fail closed), as [ADR-0011](../adr/0011-rate-limit-failure-posture-per-endpoint-class.md) requires.

### 4.7 Event catalogue

`BB-07` `[R]` (`F8-12`). Event names were scattered over `ALG-06`, `ALG-10`, `ALG-15`, `ALG-17`, `ALG-18`, `ALG-19`, `ALG-20` and `ALG-21`, three of them (`identity.role.granted`, `identity.approver.missing`, `tenant.domain.verified`) only in pseudocode, and the deactivation event of `ALG-19` and the events of publishing a post (`REQ-057`) had no name. The **catalogue** is the AsyncAPI file [`contracts/awbms/asyncapi/awbms-events.asyncapi.yaml`](../../contracts/awbms/asyncapi/awbms-events.asyncapi.yaml) (17 outbox events, with envelope, schema version, privacy class, aggregate type and example). An event the algorithms imply but do not name is marked `proposed` there. Every event written through [ALG-05](#alg-05-atomic-audit-and-outbox-write) MUST be in the catalogue, and a module descriptor MUST declare the events it produces and consumes (`REQ-025`), so that a name outside the catalogue fails the build (`VG-08`). Audit-only events (sign-in, lock, unlock, second factor, password, operator grants, purge runs) are `audit_events` rows and are not in the catalogue.

| Event | Producer | Aggregate | Class | Origin |
|---|---|---|---|---|
| `identity.reset.requested` | `ALG-06` | principal | `C` | named in `ALG-06` |
| `identity.invitation.issued` | `ALG-06` | invitation | `C` | named in `ALG-06` |
| `identity.role.granted` | `ALG-10` | principal | `I` | `ALG-10` pseudocode |
| `identity.approver.missing` | `ALG-10` | role | `I` | `ALG-10` pseudocode |
| `tenant.status.changed` | `ALG-21`, `ALG-11` | tenant | `I` | named in `ALG-21` |
| `tenant.offboarding.started` | `ALG-21` | tenant | `I` | named in `ALG-21` |
| `tenant.domain.verified` | `ALG-19` | domain | `I` | `ALG-19` pseudocode |
| `tenant.domain.deactivated` | `ALG-19` | domain | `I` | **proposed**: `ALG-19` wrote "an outbox event" without a name |
| `lifecycle.request.received` | `ALG-17` | subject request | `I` | named in `ALG-17` |
| `lifecycle.hold.placed` | `ALG-15` | legal hold | `I` | named in `ALG-15` |
| `lifecycle.erasure.completed` | `ALG-15`, `ALG-17` | subject request | `I` | named in `ALG-15` |
| `newsletter.confirmation.requested` | `ALG-18` | subscriber | `C` | named in `ALG-18` |
| `newsletter.subscriber.confirmed` | `ALG-18` | subscriber | `I` | named in `ALG-18` |
| `newsletter.subscriber.unsubscribed` | `ALG-18` | subscriber | `I` | named in `ALG-18` |
| `email.provider-event.received` | `ALG-20` | provider event | `I` | named in `ALG-20` |
| `blog.post.published` | `ALG-05` (content module) | blog post | `I` | **proposed**: `REQ-057` implies it |
| `blog.post.unpublished` | `ALG-05` (content module) | blog post | `I` | **proposed**: `REQ-057` implies it |

The two `blog.post.*` events drive the search document removal and the edge cache purge within the `REQ-057` bound. Consumers and payloads are in the AsyncAPI file and in [§10 of the step 8 contracts document](AWBMS-CONTRACTS-STEP-8.md#10-events-asyncapi).

## 5. Algorithms

Algorithms are grouped: request path (`ALG-01` to `ALG-05`), identity (`ALG-06` to `ALG-09`), access control (`ALG-10`, `ALG-11`), runtime (`ALG-12` to `ALG-14`), data lifecycle (`ALG-15` to `ALG-17`), content and mail (`ALG-18` to `ALG-20`), tenant lifecycle and import (`ALG-21`, `ALG-22`).

### ALG-01 Request pipeline

**Trigger.** Every inbound HTTP request to an AWBMS route. **Capabilities.** `CAP-01` to `CAP-16` (it is the common path).

**Shape.** `[R]` Three phases around the Blueprint order. *Phase A (identify)* finds the tenant and the actor in a short transaction (a read, plus at most one throttled `last_seen_at` write). *Admission B* charges the post-authentication buckets outside any business transaction. *Phase C (execute)* is the single business transaction in the order of [Blueprint §12](../architecture/AWBMS-MASTER-BLUEPRINT.md#12-database-and-tenant-architecture): context, authorise, mutate, audit, outbox, commit. Reason for the split: a post-authentication counter write inside the business transaction would roll back with it (a refused or failed request would not count) and would hold a hot counter row until commit ([ALG-02](#alg-02-admission-control-and-rate-limit)). The cost is one extra short transaction on authenticated requests; see `X-01` for the wording difference from Blueprint §12 and validation §11.3.

```text
fn handle(req) -> Response
  # S01  identity of the request
  rid = new_request_id()                       # accept an inbound id only from the trusted hop, charset [A-Za-z0-9-], <= 64
  corr = rid ; ctx = Ctx{rid, corr, t0 = clock.now()}
  deadline = ctx.t0 + PRM-24[route.deadline_class]

  # S02  framing and size, before routing                                    # PRQ-04, REQ-028
  if ambiguous_framing(req) or header_bytes(req) > H_MAX -> return respond(INVALID, "framing")
  # S03  body, streamed with a hard limit while reading, not only by Content-Length
  body = read_body(req, limit = body_limit(route, req), deadline)           # TOO_LARGE on excess, nothing parsed
         # body_limit = PRM-07[B-ANON] if the request presents no credential, else PRM-07[route.body_class]   # RR-10
  # S04  client address only from the trusted hop                            # PRQ-03
  src = client_address(req)                    # configured hop count, verified at startup; header ignored elsewhere
  # S05  admission, stage A: source and global                               # ALG-02
  adm = admit_pre(route.class, src)            # RATE_LIMITED | UNAVAILABLE | OVERLOADED end here
  # S06  token syntax screen: prefix, length, checksum, no database          # BB-03 I3
  cred = parse_credential(req)                 # None | Session(t) | Machine(t) | Legacy(t)
  # S07  tenant: from the credential locator, or from host/origin             # ALG-03
  asserted = carrier_tenant_assertion(req)     # step 8 defines the carrier; never trusted alone
  tenant = resolve_tenant(req, cred, asserted) # ALG-03: the credential locator wins, the assertion is only a cross-check; NOT_FOUND_NEUTRAL when none
  # S08  phase A: identify the actor under the CREDENTIAL'S OWN locator, in a short transaction, mode Authenticating
  actor = identify(tenant, cred, deadline)     # ALG-07 (session, with its broker credential), ALG-09 (machine) or Anonymous; commit; DENY_AUTHN otherwise
  # S08b tenant mismatch: only after the credential is known                  # RR-04
  if asserted and cred.locator and asserted != cred.locator:
       if actor is verified -> audit_denial(tenant = asserted, "tenant_mismatch"); deny DENY_AUTHN        # REQ-014: one row, under the asserted tenant
       else                 -> metric tenant_mismatch_unverified ; deny DENY_AUTHN                         # counted, not audited (REQ-022, ADR-0017)
  # S09  admission, stage B: verified actor and verified tenant              # ALG-02
  admit_post(route.class, tenant, actor)       # outside any business transaction
  # S10  phase C: the business transaction
  tx = begin_tenant_tx(tenant, mode_of(actor), deadline)                    # BB-01
  tx.recheck_actor(actor)                      # session id still unrevoked and unexpired; machine credential still valid (closes the gap to S08)
  tx.require_tenant_active_for(actor)          # REQ-030, REQ-004; the database FS policy is the backstop
  # S11  authorise
  d = authorize(tx, actor, route.permission, target)                        # ALG-04; denial -> audit, commit, respond
  # S12  idempotency claim, only when the route requires it                  # ALG-12
  if route.idempotency_required: claim = idempotency_claim(tx, actor, route.operation, req.key, fingerprint(req))
  # S13  the use case: owned-domain SQL with an explicit tenant predicate, no provider call   # AD-15, REQ-037
  result = use_case(tx, actor, input)
  # S14  audit and outbox, then idempotency completion                       # ALG-05
  write_audit_and_outbox(tx, ...) ; idempotency_complete(tx, claim, result)
  # S15
  tx.commit()                                  # uncertain commit is handled by F2 below
  # S16  response
  return sanitise(result)                      # stable envelope, no internals, cache headers
```

**Preconditions.** The startup validation of `ALG-02` passed; the route is in the reviewed registry with all fields of `BB-06`.

**Postconditions.**

- A write request ends with all of {mutation, audit row, outbox row, idempotency completion} committed or none (`REQ-020`, `REQ-033`).
- A denied request ends with an audit row and no mutation.
- Every response carries the correlation identifier; the same identifier is on the audit and outbox rows and on the telemetry (`REQ-076`).

**Invariants.**

- `ALG-01.I1` No repository call is reachable without a `TenantTx` (type rule, `VG-02`); no query lacks an explicit `tenant_id` predicate (`AD-10`, `VG-06`).
- `ALG-01.I2` Authorisation (S11) precedes every mutation and every read of tenant data in the use case (`REQ-016`, `VG-07`).
- `ALG-01.I3` No outbound provider call happens between S10 and S15 (`AD-15`, `REQ-037`).
- `ALG-01.I4` Argon2 verification, object-store calls, DNS and HTTP fetches never run while a transaction is open (`PRQ-12`, `AD-15`); `ALG-06` and `ALG-19` show the split.
- `ALG-01.I5` The response never contains a secret, an internal error text, a SQL fragment, another tenant's data or the deciding authorisation layer (`REQ-027`, `THR-035`).
- `ALG-01.I6` A response that depends on tenant, host, verified origin, credential class or language names that input in `Vary`, and a credential-bearing or session-bound response is `no-store` (`PRQ-01`, `THR-001`).

**Failure modes (safe direction).**

- `ALG-01.F1` Database pool exhausted or deadline exceeded: `OVERLOADED` with `Retry-After` within 1 s, no queueing beyond the deadline (`REQ-029`, `PRM-24`).
- `ALG-01.F2` Connection lost during `COMMIT` (outcome unknown): the response is `UNAVAILABLE`. For an idempotency-required route the retry with the same key resolves to the committed effect or to no effect ([ALG-12](#alg-12-idempotency)). For a route without a key the outcome is unknown to the client; this is why every high-risk mutation requires a key (`REQ-038`).
- `ALG-01.F3` A handler panic or a client disconnect drops the future, the `TenantTx` rolls back, and the response (if still deliverable) is `UNAVAILABLE`; no partial effect.
- `ALG-01.F4` The audit insert fails on an allowed operation: the whole transaction fails (`REQ-020`). The audit insert fails on a denial: the denial still stands, an alert fires, and the response stays a denial (never an allow).
- `ALG-01.F5` Counter state unavailable: decided by class in `ALG-02`.

**Limits.** `PRM-07`, `PRM-24`. Header bytes `H_MAX`, number of headers and URL length are step 8 `[O]`.

**Audit and outbox.** None of its own; it calls `ALG-05`.

**Traceability.** `REQ-001`, `REQ-014`, `REQ-016`, `REQ-020`, `REQ-022`, `REQ-027`, `REQ-028`, `REQ-029`, `REQ-030`, `REQ-033`, `REQ-037`, `REQ-045`, `REQ-049`, `REQ-076`; `THR-001`, `THR-003`, `THR-004`, `THR-005`, `THR-021`, `THR-022`, `THR-028`, `THR-033`, `THR-034`, `THR-035`; `PRQ-01`, `PRQ-03`, `PRQ-04`, `PRQ-05`, `PRQ-12`; `TBL-029`, `TBL-032`, `TBL-038`.

**Verification.**

- `ALG-01.V1` Failure injection between every pair of S10 to S15 steps leaves no partial effect (`REQ-020` scenario; `VG-11`).
- `ALG-01.V2` A request with a body one byte over the limit is refused before parsing; a streamed body without `Content-Length` is cut at the limit (`REQ-028`).
- `ALG-01.V3` A static check lists every route and fails if one reaches a repository without `authorize` (`VG-07`, `MET-05` target 0).
- `ALG-01.V4` With a fake clock past the deadline, S10 never begins and the response is `OVERLOADED`.
- `ALG-01.V5` A credential for tenant A with a host of tenant B yields `DENY_AUTHN`, one audit row under B, and no data (`REQ-014`, `AZV-28`). `ALG-01.V6` A body of 17 KiB to `acceptInvitation`, `requestPasswordReset` or `completePasswordReset` is refused before parsing, a request with no credential to a route of class `B-STD` is cut at 16 KiB and answers `DENY_AUTHN`, and `signIn` with its broker credential accepts a body above 16 KiB up to the standard limit (`REQ-028`, `RR-10`). `ALG-01.V7` A well-formed but unknown token together with a tenant header naming any tenant writes no audit row and moves a counter; a verified credential with a mismatching header writes exactly one row, under the asserted tenant (`REQ-014`, `REQ-022`, `RR-04`).

### ALG-02 Admission control and rate limit

**Trigger.** S05 and S09 of `ALG-01`; also called by `ALG-06`, `ALG-18`, `ALG-20` for their own buckets. **Capabilities.** `CAP-01` to `CAP-16`.

**Inputs.** The endpoint class, the verified or claimed bucket keys, the cost (default 1).

**Endpoint classes.** `[D]` [ADR-0011](../adr/0011-rate-limit-failure-posture-per-endpoint-class.md) fixes four classes and their posture when counter state is unavailable. `EC-A` is a **proposal of this specification** because ADR-0011 names no class for authenticated traffic; its posture was decided by [ADR-0016](../adr/0016-step-7-algorithm-decisions.md) group B (fail open per actor, below), and the ADR-0011 rule that an endpoint with no class is fail closed stays for every other endpoint.

| Class | Members `[R]` | Counter dimensions (widest first) | Posture when counter state is unavailable |
|---|---|---|---|
| `EC-S` sensitive | sign-in, MFA verify, password-reset request and completion, step-up, invitation accept, newsletter subscribe, newsletter confirm and unsubscribe, anonymous data-subject request intake and proof-of-control verification (`ALG-17`, `F8-11`), any route that triggers mail | `glob` (endpoint) → `src` → `claim` (claimed login, token hash or address, only after `src` accepted) → `acct` (verified account, post-auth routes) | **Fail closed** (`[D]`): `RATE_LIMITED` or `UNAVAILABLE` with `Retry-After`. Mitigations `[R]` below |
| `EC-R` public read | published-content search, suggest | `glob` → `src` → `tenant` (verified origin) | **Fail open with a degraded per-process limit** and a metric (`[D]`) |
| `EC-T` telemetry | anonymous visitor telemetry | `src` → `tenant` | **Drop** the event, answer `ACCEPTED_NEUTRAL` (`[D]`, `REQ-062`, `REQ-064`) |
| `EC-W` provider webhooks | provider callbacks ([ALG-20](#alg-20-provider-callback-intake)) | `tenant` (the verified locator of a valid path MAC; nothing is charged before the MAC, `RR-05`) | Decided per endpoint; **fail closed by default** while the callback is unauthenticated at admission (`[D]`) |
| `EC-A` authenticated `[R]` | every route with a session or machine credential | `tenant` (verified) → `actor` → resource and quota (below) | **Fail open with a per-actor, per-process limit** and a metric (`[D]` ADR-0016 group B, B1) |

The membership of the classes is a proposal: `[D]` ADR-0011 names sign-in, password reset, step-up, mail-triggering endpoints and invitation accept; second-factor verification and newsletter confirm and unsubscribe are not named and are placed in `EC-S` under the ADR rule that an unclassified endpoint fails closed.

**Key trust rules** (research §5 `[R]`). Pre-parse buckets use the source and the global ceiling only. A claimed value is charged **in addition to** the source bucket and only after the source bucket accepted. A claimed value never spends another party's budget unless the claimant's own source budget was spent first. Post-authentication buckets use the verified actor and verified tenant, never the address as a substitute. A pre-authentication limiter behaves identically for existing and non-existing tenants and accounts (`THR-022`, `REQ-065`).

**Counter semantics.**

```text
-- non-normative: one statement charges and decides; a refused request does not raise the count
INSERT INTO rate_counters (bucket_kind, bucket_key, window_start, count, expires_at)
VALUES ($kind, $key, date_bin($window, now(), 'epoch'), $cost, date_bin($window, now(), 'epoch') + $window + $grace)
ON CONFLICT (bucket_kind, bucket_key, window_start)
DO UPDATE SET count = rate_counters.count + $cost
   WHERE rate_counters.count + $cost <= $limit
RETURNING count;
-- a row returned: admitted.  No row: refused.  The key is a keyed hash for source and recipient buckets (PPRQ-08).
```

- `[A]` The conflicting `INSERT … ON CONFLICT DO UPDATE … WHERE` returns no row when the `WHERE` is false and serialises concurrent increments on the row lock; `ALG-02.V2` tests this. The table is `rate_counters`, `TBL-077` of the ERD (global, unlogged; `RLP-G04`, `X-02`, [ADR-0016](../adr/0016-step-7-algorithm-decisions.md) group B).
- Fixed window is the parity baseline (`RLP-P01`). `[R]` For the sign-in `claim` and `acct` buckets an effective count `prev · (1 − elapsed/W) + cur` over two adjacent windows is an extension that must be recorded as a deliberate parity difference.
- A counter row never survives its window plus a grace and is removed by the expiry purge ([ALG-15](#alg-15-retention-purge-and-legal-hold)); the test is `RLP-T07`.
- Source-bucket keys are `keyed_hash(kp.address-hash, address)`: a database dump does not list client addresses, and the address is not logged or exported (`PPRQ-08`, `REQ-063`; `OQP-13` asks whether even this counts as storage).

**Algorithm.**

```text
fn admit(class, buckets: ordered widest-first, req) -> Admission
  for b in buckets:
    match counter.charge(b)                       # the statement above, bounded by a statement timeout
      Admitted                -> req.charged.push(b)
      Refused{until}          -> return Refuse(RATE_LIMITED, retry_after = max(1, ceil(until - now)))   # earlier buckets stay charged
      Failed(e)               -> return on_counter_failure(class, b, req, e)
  return Admit

fn on_counter_failure(class, b, req, e) -> Admission
  metric limiter_state_failure{class}
  match class
    EC-S : if route in {sign-in, invitation-accept}      -> emergency_allowance(src, PRM-18) or Refuse(UNAVAILABLE, retry 5..15 s jittered)
           if route is authenticated (step-up)           -> authenticated_bypass(session) # per-session in-process bucket
           else                                          -> Refuse(UNAVAILABLE, retry 5..15 s jittered)   # reset, subscribe, mail-triggering: no allowance
    EC-R : degraded_local_limit(src, tenant) or Refuse(OVERLOADED)      # fail open, bounded per process
    EC-T : Drop(ACCEPTED_NEUTRAL)
    EC-W : Refuse(UNAVAILABLE)                                          # default; per-endpoint override recorded in the contract
    EC-A : Allow(per-actor per-process limit) + metric                  # ADR-0016 group B
```

**Mitigation of the availability lever** (`[D]` follow-on of ADR-0011, `[R]` design):

1. *Emergency allowance* (`PRM-18`): an in-process token bucket per source, **only** for sign-in and invitation accept, sized so that a legitimate person can still sign in and a sprayer is bounded per process. It does not exist for reset and subscribe, because those trigger mail and the harm is to a third party.
2. *Authenticated bypass*: a step-up request already carries a verified session, so the shared counter is replaced by a per-session in-process bucket.
3. *Alerting*: the metrics `limiter_state_failure`, `limiter_closed_refusals` and `limiter_degraded_seconds` page when closed refusals persist beyond a threshold `[O]`; the runbook is the counter-store runbook (`REQ-077`).
4. *Lever bound*: because counters are written by the request path, an attacker who can only send requests cannot degrade the store faster than the global and source ceilings admit.

**Concurrency and quota.** `[R]` Concurrency caps are in-process semaphores acquired with `try_acquire` (never an unbounded queue): per class, and per tenant at `cap / declared_replicas` `[A]`. A refused acquire is `OVERLOADED` with `Retry-After`. Quotas are enforced at the resource in the owning transaction: stored bytes at media registration (`TBL-054`); queue throughput by a `queue.tenant` counter bucket on enqueue (`PRQ-18`, `THR-027`). A per-tenant **database-time** budget is not designed here: it needs measurement (`VG-09`, `RLP-G12`, `[O]`).

**Refund.** `[R]` Only `EC-W` refunds, only the bucket this request charged, bounded below by zero, at most once per request id (held in the request context). A failed refund leaves the charge in place (the safe direction). `RLP-P08` stays deferred for the other classes.

**Startup validation.** `[D]` `PRQ-07`, `THR-010`: the process refuses to start when any limit is absent, non-numeric, zero where zero disables the limit, or out of its declared range; when `replicas > 1` is declared and a class that needs shared state is configured in-process only; and when the trusted-hop count cannot be verified against the edge (`PRQ-03`).

**Response.** `RATE_LIMITED` and `OVERLOADED` carry `Retry-After` in whole seconds (at least 1), `Cache-Control: no-store`, the same body for every bucket of a class and no remaining count (research §8). `RateLimit` headers are not emitted in the first slice (`RLP-P13`).

**Invariants.**

- `ALG-02.I1` A bucket's count never exceeds its limit within a window.
- `ALG-02.I2` Charges are made in widest-first order; a refusal at bucket *k* leaves buckets *< k* charged and buckets *> k* untouched.
- `ALG-02.I3` An endpoint belongs to exactly one class; none means `EC-S`.
- `ALG-02.I4` A degraded or dropped decision always emits a metric.
- `ALG-02.I5` No limiter decision depends on whether the tenant or account exists.

**Failure modes.** `ALG-02.F1` Counter store slow beyond its statement timeout: treated as `Failed`. `ALG-02.F2` Clock skew between replicas: windows come from database `now()` inside the statement, so replicas agree. `ALG-02.F3` Pool exhaustion of the limiter's own small pool (a separate pool so counters cannot starve the business pool, `[A]`): `Failed`.

**Audit.** A `RATE_LIMITED` outcome is not an audit row (it would be a flood); it is a metric and, for sensitive classes, a sampled security log line without the address.

**Traceability.** `REQ-009`, `REQ-028`, `REQ-029`, `REQ-062`, `REQ-063`, `REQ-064`, `REQ-065`, `REQ-066`; `THR-005`, `THR-007`, `THR-008`, `THR-009`, `THR-010`, `THR-027`, `THR-044`, `THR-046`; `PRQ-03`, `PRQ-06`, `PRQ-07`, `PRQ-18`, `PRQ-26`, `PRQ-27`, `PRQ-28`; `PPRQ-08`; `RLP-P01` to `RLP-P16`, `RLP-G04`, `RLP-G08`, `RLP-G11`, `RLP-G12`; [ADR-0011](../adr/0011-rate-limit-failure-posture-per-endpoint-class.md).

**Verification.**

- `ALG-02.V1` Per class, against a fake clock: counter-store restart, partition, pool exhaustion, slow response and replica restart each yield the posture of the table (the failover tests of research §9 and ADR-0011 verification).
- `ALG-02.V2` 50 parallel requests against a limit of 5 admit exactly 5, and the stored count equals 5 (a concurrency test in the manner of the synthetic tests of research §10).
- `ALG-02.V3` A request at window end minus 1 ms and one at window start plus 1 ms follow the fixed-window rule; an expired row stops counting at the boundary.
- `ALG-02.V4` Sign-in against an existing and a non-existing tenant and account is admitted and refused identically (`ALG-02.I5`).
- `ALG-02.V5` Start-up refuses each invalid configuration of the startup validation.
- `ALG-02.V6` A canary client address never appears in logs, traces, metrics or the exported counter table (`REQ-027`, `PPRQ-08`).

### ALG-03 Tenant resolution from host and origin

**Trigger.** S07 of `ALG-01` for anonymous requests and for credentials without a locator; also by `ALG-18`, `ALG-19`. **Capabilities.** `CAP-01`, `CAP-09`.

**Mechanism.** `[D]` [ADR-0015](../adr/0015-step-6-authorization-decisions.md): on `TBL-051` the tenant fence is declared for `INSERT`, `UPDATE`, `DELETE` only; a permissive `SELECT` policy returns verified host-to-tenant rows; the non-lookup columns live in `TBL-075`; no definer function. The lookup is a single read by the application role before any tenant context exists.

```text
fn resolve_tenant(req, cred, asserted) -> TenantId | NotFoundNeutral
  if cred.locator is some:  candidate = cred.locator ; goto confirm      # tokens carry their tenant (BB-03)
  host   = normalise_host(req.host)                  # lowercase, strip default port, IDNA to ASCII, no trailing dot,
                                                     # reject IP literals, labels > 63, length > 253, single-label names
  origin = parse_origin(req.origin)                  # must be https://<host>[:443]; any other scheme or port -> none   [A]
  by_host   = lookup(host)    if host   is a verified tenant domain       # one indexed SELECT, no tenant context
  by_origin = lookup(origin.host) if origin is some
  match (by_host, by_origin)
    (Some(a), Some(b)) if a != b -> return NotFoundNeutral               # conflicting carriers: refuse
    (Some(a), _) | (_, Some(a))   -> candidate = a
    (None, None)                  -> return NotFoundNeutral              # unknown, unverified, failed, deactivated
  confirm: if asserted is some and asserted != candidate -> return NotFoundNeutral
  return candidate

fn lookup(h) = cache.get(h) or SELECT tenant_id FROM tenant_domains WHERE hostname = $h AND status = 'verified'
  # cache: positive PRM-17 <= 30 s, negative <= 5 s; tenant status is read per request, never from this cache (REQ-030)
```

**Rules.**

- An unknown, pending, failed, deactivated or never-registered host returns `NOT_FOUND_NEUTRAL` with the same body and the same single-lookup cost (`REQ-045`, `THR-022`). The cost of the lookup is bounded by the admission of the route that triggered it and by the negative cache entry of `PRM-17`.
- `Origin` is a routing hint, not authentication: a non-browser client can send any value (`THR-022`). Authority comes from the credential or, for anonymous routes, from the fact that the route offers only the fixed anonymous action set.
- CORS: `Access-Control-Allow-Origin` echoes the request origin **only** when that origin resolved to the same tenant as the request, and `Vary: Origin` is set (`PRQ-05`, `PRQ-01`).
- A newsletter write requires an origin registered to the resolved tenant (`REQ-068`); a request with no `Origin` and no verified `Host` resolves to nothing and is refused.
- After resolution the transaction wrapper binds the tenant and every later statement is fenced.

**Invariants.** `ALG-03.I1` The lookup returns the tenant identifier and nothing else about any tenant. `ALG-03.I2` The response never differs by cause of non-resolution. `ALG-03.I3` Two carriers that resolve to two tenants never resolve to either.

**Failure modes.** `ALG-03.F1` Lookup error or timeout: `UNAVAILABLE` (never "assume the cached tenant"), except that a cached positive entry within `PRM-17` may serve `EC-R` reads `[A]`. `ALG-03.F2` Suspended or offboarding tenant: resolution succeeds, then S10 denies by tenant status (the host must not become a status oracle; the denial is the same `DENY_AUTHZ`-class neutral for anonymous callers `[A]`).

**Traceability.** `REQ-045`, `REQ-046`, `REQ-068`; `THR-022`, `THR-023`; `PRQ-01`, `PRQ-05`, `PRQ-15`; `TBL-051`, `TBL-075`; `AZV-36`.

**Verification.** `ALG-03.V1` Verified, pending, failed, deactivated and unknown hostnames: only the verified one resolves; the other four are byte-identical in response and equal in query count (`AZV-36`). `ALG-03.V2` Host of tenant A with Origin of tenant B resolves to nothing. `ALG-03.V3` Property: `normalise_host` is idempotent and maps `Example.COM.`, `example.com:443` and the IDNA form to one name. `ALG-03.V4` After deactivation a lookup returns nothing within `PRM-17` (`REQ-004`, `PRQ-15`).

### ALG-04 Authorisation decision

**Trigger.** S11 of `ALG-01` and every in-transaction check of a use case. **Capabilities.** all.

**Inputs.** The verified actor (human, machine or anonymous), the tenant, the operation (permission key or anonymous action), the target resource attributes, and the session assurance. All reads go through the request's `TenantTx`. There is **no cross-request cache** of permissions, roles, membership or SoD rules in v1 `[R]`: the revocation bound (`PRM-05`) and `REQ-030` are then met by construction, and a cache is added only with `VG-09` evidence and a hard TTL below 2 s.

**Order.** `[D]` The central decision of [matrix §4](../security/AWBMS-AUTHORIZATION-MATRIX.md#4-authorization-pipeline-and-where-each-layer-is-enforced): default deny, explicit deny wins, missing policy data fails closed, no `is_admin` bypass (`REQ-016`, validation §13). A cheaper layer that denies ends the decision.

```text
fn authorize(tx, actor, op, target) -> Decision
  L0  if actor.tenant != tx.tenant                       -> deny(layer=tenant)            # cross-tenant: audit carries target_tenant_id, no payload (AZV-38)
  L1  if tenant.status(read now) != active               -> deny(layer=tenant_status)
  L2  if op.privileged:
        if actor is machine                              -> deny(layer=assurance)         # a machine cannot answer a step-up (AZV-19)
        if now - actor.session.step_up_at > PRM-03       -> return STEP_UP_REQUIRED       # no effect, nothing written but a metric
  L3  if actor is human and not (principal.active and has_valid_assignment(actor)) -> deny(layer=membership)
  L4  if not module_enabled(op.module)                   -> deny(layer=module)            # REQ-019
  L5  if op.key not declared in permissions              -> deny(layer=permission)        # REQ-025
  L6  keys = effective_keys(actor)                       # one query: assignments in window, role active, module enabled
      if op.key not in keys.allow or op.key in keys.deny -> deny(layer=rbac)              # explicit deny wins
  L7  match eval_abac(rules_applying_to(op.key), attrs(actor, target)):
        Invalid -> deny(layer=abac, "rule_invalid")                                       # unknown attribute or operator denies
        Deny    -> deny(layer=abac)
        NoRule  -> continue
        Allow   -> continue
  L8  if op.needs_scope and not has_scope(actor, op.scope) -> deny(layer=scope)           # application only in v1 [A]
  L9  sod = sod_check(tx, actor, op, target)             # ALG-10
      if sod is Violation(rule)                          -> deny(layer=sod, rule)
  L10 if not resource_rule(op, target)                   -> deny(layer=resource)          # for example published before a consumer read
  record_decision(op, Allow, layer=default) if op.sensitive
  return Allow
```

**ABAC evaluation** `[R]`, a pure function so it is property-testable:

```text
fn eval_abac(rules, attrs) -> Allow | Deny | NoRule | Invalid
  applicable = [r in rules if r.status == active and key in r.applies_to]
  for r in applicable: if not valid_shape(r) -> return Invalid          # closed attribute and operator list, at most 8 conditions
  if any(r.effect == deny  and all_match(r, attrs)) -> return Deny
  allows = [r in applicable if r.effect == allow]
  if allows is empty -> return NoRule
  return if any(all_match(r, attrs)) then Allow else Deny               # ABAC narrows, never widens
```

**Decision recording.** Every denial of a protected operation is an `audit_events` row with `outcome = deny`, the deciding layer in `policy_ref` and no secret (`REQ-022`); a cross-tenant attempt records the target tenant without a foreign key. Sensitive decisions (privileged keys, SoD outcomes, operator classes) are also written to `authz_decisions` in the separate `oplog` store (`REQ-023`). An `allow` of an ordinary operation writes no decision row.

**Invariants.** `ALG-04.I1` Deny overrides allow across roles and across ABAC rules. `ALG-04.I2` ABAC cannot grant a key RBAC did not. `ALG-04.I3` Any attribute that cannot be read, any lookup that errors, and any shape that does not validate denies. `ALG-04.I4` A role named `admin` carries only what it was assigned (`REQ-017`). `ALG-04.I5` A machine actor passes only L0, L1, L4, L5, L6 (scope), L9 (where applicable) and L10, and never reaches a privileged or platform-scope key.

**Failure modes.** `ALG-04.F1` Database error during any read: deny, `UNAVAILABLE`. `ALG-04.F2` `STEP_UP_REQUIRED` at L2 is returned **before** any other layer's data is revealed, but after L0 to L1, so an actor of another tenant learns nothing.

**Traceability.** `REQ-016` to `REQ-019`, `REQ-022`, `REQ-025`, `REQ-030`; `THR-024`, `THR-028`, `THR-029`, `THR-030`; `PRQ-19`; `TBL-018` to `TBL-025`, `TBL-027`, `TBL-029`, `TBL-030`; `SOD-01` to `SOD-08`; `AZV-13`, `AZV-15`, `AZV-16`, `AZV-38`.

**Verification.** `ALG-04.V1` Table-driven: for each role template of the matrix, each permission key and each actor class, the decision equals the matrix cell (`AZV-14`). `ALG-04.V2` Property tests on `eval_abac`: monotonicity (adding a deny rule never turns Deny into Allow; adding an allow rule never turns Allow into Deny when a match exists); invalid shapes always `Invalid`. `ALG-04.V3` Revoke an assignment, expire one and add a future one: the next request is denied with no cache (`AZV-16`, `REQ-030`). `ALG-04.V4` A forced `authz_decisions` insert failure still returns a denial. `ALG-04.V5` Route-to-chokepoint static coverage (`VG-07`).

### ALG-05 Atomic audit and outbox write

**Trigger.** S14 of `ALG-01`, and every algorithm that mutates state. **Capabilities.** `CAP-05`, `CAP-06`.

```text
fn write_audit_and_outbox(tx, a: AuditRecord, evs: [DomainEvent])
  # precondition: the mutation statements have already run in tx; for an ordered aggregate the aggregate row is locked FOR UPDATE (I3)
  tx.insert audit_events {occurred_at = clock_timestamp(), actor_kind, actor_ref (opaque), operation, target_type, target_ref,
                          target_tenant_id?, outcome, reason_code?, policy_ref?, correlation_id = ctx.corr,
                          detail = allow_listed(a.detail), purge_after = retention(RC-04)}
  for e in evs:
    assert size(e.payload) <= PRM-22 and schema_valid(e) and class(e.payload) == e.privacy_class
    tx.insert outbox_events {id = new_uuid, event_name, schema_version, aggregate_type, aggregate_key, occurred_at = clock_timestamp(),
                             correlation_id = ctx.corr, causation_id, privacy_class, payload, status = pending}
```

**Rules.**

- **Same transaction.** The audit row, the outbox rows and the mutation commit or roll back together (`REQ-020`, `REQ-033`). The audit row is written first, so a failing audit insert aborts the request before any event row is produced; all of them still commit together.
- **Detail allow-list.** `detail` keys come from a per-operation allow-list; values are bounded and encoded; no secret, no free text, no address (`REQ-027`, `PPRQ-11`, `PRQ-22`). A person appears only as an opaque `actor_ref`.
- **Event payloads.** Reviewed per event name for personal data (validation §15). A payload never carries a value of class `S`. A one-time secret that a worker must put in an email travels as **authenticated ciphertext** under `kp.token-seal` with associated data `tenant ‖ event_id ‖ purpose`; the worker decrypts it only in memory while building the message; the ciphertext is copied, still sealed, into `TBL-047.variables`, removed from the outbox payload in the same transaction, and `variables` is set to `NULL` at every terminal status ([ALG-18](#alg-18-newsletter-double-opt-in-and-recipient-send-guard), `RR-01`); the outbox row is purged with its `RC-17` period. `[A]` The alternative of deriving the token deterministically in the worker is rejected because anyone with the key could then recompute every outstanding token.
- **Ordering.** Event `occurred_at` is `clock_timestamp()` and not `now()` (`now()` is the transaction start and would invert the order of two transactions serialised by an aggregate lock; `X-03`). Ordering holds only for an aggregate whose row lock was taken before the event was inserted (`I3`).
- **Operator and platform actions** are written to the reserved platform tenant (`tenants.kind = 'platform'`) with `actor_kind = 'operator'` ([ALG-11](#alg-11-operator-access-grants-and-import-grants)).
- **Authentication failures.** `[R]` A failed sign-in increments the per-principal counter and a metric; an audit row is written for the account **lock** and the unlock, for successful sign-in, sign-out, step-up result and every credential and role change. A flood of unknown-token requests is a metric, not a row each (`X-04` records the tension with the wording of `REQ-022`, which concerns authorisation denials of identified actors).

**Invariants.** `ALG-05.I1` For every committed mutation of a security-relevant or privileged operation there is exactly one audit row with the same `correlation_id` (`MET-06` target 100 %). `ALG-05.I2` No committed outbox row exists without its committed mutation, and the converse for events the operation declares. `ALG-05.I3` Two events of one aggregate are inserted in lock order. `ALG-05.I4` Neither table is updated or deleted by the request path (`TBL-029` append-only; `TBL-032` only through [ALG-13](#alg-13-outbox-dispatch-and-consumer-deduplication)).

**Failure modes.** `ALG-05.F1` Payload over `PRM-22` or schema-invalid: the operation fails with `INVALID` or an internal error and rolls back; it never truncates. `ALG-05.F2` The audit store is unavailable: allowed operations fail, denials stay denials with an alert (`ALG-01.F4`).

**Traceability.** `REQ-020`, `REQ-021`, `REQ-022`, `REQ-027`, `REQ-033`, `REQ-034`, `REQ-076`; `THR-033`, `THR-034`, `THR-035`, `THR-036`, `THR-039`; `PRQ-22`; `PPRQ-11`, `PPRQ-21`; `TBL-029`, `TBL-032`.

**Verification.** `ALG-05.V1` Force a failure after the audit write: neither the grant nor the audit row exists; on success both exist with one correlation id (`REQ-020` scenario). `ALG-05.V2` A payload containing a canary secret or address is rejected by schema validation. `ALG-05.V3` Two concurrent transactions on one aggregate produce events whose order equals commit order. `ALG-05.V4` The tenant administrator and the application role cannot update or delete an audit row, and the attempt is itself audited (`AZV-31`).

### ALG-06 Sign-in, lockout, second factor, reset and invitation

**Trigger.** Sign-in, second-factor verification, password-reset request and completion, invitation accept, password change. **Capabilities.** `CAP-03`. All are `EC-S`. Sign-in and second-factor verification are reachable only through a broker credential `MC-B` (`RR-03`, [ALG-08](#alg-08-consumer-session-handoff)); there is no credential-free sign-in, and the identifier of that credential is passed to `ALG-07` create. Reset request, reset completion and invitation accept are callable with no credential and use the anonymous body limit (`RR-10`).

**Split.** `[R]` The database transaction and the password hash are separated: no transaction is open while Argon2id runs (`ALG-01.I4`, `PRQ-12`, `THR-014`).

```text
fn sign_in(tenant, login, password, src) -> Outcome
  # S05 already charged glob, src; here charge claim = keyed_hash(kp.address-hash, tenant ‖ login_normalized)   # ALG-02, no existence signal
  tx1 = begin_tenant_tx(tenant, Authenticating{lookup = login_normalized})
  snap = tx1.select principal, credential where login_normalized = $login        # mode X exposes only that one row
  tx1.commit()
  permit = verifier_slots.try_acquire()      or return OVERLOADED                  # PRM-23, never an unbounded wait
  stored = match snap
             Some(s) if hash_params_within_bounds(s.hash) -> s.hash               # PRM-23 bounds checked BEFORE verification (PRQ-12)
             _                                            -> DUMMY_HASH            # unknown account or out-of-bounds: equal work (PRQ-11)
  ok = argon2id_verify(stored, password)     # on the blocking pool, outside any transaction
  new_hash = if ok and snap.needs_rehash_or_params_differ then Some(argon2id_hash(password, CURRENT_PARAMS)) else None   # REQ-010
  tx2 = begin_tenant_tx(tenant, Authenticating{lookup = login_normalized})
  match (snap, ok)
    (Some(s), true):
        row = tx2.UPDATE principals SET failed_login_count = 0, locked_until = NULL, last_login_at = now()
              WHERE id = s.id AND status = 'active' AND (locked_until IS NULL OR locked_until <= now()) RETURNING id
        if none -> tx2.rollback(); return DENY_AUTHN                              # locked or inactive: same outcome as a wrong password (REQ-009)
        if new_hash: tx2.UPDATE password_credentials SET password_hash = $new_hash, hash_origin = 'awbms', needs_rehash = false
        if s has active factor: challenge = tx2.insert mfa_challenges(purpose = sign_in, challenge_hash, expires_at = now()+5 min [A]); commit; return MFA_REQUIRED(challenge)
        session = ALG-07.create(tx2, s.id, assurance = if s.must_change then 0 else 1)
        audit identity.sign-in.succeeded ; commit ; return OK(session)
    (Some(s), false):
        r = tx2.UPDATE principals
              SET failed_login_count = CASE WHEN locked_until IS NOT NULL AND locked_until <= now() THEN 1 ELSE failed_login_count + 1 END,
                  locked_until = CASE WHEN (CASE WHEN locked_until <= now() THEN 1 ELSE failed_login_count + 1 END) >= 5 THEN now() + interval '15 minutes' ELSE locked_until END
            WHERE id = s.id AND (locked_until IS NULL OR locked_until <= now()) RETURNING failed_login_count, locked_until   # one statement, atomic (REQ-009)
        if r.just_locked: audit identity.principal.locked ; metric lockout{tenant}
        commit ; return DENY_AUTHN
    (None, _): commit ; return DENY_AUTHN                                          # no state is written for an unknown login
```

**Lockout rules.**

- The counter belongs to the principal and ignores the client address (`REQ-009`, `PD-08`). While a principal is locked, further failures do **not** extend the lock and the correct password is refused with the same outcome as a wrong one; the response never states the lock reason.
- `status = 'locked'` (a column value of `TBL-004`) is reserved here for an *administrative* lock; the time-based lock is `locked_until` `[A]` (`X-05`).
- Detection and unlock (`PRQ-08`, `RLP-G11`): the metric `lockout{tenant}` feeds an alert when one tenant's locks in a window exceed a threshold `[O]`; unlock is `principal.unlock` (tenant) or `OA-07` (operator, [ALG-11](#alg-11-operator-access-grants-and-import-grants)), audited, and resets `failed_login_count` and `locked_until`.
- `[R]` Answer to `OQ-05` (exemption of a valid second factor or recognised session): **no exemption**; `PD-08` stays as accepted. The lever is bounded by throttling before the lock (a locking attacker must first pass the `src`, `glob` and `claim` buckets), by detection and by audited unlock. A valid existing session is unaffected by a lock, because a lock only blocks sign-in.

**Second factor (TOTP).**

```text
fn verify_totp(tenant, challenge_token, code, src) -> Outcome
  charge claim = challenge hash                                                   # PRQ-10: limit attempts per factor
  tx1: load challenge (unexpired, consumed_at IS NULL, attempts < 5 [A]) and factor (status active, locked_until null/past); commit
  seed = decrypt(kp.mfa-seed, factor.secret_ciphertext)                          # outside the transaction (key service may be remote)
  step = matching_step(seed, code, clock.now(), skew = ±1 [A])                   # RFC 6238 time step; None if no match
  tx2: on a match:   UPDATE mfa_factors SET last_used_step = $step, failed_attempts = 0
                       WHERE id = $f AND (last_used_step IS NULL OR last_used_step < $step) RETURNING id       # each code accepted once
                     if none -> treat as failure (replay)
                     UPDATE mfa_challenges SET consumed_at = now() WHERE id = $c AND consumed_at IS NULL RETURNING id
                     session = ALG-07.create(tx2, principal, assurance = 2) ; audit identity.second-factor.succeeded
       on a failure: UPDATE mfa_challenges SET attempts = attempts + 1 ; UPDATE mfa_factors SET failed_attempts = failed_attempts + 1,
                       locked_until = CASE WHEN failed_attempts + 1 >= 5 THEN now() + interval '15 minutes' ELSE locked_until END
```

A recovery code is accepted by `UPDATE mfa_recovery_codes SET used_at = now() WHERE code_hash = $h AND used_at IS NULL RETURNING id` (once, `PRQ-10`). A factor in status `pending` is usable only by the session in `enrolment_session_id`, and enrolment, factor removal and recovery-code regeneration are privileged operations (step-up). Removing the last factor revokes the principal's other sessions (`ALG-07`).

**Password reset and invitation.**

- *Reset request:* always `ACCEPTED_NEUTRAL` with equal work for known and unknown login (`PRQ-11`). When the principal exists and is `active`: insert a `password_reset_tokens` row (keyed hash, short expiry `[A]` 30 minutes, `link_domain_id` = the tenant's primary verified domain of `TBL-075`, **never the request `Host`**, `PRQ-10`), write the audit row `identity.password.reset-requested` (`RR-11`: server-side, so the neutral response of the caller is unchanged; an unknown login writes no row and no state), and write an outbox event whose payload carries the sealed token (`ALG-05`). Mail is sent by the worker after commit (`REQ-070`); the worker copies the ciphertext into the message row still sealed and the **system** composes the link, so the token and the link never pass through an editable template (`ALG-18`, `RR-01`, `RR-02`).
- *Reset completion:* look up the token under `LK`; `UPDATE … SET used_at = now() WHERE used_at IS NULL AND expires_at > now() RETURNING` (single use); set the new hash computed outside the transaction; revoke **all** sessions of the principal with reason `password_reset`; clear lockout; a principal with a second factor still needs it at the next sign-in. Audit and `identity.password.reset`.
- *Invitation issue and accept:* the invitation token travels the same sealed path as a reset token (sealed in the outbox, sealed in the message row, link composed by the system, `ALG-18`); accept has the same token discipline; activates an `invited` principal and creates the credential. A `proposed_role_id` is applied only through [ALG-10](#alg-10-role-grant-grantor-rule-and-separation-of-duties) with the inviter as grantor and evaluated **at accept time**; if the inviter no longer qualifies the assignment stays a pending request.
- *Password change* (authenticated): requires the current password and a fresh step-up; revokes the principal's other sessions; rotates the current one (`ALG-07`).

**Invariants.** `ALG-06.I1` No database transaction is open during password hashing or verification. `ALG-06.I2` Every failed sign-in cause (unknown login, wrong password, locked, inactive, hash out of bounds) yields one outcome and equal verification work. `ALG-06.I3` `failed_login_count` changes only in one atomic statement. `ALG-06.I4` A TOTP step is accepted at most once per factor. `ALG-06.I5` A token is single use and bound to its tenant and to a configured tenant domain. `ALG-06.I6` A new session is created at every successful authentication; a pre-authentication token is never promoted (`PRQ-09`, `THR-011`).

**Failure modes.** `ALG-06.F1` All verifier slots busy: `OVERLOADED` with `Retry-After`; this bounds CPU and memory under a sign-in flood. `ALG-06.F2` Key service unavailable during seed decrypt: `UNAVAILABLE`; no lock increment. `ALG-06.F3` Stored hash with parameters beyond `PRM-23`: treated as a failure with the dummy verification, an alert fires, no verification at attacker-chosen cost.

**Events.** Audit: `identity.sign-in.succeeded`, `identity.principal.locked`, `identity.principal.unlocked`, `identity.second-factor.succeeded`, `identity.password.reset-requested`, `identity.password.reset`, `identity.password.changed`, `identity.invitation.accepted`. Outbox: `identity.reset.requested` and `identity.invitation.issued` (sealed token, class `C`).

**Traceability.** `REQ-005`, `REQ-008`, `REQ-009`, `REQ-010`, `REQ-011`; `THR-007`, `THR-008`, `THR-011`, `THR-012`, `THR-013`, `THR-014`; `PRQ-06`, `PRQ-08`, `PRQ-09`, `PRQ-10`, `PRQ-11`, `PRQ-12`; `OQ-05`; `TBL-004` to `TBL-011`, `TBL-014`, `TBL-015`; `AZV-50`.

**Verification.** `ALG-06.V1` 4 failures from address A and 1 from address B lock the account on the fifth; the correct password is then refused for 15 minutes (`REQ-009` scenario) and a sixth failure does not extend the lock. `ALG-06.V2` Unknown login and wrong password: same outcome and the same count of hash operations. `ALG-06.V3` Concurrent 20 failures leave `failed_login_count` consistent with the single-statement rule. `ALG-06.V4` A used TOTP code and a used recovery code are refused. `ALG-06.V5` An AWCMS-format hash verifies and is rewritten once (`REQ-010`); a plaintext or unknown format is refused by the credential check. `ALG-06.V6` A reset link is built from the tenant's configured domain even when the request `Host` is hostile. `ALG-06.V7` With the clock moved, a lock expires exactly at `locked_until` and the counter restarts at 1. `ALG-06.V8` A reset request for a known login writes one `identity.password.reset-requested` row and one for an unknown login writes none, while both answer the same body in the same timing class (`REQ-005`, `REQ-022`, `RR-11`).

### ALG-07 Session lifecycle: create, validate, rotate, revoke, step-up, epoch

**Trigger.** `ALG-06` (create), S08 of `ALG-01` (validate), step-up, sign-out, administrative and automatic revocation. **Capabilities.** `CAP-03`.

**State machine.** `[R]`

```text
          create                   validate (touch)                 rotate (step-up / privilege change)
(none) ----------> ACTIVE ------------------------> ACTIVE ------------------------> ACTIVE (new token, same row)
                      |  idle > PRM-01, age > PRM-02, epoch mismatch, principal not active
                      v
                   EXPIRED (derived; the row is not changed)         revoke: logout | admin | password_reset | membership_removed
                                                                      ACTIVE ------------------------------------------------> REVOKED (revoked_at set, final)
```

`REVOKED` and `EXPIRED` are final: no transition leaves them, and a revoked session is never re-activated (reactivation of a tenant does not revive it, `REQ-004`).

**Create.**

```text
fn create(tx, principal, assurance, broker) -> RawToken          # broker = the authenticated MC-B of the sign-in or second-factor request (RR-03)
  secret = csprng(32); token = encode("awbmss", tenant, secret)
  tx.INSERT sessions(principal_id, issuing_credential_id = broker.id, token_hash = keyed_hash(kp.token-hash, 'session' ‖ secret), hash_alg,
        issued_at = now(), last_seen_at = now(), authenticated_at = now(),
        idle_expires_at = now() + PRM-01, absolute_expires_at = now() + PRM-02,
        assurance_level = assurance, step_up_at = (assurance >= 2 ? now() : NULL),
        purge_after = absolute_expires_at + RC-13 period)
  return token                                  # returned once, never stored, never logged
```

**Validate** (phase A of `ALG-01`; the shape of one statement):

```text
-- non-normative: lookup is by (tenant_id, token_hash) under the fence; mode Authenticating bounds the read to that one row
SELECT s.id, s.principal_id, s.assurance_level, s.step_up_at, s.authenticated_at, s.last_seen_at, p.status, pc.password_changed_at
FROM sessions s JOIN principals p USING (tenant_id) ... LEFT JOIN password_credentials pc ...
WHERE s.tenant_id = $t AND s.token_hash = $h;
valid = row IS NOT NULL AND s.revoked_at IS NULL AND now() < s.idle_expires_at AND now() < s.absolute_expires_at
        AND p.status = 'active' AND s.authenticated_at >= pc.password_changed_at              -- credential epoch
        AND request.broker IS NOT NULL AND request.broker.id = s.issuing_credential_id        -- sender constraint (RR-03)
        AND request.broker is unrevoked, unexpired and request.src IN request.broker.allowed_cidrs
if valid AND now() - s.last_seen_at > PRM-06:
    UPDATE sessions SET last_seen_at = now(), idle_expires_at = now() + PRM-01 WHERE id = $id AND revoked_at IS NULL
```

- **Sender constraint (`RR-03`, [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) point 4).** `[D]` A session is valid only if the same request also authenticates as the broker credential recorded on it, from inside its `allowed_cidrs` (`ALG-08`). No credential, another `MC-B`, an address outside the ranges, or a revoked or expired `MC-B` is the one `DENY_AUTHN`. `issuing_credential_id` is written at create and never updated, so a session cannot be re-bound; the rotation of `MC-B` therefore ends the sessions of its predecessor at its revocation `[O]` (ERD §10.6 item 13).
- **Credential epoch.** `[R]` A session is valid only if it was authenticated **after** the principal's last password change (`authenticated_at >= password_changed_at`). It is defence in depth behind the explicit revocation of `ALG-06`: a missed revocation statement still cannot keep a pre-reset session alive. It uses existing columns and needs no new one (`X-06` records the alternative of an explicit counter). The cost is one join on the hot path, a `VG-09` question `[A]`.
- **Idle precision.** `idle_expires_at` is written at most every `PRM-06`, so a session can expire up to `PRM-06` earlier than 30 minutes after the last real activity, never later `[R]`. The boundary tests of `REQ-007` hold for the written time.
- **Revocation bound.** Every request reads the row (no cross-request session cache in v1), so revocation takes effect on the next request after commit, inside the 5 s of `PRM-05` (`REQ-006`). A request already in flight completes (`REQ-006` boundary). If a cache is ever added its TTL is at most 2 s, a miss or an error reads the database, and an error never allows (`REQ-030`, `AD-18`).

**Revoke.**

```text
fn revoke_sessions(tx, principal, reason)       # called in the SAME transaction as the triggering change
  tx.UPDATE sessions SET revoked_at = now(), revoke_reason_code = $reason WHERE tenant_id = $t AND principal_id = $p AND revoked_at IS NULL
  tx.INSERT revocation_ledger(kind = 'session', subject_ref = session_id, revoked_at = now(), purge_after = ...) for each     # PRQ-35
```

Triggers: sign-out (one session); administrator revocation (`session.revoke-others`); password reset or change (all, `password_reset`); removal of membership or of the principal (all, `membership_removed`); removal of the last second factor (all others). A tenant suspension does **not** revoke sessions: the application and the `FS` policy deny every request of a suspended tenant, and reactivation restores access to sessions that were not otherwise revoked (`REQ-004`); the suspension itself is written to `revocation_ledger` by the operator transaction (`OA-02`).

**Step-up and rotation.**

```text
fn step_up(tx, session, proof) -> RawToken | Outcome         # EC-S; proof = TOTP code, recovery code, or (no factor) password
  verify proof as ALG-06 (TOTP step accepted once)            # else DENY_AUTHN, no change
  new_secret = csprng(32)
  r = tx.UPDATE sessions SET token_hash = $new, hash_alg = $alg, assurance_level = GREATEST(assurance_level, $level),
                              step_up_at = now(), last_seen_at = now()
        WHERE id = $id AND token_hash = $old AND revoked_at IS NULL RETURNING id          # compare-and-swap: the old token dies in the same statement
  if none -> DENY_AUTHN                                       # a concurrent rotation won
  audit identity.step-up.succeeded ; return encode("awbmss", tenant, new_secret)
```

`[R]` Rotation is **in place**: the token hash is replaced on the same row, so the old token is invalid at once, the session identifier in audit stays stable, and no new `revoke_reason_code` value is needed (`X-07`). The same rotation runs at every privilege change of the principal (`PRQ-09`). The absolute expiry is unchanged by rotation. A response lost after rotation leaves the client without the new token; the person signs in again. This is the safe direction.

**Assurance levels** `[R]`: `0` restricted (a forced password change only), `1` password, `2` password and a second factor. A privileged operation needs `step_up_at` within `PRM-03` **and** `assurance_level = 2` `[R]`; a principal with no enrolled factor therefore cannot perform privileged operations until enrolling one (default carried in [section 9.5](#95-defaults-carried-as-r-not-elevated); `REQ-008` requires support for a second factor, not a mandate).

**Invariants.** `ALG-07.I1` Only a keyed hash of the token is stored. `ALG-07.I2` A session is valid iff the conditions of Validate, including the sender constraint, hold at the moment of the request. `ALG-07.I3` A final state is never left. `ALG-07.I4` At any instant at most one token hash is valid per session row. `ALG-07.I5` Revocation and its trigger commit together.

**Failure modes.** `ALG-07.F1` Database error on Validate: `DENY_AUTHN`-class refusal as `UNAVAILABLE`, never an allow. `ALG-07.F2` Touch update fails: the request proceeds on the already validated read (the touch is advisory) and a metric fires.

**Traceability.** `REQ-004` to `REQ-008`, `REQ-011`, `REQ-030`; `THR-011`, `THR-030`; `PRQ-09`, `PRQ-35`; `TBL-004`, `TBL-007`, `TBL-008`, `TBL-010`, `TBL-011`, `TBL-012`, `TBL-045`; `AZV-16`, `AZV-26`, `AZV-50`.

**Verification.** `ALG-07.V1` Revoke at T0: a request at T0 + 5 s is denied and one issued at T0 − ε that was in flight completes (`REQ-006`). `ALG-07.V2` Idle 31 minutes is denied; age 12 h 1 min is denied regardless of activity (`REQ-007`). `ALG-07.V3` With a full cache eviction, a revoked session is still denied and permissions equal their earlier values (`REQ-030`). `ALG-07.V4` A session authenticated before a password change is denied even when its revocation statement was skipped (epoch). `ALG-07.V5` A session authenticated 11 minutes ago and a privileged operation: `STEP_UP_REQUIRED`, no effect; after step-up it succeeds and the old token is refused (`REQ-008`). `ALG-07.V6` A dump of `sessions` cannot authenticate (`REQ-005`). `ALG-07.V7` Two concurrent rotations: exactly one new token is valid.

### ALG-08 Consumer session handoff

**Status.** `[D]` The step 4 draft left open "how a human session crosses from a consumer to AWBMS" ([step 4 §8](../product/AWBMS-STEP-4-CONSUMER-INTERFACE-VALIDATION.md#8-not-determined-by-this-draft)). [ADR-0013](../adr/0013-pd-03-v1-slices-are-contract-only.md) gives AWBMS no screen of its own, so the browser never talks to an AWBMS sign-in page. `[D]` The owner chose **H-A (broker)** on 2026-12-08 ([ADR-0016](../adr/0016-step-7-algorithm-decisions.md) group A); this entry specifies it as an algorithm and states what the alternatives would change. [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) point 4 adds that a session is sender-constrained to the broker credential that issued it (`RR-03`). The ERD models none of `session_handoff_codes`, `bff_clients` or `delegated_access_grants` ([ERD §6](../data/AWBMS-ERD-DATA-DICTIONARY.md#6-legacy-coverage)).

**H-A (recommended): the consumer's server is the session holder.**

```text
browser --(consumer cookie)--> consumer server (broker) --(broker credential + session token)--> AWBMS
 sign-in:  browser posts credentials to the consumer; the broker calls AWBMS sign-in with its broker credential and the end user's
           address as it saw it; AWBMS authenticates (ALG-06), creates the session (ALG-07) and returns the raw token ONCE to the broker;
           the broker keeps it server-side keyed by its own cookie; the token never reaches page script.
 requests: the broker presents the session token **and its own broker credential**; AWBMS validates the session as ALG-07 and accepts it only if the request authenticates as the MC-B recorded on the session, from inside its CIDR (no address needed: post-auth buckets use actor and tenant).
 sign-out: the broker calls sign-out; AWBMS revokes the row; the broker discards its cookie.
```

- `[R]` **Broker credential.** A machine credential of a new class `MC-B` with a scope `session.broker`, CIDR-bound (`allowed_cidrs` required) to the consumer's egress. Only a request that authenticates as `MC-B` may assert the end user's address; AWBMS then uses the asserted address as the `src` of its `EC-S` buckets **in addition to** a bucket keyed by the broker credential itself, so a compromised broker cannot spend other parties' budgets without spending its own (the trust rule of `ALG-02`). Without `MC-B` the `src` is the TCP peer, and every consumer user would share the broker's address bucket.
- `[D]` **Sender constraint (`RR-03`).** `signIn` and `verifySecondFactor` require an `MC-B`; there is no credential-free sign-in. The session records the broker credential that issued it (`sessions.issuing_credential_id`), and a request on that session is accepted only if it also authenticates as that same `MC-B` from inside its `allowed_cidrs`. Every other case (no credential, another `MC-B`, an address outside the ranges, a revoked or expired `MC-B`) is the one stable `DENY_AUTHN`. A session token copied from the broker's store is therefore useless from another network or with another credential. `[O]` Rotating `MC-B` (`ALG-09`: issue a successor, revoke the predecessor after an overlap) ends the sessions of the predecessor at its revocation, because a session is never re-bound; whether a re-bind is offered is open (ERD §10.6 item 13).
- The key `session.broker` and the class `MC-B` are **new** to the matrix (`X-08`); they must pass the grantor rule, the machine-eligible rule and step-up like any credential issue.
- **Obligations on the consumer** `[R]` (ADR-0013 group B, to be normative in step 8): keep the token server-side; set its own cookie `HttpOnly`, `Secure`, `SameSite` and require a cross-site request proof on state-changing calls (the intent of `PRQ-09`, moved to the party that holds the browser session); rotate its own cookie at sign-in; show a once-only secret once; forward the neutral outcomes unchanged; never log the token.

**Alternatives.** *H-B direct cookie:* AWBMS sets a `HttpOnly` session cookie on its API hostname; needs credentialed CORS for verified tenant origins, a CSRF proof, and a same-site topology that is `[A]` unknown; `PRQ-09` is then enforced in AWBMS. *H-C legacy-style handoff code:* AWBMS issues a one-time code through a browser redirect that the consumer server exchanges for a session; needs an AWBMS-reachable redirect endpoint and two new tables (`session_handoff_codes`, `bff_clients`), which `[C]` mirrors the legacy corpus.

**Invariants.** `ALG-08.I1` Under H-A no AWBMS response sets a cookie. `ALG-08.I2` A token is returned once, to the broker only. `ALG-08.I3` An asserted address is honoured only from an authenticated `MC-B` inside its CIDR. `ALG-08.I4` A session is accepted only on a request that authenticates as the `MC-B` recorded on it. `ALG-08.I5` No session is issued without an authenticated `MC-B`.

**Verification.** `ALG-08.V1` A sign-in with a forged address header and no `MC-B` is bucketed by the TCP peer. `ALG-08.V2` `MC-B` outside its CIDR is refused. `ALG-08.V3` `MC-B` cannot be scoped to any other key and cannot read content. `ALG-08.V4` A session issued under one `MC-B` is refused with no credential, with another `MC-B`, from outside the ranges and after the issuing credential is revoked, each with the one stable `DENY_AUTHN`; the issuing column cannot be updated (`AZV-50`). `ALG-08.V5` `signIn` and `verifySecondFactor` without a broker credential are refused and issue no session (`REQ-005`).

**Traceability.** `REQ-005`, `REQ-012`, `REQ-014`; `THR-003`, `THR-011`, `THR-017`; `PRQ-03`, `PRQ-09`; `TBL-011`, `TBL-012`; `AZV-47`, `AZV-50`; `PD-03` ([ADR-0013](../adr/0013-pd-03-v1-slices-are-contract-only.md)).

### ALG-09 Machine credentials

**Trigger.** Issue, verify (phase A), rotate, revoke. **Capabilities.** `CAP-03`, `CAP-09` to `CAP-16` (consumer reads).

```text
fn issue(tx, actor, req) -> RawSecret                          # credential.issue ^P, or credential.issue-write ^P for a write scope
  authorize(...)                                                # ALG-04, step-up satisfied
  require now < req.expires_at <= now + PRM-08                  # REQ-012; no non-expiring credential
  require req.scopes ⊆ machine_eligible_keys and ⊆ actor.keys   # triggers on TBL-013; grantor rule PRQ-19; AZV-19
  if any write scope: require req.allowed_cidrs non-empty       # PRQ-13
  secret = token("awbmsm", tenant, csprng(32)) ; stored = keyed_hash(kp.token-hash, 'machine' ‖ secret)
  tx.INSERT machine_credentials(name, client_label, purpose_code, prefix = secret[..8], secret_hash = stored, hash_format = 'awbms-v1',
        allowed_cidrs, expires_at, created_by_principal_id = actor.id, approved_* = NULL)
  tx.INSERT machine_credential_scopes ...
  audit credential.issued ; return secret                       # once; excluded from idempotency replay (ALG-12)

fn approve(tx, approver, cred)                                  # SOD-02: approver != created_by (CHECK); needs credential.issue-write and step-up
  tx.UPDATE machine_credentials SET approved_by_principal_id = $a, approved_at = now() WHERE id = $c AND approved_at IS NULL
  audit credential.approved
```

**Verify (phase A).**

```text
fn identify_machine(tenant, token, src) -> Actor | DENY_AUTHN
  h = keyed_hash(kp.token-hash, 'machine' ‖ token.secret)                           # or the legacy digest for hash_format = 'awcms-legacy'
  tx = begin_tenant_tx(tenant, Authenticating{lookup = h})
  c  = SELECT … FROM machine_credentials WHERE tenant_id = $t AND secret_hash = $h
  ok = c AND c.revoked_at IS NULL AND now() < c.expires_at
         AND (c has no write scope OR c.approved_at IS NOT NULL)                    # SOD-02: an unapproved write credential is unusable
         AND (c.allowed_cidrs IS NULL OR src ∈ c.allowed_cidrs)                     # src from the trusted hop only
         AND (c.hash_format = 'awbms-v1' OR legacy_allowed(route, now))              # below
  if ok and now() - c.last_used_at > 60 s [A]: UPDATE machine_credentials SET last_used_at = now() WHERE id = $id
  commit ; return Machine{id, tenant, scopes}
```

- **Tenant binding.** The tenant is the fence under which the row is looked up, taken from the token locator; if the request also asserts a tenant that differs, the request is refused and one denial is audited under the asserted tenant (`REQ-014`, `ALG-01` S07). `[A]` The audit row cannot name the credential's real tenant, because a lookup across tenants is forbidden; "the mismatch is audited" (`REQ-014`) is met by auditing the denial under the asserted tenant (`X-09`).
- **Legacy credentials** (`OD-03`, closed by [ADR-0008](../adr/0008-close-od-03-05-06-resolve-assumptions-sign-off-stage-1.md)): a `hash_format = 'awcms-legacy'` row is accepted **only** on a route of the build-time read class, **never** on an anonymous browser route or a write route, and never after its `expires_at`, which was set to the per-wave sunset date at migration (`REQ-013`, `THR-015`). `[C]` The legacy token **carries its tenant**: the 32 hexadecimal characters after `awcmsm_` are the tenant UUID (frozen source `machine-credential-token.ts`, `F8-02`), so the tenant is the fence under which the row is looked up, exactly as for an AWBMS token, and no separate carrier is needed (`SO-02` is answered). The request header `X-AWBMS-Tenant-ID`, or for the legacy format only the alias `X-AWCMS-Tenant-ID`, is an **optional cross-check**, never the carrier: a header that differs from the token's tenant is `DENY_AUTHN` and one denial is audited under the asserted tenant ([ADR-0018](../adr/0018-step-8-contract-decisions.md) group D, step 8 §5.3).
- **Rotation.** `[R]` There is no in-place secret change. Rotation is `issue` of a successor with the same scopes (a write scope repeats approval), then `revoke` of the predecessor by a `jobs` row scheduled at the end of an overlap window `[A]`; both steps are idempotent and audited. For a broker credential `MC-B` the revocation of the predecessor ends the sessions it issued ([ALG-08](#alg-08-consumer-session-handoff), `[O]`).
- **Revoke.**

```text
fn revoke(tx, actor, cred, reason)
  tx.UPDATE machine_credentials SET revoked_at = now(), revoked_by_principal_id = $a, revoke_reason_code = $reason WHERE id = $c AND revoked_at IS NULL
  tx.INSERT revocation_ledger(kind = 'machine_credential', subject_ref = $c)       # PRQ-35
  audit credential.revoked
```

  Because Verify reads the row on every request, denial follows the next request after commit, inside `PRM-05` (`REQ-012`).
- **Use observation.** `last_used_at` is a throttled write (`PRQ-13`). Alerting on an abnormal request rate is a metric. Alerting on use from a **new network** would need a stored set of known sources, which the ERD does not model (it keeps no network address); [ADR-0017](../adr/0017-revisions-after-steps-5-to-7.md) point 4 (`RVP-12`, option 1) decided that machine-credential alerts use the request rate only and that `allowed_cidrs` bounds a write credential, so nothing is stored for it (`X-10`, `SO-12`).

**Invariants.** `ALG-09.I1` The raw secret exists only in the issuing response. `ALG-09.I2` A credential never carries a privileged or platform-scope key (`ALG-04.I5`). `ALG-09.I3` A write-scope credential with no approval never authenticates. `ALG-09.I4` An expired or revoked credential never authenticates.

**Failure modes.** `ALG-09.F1` Verification error: `DENY_AUTHN`/`UNAVAILABLE`, never an allow. `ALG-09.F2` An `allowed_cidrs` check with an absent trusted address denies.

**Traceability.** `REQ-012`, `REQ-013`, `REQ-014`, `REQ-018`; `THR-015`, `THR-016`, `THR-017`, `THR-018`; `PRQ-13`, `PRQ-19`, `PRQ-35`; `TBL-012`, `TBL-013`, `TBL-045`; `SOD-02`; `AZV-19`, `AZV-28`.

**Verification.** `ALG-09.V1` Credential for `acme`, scope read, 90 days: denied on day 91; revoked on day 10: denied within 5 s; the secret is not retrievable after issuance (`REQ-012` scenario). `ALG-09.V2` A request asserting `beta` with an `acme` credential: denial, one audit row, no content (`REQ-014`). `ALG-09.V3` A legacy credential before and after the sunset, on an anonymous path and on a write path (`REQ-013`). `ALG-09.V4` A write credential is unusable until approved by a different principal (`SOD-02`). `ALG-09.V5` Scoping to a privileged or platform key fails at the database trigger and in the application (`AZV-19`).

### ALG-10 Role grant, grantor rule and separation of duties

**Trigger.** `role.grant`, `role.approve`, `role.revoke`, `role.manage`, and the assignment-time check of any change of effective permissions. **Capabilities.** `CAP-03`.

**Rules `[D]`.** [ADR-0015](../adr/0015-step-6-authorization-decisions.md) group C: the core catalogue `SOD-01` to `SOD-08` is seeded and immutable per tenant; second-person approval applies to grants of roles that carry a privileged key; a tenant with a single holder of an approving permission gets an onboarding task for a second approver; an operator MUST NOT approve on a tenant's behalf. Group D: six seeded templates plus custom roles composed under the grantor rule (`PRQ-19`).

```text
fn request_role_grant(tx, actor, target, role) -> Pending | Granted | Deny
  authorize(actor, 'role.grant')                                           # ALG-04
  require target.tenant == tx.tenant and target.status in (active, invited)
  keys = allow_keys(role)                                                  # role_permissions with effect = allow
  require keys ∩ platform_scope_keys = ∅                                   # also a trigger on TBL-020
  require keys ⊆ effective_allow_keys(actor)                               # grantor rule (PRQ-19, THR-029, AZV-18)
  require sod_assignment_ok(effective_allow_keys(target) ∪ keys)           # SOD-08 and any assignment-time rule
  if exists k in keys: permissions[k].privileged:
      INSERT access_grant_requests(status = requested, requester = actor, target, role, expires = now() + 7 days [A])
      if |holders(role.approve) \ {actor}| = 0: outbox identity.approver.missing                          # onboarding task (ADR-0015)
      audit access.grant.requested ; return Pending
  else:
      INSERT role_assignments(principal = target, role, grant_request_id = NULL)                          # X-11
      audit access.role.granted ; return Granted

fn approve_role_grant(tx, approver, req) -> Granted | Deny
  authorize(approver, 'role.approve')                                      # privileged: step-up required
  SELECT … FROM access_grant_requests WHERE id = $r FOR UPDATE ; require status = requested and now() < expires
  require approver != req.requester                                        # SOD-01; CHECK is the backstop
  require approver != req.target                                           # [R] a person must not approve their own privilege (REQ-018 intent); X-12
  require req.requester still satisfies the grantor rule and keys ⊆ effective_allow_keys(approver)       # re-evaluated now, not at request time
  UPDATE access_grant_requests SET status = approved, approver_principal_id = $a, decided_at = now()
  INSERT role_assignments(principal = req.target, role = req.role, grant_request_id = req.id)
  audit access.role.granted ; outbox identity.role.granted
```

**Rejection (`F8-10`).** `[R]` The ERD already has the status `rejected`, the `reason_code` column and the matrix cell "approve or reject" (`TBL-022`), and the step 8 contract has the operation `rejectRoleGrant`, but no step here and no key. The key is the same as for approval, `role.approve` (privileged, step-up, `SOD-01`); no new permission key exists.

```text
fn reject_role_grant(tx, rejector, req, reason_code) -> Rejected | Deny
  authorize(rejector, 'role.approve')                                      # privileged: step-up required, as for approval
  SELECT … FROM access_grant_requests WHERE id = $r FOR UPDATE ; require status = requested and now() < expires
  require rejector != req.requester and rejector != req.target             # SOD-01 and the same CHECK on approver_principal_id as for approval
  UPDATE access_grant_requests SET status = rejected, approver_principal_id = $a, decided_at = now(), reason_code = $reason
  audit access.grant.rejected                                              # no assignment row, no outbox event
```

A requester who wants to withdraw a request does not reject it: that is the separate `cancel` (own request, status `cancelled`), which this specification does not detail. A rejection never re-evaluates the grantor rule (it grants nothing), so it needs no more than the status, the expiry and the separation test.

Revocation: `role.revoke` (privileged) sets `revoked_at`, `revoked_by_principal_id`, audits, and takes effect on the next request (no session change is needed: permissions are read live, `ALG-04`). A revocation that would leave the tenant with **no active holder** of `role.grant`, `role.approve` or `role.manage` is refused `[R]` (matrix §5.3 point 8: a tenant must not lock itself out of the duties it must perform).

**Separation-of-duties check.**

```text
fn sod_check(tx, actor, op, target) -> Ok | Violation(rule_key)                          # layer L9 of ALG-04
  for r in sod_rules where status = active and enforce_at in (action, both) and op.key in (r.permission_a, r.permission_b):
     other = (op.key == r.permission_a) ? r.permission_b : r.permission_a
     violated = match r.rule_key                                                         # seeded rules use object columns, no history scan
        SOD-01: op = role.approve  and req.requester == actor
        SOD-02: op = credential.approve and cred.created_by == actor
        SOD-03: op = legal-hold.release and hold.placed_by == actor
        SOD-04: op = subject-request.execute and (sr.verified_by == actor or released_a_covering_hold(actor, sr))
        SOD-05: op in (subject-request.verify, subject-request.execute) and sr.subject_kind = principal and sr.subject_ref == actor
        SOD-06: operator grant approve (database login test, ALG-11)
        other : EXISTS (SELECT 1 FROM audit_events WHERE tenant_id = $t AND actor_ref = $actor AND operation = $other
                         AND target_type = $tt AND target_ref = $tr AND outcome = 'allow')     # tenant-added pairs
     if violated: return Violation(r.rule_key)
  return Ok
```

`SOD-07` is a process control (two identities in two systems). `SOD-08` is a set-versus-set rule evaluated at **assignment** time: it expands into one `sod_rules` row per pair of an evidence key and a control key `[A]`, and refuses an assignment or role edit whose resulting effective set contains both (`AZV-44`). Seeded rows (`is_system`) cannot be changed, disabled or deleted per tenant; a tenant may add pairs. Every violation is audited with the rule key and the outcome `deny` (`REQ-018`).

**Invariants.** `ALG-10.I1` A grant never gives a key the grantor does not hold. `ALG-10.I2` A platform-scope key never reaches a tenant role. `ALG-10.I3` A privileged-role assignment exists only with an approved request by a different principal. `ALG-10.I4` Approval re-evaluates the grantor rule at approval time. `ALG-10.I5` A tenant never reaches zero holders of the tenant-critical duties through a revocation. `ALG-10.I6` A rejection creates no assignment and no outbox event, and a request that is rejected, expired or cancelled is never approved afterwards (`F8-10`).

**Failure modes.** `ALG-10.F1` Approval races (two approvers, or an approval against a rejection): the `FOR UPDATE` and the status test make one win. `ALG-10.F2` A request expires unapproved: status `expired` by the retention-style sweeper of `ALG-14`; no assignment.

**Traceability.** `REQ-017`, `REQ-018`; `PD-17`; `THR-029`; `PRQ-19`; `TBL-018` to `TBL-022`, `TBL-025`; `SOD-01` to `SOD-08`; `AZV-18`, `AZV-19`, `AZV-20`, `AZV-43`, `AZV-44`.

**Verification.** `ALG-10.V1` `adm` requests and approves one grant: refused and audited (`REQ-018`). `ALG-10.V2` Property: for random role and permission sets, a grant succeeds iff `keys ⊆ effective_allow_keys(actor)`. `ALG-10.V3` The same suite at the database layer for `TBL-020`/`TBL-021` inserts (`AZV-18`). `ALG-10.V4` A tenant administrator cannot edit or disable a seeded rule and cannot assign `audit.export` with `role.manage` (`AZV-44`). `ALG-10.V5` Revoking the last `role.approve` holder is refused. `ALG-10.V6` A second principal rejects a pending privileged request: the status is `rejected`, `approver_principal_id` and `reason_code` are set, `access.grant.rejected` is audited, the target holds no assignment, and a later approval of the same request is refused; the requester and the target cannot reject it (`F8-10`).

### ALG-11 Operator access grants and import grants

**Trigger.** The operator command line (`REQ-083`, [ADR-0013](../adr/0013-pd-03-v1-slices-are-contract-only.md)) for `OA-01` to `OA-08`, and the data-import class of [ALG-22](#alg-22-awcms-data-import-discipline). **Capabilities.** `CAP-01`, `CAP-06`.

**Decision `[D]`.** [ADR-0015](../adr/0015-step-6-authorization-decisions.md) group B: one global table `operator_access_grants` (`TBL-076`); identity is an individual PostgreSQL login checked with `session_user`; high-impact actions need second-person approval; platform-scope audit lives in a reserved platform tenant (`tenants.kind`).

**Grant state.** `[R]` Derived from columns, never stored: `REQUESTED` (`approved_at` null, class high-impact) → `APPROVED` → `ACTIVE` (`valid_from <= now() < valid_until`, `revoked_at` null) → `EXPIRED` or `REVOKED` (final). A class that is not high-impact is `ACTIVE` from `valid_from` without approval (an incident response must be fast, `OA-02`, `OA-03`).

```text
fn op_request(session_user, class, tenant?, justification_code, from, until)             # CLI, connected as the individual login
  require class.platform_scope and (tenant is some or class in {tenant.provision, ownership.transfer})
  require until - from <= PRM-20.max_window and from >= now()
  INSERT operator_access_grants(db_login = session_user, operator_ref, action_class, tenant_id, justification_code, valid_from, valid_until)
                                                                                         # policy WITH CHECK: db_login = session_user
fn op_approve(session_user, grant)                                                       # high-impact only
  require session_user != grant.db_login                                                 # CHECK and policy (SOD-06)
  require grant.approved_at IS NULL and grant.revoked_at IS NULL and now() < grant.valid_until and now() < grant.created_at + PRM-20.approval_ttl
  UPDATE operator_access_grants SET approved_by_login = session_user, approved_at = now() WHERE id = $g AND approved_at IS NULL
fn op_run(session_user, class, tenant, command)
  g = SELECT … WHERE db_login = session_user AND action_class = $class AND tenant_id IS NOT DISTINCT FROM $tenant
        AND revoked_at IS NULL AND now() BETWEEN valid_from AND valid_until AND (NOT class.high_impact OR approved_at IS NOT NULL)
  if none -> refuse (the database would also refuse: FORCE RLS denies by default, AZV-39)
  BEGIN ; set_config('app.current_tenant_id', tenant, true)                              # the same fence F applies to the operator (F-04)
  INSERT audit_events(actor_kind = 'operator', actor_ref = g.operator_ref, operation = class, … tenant = tenant or platform tenant)   # FIRST: the INSERT policy needs an active grant
  execute the narrow statements of the class                                             # each statement is re-checked by its grant-tested policy
  COMMIT
```

- **Support read (`OA-08`).** The database cannot audit a `SELECT`. The command line writes and **commits** the audit row, then reads. The pairing is evidence, not enforcement, and the residual risk `THR-063` keeps stays visible `[A]` (`PPRQ-16`).
- **Expiry mid-command.** The policy compares `now()` per statement, so a command that crosses `valid_until` fails at the next statement and its transaction rolls back.
- **Revocation.** The requester or any other operator in `awbms_operator` sets `revoked_at`; it takes effect on the next statement.
- **Platform tenant (ERD §10.6 item 8).** `[R]` The single `tenants` row with `kind = 'platform'` is **seeded by a migration**, not created through an operator command; a partial unique index on `kind = 'platform'` is the backstop, so no runtime path can create a second one. `OA-01` therefore always provisions `customer` tenants.
- **Login authentication and alert (`RR-15`, [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) point 7).** `[D]` Every operator login is individual and authenticates by a certificate or a short-lived credential, through a bastion; no operator login uses a shared or password-only credential. Every tenant suspension (`OA-02`) raises an alert that names the opaque `operator_ref` of the grant, because `OA-02` and `OA-03` need no second person. `[A]` The bastion, the certificate authority or credential service and the alert route are operational components that no document of this repository specifies yet.
- **Login provisioning.** Creation and expiry of individual PostgreSQL logins, and whether `awbms_migrator` may create them without `CREATEROLE` on a runtime role, remain `[O]` (matrix §3.6; ADR-0015 revisit clause).

**Invariants.** `ALG-11.I1` No grant, no access to any tenant table (`AZV-39`). `ALG-11.I2` A grant for tenant `t` never reaches tenant `u`. `ALG-11.I3` An operator cannot approve their own grant, and `SET ROLE` does not change `session_user` (`AZV-40`) `[A]`. `ALG-11.I4` An operator action with no active grant cannot even be audited, so the command line must obtain the grant first. `ALG-11.I5` An operator never approves a tenant's role grant.

**Failure modes.** `ALG-11.F1` Approver unreachable: the request expires after `PRM-20`; no standing access exists as a fallback. `ALG-11.F2` Audit insert fails: the command aborts before any effect.

**Events.** Audit on the platform tenant or the target tenant: `operator.grant.requested`, `operator.grant.approved`, `operator.grant.revoked`, and one row per `op_run` with the class as `operation`.

**Traceability.** `REQ-003`, `REQ-004`, `REQ-035`, `REQ-079`, `REQ-082`, `REQ-083`; `THR-034`, `THR-061`, `THR-063`; `PRQ-17`, `PRQ-21`; `PPRQ-16`, `PPRQ-17`; `TBL-001`, `TBL-003`, `TBL-037`, `TBL-076`; `SOD-06`, `SOD-07`; `OA-01` to `OA-08`; `AZV-39` to `AZV-42`.

**Verification.** `ALG-11.V1` The vectors `AZV-39` to `AZV-42` against the algorithm as written. `ALG-11.V2` Property over a fake clock: a grant authorises a statement iff every term of the `op_run` predicate holds at that instant. `ALG-11.V3` A second `kind = 'platform'` row is refused. `ALG-11.V4` With a fake clock a short-lived operator credential is refused after its lifetime, a login without a certificate or short-lived credential is refused at the bastion, and one `OA-02` suspension raises exactly one alert naming the `operator_ref` (`RR-15`).

### ALG-12 Idempotency

**Trigger.** S12 and S14 of `ALG-01`, for a route declared `idempotency_required` (`BB-06`). **Capabilities.** `CAP-06`.

**Decision `[D]`.** `AD-23`, `REQ-038`, `REQ-039`: one committed effect and an identical response for a retried high-risk mutation with the same tenant, principal, key and content; reuse with different content is a conflict; keys expire after 24 hours. Key shape `[D]` in ERD §3.6: `(tenant_id, scope, actor_key, idempotency_key)` plus `request_hash`.

**Routes that require a key `[R]`** (fixed in the contract at step 8): credential issue and approval, role grant and approval, subject-request intake and execution, legal-hold placement and release, domain registration, post publication, media registration, tenant provisioning commands of the operator CLI. A route that is naturally idempotent (`PUT` of a full resource by id) needs none.

```text
fn idempotency_claim(tx, actor, scope, key, fp) -> Proceed(claim) | Replay(resp) | Conflict
  require 1 <= len(key) <= 128 and key matches [A-Za-z0-9_:.-]*                                       # PRM-09
  actor_key = typed id: 'p:<principal>' | 'm:<credential>'                                             # never a client-supplied value
  # runs AFTER authorize: an unauthorised caller creates no row (THR-037)
  tx.DELETE FROM idempotency_keys WHERE (tenant_id, scope, actor_key, idempotency_key) = (…) AND expires_at <= now()
  r = tx.INSERT INTO idempotency_keys(…, request_hash = fp, status = 'in_flight', expires_at = now() + 24 h)
        ON CONFLICT DO NOTHING RETURNING 1                              # [A] a concurrent identical insert blocks on the unique entry until the other transaction ends
  if r is some:                         return Proceed
  row = tx.SELECT … FOR SHARE                                          # committed row of an earlier request
  if row.request_hash != fp:            return Conflict(CONFLICT_KEY_REUSED)                           # REQ-039, no effect
  if row.status = completed:            return Replay(row.response_status, row.response_body)          # identical response (REQ-038)
  return Conflict(CONFLICT_IN_FLIGHT)                                  # only if a claim committed without completion (see I3)

fn idempotency_complete(tx, claim, result)
  if result is a committed-effect success (2xx):
     tx.UPDATE idempotency_keys SET status = 'completed', response_status = $s, response_body = redact_once_only($b) WHERE … AND status = 'in_flight'
  else: the transaction is rolled back, so the claim row disappears and the key stays reusable          # 4xx and 5xx are not stored
```

- **Same transaction.** The claim, the mutation, the audit, the outbox and the completion commit together. A concurrent identical request waits on the unique entry (bounded by `lock_timeout`, then `CONFLICT_IN_FLIGHT` with `Retry-After`) and then sees either a completed row (replay) or no row (the first request rolled back, so it proceeds). 50 parallel sends therefore yield one effect (`REQ-038` negative scenario). `[A]` The blocking behaviour is to be confirmed by `VG-11`.
- **Once-only secrets.** A response that contains a value shown once (a raw credential or token) is stored **without** it: `redact_once_only` replaces the value with a marker, and a replay returns the marker and a code meaning "completed; the secret is not retrievable" (`REQ-012`). The stored body never contains an `S`-class value.
- **Body size.** The stored response is bounded by `PRM-09`; a larger response is stored as status plus resource identifier only and the replay returns the resource by reading it.
- **Binding.** The key is scoped by tenant, operation and **actor**, so another principal's identical key is a different row and cannot read the first response (`THR-037`, `AZV-29`). `[C]` The legacy design at the pin is the weaker one (ERD §3.6).
- **Expiry.** A row older than 24 hours is deleted at claim time or by the retention sweep (`RC-16`); after that the key is reusable (`REQ-039`).

**Invariants.** `ALG-12.I1` At most one committed effect exists per `(tenant, scope, actor, key)` within 24 hours. `ALG-12.I2` A replay is byte-identical in status and body to the first response, except for a redacted once-only value. `ALG-12.I3` A committed claim row is always `completed` unless the operation declared a two-phase commit (none in v1), so `in_flight` is observable only after a defect. `ALG-12.I4` The fingerprint depends on content only (`BB-04`).

**Failure modes.** `ALG-12.F1` Uncertain commit: the retry with the same key resolves to one effect (`ALG-01.F2`). `ALG-12.F2` The idempotency table is unavailable: the route fails closed (`UNAVAILABLE`); a high-risk mutation never proceeds without its key row.

**Traceability.** `REQ-038`, `REQ-039`; `THR-037`, `THR-038`; `AD-23`; `TBL-038`; `AZV-29`; `MET-09`.

**Verification.** `ALG-12.V1` Same key, same body, sent twice with a simulated timeout between: one resource, one event sequence, equal responses. `ALG-12.V2` 50 parallel sends: one effect (`VG-11`). `ALG-12.V3` Same key, body `B'`: `CONFLICT_KEY_REUSED`, no effect; after 24 hours (fake clock) the key is reusable. `ALG-12.V4` Principal B replays principal A's key: no replay, no data (`AZV-29`). `ALG-12.V5` A credential-issue replay never returns the secret. `ALG-12.V6` Property: `fingerprint` is invariant under key order and whitespace and sensitive to every value.

### ALG-13 Outbox dispatch and consumer deduplication

**Trigger.** The dispatch loop of the worker (`WK-OUT`). **Capabilities.** `CAP-06`.

**Design.** `[R]` Events are written by `ALG-05`. The dispatcher turns each committed event into **one job per declared consumer** (`ALG-14`), so retry, lease, backoff, dead-letter and replay are the job queue's, and the outbox row records only that fan-out is complete. This fits the columns that exist: `TBL-032` has `status`, `attempts`, `next_attempt_at` and no lease column `[F]`, and `OA-06` (dead-letter replay) touches only `TBL-032` and `TBL-035` (matrix §3.5). `TBL-033` mirrors per-consumer delivery state.

```text
loop every PRM-11.poll (<= 1 s busy, <= 5 s idle):
  tenants = SELECT id, status FROM tenants                                  # the only multi-tenant read of the worker (ERD §3.9)
  for t in fair_order(tenants.filter(runnable_for_outbox)):                 # rotating start, per-tenant batch cap (PRQ-18)
    tx = begin_tenant_tx(t, Worker, deadline)
    evs = SELECT … FROM outbox_events
           WHERE tenant_id = $t AND status = 'pending' AND (next_attempt_at IS NULL OR next_attempt_at <= now())
           ORDER BY seq, id LIMIT $batch FOR UPDATE SKIP LOCKED
    for e in evs:
       consumers = registry.consumers_of(e.event_name, e.schema_version)    # compile-time registry (AD-08)
       if none or e.payload fails schema:   mark dead_letter (reason code) ; continue
       for c in consumers:
          INSERT INTO event_deliveries(event_id, consumer, status = 'pending') ON CONFLICT (tenant_id, event_id, consumer) DO NOTHING
          INSERT INTO jobs(queue = c.queue, job_type = c.job_type, payload = {event_id}, source_event_id = e.id,
                           idempotency_ref = e.id || ':' || c.name, correlation_id = e.correlation_id) ON CONFLICT DO NOTHING   # X-13
       UPDATE outbox_events SET status = 'dispatched', dispatched_at = now(), purge_after = … WHERE id = e.id
    tx.commit()                                                              # fan-out is database-only and short; a crash rolls it back whole
```

**Consumer side** (a job of `ALG-14`, in its completion transaction):

```text
fn handle_delivery(tx, job)
  ev = SELECT … FROM outbox_events WHERE id = job.source_event_id           # the event is read, not copied
  applied = INSERT INTO event_consumer_effects(consumer, event_id) ON CONFLICT DO NOTHING RETURNING 1    # same transaction as the effect
  if applied is none: UPDATE event_deliveries SET status = 'delivered' ; return Succeeded        # duplicate delivery: no second effect (REQ-034)
  apply the consumer's database effect, or enqueue the provider job (no I/O here, AD-15)
  UPDATE event_deliveries SET status = 'delivered'
```

**Rules.**

- **At least once, deduplicated.** Delivery is at least once; the composite key of `event_consumer_effects` makes a duplicate a conflict, so the effect happens once (`REQ-034`). A second worker that runs the same job concurrently blocks on the unique entry and then skips.
- **Ordering.** `[R]` Fan-out preserves insertion order per aggregate (jobs are created in event order), but **execution order is not guaranteed**. A consumer that needs order compares the aggregate **version** carried in the payload and ignores a stale event (state-based, last-writer-wins by version). This avoids per-aggregate head-of-line blocking behind a dead letter; if a consumer is later found to need strict order, a job ordering key is a schema change (`X-14`). Events of one aggregate are inserted in lock order only if the producer locked the aggregate row first (`ALG-05.I3`).
- **Ordering column.** `[R]` The dispatcher orders by an identity `seq` assigned at insert; the ERD has none and `occurred_at DEFAULT now()` is the transaction start (`X-03`).
- **Sealed payload (`RR-01`).** `[D]` `dispatched` marks only the end of the fan-out, and the consumer reads the payload later, so a one-time secret leaves the payload when the consuming job has copied it, not at dispatch: the mail consumer removes the key `tokenCiphertext` from the stored payload in the same transaction as its effect (ERD `TBL-032`, [ALG-18](#alg-18-newsletter-double-opt-in-and-recipient-send-guard)). A replay of a dead letter whose consumer never ran finds the ciphertext; a replay after the effect finds the key gone and the effect already applied (`event_consumer_effects`).
- **Dead letter.** A job that exhausts `PRM-10` is `dead_letter`; the delivery mirror becomes `dead_letter`; the event stays `dispatched`. An event that cannot be fanned out (unknown name or version, schema-invalid payload) is `dead_letter` itself. Both are visible to operators with `dead-letter.read` (`REQ-035`).
- **Replay (`OA-06`).** Under an approved high-impact grant, the operator command resets `jobs.status` to `queued` (attempts to 0) or `outbox_events.status` to `pending` for dead-lettered rows **of one tenant**, writes one audit row per replay, and relies on `event_consumer_effects` so a replay cannot duplicate an effect that already happened (`THR-039`, `THR-063`).
- **Lag.** p95 from commit to consumer start is at most 30 s (`REQ-034`, `MET-10`); the oldest `pending` age is an alert.
- **Poison.** `PRM-22` bounds the payload at write; fan-out never parses the payload beyond the schema check, so a poison payload cannot crash the dispatcher; the consumer's attempts are counted by the job queue (`ALG-14`).

**Invariants.** `ALG-13.I1` Every committed event is either `dispatched` with one job per declared consumer, or `dead_letter`. `ALG-13.I2` A consumer effect and its `event_consumer_effects` row commit together. `ALG-13.I3` No event of tenant A is fanned out under tenant B's context. `ALG-13.I4` The dispatcher holds no lock across a provider call.

**Failure modes.** `ALG-13.F1` Dispatcher crash mid-batch: the transaction rolls back, the rows are `pending` again. `ALG-13.F2` Registry lists no consumer: dead letter with a reason code, not a silent drop.

**Traceability.** `REQ-033`, `REQ-034`, `REQ-035`; `THR-025`, `THR-026`, `THR-038`, `THR-039`; `PRQ-16`, `PRQ-17`, `PRQ-18`; `TBL-032`, `TBL-033`, `TBL-034`, `TBL-035`; `AZV-37`; `VG-11`; `MET-10`.

**Verification.** `ALG-13.V1` A rolled-back business transaction leaves no event; a committed one leaves exactly one (`REQ-033`). `ALG-13.V2` 1,000 committed events: each delivered at least once, p95 lag at most 30 s, duplicates carry the same event id (`REQ-034`). `ALG-13.V3` Duplicate delivery produces one effect. `ALG-13.V4` A consumer that always fails dead-letters after 8 attempts and replay creates one audit row (`REQ-035`). `ALG-13.V5` With tenant A and B pending, a claim in A's context touches only A (`AZV-37`). `ALG-13.V6` Property: for any interleaving of two dispatchers over one batch, `I1` holds (model check or loom-style test, validation §47).

### ALG-14 Job execution, lease and queue ownership

**Trigger.** The worker claim loop (`WK-JOB`), schedulers, the reaper. **Capabilities.** `CAP-06`.

**State machine.** `[R]` over `jobs.status`:

```text
queued --claim--> running --complete--> succeeded
   ^                |  \--permanent failure--> failed        (terminal, not dead-lettered: the job type declared "no retry")
   |                |   \--retryable failure, attempts < 8--> queued (run_at = now + backoff)
   |                |    \--attempts >= 8 or lease lost 8 times--> dead_letter --replay (OA-06)--> queued
   +--reaper: lease expired, attempts < 8-------------------+
```

```text
fn claim(tenant) -> [Job]
  owned = SELECT key FROM runtime_ownership WHERE kind = 'queue' AND owner = 'awbms'                    # draining or awcms: do not claim (REQ-082)
  tx = begin_tenant_tx(tenant, Worker)
  ids = SELECT id FROM jobs WHERE tenant_id = $t AND status = 'queued' AND run_at <= now() AND queue = ANY($owned) AND job_type = ANY($enabled)
        ORDER BY run_at, id LIMIT $batch FOR UPDATE SKIP LOCKED
  UPDATE jobs SET status = 'running', attempts = attempts + 1, lease_owner = $w, lease_expires_at = now() + PRM-12.lease, heartbeat_at = now() WHERE id = ANY($ids)
  INSERT INTO job_runs(job_id, attempt_no, started_at, worker) …                                         # attempt counted and committed BEFORE the handler runs
  tx.commit()

fn run(job)                                                                                              # outside any transaction
  handler = registry.handler(job.job_type) ; every PRM-12.heartbeat: UPDATE jobs SET heartbeat_at = now(), lease_expires_at = now() + lease
                                                                       WHERE id = $j AND lease_owner = $w AND status = 'running'   # 0 rows = lease lost: cancel the handler
  result = handler.execute(job, idempotency_token = job.id)             # provider calls carry the job id as the provider-side idempotency token
  tx = begin_tenant_tx(job.tenant, Worker) ; handler.commit_effects(tx)
  n = UPDATE jobs SET status = 'succeeded', finished = now() WHERE id = $j AND lease_owner = $w AND status = 'running'
  if n = 0: tx.rollback()                                               # lease lost: the effects of this attempt are discarded
  else: UPDATE job_runs SET finished_at = now(), outcome = 'succeeded' WHERE …  (single update, F-11) ; tx.commit()
  on failure: classify retryable/permanent ; retryable and attempts < PRM-10: status = 'queued', run_at = now() + backoff(attempts)
              else dead_letter ; job_runs.outcome = 'failed' ; audit jobs.dead_lettered ; metric

fn reaper(tenant)                                                                                        # every PRM-12.reaper
  UPDATE jobs SET status = CASE WHEN attempts >= 8 THEN 'dead_letter' ELSE 'queued' END,
                  run_at = now() + backoff(attempts), lease_owner = NULL
  WHERE status = 'running' AND lease_expires_at < now() RETURNING id                                     # close the open job_runs row with outcome 'abandoned'
```

**Rules.**

- **Exactly one worker at a time, once in effect.** The claim is one transaction with `FOR UPDATE SKIP LOCKED`; the lease and the guarded completion statement mean a worker that lost its lease cannot commit. Database effects are in the completion transaction and are discarded when the lease is lost. **External effects cannot be exactly-once**: a worker that dies after a provider call and before completion causes a second attempt; the job id is therefore passed as the provider's idempotency token, and handlers record the provider reference in the same transaction. `REQ-036` ("not processed twice after a worker failure") is read as "once in effect" (`X-15`).
- **Attempts are counted before execution**, in a committed transaction. A handler that crashes the process repeatedly is dead-lettered after 8 attempts instead of looping (`THR-039`).
- **Ownership transfer** (`REQ-082`, `AD-27`, `THR-061`). The claim reads `TBL-037` at every cycle. The operator sets `draining` (`OA-05`, high-impact, second person); the old owner stops claiming; the transfer completes only when no `running` job of that queue remains and an `evidence_ref` records the drain; only then `owner` becomes the new value. A job of a queue owned by the other implementation is never claimed.
- **Tenant state.** A job type declares `runs_when` (`active` by default). `WK-RET` and export jobs also run for `offboarding` ([ALG-21](#alg-21-tenant-status-change-and-offboarding-export)); only types flagged suspension-safe run for `suspended` tenants. The worker reads `(id, status)` of every tenant (ERD §3.9) and applies this table.
- **Fairness and quota.** Per-tenant batch cap and per-tenant running cap, enqueue throughput bucket (`ALG-02`, `PRQ-18`), round-robin tenant order with a rotating start.
- **Scheduling.** A schedule inserts a job whose `idempotency_ref` is `job_type ‖ slot`; `[R]` a partial unique index on `(tenant_id, queue, idempotency_ref)` for non-terminal rows makes a duplicate slot a conflict (`X-13`).
- **`failed`.** `[R]` reserved for job types that declare "no retry"; the common path is `queued` with a later `run_at`, then `dead_letter` (`X-16`).

**Invariants.** `ALG-14.I1` A job has at most one live lease. `ALG-14.I2` A completion by a worker without the lease changes nothing. `ALG-14.I3` `attempts` never decreases except by an audited replay. `ALG-14.I4` A queue has one owner at a time; `draining` is observable. `ALG-14.I5` No handler holds a database transaction across a provider call.

**Failure modes.** `ALG-14.F1` Heartbeat store unavailable: the worker stops the handler at lease expiry and does not commit. `ALG-14.F2` Clock skew: all lease tests use database `now()` in the statement.

**Traceability.** `REQ-035`, `REQ-036`, `REQ-037`, `REQ-079`, `REQ-082`; `THR-026`, `THR-038`, `THR-039`, `THR-061`; `PRQ-17`, `PRQ-18`; `TBL-035`, `TBL-036`, `TBL-037`; `MET-11`; `VG-11`.

**Verification.** `ALG-14.V1` 4 workers, 10,000 jobs, one worker killed mid-run: every job completes once in effect, no job is claimed by two workers at once (`REQ-036` scenario). `ALG-14.V2` A lost lease cannot commit. `ALG-14.V3` A handler that panics is dead-lettered after 8 attempts. `ALG-14.V4` During a transfer test, no job is processed by both owners and the evidence record exists (`REQ-082`). `ALG-14.V5` Provider outage: transaction time stays below 100 ms while the provider is delayed 30 s (`REQ-037`).

### ALG-15 Retention, purge and legal hold

**Trigger.** Owner modules (set `purge_after`), the retention worker (`WK-RET`), the privacy officer (`legal-hold.place`, `legal-hold.release`). **Capabilities.** `CAP-07`.

**Decision `[D]`.** [ADR-0014](../adr/0014-step-5-data-model-decisions.md) group B: hybrid retention (registry plus an indexed `purge_after` column plus a restrictive `DELETE` policy that enforces legal hold in the database); `audit_events` and `visit_events` are partitioned by month and a partition holding rows under legal hold is kept until release; an erasure-ledger copy is kept outside the restorable database. [ADR-0015](../adr/0015-step-6-authorization-decisions.md): holds are by table and row, expanded from a subject; natural-key tables are held through their parent.

**Computing `purge_after`.** `[R]`

```text
fn set_purge_after(tx, table, row_id, trigger_ts)                      # by the owning module, in the same transaction as the trigger event
  class  = registry.retention_class(table)                             # TBL-040 -> TBL-039 (RC-nn)
  period = retention_periods[class] with the tenant override, if the class allows one, clamped to [floor, ceiling]
  UPDATE <table> SET purge_after = trigger_ts + period WHERE tenant_id = $t AND id = $row_id
```

The period is **not** stored in the database (one home: the privacy schedule, ERD §2.3). `[R]` The worker reads it from a generated, versioned configuration artefact; a CI check fails when an `RC-nn` of the registry has no period, and the process refuses to start with a missing or out-of-range period (the same discipline as `ALG-02`). A change of period runs a **recompute** (`lifecycle_runs.run_kind = recompute_purge_after`) in resumable batches; a recompute never moves a `purge_after` earlier than `now() + 24 h` in one run (`PRM-21`), so a configuration mistake cannot delete at once, and every run is audited with counts only.

**Purge.**

```text
fn purge_table(tenant, table)                                           # WK-RET; one batch per transaction, resumable by cursor
  run = lifecycle_runs(retention_purge, table, cursor) ; cursor = (purge_after, id)
  loop:
    tx = begin_tenant_tx(tenant, Worker, deadline)
    ids = SELECT id, purge_after FROM <table> t
           WHERE t.tenant_id = $t AND t.purge_after <= now() AND (t.purge_after, t.id) > $cursor
             AND NOT held(table, t.id) AND NOT subject_held(table, t)                    # application checks, the policy is the backstop
           ORDER BY purge_after, id LIMIT PRM-21.batch FOR UPDATE SKIP LOCKED
    if empty: tx.commit() ; break
    delete_derived(tx, table, ids)                                                      # search copies, roll-ups, by the registry (REQ-041, PRQ-16)
    n = DELETE FROM <table> WHERE tenant_id = $t AND id = ANY($ids)                      # restrictive DUE and HOLD policies filter again
    run.rows_disposed += n ; run.rows_held += (|ids| - n) ; run.cursor = last(ids) ; tx.commit()
  disposal action 'anonymise' is an UPDATE of the registry's columns to NULL instead of a DELETE ; 'rebuild' drops and rebuilds the derived copy
```

- **Held rows never starve the batch:** they are excluded by the selection predicate and by the advancing cursor. `rows_held` counts rows that were excluded or filtered by the policy.
- **Natural-key tables** (`TBL-020`, `TBL-027`, `TBL-034`, `TBL-054`, `TBL-058`, `TBL-062`, `TBL-066`, `TBL-072`) are held and purged through their parent row; the purge selects through a join to the parent.
- **Partitions.** A monthly partition of `audit_events` or `visit_events` is dropped only when **every** row of it is past `purge_after` and no hold covers any row of it; otherwise the due rows are deleted row by row under the policy and the partition stays (`[A]` cost: `VG-09`, `AZV-35`).
- **Expiry of counters.** The same worker removes expired `rate_counters` rows ([ALG-02](#alg-02-admission-control-and-rate-limit)) and expired `idempotency_keys` rows.

**Legal hold.**

```text
fn place_hold(tx, actor, spec{ table,row_id | subject_kind,subject_ref }, reason_code)         # legal-hold.place ^P, step-up
  authorize ; INSERT legal_holds(placed_by_principal_id = actor, …, released_at = NULL)
  if spec is a subject: create job hold.expand(hold_id)                                         # resumable, tenant-bound
  audit lifecycle.hold.placed ; outbox lifecycle.hold.placed

job hold.expand(hold_id): for each table in registry where it holds subject-bearing rows (keyed lookup by subject), in batches:
     INSERT legal_holds(table_name, row_id, subject_kind, subject_ref, placed_by = hold.placed_by)  ON CONFLICT DO NOTHING        # F-10
job hold.refresh: every PRM-21.refresh for each active subject hold: re-run the expansion for rows created since the last pass

fn release_hold(tx, actor, hold)                                                               # legal-hold.release ^P, step-up
  require actor != hold.placed_by_principal_id                                                  # SOD-03
  UPDATE legal_holds SET released_at = now(), released_by_principal_id = $a WHERE id = $h AND released_at IS NULL     # and every expanded row of the same subject hold
  INSERT revocation_ledger(kind = 'legal_hold_release', subject_ref = hold.id) ; audit lifecycle.hold.released
```

- **Answer to ERD §10.6 item 5 `[R]`.** A subject hold that is not yet expanded does not block a `DELETE` at the database, so the guard is layered: (1) the subject-only hold row is inserted first and is consulted by **every application path that disposes of subject data** (purge, erasure, [ALG-17](#alg-17-data-subject-requests)) before it deletes; (2) the expansion makes the database policy effective row by row; (3) the refresh job closes the window for rows created later; (4) the purge job refuses to run on a table that has an active subject hold with an unfinished or stale expansion. The residual risk is a **non-lifecycle** application path that deletes a subject's row between creation and the next refresh (at most `PRM-21.refresh`); the negative vector for it is `ALG-15.V4`.
- **Visibility.** The hold lookup runs with the caller's rights, so `legal_holds` is readable by every actor of the tenant for its opaque columns (ADR-0015 group A, accepted); a lookup the caller could not read would fail open, which is why the tier-2 read exists (`AZV-33`).
- **Offboarding.** A hold survives the tenant's `offboarding` purge: rows under hold are kept until release; the tenant row is then purged by its own `purge_after` once no hold remains `[A]`.

**Erasure ledger and the external copy.** `[R]` Each erasure writes `erasure_ledger` (`TBL-044`) in the same transaction as the erasure (`REQ-044`). ADR-0014 decided that a copy also lives **outside** the restorable database. To close the window between the erasure and the external copy, the order is **write-ahead**: (1) check holds; (2) put the ledger entry (keyed subject hash, tables, request id) into the external append-only store, idempotent by request id; (3) run the erasure transaction with its database ledger row; (4) mark the request's `external_copy` confirmed in its outcome. If (3) fails, the retry continues; an external entry for an erasure that has not yet run is harmless, because the restore gate would erase data that was due for erasure anyway. `[A]` An object store with retention lock, separate credentials and a separate bucket (`PRQ-34`, `AD-17`) is the carrier; no store is chosen here.

**Invariants.** `ALG-15.I1` No row under an unreleased hold is deleted by any role, including a defective purge job (`REQ-042`, `VG-14`). `ALG-15.I2` No purge deletes a row before its `purge_after`. `ALG-15.I3` A derived copy is removed with, or before, its source (`REQ-041`). `ALG-15.I4` A hold's creation and release are each audited. `ALG-15.I5` The purge is resumable and idempotent: re-running a batch deletes nothing twice and loses no cursor.

**Failure modes.** `ALG-15.F1` Registry row missing for a table with `purge_after`: the table is not purged and an alert fires (admission should have refused it, `REQ-040`, `PRQ-16`). `ALG-15.F2` Hold lookup error: the batch aborts, nothing is deleted. `ALG-15.F3` External ledger unavailable at step (2): the erasure does not run; the request stays `in_progress` and its deadline keeps running (`ALG-17`).

**Events.** Audit: `lifecycle.hold.placed`, `lifecycle.hold.released`, `lifecycle.purge.run`, `lifecycle.recompute.run`. Outbox: `lifecycle.hold.placed`, `lifecycle.erasure.completed`.

**Traceability.** `REQ-040`, `REQ-041`, `REQ-042`, `REQ-044`; `THR-025`, `THR-048`, `THR-057`; `PRQ-16`, `PRQ-35`; `PPRQ-02`, `PPRQ-07`, `PPRQ-17`; `TBL-039` to `TBL-045`; `SOD-03`; `RC-01` to `RC-28`; `AZV-32` to `AZV-35`; `VG-14`.

**Verification.** `ALG-15.V1` Legal hold `H1` on a subscriber: the ordinary purge after the retention end leaves the data and audits the hold; after release it is purged (`REQ-042`). `ALG-15.V2` Analytics events older than the declared period and their identifier-bearing aggregates are gone and the run is recorded (`REQ-041`). `ALG-15.V3` Purge of 10,000 due rows with one held row: exactly the held row remains and the elapsed time is recorded for `VG-09` (`AZV-35`). `ALG-15.V4` A subject hold placed, then a row created for that subject, then a non-lifecycle delete attempt before the refresh: the layered guard result is recorded as a finding if the row is lost. `ALG-15.V5` A recompute that would move a date earlier than `now() + 24 h` is clamped. `ALG-15.V6` Killing the worker mid-batch and restarting loses no row and double-counts none.

### ALG-16 Restore gate

**Trigger.** Process start after any restore, rollback or point-in-time recovery of the database. **Capabilities.** `CAP-07`, `CAP-01`.

**Rule `[D]`.** `PRQ-35`, `PPRQ-02`, `REQ-044`: after any restore the erasure ledger and a revocation ledger of sessions, credentials, suspensions and legal holds are re-applied **before serving traffic**, and the ledger outlives the oldest backup that can contain erased data.

```text
fn restore_gate()                                                         # runs before the readiness probe can pass; liveness stays separate (REQ-077)
  require operator_marker('restore') present  OR  db_identity changed (system identifier or timeline differs from the last recorded)   # [A] detection
  external = fetch_external_erasure_ledger(since = oldest_backup_time)    # error -> stay not ready
  for entry in external where entry not in TBL-044:
      for table in registry.subject_tables(entry.subject_kind):
          rows = find_by_keyed_hash(table, entry.subject_key_hash)        # recompute kp.subject-hash over the table's identifier column, compare
          erase(rows) unless covered by an unreleased hold ; INSERT erasure_ledger(entry)
  for r in TBL-045 and external revocations:                              # sessions, machine credentials, tenant suspensions, hold releases
      apply idempotently (UPDATE revoked_at / status where still active)
  record gate completion (high-water mark) ; only now report ready
```

- **Detection.** Because the database cannot reliably tell that it was restored, the restore procedure of the operator runbook sets a marker that the gate consumes, and the gate also compares a stored database identity `[A]`; either triggers the gate. A deployment that was restored and started without the gate is a runbook defect, which is why readiness depends on the gate's high-water mark, not on a flag the operator can forget.
- **Cost.** Recomputing a keyed hash over each subject-bearing table is O(rows); at the PRD capacity (up to 250,000 subscribers per tenant at S2) this is a bounded batch `[A]` (`VG-12`).
- **No external ledger.** If the external ledger cannot be read, the system stays **not ready**. A break-glass override that records the gap with an owner (`REQ-044` wording) is an operator procedure outside this specification `[O]`.

**Invariants.** `ALG-16.I1` Readiness is false until the gate completes. `ALG-16.I2` The gate is idempotent and resumable. `ALG-16.I3` The gate never un-revokes a session, credential or suspension.

**Traceability.** `REQ-044`, `REQ-075`; `THR-057`; `PRQ-34`, `PRQ-35`; `PPRQ-02`; `TBL-044`, `TBL-045`; `VG-12`.

**Verification.** `ALG-16.V1` Restore to a point before an erasure: the data is erased again before the first request is served (`REQ-044` scenario). `ALG-16.V2` A session revoked after the restore point is revoked again. `ALG-16.V3` Killing the gate midway and restarting converges to the same state. `ALG-16.V4` With the external ledger unreachable the readiness probe fails.

### ALG-17 Data-subject requests

**Trigger.** Intake by an anonymous subject (through the consumer), or by `subject-request.intake` on behalf of a subject; verification; execution. **Capabilities.** `CAP-07`.

**Deadlines `[D]`.** [ADR-0010](../adr/0010-data-subject-request-deadlines-follow-uu-pdp.md) (supersedes `PD-12`): 72 hours for access and copy, correction, stop after consent withdrawal, and restriction (`REQ-085`); 14 days for erasure, portability and objection (`REQ-043`); a shorter legal period always wins; identity verification happens **inside** the window, not before the clock starts.

**State machine.** `[R]` over `subject_requests.status`:

```text
received --verify started--> verifying --verified--> in_progress --done--> completed
   |                            |                          |  \--covering hold--> blocked_by_hold --release--> in_progress
   +--refused (not a subject, out of scope, unverified at due_at)--> refused
 Clock: received_at (UTC, server time at the recorded request) ; due_at = received_at + PRM-13[type] (absolute hours, no business days)
```

```text
fn intake(tx, actor_or_anon, type, subject_kind, subject_ref_hash, received_at?) -> ACCEPTED_NEUTRAL
  received = if staff-recorded: min(supplied received_at, now()) with supplied >= now() - 30 days [A] ; else now()      # PPRQ-04
  due_at   = received + PRM-13[type]                                                                                  # or shorter if the tenant's legal duty requires (PPRQ-04)
  INSERT subject_requests(status = 'received', received_at, due_at, …)                                                # one row per request, the same response whether or not data exists (PPRQ-03)
  outbox lifecycle.request.received ; audit lifecycle.request.received
```

**Verification of the requester** (`PPRQ-03`, `PRQ-29`, `THR-048`).

| Method | When | Mechanism | `verified_by_principal_id` |
|---|---|---|---|
| `M1` session | the subject is a staff principal | an authenticated session of that principal (step-up for erasure) | NULL, `requester_verified_at` set by the system |
| `M2` proof of control | the subject is a newsletter subscriber or other address-only subject | a one-time token sent **only if** the address exists; the neutral response is the same either way; the token hash is a row of `TBL-078` (`subject_verification_tokens`, owned by `data_lifecycle`; `RR-09`), so `M2` works for any address-only subject and not only a newsletter subscriber | NULL (system) |
| `M3` staff verification | out-of-band evidence assessed by the privacy officer | `subject-request.verify` by a principal | the officer |

**Anonymous routes (`F8-11`).** `[R]` Intake by an anonymous subject and the proof-of-control step are two routes of the step 8 contract (both `outline`, wave 2): `submitSubjectRequest`, `POST /api/v1/public/subject-requests`, and `verifySubjectRequestControl`, `POST /api/v1/public/subject-requests/verification`. Both are actor class `A` with no credential and no permission key (the anonymous actions `lifecycle.subject-request.submit` and `lifecycle.subject-request.verify-control`), admission class `EC-S` (fail closed, because the first one triggers mail, [ALG-02](#alg-02-admission-control-and-rate-limit)), body class `B-ANON` (16 KiB), no tenant header (the tenant comes from the verified origin or host, [ALG-03](#alg-03-tenant-resolution-from-host-and-origin)), and the neutral outcome `ACCEPTED_NEUTRAL` with the same body and timing class for every hidden cause (`ALG-17.I5`). The path family `/api/v1/public/` and the class are proposals to be confirmed at step 9.

`X-17` recorded that the ERD had no verification-token kind, no column that distinguishes system verification from an unverified request and no restriction marker; ERD v0.3.0 added `verification_method` and the restriction columns to `TBL-041`, and v0.5.0 moved the token to `TBL-078` (`RR-09`). Verification that is not completed by `due_at` ends as `refused` with `outcome_code = unverified`; the requester is told through the same channel that proved control, never about the existence of data.

**Execution.**

```text
fn execute(tx, actor, req)                                                            # subject-request.execute ^P, step-up
  require req.status = in_progress and req.requester_verified_at set
  sod: actor != req.verified_by (SOD-04) ; actor not the subject (SOD-05) ; actor holds no released-covering-hold act on this subject (SOD-04)
  match req.request_type
    access_copy | portability: job export(req) -> assemble per registry export_behaviour, ONE tenant only, declared categories only
                                (JSON + checksum, encrypted), store in the object store (PRM-26: deleted after first retrieval, at most 7 days), send a single-use link to the verified address
    correction:   apply through the owning module's port, audit
    stop_after_withdrawal: set subscriber suppressed, upsert email_suppressions(reason 'unsubscribed'), cancel queued newsletter mail (ALG-18)
    restrict:     set restriction_applied_at on the TBL-041 row (the restriction marker, PPRQ-05, X-17); enforcement in each subject-bearing module is [O] (RR-21)
    erasure:      if any hold covers the subject -> status = blocked_by_hold, audit, keep the clock ; else ALG-15 erasure (write-ahead ledger)
    objection:    as decided per right; counsel [OQP-02]
  UPDATE subject_requests SET status = 'completed', outcome_code, closed_at = now(), purge_after = closed_at + RC-19 period
  audit lifecycle.request.completed
```

- **Deadline watch.** `[R]` A job `dsr.deadline-watch` runs every 15 minutes `[A]`; it raises an alert for a request still not `completed` at 50 % and at 90 % of its window and a **breach record** at `due_at`. A breach is a metric and an audited event; it does not stop the request.
- **Blocked by hold.** The clock is not paused by this document; whether the law pauses it is for counsel (`OQP-02`, `[O]`).
- **Export.** The package contains only the declared categories of the subject **in the tenant** (`REQ-043`), never credentials, never other subjects' data. The link is a pre-signed object-store URL, as in [`ALG-21`](#alg-21-tenant-status-change-and-offboarding-export); the contract has no download route. `[D]` The archive is deleted after its first successful retrieval and in any case at most 7 days after it was created (`PRM-26`, class `RC-30`, [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) point 6, `RR-06`); where the subject has a session (method `M1`) the retrieval is authenticated by that session, and for `M2` and `M3` the single-use link to the verified address is the only proof. A lost link is answered by a new export, which makes a new archive and a new 7-day window.
- **Correction timing and restriction** are tenant-staff acts that AWBMS records and timestamps; AWBMS cannot guarantee a human action inside 72 hours, only that the clock, the alerts and the evidence exist.

**Invariants.** `ALG-17.I1` `due_at` equals `received_at` plus the period of the type, or less. `ALG-17.I2` Nothing is exported or erased before verification. `ALG-17.I3` The verifier and the executor are different (`SOD-04`), and staff never process a request about themselves (`SOD-05`). `ALG-17.I4` An export of tenant A never contains tenant B data. `ALG-17.I5` The response to intake and to verification is neutral.

**Failure modes.** `ALG-17.F1` Verification token delivery fails: the request stays `verifying` and the deadline keeps running; an alert fires before 50 %. `ALG-17.F2` Export store unavailable: the job retries (`ALG-14`), the request stays `in_progress`.

**Traceability.** `REQ-042` to `REQ-044`, `REQ-085`; `THR-048`; `PRQ-29`; `PPRQ-03`, `PPRQ-04`, `PPRQ-05`, `PPRQ-11`; `OQP-02`; `TBL-041` to `TBL-044`, `TBL-078`; `SOD-04`, `SOD-05`; `PD-12` (superseded) and [ADR-0010](../adr/0010-data-subject-request-deadlines-follow-uu-pdp.md).

**Verification.** `ALG-17.V1` An access request at T0: by T0 + 72 h the verified requester receives only the declared categories and the processing record (`REQ-085`); a boundary case with verification completed at T0 + 71 h 59 m. `ALG-17.V2` An erasure request: within 14 days no identifiable row remains, held data excluded (`REQ-043`). `ALG-17.V3` A request for an address that holds no data and one for an address that does produce the same intake response. `ALG-17.V4` The verifier attempts to execute: refused (`AZV-43`). `ALG-17.V5` A fake clock: the alerts fire at 50 % and 90 % and the breach record at `due_at`. `ALG-17.V6` An export archive is deleted after its first successful retrieval; an unretrieved archive is removed at 7 days; retrieval for a subject with a session is refused without that session; the retention run records counts only (`REQ-043`, `RR-06`). `ALG-17.V7` A proof of control works for an address that is not a newsletter subscriber and writes only a `TBL-078` row (`REQ-085`, `RR-09`).

### ALG-18 Newsletter double opt-in and recipient send guard

**Trigger.** Anonymous subscribe, confirm and unsubscribe, the email worker, subscriber administration. **Capabilities.** `CAP-14`, `CAP-08`. Class `EC-S` for all three anonymous routes.

**Subscribe** (anonymous; tenant by [ALG-03](#alg-03-tenant-resolution-from-host-and-origin), origin registered to the tenant, `REQ-068`; module `newsletter` enabled, `REQ-019`; body at most 16 KiB, `REQ-028`):

```text
fn subscribe(tenant, raw_email, locale, consent_text_version, src) -> ACCEPTED_NEUTRAL       # identical for every branch (REQ-065)
  admission: glob, src (5 per 5 min, PRM-14), claim = keyed_hash(kp.address-hash, normalised address)     # ALG-02; closed when counters fail
  addr  = normalise(raw_email)               # trim, NFC, lowercase domain, syntax and length <= 254; invalid -> INVALID (the only visible branch)
  h     = keyed_hash(kp.address-hash, addr)
  tx = begin_tenant_tx(tenant, Authenticating{lookup = addr_normalised})
  # constant work: every branch performs the same sequence of statements, in this order
  suppressed = EXISTS (SELECT 1 FROM email_suppressions WHERE address_key_hash = $h)                      # REQ-071
  inserted   = INSERT INTO newsletter_subscribers(email, email_normalized, status = 'pending', source, locale, consent_text_version)
                 ON CONFLICT (tenant_id, email_normalized) DO NOTHING RETURNING id                         # a repeat writes nothing (REQ-067)
  sub        = inserted or SELECT id, status, confirmation_sent_at FROM newsletter_subscribers WHERE email_normalized = $addr
  cooled     = sub.confirmation_sent_at IS NULL OR sub.confirmation_sent_at <= now() - interval '15 minutes'   # tenant cooldown (REQ-065)
  guard_ok   = send_guard(h)                                                                               # separate short transaction, below
  budget_ok  = tenant_mail_budget.charge(tenant)                                                           # PRQ-27: per-tenant outbound budget
  if not suppressed and sub.status = 'pending' and cooled and guard_ok and budget_ok:
     UPDATE newsletter_subscribers SET confirmation_sent_at = now() WHERE id = $sub AND (confirmation_sent_at IS NULL OR confirmation_sent_at <= now() - interval '15 minutes') RETURNING id
     if a row came back:                                                                                    # lost a race: no second token
        raw = token("awbmsn", tenant, csprng(32)) ; INSERT newsletter_tokens(subscriber_id, kind = 'confirm', token_hash = keyed_hash(kp.token-hash, 'newsletter-confirm' ‖ raw.secret),
               hash_format = 'awbms-keyed', expires_at = now() + 24 h [A])
        outbox newsletter.confirmation.requested {subscriber_id, token_ct = seal(kp.token-seal, raw)}      # ciphertext, ALG-05
  tx.commit() ; return ACCEPTED_NEUTRAL

fn send_guard(h) -> bool                                                                         # TBL-071, global, lookup-bound (LK = h); its own short transaction
  BEGIN ; set app.current_lookup_key = h ; SELECT pg_advisory_xact_lock(hashtextextended(h, 0))   # [A] serialises concurrent sends for one address
  if EXISTS (SELECT 1 FROM recipient_send_guard WHERE address_key_hash = $h AND expires_at > now()) -> COMMIT ; false
  INSERT recipient_send_guard(address_key_hash, window_start = now(), send_count = 1, expires_at = now() + 15 min) ; COMMIT ; true
```

The guard slot is spent in a transaction of its own (the lookup key of `TBL-071` differs from that of `TBL-069`). If the subscribe transaction then fails, the slot stays spent and no mail goes out: the safe direction.

- **Neutrality.** Status, body and timing class are the same whether or not the address exists, is suppressed, is already pending or confirmed, or was throttled (`REQ-065`, `THR-043`); an invalid address is the only visible refusal and does not depend on stored state. The statement sequence is constant so that timing does not branch on existence `[A]`; the timing equality is a measured property (`ALG-18.V2`).
- **Cross-tenant cap.** `[R]` Answer to `OQ-04` and `RLP-G09`: the cap is **global across tenants** (`PRQ-27`). `REQ-065` says "per recipient per 15 minutes" and does not state the scope; a global window is a deliberate extension of the per-tenant legacy cooldown `[C]` (research `RLP-P10`). The window is an unaligned 15 minutes from the last send, not a fixed clock window, so a boundary cannot admit two sends in a short span.
- **Retry and tokens.** A repeat subscription that is refused leaves every issued token valid (`REQ-067`). Each permitted send issues one new token; at most one is issued per 15 minutes per address.
- **Why the token is sealed.** The request transaction knows the raw token; the worker that builds the email does not, because only a hash is stored. The sealed ciphertext in the outbox payload (`ALG-05`) lets the worker build the link without a second copy of the token in clear, and it stays sealed in the message row until the worker unseals it in memory at send. A holder of `message.read`, an operator under `OA-08` or an editor of a template can therefore never read or reroute a token (`RR-01`, `RR-02`).

**Confirm.**

```text
fn confirm(tenant, raw_token, src) -> ACCEPTED_NEUTRAL | …                                        # EC-S, per client and per token (PRQ-26)
  h = keyed_hash(kp.token-hash, 'newsletter-confirm' ‖ token.secret)  (or the legacy unsalted digest for hash_format 'awcms-legacy-sha256', REQ-069)
  tx = begin_tenant_tx(tenant, Authenticating{lookup = h})
  t = UPDATE newsletter_tokens SET used_at = now() WHERE token_hash = $h AND kind = 'confirm' AND used_at IS NULL AND expires_at > now() RETURNING subscriber_id
  if none -> neutral outcome identical for unknown, used and expired tokens
  UPDATE newsletter_subscribers SET status = 'confirmed', confirmed_at = now(), consent_at = now(), confirmation_expires_at = NULL
         WHERE id = $sub AND status = 'pending' AND (confirmation_expires_at IS NULL OR confirmation_expires_at > now())
  outbox newsletter.subscriber.confirmed ; commit
```

**Unsubscribe.** Idempotent and available for the whole validity of the token (a link issued before cutover is honoured for its remaining validity, `REQ-069`). One transaction: set the subscriber `unsubscribed` with `unsubscribed_at`; upsert `email_suppressions(address_key_hash, reason 'unsubscribed')`; mark queued newsletter `email_messages` `suppressed`; outbox `newsletter.subscriber.unsubscribed`. Because the worker re-checks the suppression table **at send time** (`TBL-047`, `REQ-071`), mailing stops at commit, inside 60 seconds (`PRM-15`); the 60 s is the bound for in-flight hand-offs.

**Send (worker, `WK-MAIL`).** A job of the consumer of `newsletter.confirmation.requested` (and, with the same steps, of `identity.reset.requested` and `identity.invitation.issued`, `ALG-06`). The token is sealed from the request transaction to the moment of sending (`RR-01`) and the system, not a template, composes the link (`RR-02`) ([ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) points 2 and 3):

```text
fn send_message(job)                                                          # one consumer effect per event (ALG-13)
  tx1:  ev = outbox_events row of job.source_event_id
        INSERT email_messages(status = 'queued', purpose_code, recipient_email, template_id,
              variables = {sealed: ev.payload.tokenCiphertext, …non-secret merge values})     # still ciphertext, class S, readable by WK-MAIL only
        UPDATE outbox_events SET payload = payload - 'tokenCiphertext' WHERE id = ev.id       # same transaction as the effect; trigger-limited (TBL-032)
        if the address is suppressed: status = 'suppressed', variables = NULL, terminal_at = now(), purge_after = … ; commit ; stop     # REQ-071
  outside any transaction:                                                    # AD-15, SA-11
        token = unseal(kp.token-seal, variables.sealed, ad = tenant ‖ event_id ‖ purpose)      # in memory only; never logged, never written back
        body  = render(template, merge_values)                                # the template receives no token and no link
        link  = system_link(tenant.primary_verified_domain, purpose, token)   # composed by the system as a fixed block (TBL-075)
        assert every URL host in body and link is a verified domain of the tenant             # render check; a failure ends the message as 'failed', nothing is sent
        provider.send(message_id as the provider idempotency token)
  tx2:  INSERT email_delivery_attempts ; UPDATE email_messages SET status = 'sent', sent_at = now(), terminal_at = now(),
              variables = NULL, purge_after = terminal_at + RC-10 period
        # a permanent failure, a refused render, a dead-lettered job: status = 'failed', terminal_at = now(), variables = NULL, purge_after = …   # RR-07
```

A suppressed address is recorded `suppressed` and not sent. A permanent failure or complaint (callback, [ALG-20](#alg-20-provider-callback-intake)) writes a suppression entry (`REQ-071`). Every terminal status gives the row `terminal_at` and a purge time, so `failed` and `suppressed` rows purge like `sent` ones (`RR-07`).

**Invariants.** `ALG-18.I1` At most one confirmation message per recipient address per 15 minutes across all tenants. `ALG-18.I2` A suppressed address receives no mail. `ALG-18.I3` A confirm or unsubscribe token is single-use for confirm and idempotent for unsubscribe, and compares in constant time. `ALG-18.I4` No raw token is stored or logged. `ALG-18.I5` The only personal datum in the global table is a keyed hash that expires with its window (`PPRQ-07`, `PPRQ-08`). `ALG-18.I6` A template never receives a token or a security link, and every URL host of a security message is a verified domain of the tenant. `ALG-18.I7` `email_messages.variables` is `NULL` at every terminal status.

**Failure modes.** `ALG-18.F1` Counter state unavailable: `EC-S` fails closed and no allowance exists for this route (`ALG-02`). `ALG-18.F2` Guard table unavailable: `UNAVAILABLE`, no send. `ALG-18.F3` Provider outage: jobs retry with backoff; the subscription stays `pending` and expires at `confirmation_expires_at` (`RC-07`).

**Events.** Outbox: `newsletter.confirmation.requested`, `newsletter.subscriber.confirmed`, `newsletter.subscriber.unsubscribed`. Audit: administrator changes (`subscriber.manage`), not anonymous subscribe.

**Traceability.** `REQ-019`, `REQ-028`, `REQ-065` to `REQ-071`; `THR-043`, `THR-044`; `PRQ-26`, `PRQ-27`; `PPRQ-06`, `PPRQ-07`, `PPRQ-08`; `OQ-04`; `THR-012`; `PRQ-10`; `TBL-032`, `TBL-046` to `TBL-049`, `TBL-069` to `TBL-071`; `RLP-P10`, `RLP-G09`; `AZV-30`, `AZV-48`, `AZV-49`, `AZV-52`.

**Verification.** `ALG-18.V1` Subscribe twice (existing and new address, two tenants within 15 minutes): one confirmation in total, identical responses (`REQ-065`, `RLP-T13`). `ALG-18.V2` Response bytes equal and latency distributions indistinguishable across the branches. `ALG-18.V3` A refused repeat leaves the earlier token valid (`REQ-067`). `ALG-18.V4` After unsubscribe commit, no message is handed to the provider (`REQ-069`). `ALG-18.V5` A pre-cutover legacy token confirms and unsubscribes within its validity, not after. `ALG-18.V6` `SELECT * FROM recipient_send_guard` returns zero rows without the lookup key (`AZV-30`). `ALG-18.V7` Subscribe from an origin not registered to the tenant is refused (`REQ-068`). `ALG-18.V8` A reset, an invitation and a newsletter message never hold a token in clear: the message row holds the sealed ciphertext until send, the outbox payload loses `tokenCiphertext` in the copying transaction, the column is `NULL` at `sent`, `failed` and `suppressed` and for a dead-lettered job, and no role but `WK-MAIL` can select it (`REQ-070`, `RR-01`, `AZV-48`, `AZV-52`). `ALG-18.V9` A template that names a foreign host or tries to carry a token is refused at render, a security link always carries the tenant's primary verified domain, and a principal with only `template.manage` cannot edit a security template (`REQ-070`, `RR-02`, `AZV-49`). `ALG-18.V10` A message that ends `failed` or `suppressed` gets `terminal_at` and a purge time, and its address is purged with the sent ones (`REQ-041`, `RR-07`).

### ALG-19 Custom domain registration and verification

**Trigger.** `domain.register`, `domain.deactivate`, verification and re-verification jobs. **Capabilities.** `CAP-09`.

```text
fn register_domain(tx, actor, raw_host)                                   # domain.register ^P, step-up; idempotency-required
  host = normalise_host(raw_host) ; require not an IP literal, not a single label, not the platform's own apex, not on the reserved list
  challenge = base64url(csprng(16)) ; INSERT tenant_domains(hostname = host, status = 'pending') ; INSERT tenant_domain_details(domain_id, verification_method, verification_challenge = challenge)
  enqueue job domain.verify(domain_id) with run_at = now()
  audit domain.registered                                                  # neutral to the caller about other tenants' claims (X-18)

job domain.verify(domain_id)                                               # outside any transaction for the network step
  d = read (hostname, method, challenge) ; expires = created + PRM-19.challenge_ttl
  proof = match method
     dns_txt   : resolve TXT of "_awbms-challenge." + hostname via the SSRF-safe resolver
     http_file : GET https://hostname/.well-known/awbms-verification/<challenge>     # https only, port 443
  fetch rules (PRQ-23): resolve first, reject any address in loopback, private, link-local, metadata or multicast ranges, connect to the checked
        address (no second resolution), no redirect, timeout 5 s, body <= 1 KiB, certificate validated
  if proof matches: tx: UPDATE tenant_domains SET status = 'verified', verified_at = now() WHERE id = $d AND status = 'pending'        # unique verified hostname is the backstop
                       UPDATE tenant_domain_details SET last_checked_at = now() ; audit domain.verified ; outbox tenant.domain.verified
     else if now < expires: retry with backoff (PRM-10) ; else status = 'failed' ; audit domain.failed
```

- **Uniqueness.** `[R]` A hostname is unique **among verified domains**, not among all registrations: with the ERD's `UNIQUE (hostname)` across every status, one tenant could register a hostname it does not control and block the rightful owner (`THR-023`). The first tenant to **prove control** wins; pending claims expire after `PRM-19.challenge_ttl`. This needs a partial unique index (`X-18`).
- **Re-verification** (`PRQ-15`). A job `domain.reverify` runs every `PRM-19.interval` per verified domain with the retry budget of `PRM-19` (3 attempts at 1 h and 6 h backoff). **Exhaustion** of the retries deactivates the domain (`status = 'deactivated'`) and writes audit `domain.deactivated` and the outbox event `tenant.domain.deactivated` (a `proposed` name, [section 4.7](#47-event-catalogue), `F8-12`); a success resets the chain. The failure count lives in the job's attempts, so no new column is needed (`[A]`, in place of a counter in `TBL-075`).
- **Effect of deactivation.** The host stops resolving after at most `PRM-17` (`ALG-03`); an outbox event drives the edge cache purge job (`PRQ-02`, `PRM-16`).
- **Domain used in links.** A reset or invitation link is built from the tenant's **primary verified** domain, never the request `Host` (`PRQ-10`); a tenant with no verified domain cannot send such links `[A]`.

**Invariants.** `ALG-19.I1` A domain resolves a tenant only when `verified`. `ALG-19.I2` At most one tenant holds a given hostname as `verified`. `ALG-19.I3` No outbound fetch targets a private, loopback, link-local or metadata address, and none follows a redirect (`PRQ-23`). `ALG-19.I4` No network call runs inside a transaction.

**Failure modes.** `ALG-19.F1` DNS or HTTP error: counts as a failed attempt, never as proof. `ALG-19.F2` Two tenants prove the same host in the same instant: the unique index lets one win, the other becomes `failed` with a coded reason.

**Traceability.** `REQ-045`, `REQ-046`; `THR-022`, `THR-023`, `THR-040`; `PRQ-02`, `PRQ-10`, `PRQ-15`, `PRQ-23`; `TBL-051`, `TBL-075`; `RC-27`.

**Verification.** `ALG-19.V1` `news.acme.example` stays inactive until proof; an unverified domain resolves to no tenant (`REQ-046`). `ALG-19.V2` Pointing the host at `127.0.0.1`, `169.254.169.254` or a name that rebinds between checks is refused. `ALG-19.V3` Two tenants register one host; only the one that proves control becomes `verified`. `ALG-19.V4` With the proof removed, three retries exhaust and the domain deactivates; the lookup returns nothing within `PRM-17`.

### ALG-20 Provider callback intake

**Trigger.** An e-mail provider callback (delivery, bounce, complaint). **Capabilities.** `CAP-08`. Class `EC-W`.

**This is the proposed answer to `F-13`** (the tenant of a provider callback; [section 6](#6-answers-to-f-13-f-14-and-f-16)).

**Callback address.** `[R]` A **per-tenant callback path segment** `cbseg = tenant_locator "." kid "." mac`, with `mac = MAC(kp.callback-mac[kid], "cb1|" ‖ provider ‖ "|" ‖ tenant_uuid)` truncated to 128 bits. The operator configures that URL for the tenant in the provider console. The segment is **stateless**: it needs no table and no database read before the tenant is known, so the allow-list of global tables does not grow and no third pre-tenant read exists.

```text
fn handle_callback(provider, cbseg, headers, raw_body) -> OK | NOT_FOUND_NEUTRAL | UNAVAILABLE
  body_limit PRM-25 ; read raw bytes (the signature is over the raw bytes, never the parsed JSON)
  (locator, kid, mac) = parse(cbseg) ; if not ct_eq(mac, MAC(kp.callback-mac[kid], …)) -> NOT_FOUND_NEUTRAL        # same body as an unknown route; stateless, no counter is charged (RR-05)
  tenant = locator
  admission EC-W: tenant (the verified locator) ; closed when counters fail (default)                            # charged after the MAC, so junk cannot spend the budget of genuine bounces
  tx = begin_tenant_tx(tenant, Anonymous, deadline)                                                    # actor A: a signature the application verified
  require tenant.status in (active, offboarding)                                                       # a suspended tenant ignores callbacks, neutrally
  verify provider signature over raw_body with the tenant's provider credential (key service) ; require |now - ts| <= PRM-25.skew      # PRQ-25
        # a verification failure -> NOT_FOUND_NEUTRAL, metric, no row
  ev = parse(raw_body)                                                                                 # only after the signature verified
  INSERT INTO email_provider_events(provider, provider_event_id, kind, message_id = lookup(provider_message_id), received_at)
         ON CONFLICT (tenant_id, provider, provider_event_id) DO NOTHING RETURNING 1                    # each callback processed once
  if inserted: outbox email.provider-event.received {event row id}                                      # the suppression effect runs in a job
  tx.commit() ; return OK                                                                              # also OK for a duplicate
```

- **Admission order (`RR-05`).** `[R]` The path MAC is stateless and cheap, so it runs before any counter is charged. A request with a bad MAC charges no PostgreSQL bucket and answers the neutral `NOT_FOUND`; the budget is then charged to the **verified tenant locator**, not to a global or source bucket, so unauthenticated junk cannot spend the webhook budget of genuine bounces and complaints and delay suppression. `[A]` The pre-MAC path is bounded by the body limit `PRM-25`, the deadline and the edge; a per-source in-process limit that touches no counter store may be added without changing this order.
- **Message match.** `message_id` is looked up **within the tenant** by `provider_message_id`; a callback whose message belongs to another tenant matches nothing and has no effect (`THR-042`). Where a provider echoes custom metadata, the tenant id in that metadata is a **cross-check** against the path segment, not a second source `[A]` (`AS-07`).
- **Effect.** The consumer job turns a `bounce` (permanent) or `complaint` into an `email_suppressions` entry by `kp.address-hash` and cancels queued messages to that address (`REQ-071`, `PPRQ-07`).
- **Retry semantics.** A provider normally retries on a non-2xx response. Failing closed on counter loss therefore delays callbacks rather than losing them `[A]`; the class override for a given provider is a contract decision.
- **Rotation.** `kid` selects the MAC key; rotation adds a key, accepts both for an overlap and removes the old key; the per-tenant URL changes by the operator in the provider console.
- **Why a path segment and not a header or a lookup.** The tenant must be known before the signature can be checked with the tenant's credential, and before any fenced table can be read. A header could be set by anyone and a global table lookup would be a new cross-tenant read; the MAC makes the claim **unforgeable without a key**, and the signature then proves the sender.

**Invariants.** `ALG-20.I1` No row is written for a callback whose path MAC or provider signature failed. `ALG-20.I2` A tenant is bound only by a valid MAC. `ALG-20.I3` A callback identifier is processed once per tenant and provider. `ALG-20.I4` No parsing of the body precedes signature verification. `ALG-20.I5` A callback never reads or writes another tenant's rows.

**Failure modes.** `ALG-20.F1` Key service unavailable: `UNAVAILABLE`, no row. `ALG-20.F2` Replayed old callback: refused by the timestamp window, or a no-op by the unique key.

**Traceability.** `REQ-070`, `REQ-071`; `THR-042`; `PRQ-25`; `PPRQ-07`; `TBL-047` to `TBL-050`, `TBL-049`; `F-13`; `AS-07`.

**Verification.** `ALG-20.V1` Forged signature, stale timestamp, tampered path MAC and unknown provider each produce the same neutral response and no row (`THR-042`). `ALG-20.V2` A valid callback twice yields one `TBL-050` row. `ALG-20.V3` A valid callback for tenant A's path carrying tenant B's message id has no effect. `ALG-20.V4` The allow-list check (`CK-03`) finds no new global table. `ALG-20.V5` A flood of callbacks with a tampered path MAC moves no PostgreSQL counter and a genuine callback of the same tenant is still processed (`REQ-071`, `RR-05`).

### ALG-21 Tenant status change and offboarding export

**Trigger.** Operator commands `OA-01` to `OA-04`. **Capabilities.** `CAP-01`, `CAP-07`.

**Status machine `[D]` values, `[R]` transitions.** `tenants.status` in (`provisioning`, `active`, `suspended`, `offboarding`, `deleted`):

```text
(none) --OA-01--> provisioning --OA-01 completion--> active <--OA-02 / OA-03--> suspended
                                                       |                          |
                                                       +--------OA-04-------------+--> offboarding --purge due and no hold--> deleted
```

Every transition is one operator transaction ([ALG-11](#alg-11-operator-access-grants-and-import-grants)): update `tenants`, insert `tenant_status_transitions` (`reason_code`, `correlation_id`), insert `revocation_ledger` for a suspension, audit, outbox `tenant.status.changed`. A transition not in the diagram is refused. Reactivation from `offboarding` is **not** supported in v1 `[O]`.

**Provisioning** (`REQ-003`): transaction 1 inserts the tenant `provisioning` with the enabled module set, the six role templates, settings, email templates, `media_tenant_state`, `seo_settings`, `search_settings`, `site_profiles`, the initial administrator in `invited` status and its invitation (sealed token, `ALG-05`); a duplicate `tenant_key` fails the whole transaction (no partial tenant). Transaction 2, by the same grant, verifies the seed (counts equal the descriptor) and sets `active`. A tenant left in `provisioning` is invisible to the application (`FS`) and is completed or removed by an operator. The target is five minutes (`MET-31`).

**Suspension and reactivation** (`REQ-004`): the database policy `FS` and the per-request status read deny every principal and credential at the next statement. Sessions are not revoked by suspension, so reactivation restores the data and every session that was not otherwise revoked (`REQ-004` scenario). An outbox event drives the edge cache purge (`PRQ-02`). Anonymous callers resolve the tenant and receive the same neutral denial as for an unverified host ([ALG-03](#alg-03-tenant-resolution-from-host-and-origin), `F2`).

**Offboarding and the export reader (answer to `F-16`).** `[R]` There is **no new reader role**. The reader of an offboarding tenant is the **worker** under the tenant fence: the `FS` policy exempts the worker by design (matrix §4, `L1`), `awbms_app` stays denied, and the operator never reads tenant data for an export (`PPRQ-16`).

```text
OA-04 (high-impact, second person): tx: status = offboarding, offboarding_started_at = now(), purge_after = now() + export_window + deletion_period [O: values from counsel, PPRQ-17]
                                     transition row ; audit ; outbox tenant.offboarding.started ; enqueue job tenant.export (runs_when offboarding)
job tenant.export (WK-RET with the export grants of the registry, tenant-bound):
   for each table of the registry with export_behaviour != none: stream rows (declared categories only; credentials never) into an archive per table
   encrypt the archive, store it under the tenant's object prefix, record a manifest with counts and a checksum (counts and checksums only in the audit)
   send the tenant's active administrators a link to the archive (WK-MAIL, sealed): a pre-signed object-store URL valid for PRM-26 ; reminder at 50 % and 90 % of the export window
a lost link is answered by re-running the export job under the same grant (`X-19`); the operator never reads content
at purge_after: WK-RET purges every table of the tenant under DUE and HOLD (ALG-15) ; rows under hold stay ; the tenant row becomes 'deleted' when none remain
```

**Delivery of the export link (`F8-13`).** `[R]` The link is a **pre-signed object-store URL** that the worker issues for the encrypted archive. There is no AWBMS route for it: `awbms_app` is denied for an `offboarding` tenant (`ALG-21.I2`), and the step 8 contract defines no download operation, so the object store, not AWBMS, serves the download. The URL is a bearer capability: it is never logged, appears in no audit row or outbox payload except as sealed ciphertext ([ALG-05](#alg-05-atomic-audit-and-outbox-write)), and a lost link gets a new URL by re-running the job. A pre-signed URL carries an expiry but no download counter. `[D]` [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) point 6 fixes the rule: the archive is deleted after its first successful retrieval and in any case at most 7 days after it was created (`PRM-26`, class `RC-30`, ERD §3.7 item 6, `RR-06`). The object store applies a 7-day expiry rule to the export prefix and realises the first-retrieval deletion (a one-time retrieval policy or a removal by the worker); the retention run lists the prefix, deletes any archive older than 7 days and records counts only. `[A]` Whether the object store can delete on first retrieval is still `SO-14`; without it the 7-day expiry is the bound.

**Invariants.** `ALG-21.I1` Only transitions of the diagram occur, each with exactly one ledger row. `ALG-21.I2` A suspended or offboarding tenant is denied to `awbms_app` at the next statement. `ALG-21.I3` An export contains only the tenant's declared categories and no credential. `ALG-21.I4` The operator reads no tenant content for an export.

**Failure modes.** `ALG-21.F1` Export job fails: retried (`ALG-14`); an alert fires before the export window ends. `ALG-21.F2` Held rows at purge time: kept, `rows_held` recorded.

**Traceability.** `REQ-003`, `REQ-004`, `REQ-041`; `THR-063`; `PRQ-21`; `PPRQ-16`, `PPRQ-17`; `TBL-001`, `TBL-003`, `TBL-045`; `OA-01` to `OA-04`; `F-16`; `AZV-06`; `MET-31`.

**Verification.** `ALG-21.V1` Three active sessions and one credential of `acme`: all four denied within 60 s of suspension, and after reactivation the same data is readable and previously revoked sessions stay revoked (`REQ-004`, `AZV-06`). `ALG-21.V2` A duplicate tenant key leaves no partial tenant (`REQ-003`). `ALG-21.V3` During `offboarding`, `awbms_app` is denied and the export job reads. `ALG-21.V4` The export of tenant A contains no row of tenant B and no `S` column. `ALG-21.V5` An offboarding archive is deleted after its first successful retrieval and at 7 days at the latest, and the retention run records counts only (`REQ-041`, `RR-06`).

### ALG-22 AWCMS data import discipline

**Trigger.** A migration wave (`REQ-078`, `REQ-084`; [Blueprint §9](../architecture/AWBMS-MASTER-BLUEPRINT.md#9-migration-strategy--od-01-decision)). **Capabilities.** all migrated capabilities.

**This is the proposed answer to `F-14`** (the database role that imports AWCMS data; [section 6](#6-answers-to-f-13-f-14-and-f-16)).

**Role `[R]`.** A sixth database role, `awbms_importer` (`NOLOGIN` group, `NOINHERIT`, the same catalogue flags as `awbms_app`: no superuser, no `BYPASSRLS`, no ownership, no DDL). One **individual login per wave** is a member of it. Its privileges:

- `INSERT` on the target tables, column-listed, including the `S` columns of credential tables (migrated password hashes with `hash_origin = 'awcms-migrated'`, token hashes with their legacy `hash_format`, MFA seeds **already re-encrypted** by the migration tool, `REQ-084`); **no `SELECT` of any `S` column; no `UPDATE`; no `DELETE`; no `TRUNCATE`**.
- It is under the tenant fence `F` (one tenant per transaction, `app.current_actor_kind = 'importer'`) and under a grant test like the operator: every `INSERT` policy requires an active, approved grant of class `OA-09` = `tenant_admin:tenant-data.import` (platform-scope, **high-impact**, second-person approval) for that login and tenant, and that the capability's `runtime_ownership.owner` is **not** `awbms` (AWBMS cannot import into a capability it already owns, `REQ-079`).

```text
fn import_batch(login, tenant, table, batch)                                  # one transaction per batch, one tenant per transaction
  BEGIN ; set app.current_tenant_id = tenant ; set app.current_actor_kind = 'importer'
  INSERT INTO audit_events(actor_kind = 'importer', actor_ref = grant.operator_ref, operation = 'migration.import.batch', detail = {table, run_id, count, checksum})      # FIRST, counts only (RR-22)
  INSERT INTO <table>(…) VALUES … ON CONFLICT (tenant_id, id) DO NOTHING                  # ids are derived deterministically (below); a re-run inserts nothing twice
  COMMIT                                                                                  # no outbox row, no job: an import emits no domain event and sends no mail
fn id_for(legacy_table, legacy_id) = uuid_from(HMAC(wave_key, legacy_table ‖ legacy_id))  # the map is recomputable only while wave_key exists; the key is destroyed after the wave (PPRQ-13)
```

- **Insert only.** A legacy row that changes after its first import is a **reconciliation difference to be explained**, not silently overwritten. A delta strategy that needs `UPDATE` is a wave-plan decision `[O]` and would need a grant decision of its own.
- **Reconciliation** (`REQ-078`): per table and tenant, counts, checksums over declared columns and domain invariants (every referenced parent exists in the tenant, no cross-tenant reference); the report holds counts and checksums only (`PPRQ-13`).
- **No carried sessions.** Legacy sessions are not imported (`REQ-011`); legacy machine credentials get `expires_at` = the per-wave sunset (`REQ-013`).
- **Rollback** is the rehearsed recovery point of the wave (`REQ-081`, `VG-12`), not a `DELETE` by the importer.
- **Where it runs.** Production-like data and secrets handled by the migration tool are under production controls and destroyed after reconciliation (`THR-058`, `OQ-03`, `PPRQ-12`, `PPRQ-13`). Rehearsals import into a rehearsal database, not into production.

**Invariants.** `ALG-22.I1` The importer can insert only inside an active approved grant for that login and tenant. `ALG-22.I2` It cannot read, update or delete any row, and cannot read a secret column. `ALG-22.I3` It cannot write into a capability that AWBMS owns. `ALG-22.I4` A batch is audited with counts only and is idempotent.

**Failure modes.** `ALG-22.F1` Grant expires mid-wave: the next statement fails and the batch rolls back; resume after a new grant. `ALG-22.F2` Cross-tenant reference in source data: the composite foreign key refuses it and the batch is reported, not patched.

**Traceability.** `REQ-011`, `REQ-013`, `REQ-078`, `REQ-079`, `REQ-081`, `REQ-084`; `THR-058`, `THR-059`, `THR-062`; `PRQ-21`, `PRQ-33`; `PPRQ-12`, `PPRQ-13`; `OQ-03`; `OD-01`; `F-14`.

**Verification.** `ALG-22.V1` With no grant, every `INSERT` is refused; with a grant for tenant A, an insert for tenant B is refused (`AZV-39`, `AZV-40` analogues). `ALG-22.V2` The same batch run twice inserts once. `ALG-22.V3` `SELECT password_hash` as the importer is refused on the column (`CK-06`, `CK-07`). `ALG-22.V4` After ownership moves to `awbms`, the importer is refused for that capability. `ALG-22.V5` The batch audit row carries `actor_kind = 'importer'` and the opaque `operator_ref` of the grant, never the operator kind (`REQ-078`, `RR-22`, `AZV-53`).

## 6. Answers to F-13, F-14 and F-16

[ADR-0015](../adr/0015-step-6-authorization-decisions.md) left these three points of the [step 5 draft §10.6](../data/AWBMS-ERD-DATA-DICTIONARY.md#106-questions-carried-to-step-7-and-deferred-corrections) to this step. Each answer below is a **proposal** `[R]`. The owner decides in group C of [section 9](#9-open-items-and-owner-decisions); the algorithms of section 5 are written as if the recommendation is accepted.

| Point | Question | Proposed answer | Where specified | What it changes elsewhere if accepted |
|---|---|---|---|---|
| `F-13` | Which tenant does an unauthenticated provider callback (`TBL-050`) belong to, given that no tenant context exists yet? | A **stateless per-tenant callback path segment** `locator . kid . mac`; the application verifies the MAC (key purpose `kp.callback-mac`), then opens the tenant-bound transaction, **then** verifies the provider signature and timestamp, then inserts once. No table, no new pre-tenant read, no global table | [ALG-20](#alg-20-provider-callback-intake) | Matrix §8.5 can state that the callback is **not** a cross-tenant read; the `TBL-050` insert policy (`A`: signature verified by the application) stays; the contract gains the callback path shape (step 8); the operator configures one URL per tenant in the provider console `[A]` |
| `F-14` | Which database role imports AWCMS data (`REQ-078`)? | A dedicated **`awbms_importer`** group role, one individual login per wave, `INSERT`-only and column-listed, under the tenant fence and a grant test of a new high-impact platform-scope class `OA-09` (`tenant_admin:tenant-data.import`), refused for any capability AWBMS already owns | [ALG-22](#alg-22-awcms-data-import-discipline), [ALG-11](#alg-11-operator-access-grants-and-import-grants) | A sixth runtime role (ADR-0014 added the fifth), a new actor kind `importer` for `app.current_actor_kind`, one permission key, one row in the operator-class table, `CK-01` and `CK-06` extended (`X-21`) |
| `F-16` | Who reads an offboarding tenant's data for the `PPRQ-17` export, when `awbms_app` is denied by `FS`? | The **worker** (`WK-RET`, export grants of the registry), tenant-bound, exempt from `FS` by design; the tenant's administrators receive a single-use link; no operator read, no change to `FS` | [ALG-21](#alg-21-tenant-status-change-and-offboarding-export), [ALG-14](#alg-14-job-execution-lease-and-queue-ownership) | An `export` workload with explicit read grants on the registry's exportable columns (never an `S` column); an `OA-04` transaction that enqueues the export job (`X-19`); a job attribute `runs_when` |

Other §10.6 items taken at this step:

- **Item 5** (a subject hold that is not expanded does not block a delete): answered by the layered guard of [ALG-15](#alg-15-retention-purge-and-legal-hold); group D of section 9 lets the owner choose a different trade-off.
- **Item 8** (at most one platform tenant): the row is seeded by a migration and a partial unique index is the backstop ([ALG-11](#alg-11-operator-access-grants-and-import-grants)).
- Items 4, 6 and 7 are not step 7 questions (`F-12` is conditional on a write-capable consumer; the retention of `TBL-076` rows is for the owner and counsel; the spike fixture cast is a fixture revision).

## 7. Traceability

The per-algorithm lines **Traceability** in section 5 are the source. The two tables below are derived from them. `[F]` Every identifier listed was checked mechanically against its source document at `main` `9aa97c8` (a row exists in the source); a requirement that appears in no algorithm is listed as not covered.

### 7.1 Algorithm coverage of requirements

| REQ | Algorithms | REQ | Algorithms |
|---|---|---|---|
| `REQ-001` | `ALG-01` | `REQ-044` | `ALG-15`, `ALG-16`, `ALG-17` |
| `REQ-003` | `ALG-11`, `ALG-21`, `ALG-22` | `REQ-045` | `ALG-01`, `ALG-03`, `ALG-19` |
| `REQ-004` | `ALG-07`, `ALG-11`, `ALG-21` | `REQ-046` | `ALG-03`, `ALG-19` |
| `REQ-005` | `ALG-06`, `ALG-07`, `ALG-08` | `REQ-049` | `ALG-01` |
| `REQ-006` | `ALG-07` | `REQ-052` to `REQ-064` | no algorithm of this step beyond the common path (`ALG-01`, `ALG-02`, `ALG-04`); the content, search, SEO and analytics use cases are step 8 contract material |
| `REQ-007` | `ALG-07` | `REQ-062`, `REQ-064` | `ALG-02` |
| `REQ-008` | `ALG-04`, `ALG-06`, `ALG-07` | `REQ-063` | `ALG-02` |
| `REQ-009` | `ALG-02`, `ALG-06` | `REQ-065` | `ALG-02`, `ALG-18` |
| `REQ-010` | `ALG-06` | `REQ-066` to `REQ-071` | `ALG-18`, `ALG-20` (`REQ-070`, `REQ-071`) |
| `REQ-011` | `ALG-06`, `ALG-22` | `REQ-075` | `ALG-16` |
| `REQ-012` | `ALG-09`, `ALG-12`, `ALG-08` | `REQ-076` | `ALG-01`, `ALG-05` |
| `REQ-013` | `ALG-09`, `ALG-22` | `REQ-078` | `ALG-22` |
| `REQ-014` | `ALG-01`, `ALG-08`, `ALG-09` | `REQ-079` | `ALG-11`, `ALG-14`, `ALG-22` |
| `REQ-016` | `ALG-01`, `ALG-04` | `REQ-081` | `ALG-22` |
| `REQ-017` | `ALG-04`, `ALG-10` | `REQ-082` | `ALG-11`, `ALG-14` |
| `REQ-018` | `ALG-09`, `ALG-10` | `REQ-083` | `ALG-11` |
| `REQ-019` | `ALG-04`, `ALG-18` | `REQ-084` | `ALG-22` |
| `REQ-020` | `ALG-01`, `ALG-05` | `REQ-085` | `ALG-17` |
| `REQ-021` | `ALG-05` | `REQ-029` | `ALG-01` |
| `REQ-022` | `ALG-01`, `ALG-04`, `ALG-05` | `REQ-030` | `ALG-01`, `ALG-03`, `ALG-04`, `ALG-07` |
| `REQ-025` | `ALG-04` | `REQ-033`, `REQ-034` | `ALG-05`, `ALG-13` |
| `REQ-027` | `ALG-01`, `ALG-05` | `REQ-035`, `REQ-036` | `ALG-13`, `ALG-14` |
| `REQ-028` | `ALG-01`, `ALG-02`, `ALG-18` | `REQ-037` | `ALG-01`, `ALG-14` |
| `REQ-038`, `REQ-039` | `ALG-12` | `REQ-040` to `REQ-043` | `ALG-15`, `ALG-17` (`REQ-043`), `ALG-21` (`REQ-041`) |

Not covered by a dedicated algorithm: `REQ-002`, `REQ-015`, `REQ-023` (a storage separation, `TBL-029` against `TBL-030`, honoured in `ALG-04` and `ALG-05`), `REQ-024`, `REQ-026`, `REQ-031`, `REQ-032`, `REQ-047` to `REQ-051`, `REQ-072` to `REQ-074`, `REQ-077`, `REQ-080`. They are properties of the contract, the build or operations, not of a domain algorithm.

### 7.2 Algorithm to threat, privacy requirement and table

| ALG | Threats | PRQ / PPRQ | Tables |
|---|---|---|---|
| `ALG-01` | `THR-001`, `THR-003`, `THR-004`, `THR-005`, `THR-021`, `THR-022`, `THR-028`, `THR-035` | `PRQ-01`, `PRQ-03`, `PRQ-04`, `PRQ-05`, `PRQ-12` | `TBL-029`, `TBL-032`, `TBL-038` |
| `ALG-02` | `THR-005`, `THR-007`, `THR-008`, `THR-009`, `THR-010`, `THR-027`, `THR-044`, `THR-046` | `PRQ-03`, `PRQ-06`, `PRQ-07`, `PRQ-18`, `PRQ-26` to `PRQ-28`; `PPRQ-08` | none in the ERD (`X-02`) |
| `ALG-03` | `THR-022`, `THR-023` | `PRQ-01`, `PRQ-05`, `PRQ-15` | `TBL-051`, `TBL-075` |
| `ALG-04` | `THR-024`, `THR-028` to `THR-030` | `PRQ-19` | `TBL-018` to `TBL-025`, `TBL-027`, `TBL-029`, `TBL-030` |
| `ALG-05` | `THR-033` to `THR-036`, `THR-039` | `PRQ-22`; `PPRQ-11`, `PPRQ-21` | `TBL-029`, `TBL-032` |
| `ALG-06` | `THR-007`, `THR-008`, `THR-011` to `THR-014` | `PRQ-06`, `PRQ-08` to `PRQ-12` | `TBL-004` to `TBL-011`, `TBL-014`, `TBL-015` |
| `ALG-07` | `THR-011`, `THR-030` | `PRQ-09`, `PRQ-35` | `TBL-004`, `TBL-007`, `TBL-008`, `TBL-010`, `TBL-011`, `TBL-012`, `TBL-045` |
| `ALG-08` | `THR-003`, `THR-011`, `THR-017` | `PRQ-03`, `PRQ-09` | `TBL-011`, `TBL-012` (the issuing column, v0.5.0) |
| `ALG-09` | `THR-015` to `THR-018` | `PRQ-13`, `PRQ-19`, `PRQ-35` | `TBL-012`, `TBL-013`, `TBL-045` |
| `ALG-10` | `THR-029` | `PRQ-19` | `TBL-018` to `TBL-022`, `TBL-025` |
| `ALG-11` | `THR-034`, `THR-061`, `THR-063` | `PRQ-17`, `PRQ-21`; `PPRQ-16`, `PPRQ-17` | `TBL-001`, `TBL-003`, `TBL-037`, `TBL-076` |
| `ALG-12` | `THR-037`, `THR-038` | none | `TBL-038` |
| `ALG-13` | `THR-025`, `THR-026`, `THR-038`, `THR-039` | `PRQ-16` to `PRQ-18` | `TBL-032` to `TBL-035` |
| `ALG-14` | `THR-026`, `THR-038`, `THR-039`, `THR-061` | `PRQ-17`, `PRQ-18` | `TBL-035` to `TBL-037` |
| `ALG-15` | `THR-025`, `THR-048`, `THR-057` | `PRQ-16`, `PRQ-35`; `PPRQ-02`, `PPRQ-07`, `PPRQ-17` | `TBL-039` to `TBL-045` |
| `ALG-16` | `THR-057` | `PRQ-34`, `PRQ-35`; `PPRQ-02` | `TBL-044`, `TBL-045` |
| `ALG-17` | `THR-048` | `PRQ-29`; `PPRQ-03`, `PPRQ-04`, `PPRQ-05`, `PPRQ-11` | `TBL-041` to `TBL-044`, `TBL-078` |
| `ALG-18` | `THR-012`, `THR-043`, `THR-044` | `PRQ-10`, `PRQ-26`, `PRQ-27`; `PPRQ-06`, `PPRQ-07`, `PPRQ-08` | `TBL-032`, `TBL-046` to `TBL-049`, `TBL-069` to `TBL-071` |
| `ALG-19` | `THR-022`, `THR-023`, `THR-040` | `PRQ-02`, `PRQ-10`, `PRQ-15`, `PRQ-23` | `TBL-051`, `TBL-075` |
| `ALG-20` | `THR-042` | `PRQ-25`; `PPRQ-07` | `TBL-047` to `TBL-050` |
| `ALG-21` | `THR-063` | `PRQ-21`; `PPRQ-16`, `PPRQ-17` | `TBL-001`, `TBL-003`, `TBL-045` |
| `ALG-22` | `THR-058`, `THR-059`, `THR-062` | `PRQ-21`, `PRQ-33`; `PPRQ-12`, `PPRQ-13` | target tables per wave |

## 8. Assumptions

Assumptions of this document, labelled `SA-nn` so that they are not confused with the `AS-` register of the architecture validation. None is promoted to a register row by this document.

| ID | Assumption | Relied on by | If false | Validation |
|---|---|---|---|---|
| `SA-01` | `INSERT … ON CONFLICT DO UPDATE … WHERE` returns no row when the `WHERE` is false and serialises concurrent increments on the row lock | `ALG-02` | The atomic charge needs another construct (advisory lock or `SELECT FOR UPDATE`) | `ALG-02.V2`, `VG-09` |
| `SA-02` | A second `INSERT … ON CONFLICT DO NOTHING` on a unique entry still uncommitted by another transaction waits for that transaction to end | `ALG-12` | The key claim needs an advisory lock keyed by the key hash | `ALG-12.V2`, `VG-11` |
| `SA-03` | `FOR UPDATE SKIP LOCKED` lets concurrent claimers take disjoint rows | `ALG-13`, `ALG-14` | Another claim construct | `ALG-14.V1`, `VG-11` |
| `SA-04` | `session_user` is not changed by `SET ROLE` and an unprivileged login cannot change it | `ALG-11` | The operator identity needs another carrier | `AZV-40` |
| `SA-05` | `pg_advisory_xact_lock` on a 64-bit digest of the address hash serialises one address across tenants and its collisions only cause extra waiting | `ALG-18` | A different serialisation of the guard | `ALG-18.V1` |
| `SA-06` | Unlogged tables for `rate_counters` are acceptable: counters are lost on a crash, and short windows make that bounded | `ALG-02` | Logged table, with its write cost, or a different store | `VG-09` |
| `SA-07` | The edge forwards the client address in a header at a configured hop, and the hop count can be verified at start-up | `ALG-01`, `ALG-02`, `ALG-09` | `src` buckets key on the edge's own address and every user shares one | `PRQ-03`, startup check |
| `SA-08` | A browser `Origin` of a production tenant site is `https://` plus a verified hostname on port 443 (ERD §9) | `ALG-03` | Origin matching needs a scheme and port column | step 8 consumer inventory |
| `SA-09` | One database `now()` per statement is monotonic enough for lease and window decisions across replicas | `ALG-02`, `ALG-14` | Clock discipline becomes an operational requirement | `VG-09` |
| `SA-10` | The request path may use two short transactions (identify, then execute) without breaching the write target `REQ-073` | `ALG-01` | Fold identify into the business transaction and charge post-authentication buckets after commit | `VG-09` |
| `SA-11` | A key service operation (seal, unseal, MAC, decrypt) is available in-process or by a short call, and never inside a database transaction | `ALG-05`, `ALG-06`, `ALG-20` | The sealed-token pattern needs a local data key | `PRQ-33` design |
| `SA-12` | The consuming screens can honour the obligations of `ALG-08` (ADR-0013 group B) | `ALG-08` | Slices that depend on it fail step 4 by rule D of ADR-0013 | `SC-4`, `SC-6` of `#101` |
| `SA-13` | The migration tool can re-encrypt MFA seeds under `kp.mfa-seed` before insert and holds the wave key only during the wave | `ALG-22` | The importer needs a decrypt path, which it must not have | `REQ-084` rehearsal |
| `SA-14` | An object store with a retention lock and separate credentials exists for the erasure ledger | `ALG-15`, `ALG-16` | The external copy of ADR-0014 group B has no carrier | `PRQ-34` |

## 9. Open items and owner decisions

Four groups, **all decided** (A, B, C-1 to C-3 and D by [ADR-0016](../adr/0016-step-7-algorithm-decisions.md); `SO-12` by [ADR-0017](../adr/0017-revisions-after-steps-5-to-7.md)); the options and criteria below are kept as written at v0.1.1 for the record (v0.3.0, `RR-12`). Each states the question, the options, the eleven criteria of [AGENTS.md rule 8](../../AGENTS.md) (strengths and weaknesses, security, performance, maintainability, scalability, accessibility, SEO impact, UI/UX, compatibility, operational complexity, long-term implications) and a recommendation `[R]`. **Nothing here is decided.** A reply in free text is a new instruction, not an approval.

### 9.1 Group A — How a browser session crosses between a consumer and AWBMS (`ALG-08`)

The question left open by [step 4 §8](../product/AWBMS-STEP-4-CONSUMER-INTERFACE-VALIDATION.md#8-not-determined-by-this-draft). It decides whether group B of [ADR-0013](../adr/0013-pd-03-v1-slices-are-contract-only.md) is workable without an AWBMS screen.

| Option | Description |
|---|---|
| **A1 (recommended)** | **Broker.** The consumer's server holds the AWBMS session token server-side; the browser holds only the consumer's own cookie. A CIDR-bound broker credential of a new class `MC-B` lets the broker assert the end user's address |
| A2 | **Direct cookie.** AWBMS sets a `HttpOnly` session cookie on its API hostname; credentialed cross-origin calls from verified tenant origins; a cross-site request proof in AWBMS |
| A3 | **Legacy-style handoff code.** AWBMS issues a one-time code by browser redirect which the consumer server exchanges for a session; needs a redirect endpoint and the tables `session_handoff_codes` and `bff_clients` |

| Criterion | A1 | A2 | A3 |
|---|---|---|---|
| Pros and cons | No AWBMS cookie surface; relies on the consumer's server; needs a new credential class | No broker; needs a same-site topology and a CSRF design in AWBMS | Parity with the legacy flow `[C]`; two new tables and a redirect endpoint |
| Security | Token never reaches page script; address trust only from `MC-B` in its CIDR; consumer must keep its cookie safe (`PRQ-09` intent moves to the consumer) | AWBMS carries the full browser-session threat surface (`THR-011`); third-party cookie rules unknown `[A]` | Redirect and code-exchange surface (open redirect, code interception) |
| Performance | One extra hop already present in the consumer | Direct | Extra round trip per sign-in |
| Maintainability | One credential class and one rule | Cookie, CORS and CSRF code in AWBMS | Two tables, a code lifecycle, a redirect allow-list |
| Scalability | Stateless at AWBMS apart from sessions | Same | Code table writes per sign-in |
| Accessibility | n/a (no AWBMS screen) | n/a | n/a |
| SEO impact | None | None | None |
| UI/UX | The consumer owns sign-in screens (ADR-0013 B) | Same, plus cross-site cookie breakage risk | Visible redirects |
| Compatibility | Needs the consumer maintainers to run a broker `[A]` | Needs a topology the owner has not confirmed | Closest to the legacy shape |
| Operational complexity | Broker credential issue and rotation per consumer | Cookie and CORS configuration per tenant | Redirect allow-list per tenant |
| Long-term | Keeps AWBMS headless (consistent with ADR-0013 and `PD-22`) | Pulls AWBMS toward owning a browser session | Carries a legacy mechanism the ERD deliberately did not model |

**Recommendation `[R]`: A1.** It keeps AWBMS headless, puts the browser session where the browser-facing code already is, and the only cost on AWBMS is one credential class. It needs a step 6 matrix addition (`X-08`, `X-22`).

### 9.2 Group B — Where abuse counters live and what `EC-A` does when they fail (`ALG-02`)

[ADR-0011](../adr/0011-rate-limit-failure-posture-per-endpoint-class.md) fixed the posture of four classes and left the storage open (`RLP-G04`); its revisit clause covers a class that fits none of the four, which `EC-A` (authenticated traffic) is.

| Option | Description |
|---|---|
| **B1 (recommended)** | PostgreSQL-authoritative counters (an unlogged global table `rate_counters`) for `EC-S`, `EC-W` and `EC-A` quotas; **in-process** token buckets for `EC-R` and `EC-T`; `EC-A` fails **open with a per-actor per-process limit** and a metric; the emergency allowance of `PRM-18` for sign-in and invitation accept only |
| B2 | PostgreSQL-authoritative counters for **every** class, including public read and telemetry; `EC-A` as in B1 |
| B3 | In-process counters only, valid with a single declared replica; start-up refuses a multi-replica declaration (`PRQ-07`); `EC-A` as in B1 |

| Criterion | B1 | B2 | B3 |
|---|---|---|---|
| Pros and cons | One authoritative store for the classes that must be correct across replicas; cheap hot paths for public read | Uniform | Simplest |
| Security | Correct across replicas for sensitive classes (`PRQ-07`); public read bounded per process only | Strongest | Limits multiply by replica count unless one replica; resets on restart |
| Performance | One counter write per sensitive request; none on public read | 300 sustained to 900 burst writes per second at S2 on the anonymous path (PRD §8) `[A]` | None |
| Maintainability | Two mechanisms, one decision table | One mechanism | One mechanism |
| Scalability | Counter rows keyed by hash; purge by expiry | Hot rows on global keys | Per process |
| Accessibility | n/a | n/a | n/a |
| SEO impact | Public read stays available under counter failure (class posture) | Same | Same |
| UI/UX | Fewer false refusals on authenticated work (`EC-A` open) | Same | Same |
| Compatibility | Needs one new global table and an ADR amendment for `EC-A` (`X-02`) | Same | No table; conflicts with `PRQ-07` if more than one replica |
| Operational complexity | Counter purge and a pool for the limiter | Higher write load | Lowest, but a hard single-replica rule |
| Long-term | Leaves room for an accelerator behind the same port | Same | A later move to many replicas reopens the decision |

**Recommendation `[R]`: B1.** It is the research recommendation (§6.1, option A for the sensitive classes, option C only for a single declared replica) made concrete, and it measures cost only where correctness needs it (`VG-09`). Needs: the table, and an amendment of ADR-0011 for `EC-A`.

### 9.3 Group C — The three pre-tenant and out-of-band paths (`F-13`, `F-14`, `F-16`)

Three sub-questions, answered in [section 6](#6-answers-to-f-13-f-14-and-f-16). The owner may answer them separately.

**C-1 (`F-13`): the tenant of a provider callback.**

| Option | Description |
|---|---|
| **C-1a (recommended)** | Stateless per-tenant callback path segment with a MAC (`ALG-20`) |
| C-1b | One global callback endpoint verifying a provider-level signature, a worker-side inbox that maps `provider_message_id` to a tenant through a **global** index table |
| C-1c | The tenant read from a header or from echoed provider metadata only |

| Criterion | C-1a | C-1b | C-1c |
|---|---|---|---|
| Pros and cons | No new table; one URL per tenant to configure | One URL; a new global table holding provider message ids | Simplest |
| Security | MAC is unforgeable without the key; signature then proves the sender | Provider-level secret shared by all tenants; a global table is a new cross-tenant read | Anyone can set a header; metadata is trusted only after signature, and a shared secret is still global |
| Performance | One MAC check before the transaction | One extra global lookup | None |
| Maintainability | One key purpose and rotation by `kid` | A table, its policy and its purge | Least code, weakest |
| Scalability | Stateless | Table grows with mail volume | Stateless |
| Accessibility | n/a | n/a | n/a |
| SEO impact | None | None | None |
| UI/UX | Operator configures a URL per tenant | None | None |
| Compatibility | Needs the provider to allow a per-tenant URL `[A]` (`AS-07`) | Works with any provider | Needs provider metadata support |
| Operational complexity | One URL per tenant at onboarding | Table purge and index | Lowest |
| Long-term | Allow-list stays at nine tables | Allow-list grows to ten or more | Fragile |

**Recommendation `[R]`: C-1a.**

**C-2 (`F-14`): the role that imports AWCMS data.**

| Option | Description |
|---|---|
| **C-2a (recommended)** | Dedicated `awbms_importer` role, per-wave login, `INSERT`-only, tenant fence plus an `OA-09` grant (`ALG-22`) |
| C-2b | An operator action class: the operator role gets `INSERT` on the target tables under an `OA-` grant |
| C-2c | The migrator role writes data |

| Criterion | C-2a | C-2b | C-2c |
|---|---|---|---|
| Pros and cons | Least privilege per purpose; a sixth role | No new role; the operator gains broad `INSERT` | No new role; breaks the migrator's "no data" rule |
| Security | No read, update or delete; refused once AWBMS owns the capability | Operator role widened to credential-column `INSERT` | The owner path is subject to `FORCE RLS` and no policy names it, so it would need a bypass (`AZV-10`) |
| Performance | Batch insert, one tenant per transaction | Same | Same |
| Maintainability | One more role in `CK-01` and the grant lists | Operator grants grow | Contradicts matrix §3.6 |
| Scalability | n/a | n/a | n/a |
| Accessibility | n/a | n/a | n/a |
| SEO impact | None | None | None |
| UI/UX | n/a | n/a | n/a |
| Compatibility | Needs a new actor kind and `OA-09` | Fits the existing grant mechanism | Needs a policy exception |
| Operational complexity | One login per wave to provision | Same logins as operators | Lowest, riskiest |
| Long-term | Removed after the last wave | Operator role keeps import privilege | Weakens a catalogue check permanently |

**Recommendation `[R]`: C-2a.**

**C-3 (`F-16`): the reader for offboarding export.**

| Option | Description |
|---|---|
| **C-3a (recommended)** | The worker exports under the tenant fence; administrators receive a single-use link (`ALG-21`) |
| C-3b | Change `FS` so `awbms_app` may read (read-only) while the tenant is `offboarding` |
| C-3c | The operator reads or exports under `OA-08` support-read |

| Criterion | C-3a | C-3b | C-3c |
|---|---|---|---|
| Pros and cons | No policy change; asynchronous | Self-service in the consumer screens; weakens `FS` | Immediate; the operator sees tenant data |
| Security | The worker is already exempt; no new reader | Sessions of an offboarding tenant would work again; a larger lever | Contradicts `PPRQ-16` (no standing or routine operator read) |
| Performance | Batch job | Interactive reads on a tenant being wound down | Manual |
| Maintainability | Reuses the job queue | A second status branch in many policies | Manual runbook |
| Scalability | Parallel per tenant | n/a | Does not scale |
| Accessibility | n/a (link) | n/a | n/a |
| SEO impact | None | None | None |
| UI/UX | Link by email; no screen | Needs consumer screens | No screen |
| Compatibility | Fits ADR-0013 (no AWBMS screen) | Needs consumer changes | Fits |
| Operational complexity | An export job and a store prefix | Policy testing for a new state | High, per tenant |
| Long-term | Same path reusable for subject portability (`ALG-17`) | Policy debt | Does not scale |

**Recommendation `[R]`: C-3a.**

### 9.4 Group D — Holding a subject (`ERD §10.6` item 5)

A hold placed on a **subject** cannot be tested row by row in a policy; only a hold on `(table, row)` can. [ADR-0015](../adr/0015-step-6-authorization-decisions.md) chose expansion at placement. This group chooses what guards the gap before and after expansion.

| Option | Description |
|---|---|
| **D1 (recommended)** | Layered guard: the subject-hold row is consulted by every lifecycle path before it deletes; expansion to `(table, row)` makes the database policy effective; a refresh job closes the window for later rows; the purge refuses a table with a stale expansion (`ALG-15`) |
| D2 | Holds by `(table, row)` only: the privacy officer selects rows; no subject holds exist |
| D3 | A subject hold blocks **all** disposal of the tables that can hold that subject, for the whole tenant, until released |

| Criterion | D1 | D2 | D3 |
|---|---|---|---|
| Pros and cons | Matches how counsel will describe a hold ("this person"); a residual window of at most `PRM-21.refresh` for non-lifecycle deletes | Exact at the database; the officer cannot hold a person without finding every row | Closes the window; stops retention for everyone |
| Security | Database-effective for expanded rows; application guard for the rest | Strongest at the database | Strongest in effect, coarse |
| Performance | Expansion and refresh jobs | None | None |
| Maintainability | Expansion code per subject-bearing table | Least code | Least code |
| Scalability | Expansion cost grows with subject rows | n/a | One hold can stop purges at scale |
| Accessibility | n/a | n/a | n/a |
| SEO impact | None | None | None |
| UI/UX | Officer names a subject | Officer must know the rows | Officer names a subject |
| Compatibility | `legal_holds` already allows both forms (ERD `TBL-042`) | Same | Same |
| Operational complexity | Jobs to monitor | Manual effort | A privacy-vs-retention conflict for unrelated data |
| Long-term | Registry-driven, extends with new modules | Does not extend | Blocks `REQ-041` compliance during holds |

**Recommendation `[R]`: D1.**

### 9.5 Defaults carried as `[R]`, not elevated

These shape behaviour and are stated as proposals; the owner may contest any of them, but they are not put to the four groups.

1. **Assurance for privileged operations** (`ALG-07`): `step_up_at` within `PRM-03` **and** `assurance_level = 2`, so a principal with no enrolled second factor cannot perform privileged operations. Consequence: the initial tenant administrator must enrol a factor at first sign-in. `REQ-008` requires support for a second factor, not a mandate. Alternative: password re-entry suffices when no factor exists.
2. **`OQ-05` lockout exemption** (`ALG-06`): none; `PD-08` stays.
3. **`OQ-04` and `RLP-G09`** (`ALG-18`): the confirmation cap is global across tenants, on an unaligned 15-minute window.
4. In-place session rotation; credential epoch from `authenticated_at >= password_changed_at` (`ALG-07`).
5. Idempotency stores only committed `2xx` effects (`ALG-12`).
6. Fan-out of events to jobs, unordered execution with version comparison (`ALG-13`).
7. The platform tenant is seeded by a migration (`ALG-11`).
8. Reactivation from `offboarding` is not supported in v1 (`ALG-21`).
9. `REQ-036` is read as "once in effect" (`ALG-14`).

### 9.6 Other open items `[O]`

| ID | Item | Owner of the answer | Needed by |
|---|---|---|---|
| `SO-01` | Authenticated body limit, header limits, deadlines (`PD-19`, `PRM-07`, `PRM-24`) | Step 8 | Contract |
| `SO-02` | **Answered in v0.2.0 (`F8-02`).** The legacy `awcmsm_` credential carries a tenant locator, so no carrier is needed; the tenant header is an optional cross-check ([ADR-0018](../adr/0018-step-8-contract-decisions.md) group D) | Closed by step 8 | Contract, `REQ-014` |
| `SO-03` | Operator login provisioning and expiry; who creates logins without `CREATEROLE` on a runtime role | Owner and operations | Gate 9 |
| `SO-04` | Alert thresholds for `limiter_closed_refusals` and `lockout{tenant}` | Operations | `VG-09` |
| `SO-05` | Per-tenant database-time budget (`RLP-G12`) | Measurement | `VG-09` |
| `SO-06` | Retention of `operator_access_grants` rows (ERD §10.6 item 6) | Owner and counsel | Privacy schedule |
| `SO-07` | Offboarding export window, deletion period and backup treatment (`PPRQ-17`) | Owner and counsel | `ALG-21` |
| `SO-08` | Whether the 72-hour or 14-day clock pauses under a hold or while unverified (`OQP-02`) | Counsel | `ALG-17` |
| `SO-09` | Break-glass override of the restore gate when the external ledger is unreachable (`REQ-044` wording) | Owner | `ALG-16` |
| `SO-10` | Audit tamper-evidence and export (`PRQ-20`) | Audit export design | Later |
| `SO-11` | Whether the edge is relied on as a control (`OQ-06`) | Owner | Gate for edge controls |
| `SO-12` | **Answered by [ADR-0017](../adr/0017-revisions-after-steps-5-to-7.md) point 4 (`RVP-12`, option 1).** New-network detection would need stored data the ERD does not have (`PRQ-13`); machine-credential alerts use the request rate only and `allowed_cidrs` bounds a write credential | Closed by ADR-0017 | `ALG-09` |
| `SO-13` | The deterministic-id and delta strategy for repeated imports (`ALG-22`) | Wave plan | Wave 1 |
| `SO-14` | Whether the object store can delete an export archive on its first retrieval when the link is a pre-signed URL (`F8-13`, `ALG-17`, `ALG-21`). The rule itself is decided (ADR-0021 point 6: deleted after the first retrieval and at most 7 days after creation); without the first-retrieval deletion the 7-day expiry is the bound | Owner, with the object-store choice (`SA-14`) | Gate 9 |

## 10. Findings on other documents

`[R]` Points where an earlier document needs correction or completion, found while writing. **This document does not edit them.** Each is for the orchestrator to route.

| # | Document | Observation | Proposed correction |
|---|---|---|---|
| `X-01` | Blueprint §12, validation §11.3 | Both show one `BEGIN` ending at `COMMIT`; `ALG-01` separates a short *identify* transaction and an admission step from the business transaction | Reword to "context, authenticate, authorise, mutate, audit, outbox, commit **within** the business transaction", or accept two transactions for authenticated requests |
| `X-02` | ERD §3.8, matrix §8.4 | No table exists for abuse counters (`RLP-G04`); B1 adds a global `rate_counters` (a tenth allow-listed table, personal data as keyed hashes) | Add a table and its policy if group B is accepted; amend ADR-0011 for `EC-A` |
| `X-03` | ERD `TBL-029`, `TBL-032` | `occurred_at DEFAULT now()` is the transaction start; two transactions on one aggregate can invert; there is no ordering column | `clock_timestamp()` and an identity `seq` on `TBL-032` |
| `X-04` | PRD `REQ-022`, `REQ-020` | "Audit every authorisation denial" and "every security-relevant operation" would turn a sign-in or unknown-token flood into an audit flood against `RC-04` capacity (5,000,000 rows per tenant per year at S1) | Clarify that authentication failures are counted and alerted, with audit rows for locks, successes and changes |
| `X-05` | ERD `TBL-004` | `status = 'locked'` and `locked_until` overlap | State that `locked` is administrative and `locked_until` is the timed lock |
| `X-06` | ERD `TBL-011` | No credential epoch column; `ALG-07` derives it from existing timestamps | Optional explicit counter on `principals` and `sessions` if a join on the hot path misses `VG-09` |
| `X-07` | ERD `TBL-011`, grants | In-place rotation needs `UPDATE` of `token_hash`, `hash_alg`, `assurance_level`, `step_up_at` by `awbms_app` | List the column-level `UPDATE` grants |
| `X-08` | Matrix §3.3, §5.1 | A broker credential class `MC-B` and a key `session.broker` do not exist | Add them if group A chooses A1 |
| `X-09` | PRD `REQ-014` | "The mismatch is audited" cannot name the credential's own tenant because cross-tenant lookup is forbidden | Read as "denial audited under the asserted tenant" |
| `X-10` | Threat model `PRQ-13` | "Alert on use from a new network" needs stored sources; the ERD stores none | Metrics-only, or add a bounded column |
| `X-11` | Matrix §5.3 point 5 against §14.3 option C1 and ADR-0015 | §5.3(5) says a grant without an approved request exists only for seeded and provisioning rows; C1 says ordinary assignments need no second person | State that `grant_request_id` is `NULL` also for direct grants of non-privileged roles |
| `X-12` | Matrix `SOD-01` | Requester against approver only; the approver may be the **target** of the grant | Add "approver is not the target" |
| `X-13` | ERD `TBL-035`, `TBL-033` | No uniqueness for scheduled slots or fan-out jobs | Partial unique index on `(tenant_id, queue, idempotency_ref)` for non-terminal rows |
| `X-14` | Validation §15, §16 | "Deterministic ordering key where ordering matters" has no execution-order support in `jobs` | Document that execution is unordered and consumers compare versions, or add a job ordering key |
| `X-15` | PRD `REQ-036` | "Not processed twice after a worker failure" cannot hold for external effects | Reword to "once in effect" with provider-side idempotency |
| `X-16` | ERD `TBL-035` | `failed` and `dead_letter` both exist; the difference is undefined | Define `failed` as "no-retry terminal" |
| `X-17` | ERD `TBL-041`, `TBL-070`; privacy `PPRQ-05` | No token kind for requester verification, no representation of system verification, no restriction marker | `kind = 'subject_verify'`, a `verification_method` column, a restriction marker |
| `X-18` | ERD `TBL-051` | `UNIQUE (hostname)` across all statuses lets one tenant squat a hostname it cannot prove | Unique among `verified`; expire pending claims |
| `X-19` | Matrix §3.5 | `OA-01` to `OA-04` write outbox and job rows (events, `tenant.export`) but list audit only | Add `TBL-032` and `TBL-035` to the affected classes |
| `X-20` | ERD `TBL-025`, matrix `SOD-08` | `sod_rules` holds pairs; `SOD-08` is set against set | State the expansion into pairs or add a set-valued representation |
| `X-21` | ADR-0014 group A, Blueprint §12 | Five roles; C-2a adds `awbms_importer` and an actor kind `importer` | Update after the decision |
| `X-22` | Threat model `PRQ-09` | "Deliver a browser session only in a cookie" assumes AWBMS holds the browser session; under A1 the consumer does | Reword as an obligation on the party that holds the browser session |

Documents that become stale **if** this draft is approved: the ERD (`X-02`, `X-03`, `X-13`, `X-16`, `X-17`, `X-18`), the matrix (`X-08`, `X-11`, `X-12`, `X-19`, `X-20`), the architecture validation §11.3 and Blueprint §12 (`X-01`), the PRD (`X-04`, `X-09`, `X-15`; the `content_author` requirement of ADR-0015 is separate), and ADR-0011 (group B) and ADR-0014 (group A).

## 11. Hand-off to steps 8 and 9

**Step 8** (OpenAPI, AsyncAPI, mock) takes from here: the symbolic outcomes of [section 2.2](#22-symbolic-outcomes) (status, code and envelope), the admission class of every route (`BB-06`), the idempotency-required routes (`ALG-12`), the event names and payload classes listed under **Events** (AsyncAPI), the callback path shape (`ALG-20`), the consumer obligations of `ALG-08`, the carriers of `SO-01` and `SO-02`, and the operator command line (`REQ-083`).

**Step 9** (cross-spec review, Definition of Ready) checks that: every algorithm that this document marks `[O]` has an answer; the findings of section 10 are routed; every `ALG-nn.Vk` has a test owner in the vertical slice that implements it; and `VG-06`, `VG-07`, `VG-09`, `VG-11`, `VG-14` have an evidence plan that includes the verification obligations here. Gate 9 remains a human decision.

**Verification obligations by gate** `[R]`: `VG-06` and `VG-07` (`ALG-01`, `ALG-04`, `ALG-10`, `ALG-11`, with `AZV-01` to `AZV-44`); `VG-09` (`SA-01`, `SA-06`, `SA-09`, `SA-10`, `ALG-15.V3`); `VG-11` (`ALG-12`, `ALG-13`, `ALG-14`); `VG-12` (`ALG-16`, `ALG-22`); `VG-14` (`ALG-15`, `ALG-17`).

## 12. Changes in v0.2.0

`[R]` The owner chose on 2026-12-08 to apply the findings `F8-01`…`F8-14` of [§13 of the step 8 contracts document](AWBMS-CONTRACTS-STEP-8.md#13-findings-on-other-documents) in one alignment change ([ADR-0018](../adr/0018-step-8-contract-decisions.md)). The sections and identifiers of this specification were not renumbered: §4.7 and §12 and the open item `SO-14` are new. The text of [section 10](#10-findings-on-other-documents) and [section 11](#11-hand-off-to-steps-8-and-9) is kept as written.

| Finding | Status | What changed | Where |
|---|---|---|---|
| `F8-01` | No change here | Concerns validation §21.1 and §21.2 | validation |
| `F8-02` | Applied | The legacy `awcmsm_` credential carries the tenant UUID; note A of §4.3 and the legacy bullet of `ALG-09` corrected; `SO-02` answered: the tenant header is an optional cross-check | [4.3](#43-secrets-keyed-hashes-and-tokens), `ALG-09`, [9.6](#96-other-open-items-o) |
| `F8-03`, `F8-04`, `F8-05`, `F8-08` | No change here | Concern the ERD v0.4.0 | ERD |
| `F8-06`, `F8-07`, `F8-09` | No change here | Concern the PRD; collected as `RVP-14`, `RVP-15`, `RVP-16` | revision proposals |
| `F8-10` | Applied | `reject_role_grant` added to `ALG-10` under `role.approve`; invariant `ALG-10.I6`, failure `F1` widened, verification `ALG-10.V6` | `ALG-10` |
| `F8-11` | Applied | The two anonymous routes, their class `EC-S`, body class `B-ANON` and neutral outcome; the `EC-S` membership names them; the path family and class are to be confirmed at step 9 | `ALG-17`, `ALG-02` |
| `F8-12` | Applied | The AsyncAPI file is the event catalogue; `tenant.domain.deactivated`, `blog.post.published` and `blog.post.unpublished` are `proposed` names; module descriptors declare their events | [4.7](#47-event-catalogue), `ALG-19` |
| `F8-13` | Applied | The export link is a pre-signed object-store URL with no AWBMS route; the single download counter is open (`SO-14`) | `ALG-21`, `ALG-17`, [9.6](#96-other-open-items-o) |
| `F8-14` | No change here | A statement about the migration plan | none |

## 13. Changes in v0.3.0

`[R]` The owner decided on 2026-12-10 ([ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md)) to apply its points 1 to 8, and the findings of the [security and privacy re-review](../security/AWBMS-SECURITY-PRIVACY-REREVIEW.md) with no decision pending, in one alignment change (`#134`). The sections and `ALG-` identifiers of this specification were not renumbered. `[D]` marks a change that an ADR point decides, `[R]` a change that applies a proposed disposition.

| Item | Status | What changed | Where |
|---|---|---|---|
| `RR-01` | Applied `[D]` (point 2) | The one-time token stays sealed from the outbox payload to the send: the mail consumer copies the ciphertext into `TBL-047.variables`, removes it from the payload in the same transaction, unseals in memory only, and clears `variables` at every terminal status; verification `ALG-18.V8` | [4.3](#43-secrets-keyed-hashes-and-tokens), `ALG-05`, `ALG-06`, `ALG-13`, `ALG-18` |
| `RR-02` | Applied `[D]` (point 3) | The system composes the security link on the tenant's primary verified domain and a render check refuses any other host; a template never receives a token; invariant `ALG-18.I6`, verification `ALG-18.V9` | `ALG-06`, `ALG-18` |
| `RR-03` | Applied `[D]` (point 4) | `signIn` and `verifySecondFactor` require `MC-B`; the session records it and is accepted only with it; invariants `ALG-08.I4`, `ALG-08.I5`; verification `ALG-08.V4`, `ALG-08.V5`; the rotation consequence is decided: sessions end with the issuing credential (ADR-0022 point 4, ERD §10.6 item 13) | `ALG-06`, `ALG-07`, `ALG-08`, `ALG-09` |
| `RR-06` | Applied `[D]` (point 6) | An export archive is deleted after its first retrieval and at most 7 days after creation; authenticated retrieval where the subject has a session; `PRM-26`, `SO-14` narrowed; verification `ALG-17.V6`, `ALG-21.V5` | `ALG-17`, `ALG-21`, [3](#3-parameters), [9.6](#96-other-open-items-o) |
| `RR-10` | Applied `[D]` (point 5) | A request with no credential reads at most 16 KiB; `PRM-07`; verification `ALG-01.V6` | `ALG-01`, [3](#3-parameters) |
| `RR-15` | Applied `[D]` (point 7) | Operator login authentication and the suspension alert; verification `ALG-11.V4` | `ALG-11` |
| `RR-04` | Applied `[R]` | The credential is identified under its own locator first; a mismatch is audited only for a verified credential and counted otherwise; verification `ALG-01.V7` | `ALG-01` |
| `RR-05` | Applied `[R]` | The path MAC is verified before any counter is charged; the budget is per verified tenant; verification `ALG-20.V5` | `ALG-02`, `ALG-20` |
| `RR-07` | Applied `[R]` | Every terminal status gives `terminal_at` and a purge time; verification `ALG-18.V10` | `ALG-18` |
| `RR-09` | Applied `[R]` | The proof-of-control token is a row of `TBL-078`; verification `ALG-17.V7` | `ALG-17` |
| `RR-11` | Applied `[R]` | The reset request writes `identity.password.reset-requested` server-side for a known login; the caller's response stays neutral; verification `ALG-06.V8` | `ALG-06` |
| `RR-12` | Applied `[R]` | Stale text corrected: `rate_counters` exists and `EC-A` fails open (`ALG-02`), the broker is decided (`ALG-08`), the new-network alert is decided (`ALG-09`, `SO-12`), the restriction marker exists (`ALG-17`), the AsyncAPI envelope cites the current ERD; section 9 states that its groups are decided | `ALG-02`, `ALG-08`, `ALG-09`, `ALG-17`, [9](#9-open-items-and-owner-decisions) |
| `RR-22` | Applied `[R]` | The import batch audit row uses `actor_kind = 'importer'` and the opaque `operator_ref`; verification `ALG-22.V5` | `ALG-22` |
| `RR-08`, `RR-13`, `RR-18`, `RR-19` | No change here | Concern the ERD, the matrix or the contract | ERD, matrix, contract |
