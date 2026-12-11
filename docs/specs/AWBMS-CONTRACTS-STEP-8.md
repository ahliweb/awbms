# AWBMS Step 8 — OpenAPI and AsyncAPI Contracts, Mock and Consumer Obligations

| Field | Value |
|---|---|
| Document version | v0.2.1 |
| Date | 2026-12-10 |
| Status | **ACCEPTED as the step 8 output at v0.1.2 by [ADR-0020](../adr/0020-accept-step-5-to-8-artifacts.md) (owner, 2026-12-09) and revised from v0.2.0 under [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) (owner, 2026-12-10); revisable only by ADR, including after the #63 review; not a gate 9 decision and no authorisation of code.** This document and the two contract files decide nothing. Where they rely on an accepted decision they cite the ADR; every other statement is a proposal `[R]`, an assumption `[A]` or an open item `[O]`. v0.1.1: the owner chose A2, B1, C1 and D1 of §14 on 2026-12-08, recorded in [ADR-0018](../adr/0018-step-8-contract-decisions.md); this document still decides nothing by itself. v0.1.2: the findings of [section 13](#13-findings-on-other-documents) are **applied** (or routed) in the alignment change that the owner chose in ADR-0018 (ERD v0.4.0, algorithm specification v0.2.0, matrix v0.2.1, validation §21.1 and §21.2, revision proposals `RVP-14`…`RVP-16`); the status of each is in the last column of section 13; the contract files are unchanged v0.1.3: status line only, recording the acceptance by ADR-0020; the content accepted is v0.1.2 and is unchanged. v0.2.0: applies, in the alignment change of `#134`, the points of [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) that change a contract or a consumer obligation (`U1` the content envelope keeps unknown keys, `RR-02` the security-template key, `RR-03` the broker-bound session, `RR-10` the anonymous body limit, `RR-15` operator authentication) and the contract findings of the [security and privacy re-review](../security/AWBMS-SECURITY-PRIVACY-REREVIEW.md) with no decision pending (`RR-04`, `RR-05`, `RR-11`, `RR-13`, `RR-18`); both contract files are at `0.2.0-draft`; the mock fixture is regenerated and the 15 consumer paths keep their operations and examples; this document and the two contract files still decide nothing beyond those ADR points. The change map is in [§16](#16-changes-in-v020). v0.2.1: updates [section 8](#8-mock-and-the-sc-2-harness-plan) for the mock change of `#135` (the fixture and the mock now carry the response headers that the contract declares and the body-less responses such as the preflight `204`; the limits of the mock are stated, `RR-16`); the only contract change is an `example` value on the shared header `CorrelationId` (additive, no operation, path, status or body changes, `info.version` stays `0.2.0-draft`); this document still decides nothing |
| Tracker | [#107](https://github.com/ahliweb/awbms/issues/107) |
| Lifecycle stage | Step 8 — OpenAPI / AsyncAPI contract and mock ([ADR-0004](../adr/0004-adopt-product-development-flow-v2.md), [validation §50](../architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md#50-mandatory-engineering-lifecycle)) |
| Contract files | [`contracts/awbms/openapi/awbms-api.openapi.yaml`](../../contracts/awbms/openapi/awbms-api.openapi.yaml) (OpenAPI 3.1); [`contracts/awbms/asyncapi/awbms-events.asyncapi.yaml`](../../contracts/awbms/asyncapi/awbms-events.asyncapi.yaml) (AsyncAPI 3.0) |
| Inputs | [AWBMS PRD](../product/AWBMS-PRD.md) (`CAP-`, `REQ-001`…`REQ-086`, `PD-19`); [architecture validation](../architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md) §21, §29, §31 and `AD-19`, `AD-21`, `AD-23`; [step 4 consumer interface validation](../product/AWBMS-STEP-4-CONSUMER-INTERFACE-VALIDATION.md); [step 5 ERD](../data/AWBMS-ERD-DATA-DICTIONARY.md) v0.3.1 (v0.4.0 after the first alignment, v0.5.0 after `#134`); [step 6 matrix](../security/AWBMS-AUTHORIZATION-MATRIX.md) v0.2.0 (v0.2.1, v0.3.0); [step 7 algorithms](AWBMS-ALGORITHM-SPECIFICATION.md) v0.1.3 (§2.2, §11; v0.2.0, v0.3.0); ADR-0010, ADR-0011, ADR-0013 to ADR-0017, [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md); the frozen corpus under `contracts/legacy/awcms/frozen/static/` (`astro-consumer.json`, `source/awcms-api-consumer-contract.ts`, `source/awcms-public-api.openapi.yaml`, `source/awcms-domain-events.asyncapi.yaml`, `source/awcms-impl/src/lib/auth/machine-credential-token.ts`) |
| Decides | **Nothing.** No ADR, requirement, gate, register, ERD table or matrix cell is changed by this document. Points where an earlier document needs correction are in [section 13](#13-findings-on-other-documents); this document does not edit them, and from v0.1.2 section 13 records where the alignment change applied them |
| Implementation | **Blocked until gate 9.** The files describe an HTTP API that does not exist; no route or handler was written. The example-replay mock and its tests in `crates/verification` are verification tooling (ADR-0018 A2), not product code. Gate 9 remains a human decision |

## Contents

1. [Purpose, scope and limits](#1-purpose-scope-and-limits)
2. [Conventions of the contract files](#2-conventions-of-the-contract-files)
3. [Coverage](#3-coverage)
4. [Mapping of algorithm outcomes to HTTP and error codes](#4-mapping-of-algorithm-outcomes-to-http-and-error-codes)
5. [Idempotency, limits and tenant carriers](#5-idempotency-limits-and-tenant-carriers)
6. [Contract versioning and compatibility policy](#6-contract-versioning-and-compatibility-policy)
7. [Obligations on the consumer (ADR-0013 group B)](#7-obligations-on-the-consumer-adr-0013-group-b)
8. [Mock and the SC-2 harness plan](#8-mock-and-the-sc-2-harness-plan)
9. [Operator command line (REQ-083)](#9-operator-command-line-req-083)
10. [Events (AsyncAPI)](#10-events-asyncapi)
11. [Traceability](#11-traceability)
12. [Assumptions and open items](#12-assumptions-and-open-items)
13. [Findings on other documents](#13-findings-on-other-documents)
14. [Owner decisions required](#14-owner-decisions-required)
15. [Hand-off to step 9](#15-hand-off-to-step-9)
16. [Changes in v0.2.0](#16-changes-in-v020)

## 1. Purpose, scope and limits

Claim labels are those of [validation §0.2](../architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md#02-claim-labels). In this document **[F]** is a fact checked in this repository at `d2f8a3d` (`main`) or by a command named here; **[C]** is a recorded claim, and every statement about AWCMS or AWCMS-Astro is `[C]` (frozen corpus at the pin of [ADR-0012](../adr/0012-keep-vg-01-pin-and-refresh-to-release-tag-before-vg-05.md), `v10.1.0`); **[R]** is a recommendation; **[A]** an assumption; **[O]** an open question; **[G]** names a gate and is not a passed gate.

**Purpose.** Steps 5 to 7 fixed what is stored, who may touch it and how the system behaves, in symbolic outcomes. Step 8 fixes what a **client sees**: paths, methods, request and response bodies, status codes, the error envelope, headers, the events that leave a transaction, and what a consuming screen must honour. `AD-19` makes these reviewed files, not derive macros, the source of API truth; the files are written so that `VG-08` (specified routes equal implemented routes) and the consumer parity run `VG-05` can be built against them later.

**What the files contain.** One OpenAPI 3.1 file and one AsyncAPI 3.0 file under `contracts/awbms/`. Every operation carries machine-readable extensions: actor class, permission key from the step 6 catalogue or an explicit public marker, admission class, body-limit class, deadline class, idempotency rule, step-up flag, separation-of-duties rule, audit operation, trace to `REQ-`, `ALG-`, `CAP-` and `THR-` identifiers, the consumer obligations, a status (`complete` or `outline`) and a wave. Operations in `complete` status have a realistic synthetic example for the success response, which is enough for an example-driven mock ([section 8](#8-mock-and-the-sc-2-harness-plan)).

**Not an import.** The legacy OpenAPI and AsyncAPI files are licensed third-party evidence and are not copied. They were read only for the response **shape** of the 15 consumer paths, so that the AWBMS contract can satisfy the frozen consumer fixture; field names that the fixture requires are the same, everything else (descriptions, schemas, examples, error taxonomy) is written for AWBMS.

**Not in this step.**

- Product code, a mock server, a conformance check, a contract linter or any new dependency. No OpenAPI or AsyncAPI validator is installed in this repository, so none was run ([section 12](#12-assumptions-and-open-items), `A8-01`).
- The wave 2 and wave 3 operation bodies beyond the consumer set: they are skeletons marked `x-awbms-status: outline`.
- Federated sign-in (`OQ-01`), who sanitises editor markup (`OQ-02`), the production host and the edge cache configuration.
- The operator command line is not HTTP; it is specified in [section 9](#9-operator-command-line-req-083) and not as an OpenAPI path.

**Mechanical checks performed on the files `[F]`** (scripts kept outside the repository, run from this worktree):

| Check | Result |
|---|---|
| Both files parse as YAML | pass |
| Every internal `$ref` resolves | pass: 1,498 references in the OpenAPI file, 129 in the AsyncAPI file (counts at v0.1.0) |
| All 15 consumer paths of `astro-consumer.json` exist (13 consumed, 2 committed) | pass |
| `operationId` unique; every operation declares `security`; every operation has a catalogue permission key, `self`, or a public marker | pass: 118 operations |
| Every permission key exists in matrix §5.1; every `REQ-`, `ALG-`, `CAP-`, `THR-`, `SOD-` in a trace exists in its register | pass |
| Every operation references at least one `ApiError` response; every 429 and 503 response declares `Retry-After`; the idempotency header and the `x-awbms-idempotency-required` flag agree | pass |
| Every request and response example validates against its schema (JSON Schema 2020-12, `jsonschema` 4.10.3 in the orchestrator's environment) | pass: 116 examples; date-time formats are not enforced by that checker |
| Examples use only `example.test` and `example.com` hosts; the secret scanner of the CI leg (gitleaks 8.30.1) finds nothing in `contracts/awbms/` | pass |

These checks show the files are internally consistent. They do **not** show that an OpenAPI tool accepts the files, that the contract is complete, or that it is right.

## 2. Conventions of the contract files

### 2.1 Layout

`[R]` `contracts/awbms/openapi/` and `contracts/awbms/asyncapi/`, one file per protocol, beside (not inside) `contracts/legacy/`. [Validation §21.1 and §21.2](../architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md#21-api-contracts) name `contracts/openapi/` and `contracts/asyncapi/`; the difference was finding `F8-01` and the owner's group B in [section 14](#14-owner-decisions-required); the owner chose B1 ([ADR-0018](../adr/0018-step-8-contract-decisions.md)) and validation §21.1 and §21.2 now name `contracts/awbms/`. `[R]` Splitting a protocol file per module is deferred until a file becomes hard to review; the OpenAPI file is large (about 12,600 lines) because it repeats examples, not because it holds much structure.

### 2.2 Envelope and error shape

`[R]` Success: `{ "success": true, "data": …, "meta": { "correlationId", "requestId" } }`. Error (`ApiError`, `AD-21`, `REQ-049`): `{ "success": false, "error": { "code", "message", "category", "details" }, "meta": … }`. This is a **superset of the legacy envelope** `[C]`: `success`, `error.code`, `error.message`, `error.details` and `meta` keep their names and meaning, so the 15 consumer paths do not change shape; `error.category` is added. The category follows validation §29: `domain`, `security`, `validation`, `infrastructure`, `internal`. `details` is coded (field pointers and reason codes) and never echoes a submitted value, a secret or internal text (`REQ-027`, `THR-035`). A client treats an unknown `code` as its HTTP status class, so adding a code is additive.

### 2.3 Extension vocabulary

| Extension | Meaning |
|---|---|
| `x-awbms-actor` | `H` human session, `M` machine credential, `A` anonymous, `X` pre-authentication step (`signIn` and `verifySecondFactor` require the broker credential `MC-B`; reset request, reset completion and invitation accept carry no credential). `O` (operator) is not HTTP |
| `x-awbms-required-permission` | Catalogue key `module_key:resource.action`; or an object keyed by actor class or case when it depends on it; or the literal `self` (the own-resource rule of `RB-05`, not a key); a list means all keys are required |
| `x-awbms-public` | The fixed anonymous action name of actor `A` or `X` (no key, [matrix §5.1](../security/AWBMS-AUTHORIZATION-MATRIX.md#51-permission-catalogue-proposed)) |
| `x-awbms-admission-class` | `EC-S`, `EC-R`, `EC-T`, `EC-W`, `EC-A` of [ALG-02](AWBMS-ALGORITHM-SPECIFICATION.md#alg-02-admission-control-and-rate-limit) (`BB-06`) |
| `x-awbms-body-limit-class`, `x-awbms-deadline-class` | Classes of [section 5.2](#52-limits) |
| `x-awbms-idempotency-required`, `x-awbms-step-up`, `x-awbms-sod`, `x-awbms-audit-operation` | `ALG-12` routes, `REQ-008` privileged operations, rules `SOD-01`…`SOD-08`, the audit operation name written by `ALG-05` |
| `x-awbms-trace` | `req`, `alg`, `cap`, `thr` identifiers the operation implements |
| `x-awbms-consumer-obligations` | Identifiers `CO-01`…`CO-17` of the root catalogue ([section 7](#7-obligations-on-the-consumer-adr-0013-group-b)) |
| `x-awbms-status`, `x-awbms-wave` | `complete` or `outline`; wave 1, 2 or 3 of the PRD capability table |
| `x-awbms-compatibility` | Present on the 15 consumer paths: `consumed` or `committed`, the legacy execution class and the rule |

### 2.4 Security schemes per actor class

`humanSession` (bearer, prefix `awbmss`, class `H`); `machineCredential` (bearer, prefix `awbmsm`, classes `MC-R` and `MC-W`; the legacy `awcmsm_` format only on build-time reads, `REQ-013`); `brokerCredential` (bearer, class `MC-B`, the only scope `identity_access:session.broker`, network-bound); `providerSignature` (placeholder header for the callback of `ALG-20`); anonymous operations and the three credential-free pre-authentication operations (reset request, reset completion, invitation accept) declare `security: []`, while `signIn` and `verifySecondFactor` declare `brokerCredential` alone (there is no credential-free sign-in, `RR-03`). `humanSession` is **sender-constrained**: the session records the broker credential that issued it and is accepted only on a request that also authenticates as that same credential from inside its ranges, otherwise `AUTHENTICATION_REQUIRED`. OpenAPI cannot say "the same credential" per operation, so the rule is stated once on the scheme (`x-awbms-sender-constraint`) and enforced by `ALG-07` and `ALG-08`, not repeated as a second scheme on each of the 93 human operations (`A8-12`). `[R]` An anonymous-class route refuses a request that presents a credential, and a build-time read refuses an anonymous request, which is the negative scenario of `REQ-047`.

## 3. Coverage

| Wave | Scope | Paths | Operations | complete | outline |
|---|---|---|---|---|---|
| 1 | Kernel: tenant, profile, sign-in and sessions, broker, credentials, roles and grants, audit search, modules (`CAP-01`…`CAP-05`) | 43 | 52 | 46 | 6 |
| 2 | Lifecycle, runtime, email and provider callback (`CAP-06`…`CAP-08`) | 16 | 19 | 0 | 19 |
| 3 | Content and site, including the 13 consumed paths (`CAP-09`…`CAP-16`) | 32 | 47 | 17 | 30 |
| all | | 91 | 118 | 63 | 55 |

"Complete" means: request and response schemas, all status codes, the extensions of [section 2.3](#23-extension-vocabulary), and a synthetic example per success response (11 operations answer `204` with no body and have no example). "Outline" means path, method, actor, permission, admission class, idempotency rule, step-up rule, trace and obligations are fixed, and the bodies are `OutlineResource`. Wave 1 and the consumer set are complete as required by #107; wave 2 and the non-consumer part of wave 3 are outline. Six wave 1 operations are outline on purpose: business-scope assignment, ABAC and separation-of-duties rule management, the authorization-decision log and the provisional audit export are not part of the "grant with separation of duties" core.

### 3.1 By capability

| CAP | Module | Complete | Outline |
|---|---|---|---|
| `CAP-01` | `tenant_admin` | 3 | 0 |
| `CAP-02` | `profile_identity` | 4 | 0 |
| `CAP-03` | `identity_access` | 33 | 4 |
| `CAP-04` | `module_management` | 5 | 0 |
| `CAP-05` | `logging` | 1 | 2 |
| `CAP-06` | `domain_event_runtime` | 0 | 1 |
| `CAP-07` | `data_lifecycle` | 0 | 12 |
| `CAP-08` | `email` | 0 | 6 |
| `CAP-09` | `tenant_domain` | 0 | 3 |
| `CAP-10` | `media_library` | 2 | 4 |
| `CAP-11` | `blog_content` | 4 | 10 |
| `CAP-12` | `seo_distribution` | 0 | 5 |
| `CAP-13` | `site_search` | 2 | 3 |
| `CAP-14` | `newsletter` | 7 | 2 |
| `CAP-15` | `site_profile` | 1 | 2 |
| `CAP-16` | `visitor_analytics` | 1 | 1 |

### 3.2 The 15 consumer paths

All 20 operations are `complete`: 13 on the consumed paths, 3 on the two committed paths (list and issue on one path, introspection on the other) and 4 preflight methods. The preflight `OPTIONS` operations exist for `analytics/collect` and the three `newsletter` paths, because the consumer posts `application/json` cross-origin (legacy rule `[C]`); the two search reads are simple requests and have none.

| Path | Methods in the contract | Class | Operation (consumer-set) | Permission | Admission |
|---|---|---|---|---|---|
| `/api/v1/access/machine-credentials` | GET | committed | `accessListMachineCredentials` | `identity_access:credential.read` | `EC-A` |
| `/api/v1/access/machine-credentials` | POST | committed | `accessIssueMachineCredential` | `{"read scopes": "identity_access:credential.issue", "write scope": "identity_access:credential.issue-write"}` | `EC-A` |
| `/api/v1/analytics/collect` | POST | consumed | `analyticsCollect` | `public: analytics.collect` | `EC-T` |
| `/api/v1/auth/session` | GET | committed | `introspectAuthSession` | `self` | `EC-A` |
| `/api/v1/blog/menus` | GET | consumed | `blogListMenus` | `blog_content:published.read` | `EC-A` |
| `/api/v1/blog/posts` | GET | consumed | `blogListPosts` | `{"M": "blog_content:published.read", "H": "blog_content:post.read-draft"}` | `EC-A` |
| `/api/v1/blog/terms` | GET | consumed | `blogListTerms` | `blog_content:published.read` | `EC-A` |
| `/api/v1/blog/widgets` | GET | consumed | `blogListWidgets` | `blog_content:published.read` | `EC-A` |
| `/api/v1/media/objects` | GET | consumed | `mediaResolveObjects` | `media_library:published.read` | `EC-A` |
| `/api/v1/media/public-origin` | GET | consumed | `mediaPublicOrigin` | `media_library:media-state.read` | `EC-A` |
| `/api/v1/newsletter/confirm` | POST | consumed | `newsletterConfirm` | `public: newsletter.confirm` | `EC-S` |
| `/api/v1/newsletter/subscribe` | POST | consumed | `newsletterSubscribe` | `public: newsletter.subscribe` | `EC-S` |
| `/api/v1/newsletter/unsubscribe` | POST | consumed | `newsletterUnsubscribe` | `public: newsletter.unsubscribe` | `EC-S` |
| `/api/v1/site-profile/composed` | GET | consumed | `siteProfileComposedRead` | `["site_profile:site-profile.read", "seo_distribution:seo.read"]` | `EC-A` |
| `/api/v1/site-search/query` | GET | consumed | `siteSearchQuery` | `public: site_search.query` | `EC-R` |
| `/api/v1/site-search/suggest` | GET | consumed | `siteSearchSuggest` | `public: site_search.suggest` | `EC-R` |

Differences from the legacy shape, all additive unless stated (details in findings `F8-03` to `F8-08`):

- Every path gains the error codes `404` (neutral tenant), `429` and `503` with `Retry-After`; the sensitive newsletter paths fail closed (`ADR-0011`).
- `blog/posts` and its neighbours keep every legacy field; the ERD stores them since v0.4.0 (`F8-03`, `F8-05`), except `institutionIds`, which is returned as an empty list.
- `blog/widgets` returns active widgets only (legacy returns all and the consumer filters) (`F8-06`).
- `analytics/collect` keeps `tenantCode` in the body but resolves the tenant from the verified origin (`F8-07`).
- `access/machine-credentials` adds `credentialClass`, `clientLabel`, `purposeCode`, `prefix`, `approvedAt` and `tokenStatus`; `tenantUserId` stays and returns the issuing principal, because the ERD binds a credential to no user (`F8-04`).
- `auth/session` adds the assurance value `aal0` (`F8-08`).

### 3.3 Permission keys not used by an HTTP operation

Of the 92 catalogue keys, 80 are the permission of at least one operation (`email:template.manage-security` is the new key of `updateEmailTemplate`, `RR-02`); the remaining 12 are: the seven platform-scope operator keys (`tenant.provision`, `tenant.suspend`, `tenant.reactivate`, `tenant.offboard`, `tenant-data.support-read`, `tenant-data.import`, `admin.unlock`), held only through an operator grant ([section 9](#9-operator-command-line-req-083)); `dead-letter.replay` and `ownership.transfer` (operator command line); `provider.manage` (provisional, `OQ-01` undecided, no operation written); `session.broker` (not a permission of an operation: it is the scope that lets `MC-B` assert the end-user address on sign-in and makes the credential the sender of every session it issues); and `settings.read-restricted` (an additional key that widens the response of `getTenant` and `getModuleSettings`, described in their notes, not a separate operation).

## 4. Mapping of algorithm outcomes to HTTP and error codes

[Step 7 §2.2](AWBMS-ALGORITHM-SPECIFICATION.md#22-symbolic-outcomes) leaves the symbolic outcomes to this step. The OpenAPI file carries the same table as `x-awbms-error-taxonomy` and `x-awbms-outcome-map`.

### 4.1 Error taxonomy

| Code | HTTP | Algorithm outcome | Category | `Retry-After` | Meaning |
|---|---|---|---|---|---|
| `VALIDATION_FAILED` | 400 | `INVALID` | validation | no | Input failed validation. details.fields lists JSON pointers and coded reasons and never echoes a value. |
| `IDEMPOTENCY_KEY_REQUIRED` | 400 | `INVALID` | validation | no | A route that requires Idempotency-Key was called without a well-formed key (ALG-12). |
| `UNSUPPORTED_MEDIA_TYPE` | 415 | `INVALID` | validation | no | The content type is not application/json (a form-like type is refused by origin checks). |
| `PAYLOAD_TOO_LARGE` | 413 | `TOO_LARGE` | validation | no | The body exceeded the limit of its body-limit class; nothing was parsed (REQ-028, PD-19). Same code as the legacy contract. |
| `AUTHENTICATION_REQUIRED` | 401 | `DENY_AUTHN` | security | no | No, expired, revoked, unknown or malformed credential. One code and one body for every cause; a tenant assertion that differs from the credential tenant also lands here (REQ-014). |
| `FORBIDDEN` | 403 | `DENY_AUTHZ` | security | no | Authenticated but not allowed by any layer of ALG-04, or refused by a separation-of-duties rule. Never names the deciding layer. |
| `STEP_UP_REQUIRED` | 403 | `STEP_UP_REQUIRED` | security | no | A privileged operation needs a step-up within the window (PRM-03); no effect occurred. details.maxAgeSeconds is 600. |
| `NOT_FOUND` | 404 | `NOT_FOUND_NEUTRAL` | security | no | Unknown or unverified tenant, host, token or object, or an unknown route. One body for every cause (REQ-045, THR-022). |
| `RESOURCE_CONFLICT` | 409 | — | domain | no | A domain uniqueness or version conflict (duplicate slug, stale version). Not used for idempotency. |
| `IDEMPOTENCY_IN_FLIGHT` | 409 | `CONFLICT_IN_FLIGHT` | domain | yes | The same idempotency key is in flight; retry after Retry-After (ALG-12). |
| `IDEMPOTENCY_KEY_REUSED` | 422 | `CONFLICT_KEY_REUSED` | domain | no | The idempotency key was reused with different request content; no effect occurred (REQ-039). |
| `UNPROCESSABLE` | 422 | — | domain | no | A well-formed request refused by a domain rule (for example a revocation that would leave no holder of an approving permission). details.reason is a coded value. |
| `RATE_LIMITED` | 429 | `RATE_LIMITED` | infrastructure | yes | A hard budget refused. Retry-After carries whole seconds, at least 1; the body is identical for every bucket of a class and shows no remaining count (ALG-02). |
| `OVERLOADED` | 503 | `OVERLOADED` | infrastructure | yes | A concurrency cap, deadline or pool limit refused (ALG-01.F1, ALG-02, ALG-06.F1). Retry-After within 1 s to a few seconds. |
| `SERVICE_UNAVAILABLE` | 503 | `UNAVAILABLE` | infrastructure | yes | A dependency failed in the closed direction: counter state for a sensitive class (ADR-0011), key service, uncertain commit (ALG-01.F2). Retry-After 5 to 15 s, jittered. |
| `INTERNAL_ERROR` | 500 | — | internal | no | Unexpected failure. The body carries only the correlation identifier; no stack, SQL or provider text (REQ-027, THR-035). |

Mapping rules `[R]`:

1. `NOT_FOUND_NEUTRAL` and `DENY_AUTHN` are each **one** body and one status whatever the hidden cause (`PRQ-11`, `REQ-045`); the legacy 401 and 403 split of the consumer paths is kept (`401` unauthenticated, `403` authenticated but denied).
2. `DENY_AUTHZ` never names the deciding layer (`ALG-01.I5`); a separation-of-duties refusal and a grantor-rule refusal are therefore plain `FORBIDDEN` (open question `SO-10` in [section 12](#12-assumptions-and-open-items)).
3. `STEP_UP_REQUIRED` is `403` with `details.maxAgeSeconds: 600`, so a consumer can tell it from `FORBIDDEN` by code; no effect occurred (`CO-04`).
4. `400` is used for every validation failure, including the anonymous consumed paths (legacy `400` `[C]`); `422` is reserved for idempotency-key reuse and domain-rule refusals.
5. A refusal never sets a cookie and always carries `Cache-Control: no-store` and the correlation identifier.

### 4.2 Success and neutral outcomes

| Outcome | HTTP | Body |
|---|---|---|
| `OK` | 200 or 201 | Success envelope. 201 for creation. |
| `OK_REPLAY` | status of the first response | Same status and body as the first response; header Idempotent-Replayed: true. A once-only secret is replaced by tokenStatus: not_retrievable (ALG-12). |
| `ACCEPTED_NEUTRAL` | 200 or 202 | 200 with a fixed message on the three consumed newsletter paths (legacy shape); 202 with accepted: true on telemetry and on new neutral routes. Same body and timing class for every hidden cause. |
| `MFA_REQUIRED` | 200 | Sign-in success envelope whose data.result is mfa_required (ALG-06). |

### 4.3 Admission outcomes per class (ADR-0011)

| Class | Members (examples) | Hard budget refused | Counter state unavailable | Header |
|---|---|---|---|---|
| `EC-S` sensitive | `signIn`, `verifySecondFactor`, `stepUp`, `changePassword`, password reset, invitation accept, `invitePrincipal`, the three newsletter writes, anonymous subject-request submit | `429 RATE_LIMITED` | **fail closed**: `503 SERVICE_UNAVAILABLE`; only `signIn` and invitation accept admit a bounded in-process emergency allowance (`PRM-18`) | `Retry-After` |
| `EC-R` public read | `siteSearchQuery`, `siteSearchSuggest` | `429 RATE_LIMITED` | fail open with a degraded per-process limit and a metric; `503 OVERLOADED` only when that limit is also spent | `Retry-After` on refusal |
| `EC-T` telemetry | `analyticsCollect` | `202` neutral (the event is dropped) | `202` neutral | none |
| `EC-W` provider webhook | `receiveEmailProviderCallback` | `429 RATE_LIMITED` | fail closed: `503` (a provider retries) | `Retry-After` |
| `EC-A` authenticated `[R]` | every operation with a session or machine credential | `429 RATE_LIMITED` | bounded in-process quota (step 7 group B); `503 SERVICE_UNAVAILABLE` if that is spent | `Retry-After` |

An operation with no class is treated as `EC-S`; the contract gives every operation a class, and the check in [section 1](#1-purpose-scope-and-limits) fails on a missing one.

## 5. Idempotency, limits and tenant carriers

### 5.1 Idempotency (`AD-23`, `ALG-12`)

`[R]` The header `Idempotency-Key` (1 to 128 characters of `[A-Za-z0-9_:.-]`) is **required** on exactly these operations; the OpenAPI parameter is `required: true` on them and absent elsewhere:

| Method and path | Operation | Wave |
|---|---|---|
| POST `/api/v1/access/machine-credentials` | `accessIssueMachineCredential` | 1 |
| POST `/api/v1/access/machine-credentials/{credentialId}/approve` | `approveMachineCredential` | 1 |
| POST `/api/v1/blog/posts/{postId}/publish` | `publishPost` | 3 |
| POST `/api/v1/legal-holds` | `placeLegalHold` | 2 |
| POST `/api/v1/legal-holds/{holdId}/release` | `releaseLegalHold` | 2 |
| POST `/api/v1/media/uploads` | `registerMedia` | 3 |
| POST `/api/v1/role-grants` | `requestRoleGrant` | 1 |
| POST `/api/v1/role-grants/{requestId}/approve` | `approveRoleGrant` | 1 |
| POST `/api/v1/subject-requests` | `recordSubjectRequest` | 2 |
| POST `/api/v1/subject-requests/{requestId}/execute` | `executeSubjectRequest` | 2 |
| POST `/api/v1/tenant/domains` | `registerTenantDomain` | 3 |

Behaviour: same tenant, operation, actor and content within 24 hours returns the first response with `Idempotent-Replayed: true`; different content is `422 IDEMPOTENCY_KEY_REUSED`; a concurrent identical request is `409 IDEMPOTENCY_IN_FLIGHT` with `Retry-After`; a missing key on these routes is `400 IDEMPOTENCY_KEY_REQUIRED`; only `2xx` results are stored. A once-only secret is stored as a marker, so a replayed credential issue answers `tokenStatus: not_retrievable` (`CO-01`). `ALG-12` also lists the operator provisioning commands, which are in [section 9](#9-operator-command-line-req-083). The header name `Idempotent-Replayed` and the status split follow the idempotency-key pattern of the IETF HTTP API working group draft `[C]`, which was not re-read in this session `[A]` (`A8-05`).

### 5.2 Limits

`[R]` for everything except the anonymous body limit, which is `[D]` (`PD-19`, `REQ-028`). `PD-19` leaves "authenticated body and timeouts" to this step (`SO-01`); the values below are a proposal for group D of [section 14](#14-owner-decisions-required).

| Class | Value | Applies to |
|---|---|---|
| `B-ANON` | 16 KiB `[D]` | every route that can be called with no credential: the three newsletter writes, telemetry, the anonymous subject-request routes, and (from `RR-10`) reset request, reset completion and invitation accept. A request that presents no credential reads at most this many bytes whatever the class of its route, then is refused with `AUTHENTICATION_REQUIRED` |
| `B-STD` | 128 KiB (legacy default `[C]`) | authenticated JSON, and `signIn` and `verifySecondFactor`, which require the broker credential: 128 KiB applies only with a credential (`[ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md)` point 5) |
| `B-CONTENT` | 1 MiB | post bodies of wave 3 (outline) |
| `B-WEBHOOK` | 64 KiB (`PRM-25`) | the provider callback |
| Deadlines | anonymous 5 s, read 10 s, write 15 s (`PRM-24`); statement timeout one third | all |
| Headers | 16 KiB total, 100 headers, 8 KiB URL | all (`H_MAX` of `ALG-01`) |

An over-limit body is refused before parsing with `413 PAYLOAD_TOO_LARGE`, even for a streamed body without `Content-Length` (`ALG-01.V2`). `[D]` [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) point 5 settles what `A8-06` left to group D: the three pre-authentication routes without a credential use `B-ANON`; `signIn` and `verifySecondFactor` keep `B-STD` because they require the broker credential, and a request without it is cut at 16 KiB.

### 5.3 Tenant carriers (`SO-02`)

`[F]` The frozen source `machine-credential-token.ts` documents the legacy machine-credential format as `awcmsm_<32 hex characters = tenant uuid>_<43 characters>` and says a build "needs exactly ONE environment variable". The legacy token therefore **does carry a tenant locator**, which differed from the statement "no tenant locator" in [step 7 §4.3](AWBMS-ALGORITHM-SPECIFICATION.md#43-secrets-keyed-hashes-and-tokens) and [`ALG-09`](AWBMS-ALGORITHM-SPECIFICATION.md#alg-09-machine-credentials) before they were corrected (finding `F8-02`, specification v0.2.0). `[R]` `SO-02` is then not a missing carrier but a cross-check: every credential format (`awbmss`, `awbmsm`, `awcmsm_`) names its tenant; the optional header `X-AWBMS-Tenant-ID` (and, for the legacy format only, the legacy `X-AWCMS-Tenant-ID`) is compared with it and a mismatch is `401` and, only when the credential itself is verified, audited under the asserted tenant (`REQ-014`); a mismatch next to an unverified token is counted and not audited, because an unverified token must not write into any tenant (`REQ-022`, `RR-04`, `ALG-01`). Anonymous routes accept **no** tenant header: the tenant comes from the verified `Origin` or `Host` (`ALG-03`). `[A]` Whether the AWCMS-Astro build sends a tenant header today is not visible in the frozen test file (a search for the header names finds none); the contract works either way.

The end-user address asserted by a broker uses `X-AWBMS-Client-Address`, honoured only on a request that authenticates as `MC-B` inside its ranges (`ALG-08.I3`). The same credential is also the second factor of every human request of a session it issued (`ALG-08.I4`, `RR-03`).

## 6. Contract versioning and compatibility policy

`[R]` unless cited.

| Topic | Policy |
|---|---|
| Path version | `/api/v1`. A breaking change of a path outside the guarantee needs `/api/v2` for that path, or a compatibility window decided with the consumer |
| Guarantee | (`U1`, [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) point 1: `BlogContentJson` no longer forbids keys other than `blocks`, an additive change; they are stored and returned unchanged.) The 15 consumer paths (13 consumed, 2 committed) keep their path, methods, status codes and response field names and types under the **additive-superset** rule: a change may add optional fields, enum values, response codes and optional parameters, and may not remove or retype a field, narrow an enum or change a status code (`REQ-047`, `REQ-048`; the rule is the one the frozen consumer fixture uses `[C]`). The boundary is the one set when `OD-03` was closed by [ADR-0008](../adr/0008-close-od-03-05-06-resolve-assumptions-sign-off-stage-1.md); [ADR-0013](../adr/0013-pd-03-v1-slices-are-contract-only.md) does not extend it, so admin paths carry no guarantee |
| Other paths | No frozen-fixture guarantee. `SC-6` was performed on 2026-12-08 (the maintainer of AWCMS-Astro and the AWCMS admin surface, who is the owner, recorded a commitment for every v1 slice, in wave order, with the contract mock as development target; [#101](https://github.com/ahliweb/awbms/issues/101)), but [ADR-0013](../adr/0013-pd-03-v1-slices-are-contract-only.md) does not extend the `OD-03` boundary, so the commitment alone gives these paths no additive-superset guarantee. They change by contract version and changeset, announced to the consumer; extending the guarantee to them is group B |
| Contract version | `info.version` of each file is its own semantic version (`0.2.0-draft` now); it moves with a changeset. A removed operation is first marked `deprecated: true` and stays for the compatibility window that applies to its class |
| Gates | `VG-08` (route set equals contract set, unique `operationId`, envelope present, security declared) and the consumer-fixture comparison (`REQ-048` scenario: removing `slug` fails CI) are the enforcement; both are `[G]`, not built |
| Events | `schemaVersion` per event; a consumer ignores unknown payload fields; a removed or retyped field needs a new `schemaVersion` with both versions published for one release `[R]` |
| Refresh | The legacy baseline is pinned at `v10.1.0` until `#98` (ADR-0012). If the refresh changes the frozen shapes, the 15 paths are re-compared and this document is revised |

## 7. Obligations on the consumer (ADR-0013 group B)

[ADR-0013](../adr/0013-pd-03-v1-slices-are-contract-only.md) decides that no slice has an AWBMS-owned screen and that the security and privacy needs of [step 4 §4](../product/AWBMS-STEP-4-CONSUMER-INTERFACE-VALIDATION.md#4-privacy-and-security-needs-that-must-land-on-the-interface) become **normative obligations on the consuming screens**. They are in the root of the OpenAPI file as `x-awbms-consumer-obligations` (`CO-01`…`CO-17`) and referenced from each operation they apply to. The consumer commitment (`SC-6`) was recorded on 2026-12-08 for every v1 slice. Whether the consuming screens honour each obligation is what the walkthroughs `SC-3` (editors) and `SC-4` (identity and privacy) are for; they are **not performed**, and AWBMS cannot test the obligations in the consumer's code.

| ID | Obligation | Operations | Source |
|---|---|---|---|
| `CO-01` | Show a once-only secret once | 5 | step 4 section 4 CAP-03 |
| `CO-02` | Forward neutral outcomes unchanged | 10 | step 4 section 4 CAP-03, CAP-07, CAP-14 |
| `CO-03` | Report a lock without confirming the account | 1 | step 4 section 4 CAP-03 |
| `CO-04` | Prompt for step-up on a privileged operation | 22 | step 4 section 4 CAP-03 |
| `CO-05` | Broker session handling | 4 | ADR-0016 group A; ADR-0013 group B |
| `CO-06` | Send only the tenant the consumer derived | 1 | step 4 section 4 CAP-01, CAP-03 |
| `CO-07` | Show the request clock per right | 6 | ADR-0010; step 4 section 4 CAP-07 |
| `CO-08` | Render opaque identifiers and masked values | 8 | step 4 section 4 CAP-05 |
| `CO-09` | Treat editor content as untrusted | 6 | step 4 section 4 CAP-11 |
| `CO-10` | Fresh idempotency key per intent | 11 | AD-23 |
| `CO-11` | Honour Retry-After | 11 | ADR-0011 |
| `CO-12` | Respect cache semantics | 10 | step 4 section 4 CAP-11, CAP-12, CAP-15 |
| `CO-13` | Newsletter flows | 3 | step 4 section 4 CAP-14 |
| `CO-14` | Visitor notice and objection path | 1 | step 4 section 4 CAP-16 |
| `CO-15` | Report unresolved media explicitly | 1 | step 4 section 4 CAP-10 |
| `CO-16` | Keep machine credentials out of browsers | 8 | step 4 section 4 CAP-03 |
| `CO-17` | Do not widen CORS or origins | 6 | step 4 section 4 CAP-09; legacy consumer contract [C] |

`[D]` [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) extends two obligations without adding one: `CO-05` now also requires the broker to present its own broker credential on sign-in, on the second-factor step and on every later request that uses a session it issued (a session presented without that credential is refused), and `CO-09` covers every key of `contentJson` other than `blocks`, notably a consumer-owned sidecar, which AWBMS stores and returns unchanged and does not validate (`THR-047`).

`[O]` `CO-05` presumes that every consumer can run a server-side broker; [ADR-0016](../adr/0016-step-7-algorithm-decisions.md) lists this as a revisit trigger. The conditional `PPRQ-` rows that some obligations rest on are proposals of the privacy analysis, not PRD requirements.

## 8. Mock and the SC-2 harness plan

**What exists `[F]`.** Every `complete` operation has realistic synthetic response examples, and the error responses carry example bodies; the 116 examples validate against their schemas ([section 1](#1-purpose-scope-and-limits)). Operations with several outcomes carry several named examples (`session` and `mfa`, `pending` and `granted`, `first` and `replay`). Scenario selection in a mock is by operation and example name. The example-replay mock chosen in [ADR-0018](../adr/0018-step-8-contract-decisions.md) group A2 exists as verification tooling, not product code: `crates/verification/src/contract_mock.rs` with its tests, reading the fixture `contracts/awbms/mock/examples.json`, which `scripts/contracts-extract-examples.py` generates from the OpenAPI file and check 11 of `scripts/check-docs.sh` keeps in sync.

**Headers and body-less responses (v0.2.1, `#135`) `[F]`.** Besides the body, every example in the fixture carries the response headers that the contract declares for its response (`Cache-Control`, `X-Correlation-ID`, `WWW-Authenticate`, `Retry-After`, `Idempotent-Replayed`, `Access-Control-Allow-Origin`, `Vary`), each with the value documented by the header's `example`, `examples`, `schema.example`, `schema.const` or `schema.enum[0]`; the mock replays them. A value is never invented: a declared header with no documented value is listed in the fixture key `headerGaps`, and is not replayed. At v0.2.0 the one header without a value was `X-Correlation-ID` (917 declarations of the shared component `CorrelationId`); the component now carries `example: 4ca5393c-8fb1-5e7c-ba07-01090cac4d04`, the `meta.correlationId` of every body example, so `headerGaps` is empty. The 13 responses that declare no body (the four preflight `OPTIONS` `204`, six deletions, sign-out, invitation accept and password-reset completion) are examples named `no_body_<status>` with no body and no content type, and, because the examples of an operation are ordered by status, the `204` is the default example of those operations (before this change the default of a deletion was its first error example). The 15 consumer paths keep their 24 operations and the fixture its 118 operations; the 969 examples of v0.2.0 are unchanged in name, status, body and media type, and 13 body-less examples are added (982). `[O]` The preflight declares only `Access-Control-Allow-Origin` and `Vary` (`A8-10`). A browser needs `Access-Control-Allow-Methods` and `Access-Control-Allow-Headers` to accept the preflight of a `POST` with `Content-Type: application/json`, and the contract declares neither; the mock replays what is declared and nothing more, and the question is for the contract, not for the mock.

**What a mock can and cannot show.** An example-driven mock replays the examples; it shows that a consumer can parse the shapes and branch on codes. It does not enforce authorization, idempotency, rate limits, lock-out or the neutral-outcome timing, so it cannot discharge `REQ-047` or `VG-05`; those need the real service and the parity harness (`AD-26`).

**Limits stated for the consumer (`RR-16`, v0.2.1) `[F]`.** The mock is not an authentication oracle: it never reads `Authorization` or another credential and does not check that a request is well formed, so a request with no credential, or a meaningless one, still receives the success example of an operation that the contract protects (a test pins this). A consumer developed against the mock alone has not exercised `401`, `403`, `429` or `503`; the `SC-2` harness selects those examples by name with `Prefer: example=<name>`, and each replays its declared headers. Header values are the contract's fixed examples (`Access-Control-Allow-Origin` is not derived from the request `Origin`). The library returns a router and has no listener; a harness that serves it on a port binds loopback only. `[R]` Rejecting a request with no credential in the mock was considered and not applied: it turns a replay tool into a partial simulation that proves nothing about authorization and would change what the accepted `SC-2` run relied on; it is an owner choice if wanted (options in `#135`).

**`SC-2` plan `[R]`.** The step 4 scenario `SC-2` is a harness of the AWCMS-Astro consumer against a mock of the 15 consumer paths.

1. Select the mock tool (group A of [section 14](#14-owner-decisions-required)).
2. Serve the 15 consumer operations from the examples, scenario chosen by example name, or the operation's first example by default.
3. Run the consumer's own contract test and a build against the mock, bound to loopback, on a CI server (a run of this size is expected to exceed the 60-second limit for local CI in `AGENTS.md`, so it does not run on the work machine).
4. Record the differences between the mock and the legacy fixture. Zero unexplained differences in shape is the exit condition of `SC-2`; behavioural parity remains `VG-05`.
5. Record the evidence in `#101`. `SC-2` is a human-run scenario with the consumer; this document does not perform it, and `#101` stays open until it is done (ADR-0013).

`SC-1` (contract harness walk-through) and `SC-3` to `SC-5` (editor, identity and privacy, operator walk-throughs) are unchanged by this step and remain not performed; `SC-6` (consumer commitment, including acceptance of the mock as development target) is recorded as performed in `#101`.

## 9. Operator command line (REQ-083)

`REQ-083` (Should) asks for an audited command-line surface for provisioning, ownership transfer and dead-letter replay; [ADR-0013](../adr/0013-pd-03-v1-slices-are-contract-only.md) group C decides there is no operator screen; [ADR-0015](../adr/0015-step-6-authorization-decisions.md) group B decides that operator identity is an individual PostgreSQL login checked with `session_user` and that high-impact classes need a second person. The command line is therefore **not an HTTP client**: it connects to the database as the operator's own login, under a grant row of `operator_access_grants`, with no definer function (`PRQ-14`). `[R]` The tool is called `awbmsctl` here; the name and binary packaging are not decided.

**Common rules `[R]`.**

- Every mutating command needs `--grant <grant-id>`, an approved grant of the matching class (`OA-nn`) for the named tenant, inside its window (at most 8 hours, `PRM-20`); without one the database denies everything (`AZV-39`, `AZV-40`).
- `--reason-code <code>` is a coded reason (`PPRQ-21`); free text is not accepted.
- `--idempotency-key <key>` is required for `provision`, `ownership transfer` and `replay` (`ALG-12`); the scope is the operator login and the target.
- `--output json|text` (default `text`); `--tenant <tenant-key>`; `--dry-run` prints the plan and the audit operation without writing.
- Every command is run by an individual database login authenticated by a certificate or a short-lived credential through a bastion; a shared or password-only login is refused (`RR-15`, [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) point 7). `tenant suspend` raises an alert that names the opaque `operator_ref` of the grant, because it needs no second person.
- Every command prints the correlation identifier and writes exactly one audit row (`operator.grant.*` rows or the class operation), under the reserved platform tenant for global targets and under the target tenant otherwise, with `actor_kind = operator` and the opaque `operator_ref` (`ALG-11`, `REQ-083` scenario).
- A command never prints a secret, a token or tenant content. An invitation token travels only inside the sealed outbox event.
- Exit codes: `0` done; `2` usage; `3` denied (no valid grant); `4` approval pending; `5` conflict or idempotency mismatch; `6` unavailable (retry); `7` refused by a rule (illegal transition, refused capability).

| Command | Class and permission key | Approval | Audit operation | Notes |
|---|---|---|---|---|
| `awbmsctl grant request --class OA-nn [--tenant T] --reason-code C --valid-for D` | — | — | `operator.grant.requested` | Window at most 8 h; an unapproved high-impact request expires after 1 h (`PRM-20`) |
| `awbmsctl grant approve <grant-id>` | — | a different operator login (`SOD-06`, `AZV-41`) | `operator.grant.approved` | The approver is not the requester; an operator never approves on a tenant's behalf |
| `awbmsctl grant revoke <grant-id>` | — | — | `operator.grant.revoked` | |
| `awbmsctl grant list [--mine]` | — | — | — | Reads only the operator's own grants |
| `awbmsctl tenant provision --tenant-key K --display-name N --admin-login L [--modules m1,m2] --idempotency-key I` | `OA-01` `tenant_admin:tenant.provision` | high-impact | `tenant.provisioned` | Two transactions; the tenant stays invisible until verified; target 5 minutes (`REQ-003`, `ALG-21`) |
| `awbmsctl tenant suspend --tenant T --reason-code C` | `OA-02` `tenant_admin:tenant.suspend` | none (fast incident response) | `tenant.suspended` | Denial within 60 s (`REQ-004`); raises an alert naming the `operator_ref` (`RR-15`) |
| `awbmsctl tenant reactivate --tenant T --reason-code C` | `OA-03` `tenant_admin:tenant.reactivate` | none | `tenant.reactivated` | Not from `offboarding` in v1 |
| `awbmsctl tenant offboard --tenant T --reason-code C` | `OA-04` `tenant_admin:tenant.offboard` | high-impact | `tenant.offboarding.started` | Enqueues `tenant.export`; the operator reads no content (`PPRQ-16`) |
| `awbmsctl runtime ownership transfer --key K --to awbms\|awcms --evidence-ref E --idempotency-key I` | `OA-05` `domain_event_runtime:ownership.transfer` | high-impact | `runtime.ownership.transferred` | Refused unless the old owner has drained (`draining`, `REQ-082`) |
| `awbmsctl dead-letter list --tenant T` | `OA-06` | high-impact grant (reads `TBL-032`, `TBL-035`) | `dead-letter.listed` `[A]` | Whether listing needs the grant is open |
| `awbmsctl dead-letter replay --tenant T (--event ID \| --job ID) --idempotency-key I` | `OA-06` `domain_event_runtime:dead-letter.replay` | high-impact | `dead-letter.replayed` | One audit row per replay; a duplicate effect is prevented by `event_consumer_effects` |
| `awbmsctl principal unlock --tenant T --principal P --reason-code C` | `OA-07` `identity_access:admin.unlock` | high-impact | `identity.principal.unlocked` | Resets the lock fields only |
| `awbmsctl support-read --tenant T --table-set S --reason-code C` | `OA-08` `tenant_admin:tenant-data.support-read` | high-impact | `tenant.support-read` | The audit row is written **before** the read; the database cannot audit a `SELECT`, so pairing is a property of the tool and database logging (residual risk of `THR-063`) |
| `awbmsctl import run --wave W --tenant T` | `OA-09` `tenant_admin:tenant-data.import` | high-impact; the second person is an operator login | `tenant.import.run` | Held by the per-wave importer login of `awbms_importer`, not an operator login; `INSERT` only; refused once AWBMS owns the capability (`REQ-079`). Detail follows the migration plan and is **outline** |

`[O]` Open for the owner or operations: the provisioning and expiry of operator logins without `CREATEROLE` on a runtime role (`SO-03`); whether the idempotency scope of an operator command is the platform tenant; whether a read-only `ownership show` needs a grant; the binary name and distribution.

## 10. Events (AsyncAPI)

The AsyncAPI file lists 17 outbox events with envelope, privacy class, producing algorithm, consumers and an example each. The envelope mirrors `outbox_events` (`TBL-032`, [ERD v0.5.0](../data/AWBMS-ERD-DATA-DICTIONARY.md)): `id` (stable deduplication key), `tenantId`, `seq`, `eventName`, `schemaVersion`, `aggregateType`, `aggregateKey`, `occurredAt` (`clock_timestamp()`), `correlationId`, `causationId`, `privacyClass`, `payload`.

Delivery semantics `[D]`/`[R]` as in [`ALG-13`](AWBMS-ALGORITHM-SPECIFICATION.md#alg-13-outbox-dispatch-and-consumer-deduplication): at least once; a consumer deduplicates on `(consumer, id)` in the same transaction as its effect; dispatch is ordered by `(seq, id)` per tenant but execution is unordered, so a consumer that needs order compares `aggregateVersion` in the payload; 8 attempts with full-jitter backoff, then dead letter, replayable only by an audited operator command; payload at most 64 KiB and schema-validated at write; a secret travels sealed (class `C`) and its ciphertext is removed from the stored payload in the transaction in which the mail consumer copies it into the message row (`RR-01`), a person is an opaque reference. The events are internal: no external broker, subscription or webhook exists in v1, so the file declares no server.

| Event | Module | Class | Aggregate | Producer | Consumers | Origin |
|---|---|---|---|---|---|---|
| `identity.reset.requested` | `identity_access` | C | principal | `ALG-06`, `ALG-05` | `email.send-reset-message` | documented |
| `identity.invitation.issued` | `identity_access` | C | invitation | `ALG-06`, `ALG-05` | `email.send-invitation` | documented |
| `identity.role.granted` | `identity_access` | I | principal | `ALG-10`, `ALG-05` | `access.audit-projection` | documented |
| `identity.approver.missing` | `identity_access` | I | role | `ALG-10` | `tenant.onboarding-task` | documented |
| `tenant.status.changed` | `tenant_admin` | I | tenant | `ALG-21`, `ALG-11` | `edge.cache-purge`, `access.revocation-ledger` | documented |
| `tenant.offboarding.started` | `tenant_admin` | I | tenant | `ALG-21` | `tenant.export` | documented |
| `tenant.domain.verified` | `tenant_domain` | I | domain | `ALG-19` | `edge.cache-purge` | documented |
| `tenant.domain.deactivated` | `tenant_domain` | I | domain | `ALG-19` | `edge.cache-purge` | proposed |
| `lifecycle.request.received` | `data_lifecycle` | I | subject_request | `ALG-17` | `lifecycle.verification-mail`, `lifecycle.deadline-watch` | documented |
| `lifecycle.hold.placed` | `data_lifecycle` | I | legal_hold | `ALG-15` | `lifecycle.hold-expansion` | documented |
| `lifecycle.erasure.completed` | `data_lifecycle` | I | subject_request | `ALG-15`, `ALG-17` | `edge.cache-purge`, `search.document-removal` | documented |
| `newsletter.confirmation.requested` | `newsletter` | C | subscriber | `ALG-18` | `email.send-newsletter-confirmation` | documented |
| `newsletter.subscriber.confirmed` | `newsletter` | I | subscriber | `ALG-18` | `newsletter.consent-projection` | documented |
| `newsletter.subscriber.unsubscribed` | `newsletter` | I | subscriber | `ALG-18` | `email.cancel-queued-mail` | documented |
| `email.provider-event.received` | `email` | I | provider_event | `ALG-20` | `email.apply-suppression` | documented |
| `blog.post.published` | `blog_content` | I | blog_post | `ALG-05` | `search.index-document`, `edge.cache-purge` | proposed |
| `blog.post.unpublished` | `blog_content` | I | blog_post | `ALG-05` | `search.document-removal`, `edge.cache-purge` | proposed |

`origin: proposed` marks a name that [step 7](AWBMS-ALGORITHM-SPECIFICATION.md) implies but does not give (`F8-12`). The audit-only events (sign-in, lock, unlock, second factor, password, operator grants, purge runs) are `audit_events` rows and are listed in the file's description, not as channels.

## 11. Traceability

Each operation carries its trace in `x-awbms-trace`. The table lists the requirements that at least one operation implements and the number of operations; the requirement itself lives in the [PRD](../product/AWBMS-PRD.md).

| Requirement | Operations | Example operations |
|---|---|---|
| `REQ-001` | 1 | `getTenant` |
| `REQ-004` | 3 | `getTenant`, `listTenantStatusHistory`, `updateTenantSettings` |
| `REQ-005` | 9 | `acceptInvitation`, `changePassword`, `completePasswordReset`, `getPrincipal` … |
| `REQ-006` | 7 | `changePassword`, `completePasswordReset`, `listSessions`, `removePrincipal` … |
| `REQ-008` | 2 | `stepUp`, `verifySecondFactor` |
| `REQ-009` | 2 | `signIn`, `unlockPrincipal` |
| `REQ-010` | 1 | `signIn` |
| `REQ-011` | 1 | `signIn` |
| `REQ-012` | 5 | `accessIssueMachineCredential`, `accessListMachineCredentials`, `approveMachineCredential`, `getMachineCredential` … |
| `REQ-014` | 1 | `accessIssueMachineCredential` |
| `REQ-015` | 4 | `getOwnProfile`, `getProfile`, `updateOwnProfile`, `updateProfile` |
| `REQ-016` | 3 | `listAbacPolicies`, `listPermissions`, `replaceAbacPolicy` |
| `REQ-017` | 15 | `acceptInvitation`, `approveRoleGrant`, `createRole`, `deleteRole` … |
| `REQ-018` | 7 | `accessIssueMachineCredential`, `approveMachineCredential`, `approveRoleGrant`, `listSodRules` … |
| `REQ-019` | 3 | `getModule`, `listModules`, `setModuleEnabled` |
| `REQ-020` | 5 | `searchAuditEvents`, `updateModuleSettings`, `updateOwnProfile`, `updateProfile` … |
| `REQ-022` | 2 | `listAuthorizationDecisions`, `searchAuditEvents` |
| `REQ-023` | 1 | `listAuthorizationDecisions` |
| `REQ-024` | 2 | `requestAuditExport`, `searchAuditEvents` |
| `REQ-025` | 4 | `getModuleSettings`, `listModules`, `listPermissions`, `updateModuleSettings` |
| `REQ-026` | 1 | `setModuleEnabled` |
| `REQ-035` | 1 | `listDeadLetters` |
| `REQ-038` | 11 | `accessIssueMachineCredential`, `approveMachineCredential`, `approveRoleGrant`, `executeSubjectRequest` … |
| `REQ-040` | 1 | `getRetentionOverview` |
| `REQ-041` | 2 | `getRetentionOverview`, `listLifecycleRuns` |
| `REQ-042` | 4 | `executeSubjectRequest`, `listLegalHolds`, `placeLegalHold`, `releaseLegalHold` |
| `REQ-043` | 7 | `executeSubjectRequest`, `getSubjectRequest`, `listSubjectRequests`, `recordSubjectRequest` … |
| `REQ-045` | 7 | `analyticsCollectPreflight`, `listTenantDomains`, `newsletterConfirmPreflight`, `newsletterSubscribePreflight` … |
| `REQ-046` | 3 | `deactivateTenantDomain`, `listTenantDomains`, `registerTenantDomain` |
| `REQ-047` | 13 | `analyticsCollect`, `blogListMenus`, `blogListPosts`, `blogListTerms` … |
| `REQ-051` | 3 | `accessIssueMachineCredential`, `accessListMachineCredentials`, `introspectAuthSession` |
| `REQ-052` | 1 | `mediaResolveObjects` |
| `REQ-053` | 4 | `deleteMedia`, `listMedia`, `registerMedia`, `updateMedia` |
| `REQ-054` | 1 | `mediaPublicOrigin` |
| `REQ-055` | 10 | `createMenu`, `createPost`, `createTerm`, `createWidget` … |
| `REQ-056` | 4 | `blogListMenus`, `blogListPosts`, `blogListTerms`, `blogListWidgets` |
| `REQ-057` | 5 | `blogListPosts`, `publishPost`, `rebuildSearchIndex`, `siteSearchQuery` … |
| `REQ-058` | 4 | `listSearchQueryLog`, `rebuildSearchIndex`, `siteSearchQuery`, `updateSearchSettings` |
| `REQ-059` | 1 | `siteSearchSuggest` |
| `REQ-060` | 3 | `getSiteProfile`, `siteProfileComposedRead`, `updateSiteProfile` |
| `REQ-061` | 6 | `createSeoRedirect`, `getSeoSettings`, `listNotFoundObservations`, `listSeoRedirects` … |
| `REQ-062` | 2 | `analyticsCollect`, `getAnalyticsReport` |
| `REQ-063` | 2 | `analyticsCollect`, `getAnalyticsReport` |
| `REQ-064` | 1 | `analyticsCollect` |
| `REQ-065` | 4 | `listNewsletterSubscribers`, `newsletterConfirm`, `newsletterSubscribe`, `newsletterUnsubscribe` |
| `REQ-066` | 1 | `newsletterSubscribe` |
| `REQ-067` | 1 | `newsletterSubscribe` |
| `REQ-068` | 7 | `analyticsCollectPreflight`, `newsletterConfirm`, `newsletterConfirmPreflight`, `newsletterSubscribe` … |
| `REQ-069` | 4 | `listNewsletterSubscribers`, `newsletterConfirm`, `newsletterUnsubscribe`, `suppressNewsletterSubscriber` |
| `REQ-070` | 7 | `invitePrincipal`, `listEmailMessages`, `listEmailTemplates`, `newsletterSubscribe` … |
| `REQ-071` | 5 | `addEmailSuppression`, `listEmailMessages`, `listEmailSuppressions`, `receiveEmailProviderCallback` … |
| `REQ-085` | 7 | `executeSubjectRequest`, `getSubjectRequest`, `listSubjectRequests`, `recordSubjectRequest` … |
| `REQ-086` | 2 | `createPost`, `updatePost` |

Requirements that no operation traces (33): `REQ-002`, `REQ-003`, `REQ-007`, `REQ-013`, `REQ-021`, `REQ-027`, `REQ-028`, `REQ-029`, `REQ-030`, `REQ-031`, `REQ-032`, `REQ-033`, `REQ-034`, `REQ-036`, `REQ-037`, `REQ-039`, `REQ-044`, `REQ-048`, `REQ-049`, `REQ-050`, `REQ-072`, `REQ-073`, `REQ-074`, `REQ-075`, `REQ-076`, `REQ-077`, `REQ-078`, `REQ-079`, `REQ-080`, `REQ-081`, `REQ-082`, `REQ-083`, `REQ-084`. They are mostly platform properties (isolation, observability, migration, supply chain) and runtime properties carried by the events and by `ALG-` verification; the list is shown so that the owner can check that no behavioural requirement lacks a contract. The check is a reading, not a script `[A]`.

## 12. Assumptions and open items

| ID | Assumption or open item | Label | Settled by |
|---|---|---|---|
| `A8-01` | No OpenAPI or AsyncAPI validator exists in this repository and none was added; only the mechanical checks of [section 1](#1-purpose-scope-and-limits) were run. Whether a standard tool accepts the files is unknown | `[A]` | `VG-08` tooling at gate 9 |
| `A8-02` | The example check does not enforce `date-time` formats; `uuid` is checked only if the checker has the format installed. Examples were written by hand to be valid | `[A]` | the mock tool |
| `A8-03` | `siteProfileComposedRead` needs both `site_profile:site-profile.read` and `seo_distribution:seo.read`, because the legacy response merges the two halves | `[A]` | consumer inventory, `SC-2` |
| `A8-04` | Only the 15 consumer paths are fixed by the frozen fixture. Every other path name (`/auth/sign-in`, `/role-grants`, `/profile`, …) is a proposal and may be renamed freely until the owner approves the contract (gate 9) | `[R]` | gate 9 |
| `A8-05` | The idempotency header semantics (`Idempotent-Replayed`, `409` in flight, `422` key reuse, `400` missing key) follow the IETF HTTP API working group idempotency-key draft as the author remembers it; that draft was not re-read, so the pattern is a proposal | `[A]` | review |
| `A8-06` | **Settled by [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) point 5 (`RR-10`).** `signIn` and `verifySecondFactor` are in `B-STD` because they require the broker credential; reset request, reset completion and invitation accept are in `B-ANON` because they can be called with no credential | `[D]` | closed |
| `A8-07` | `Retry-After` is always whole seconds, never an HTTP date | `[R]` | review |
| `A8-08` | Audit operation names of the operator commands other than `operator.grant.*` (for example `tenant.provisioned`) are new; `ALG-11` says only "one row per `op_run` with the class as `operation`" | `[A]` | step 9 |
| `A8-09` | A principal that must change its password has assurance 0; the legacy introspection knew only `aal1` and `aal2`, so `aal0` is added as an additive enum value | `[A]` | `F8-08` |
| `A8-10` | A preflight `OPTIONS` answers `204` with `Access-Control-Allow-Origin` of the registered origin only when the tenant resolves; otherwise `404` with no CORS headers | `[R]` | `SC-2` |
| `A8-11` | A template of a security purpose is recognised by its `template_key`, which equals the purpose code (`password_reset`, `invitation`, `newsletter_confirmation`); the template operations are outline and carry no purpose field yet | `[A]` | wave 2 detailing of `CAP-08` |
| `A8-12` | The rule that a session needs the same broker credential is stated on the `humanSession` scheme and not as a second scheme on every human operation; a contract linter that wants it per operation would need that change | `[A]` | `VG-08` tooling |
| `SO-10` | Whether a refusal by a separation-of-duties or grantor rule may carry a coded reason to the caller. [Step 7 §2.2](AWBMS-ALGORITHM-SPECIFICATION.md#22-symbolic-outcomes) and `ALG-01.I5` say the deciding layer is not disclosed; an administrator would find the reason useful. The contract follows them | `[O]` | owner, with the privacy and security reviewers of `#63` |
| `SO-11` | The closed list of email providers for the callback path, and each provider's signature header and algorithm | `[O]` | wave 2 detailing |
| `SO-12` | Whether `status` other than `published` on a machine-credential read is refused (`FORBIDDEN`, as written) or ignored | `[O]` | `SC-2` |
| `SO-13` | Whether the rotation of a broker credential may re-bind the live sessions it issued; the literal rule of [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) point 4 ends them at the revocation of the predecessor (ERD §10.6 item 13) | `[O]` | owner, before the first consumer rotates a broker credential |

## 13. Findings on other documents

Findings were reported, not edited, in v0.1.0 and v0.1.1. Each names the document, what it says, what the contract work found, and the proposed correction. In v0.1.2 the last column records what the alignment change did with it: **applied** means the target document was edited in that change (its own change map says where); **proposed** means a revision proposal awaits an owner decision; the other columns are the record of the draft and are not edited.

| ID | Document | Finding | Proposed correction | Status (v0.1.2) |
|---|---|---|---|---|
| `F8-01` | [Validation §21.1 and §21.2](../architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md#21-api-contracts) | Name `contracts/openapi/` and `contracts/asyncapi/`; the repository already holds `contracts/legacy/` and this step used `contracts/awbms/openapi/` and `contracts/awbms/asyncapi/` | Either change the validation text to the `contracts/awbms/` layout or move the files (group B) | **Applied.** Validation §21.1 and §21.2 (and the repository tree of the layout section) name `contracts/awbms/openapi/` and `contracts/awbms/asyncapi/` (`ADR-0018` B1) |
| `F8-02` | [Step 7 §4.3](AWBMS-ALGORITHM-SPECIFICATION.md#43-secrets-keyed-hashes-and-tokens) (note A) and [`ALG-09`](AWBMS-ALGORITHM-SPECIFICATION.md#alg-09-machine-credentials) `[C]` | Say the legacy machine credential `awcmsm_…` has no tenant locator and that its carrier is open (`SO-02`). The frozen source `machine-credential-token.ts` documents `awcmsm_<32 hex = tenant uuid>_<43 characters>` | Correct the two statements; `SO-02` becomes an optional cross-check ([section 5.3](#53-tenant-carriers-so-02)). The matrix §3.3 (`MC-R`) and the ERD `hash_format` text should be re-read for the same assumption | **Applied.** [Specification](AWBMS-ALGORITHM-SPECIFICATION.md#12-changes-in-v020) §4.3 note A, `ALG-09` and `SO-02` corrected; ERD `TBL-012` text corrected; matrix `MC-R` re-read, no change |
| `F8-03` | [ERD](../data/AWBMS-ERD-DATA-DICTIONARY.md) `TBL-055` `blog_posts` | Cannot store what the consumed `blog/posts` shape returns: `visibility`, `version`, `canonicalUrl`, `metaDescription`, `seoImageMediaId`, `translationGroupId`, `scheduledAt`, `unpublishAt`, `authorByline`, structured content (`contentJson`, `bodyPortableText`, `contentText`), the term and institution links, and the status values `review` and `scheduled` (the ERD has `draft`, `published`, `archived`; one `body` with `body_format`) | Add the columns or decide to return fixed defaults; the contract keeps the legacy shape (`REQ-047`) | **Applied** in [ERD v0.4.0](../data/AWBMS-ERD-DATA-DICTIONARY.md#13-changes-in-v040) (`TBL-055`); institution links stay open (ERD §10.6 item 9) |
| `F8-04` | ERD `TBL-012`, `TBL-013` | The committed `access/machine-credentials` shape returns `tenantUserId` and `allowedWriteActions`; the ERD binds a credential to no user and shows no write-action scope | Decide the meaning of `tenantUserId` (the contract returns the issuing principal) and the shape of write scopes | **Applied** in ERD v0.4.0 (`TBL-012`: `allowed_write_actions`; `tenantUserId` is the issuing principal; `TBL-013`) |
| `F8-05` | ERD `TBL-052`, `TBL-057`, `TBL-060`, `TBL-061`, `TBL-072`, `TBL-065` | Consumed shapes need: media `width`, `height` and a public URL; terms of kinds `channel` and `topic` (the ERD allows `category`, `tag`); menu items with `linkType` and `targetId`; widgets with `position`, `title`, `bodyText` and `isActive` (the ERD has `widget_key`, `area`, `config`); a site profile with `tagline`, `copyrightNotice`, `faviconMediaId`, `whatsappNumber` and a site name; search results of any `resourceType` (the ERD allows `blog_post`) | Extend the tables or map in the contract layer; either way record it in the ERD | **Applied** in ERD v0.4.0 (`TBL-052`, `TBL-054`, `TBL-057`, `TBL-060`, `TBL-061`, `TBL-062`, `TBL-065`, `TBL-072`) |
| `F8-06` | PRD `REQ-056` | Says only **published** posts, terms, menus and widgets; the legacy widgets read returns inactive widgets and the consumer filters them `[C]` | Keep `REQ-056` and return active widgets only (shape-compatible), or amend `REQ-056` | **Proposed** as [`RVP-14`](../product/AWBMS-REVISION-PROPOSALS-2026-12-08.md#rvp-14--req-056-published-widgets-f8-06), owner choice; the contract and the ERD already return active widgets only |
| `F8-07` | PRD `REQ-045` and the legacy `analytics/collect` | The legacy body carries `tenantCode` and the tenant is resolved from it `[C]`; `REQ-045` requires resolution from the verified origin | Keep the field for shape compatibility and ignore it; record the difference in the parity plan | **Proposed** as [`RVP-15`](../product/AWBMS-REVISION-PROPOSALS-2026-12-08.md#rvp-15--req-045-the-tenant-code-of-a-legacy-beacon-f8-07), owner choice |
| `F8-08` | ERD `TBL-011` | `assurance_level` is 0 to 2; the legacy introspection has `aal1`, `aal2` | The contract adds `aal0` (additive); confirm 0 is observable | **Applied** in ERD v0.4.0 (`TBL-011`): level 0 is observable; no column change |
| `F8-09` | PRD `REQ-047` | Says the 13 consumed paths fall "in all five execution classes"; `astro-consumer.json` has **four** classes among the 13 (build-time machine read, anonymous cross-origin read, security-sensitive write, telemetry write) and a fifth, `future-consumer-contract`, for the 2 committed paths | Reword to "the four classes of the 13 consumed paths and the committed class" | **Proposed** as [`RVP-16`](../product/AWBMS-REVISION-PROPOSALS-2026-12-08.md#rvp-16--req-047-execution-classes-f8-09) |
| `F8-10` | [`ALG-10`](AWBMS-ALGORITHM-SPECIFICATION.md#alg-10-role-grant-grantor-rule-and-separation-of-duties) | The ERD has status `rejected` for a grant request and there is no algorithm or permission for rejecting; the contract adds `rejectRoleGrant` under `role.approve` | Add the reject step to `ALG-10` or drop the operation | **Applied.** `reject_role_grant` in `ALG-10` under `role.approve`; matrix `RB-14`, `SOD-01`, `AZV-43` read "approve or reject" |
| `F8-11` | [`ALG-17`](AWBMS-ALGORITHM-SPECIFICATION.md#alg-17-data-subject-requests) | Anonymous intake and proof-of-control verification have no route and no admission class; the contract adds two `EC-S` routes under `/api/v1/public/subject-requests` (outline) | Confirm the class and the path family at step 9 | **Applied.** `ALG-17` and `ALG-02` name the two routes and class `EC-S`; the path family and the class stay to be confirmed at step 9 |
| `F8-12` | `ALG-` events | Event names are scattered (`ALG-06`, `ALG-10`, `ALG-15`, `ALG-17`, `ALG-18`, `ALG-19`, `ALG-20`, `ALG-21`); `identity.role.granted`, `identity.approver.missing` and `tenant.domain.verified` appear in pseudocode only; `ALG-19` writes a deactivation event without a name; no document names the events that publication and unpublication of a post need (`REQ-057`) | Adopt the event catalogue of the AsyncAPI file (marked `proposed` where unnamed) and require module descriptors to declare them (`REQ-025`) | **Applied.** Specification §4.7 adopts the AsyncAPI file as the event catalogue; `tenant.domain.deactivated` named in `ALG-19` |
| `F8-13` | [`ALG-21`](AWBMS-ALGORITHM-SPECIFICATION.md#alg-21-tenant-status-change-and-offboarding-export) | The export is delivered by a single-use link, but `awbms_app` is denied for an `offboarding` tenant, so an AWBMS route cannot serve it; no object-store contract or endpoint is named. The contract defines no route for it | Decide whether the link is a pre-signed object-store URL (no AWBMS route) and record it | **Applied.** `ALG-21` and `ALG-17`: the link is a pre-signed object-store URL, no AWBMS route; the single download counter is open (`SO-14`) |
| `F8-14` | Step 4 §3 and the legacy corpus | The legacy API has 308 paths and 388 route files; AWBMS needs only the slices of `CAP-01`…`CAP-16`. The AWCMS bootstrap routes `setup/status` and `setup/initialize` have no AWBMS counterpart because provisioning is an operator command (`REQ-003`). The contract is therefore **not** a parity target beyond the 15 paths | State this boundary in the migration plan so that nobody reads the contract as full legacy parity | **Not applied.** No migration plan document exists yet; the boundary is stated in this row, in [section 6](#6-contract-versioning-and-compatibility-policy) and in ADR-0018, and is to be copied into the migration plan when it is written |

**Documents made stale or needing an update when this draft is approved (record of v0.1.0; see the last column for what v0.1.2 did).** `docs/README.md` (index, updated here); the "Known gaps" row of `docs/README.md` that lists contracts as absent (left unchanged, since this is a draft); validation §21.1 and §21.2 (`F8-01`); `AWBMS-ALGORITHM-SPECIFICATION.md` §4.3 and `ALG-09` (`F8-02`); the ERD (`F8-03` to `F8-05`, `F8-08`); the PRD (`REQ-047`, `REQ-056`, `F8-06`, `F8-09`).

## 14. Owner decisions required

At most four groups, each independent. Recommendation first, then the other options. The assessment uses the eleven criteria of the execution guidelines. These are proposals `[R]`; nothing is decided by this document.

### 14.1 Group A — Which mock, and where it runs (`SC-2`)

| Option | What it is |
|---|---|
| **A2 (recommended)** | A small example-replay mock written in Rust inside `crates/verification`, reading the OpenAPI examples, used first for the 15 consumer paths |
| A1 | An external, example-driven mock server (a Node-based tool) run on the CI server against the OpenAPI file |
| A3 | No mock until gate 9; the examples stay as validated documentation only |

| Criterion | A2 Rust mock | A1 external tool | A3 none |
|---|---|---|---|
| Pros and cons | One toolchain, reproducible, tied to the file by a test; costs build and upkeep | Ready quickly, rich features; a second toolchain, version churn | No cost now; `SC-2` cannot run |
| Security | No new runtime; a YAML crate enters `cargo-deny` and `cargo audit` | A large JavaScript dependency tree; the supply-chain leg has no equivalent of `cargo-deny` for it | None |
| Performance | Irrelevant (test only); runs well under the CI limit | Irrelevant; start-up cost | None |
| Maintainability | Code the project owns; breaks with the file by design | Tool upgrades and quirks outside the project | None |
| Scalability | Extends to the parity harness (`AD-26`) | Limited to what the tool does | None |
| Accessibility | n/a | n/a | n/a |
| SEO | none | none | none |
| UI/UX | Consumers see stable example responses | Same | Consumer has nothing to run against |
| Compatibility | Behaves exactly as the project defines | Fixed by the tool's reading of OpenAPI 3.1 | n/a |
| Operational complexity | Part of the workspace CI | An extra CI image and pin | None |
| Long-term | Becomes the seed of `VG-05` and `VG-08` tooling | Likely replaced once the real service exists | Delays `SC-2` and Gate 9 evidence |

`[R]` A2, staged: first the replay of the 15 consumer operations. A new YAML crate must pass the licence allow-list of [ADR-0005](../adr/0005-licence-mit-and-dependency-licence-allow-list.md); that check is `[A]` and not made here.

### 14.2 Group B — Layout and compatibility policy

| Option | What it is |
|---|---|
| **B1 (recommended)** | `contracts/awbms/openapi` and `contracts/awbms/asyncapi`; the additive-superset guarantee covers the 15 consumer paths only (the `OD-03` boundary); other paths change by contract version and changeset, announced to the consumer |
| B2 | As B1, but the guarantee covers every operation of a deployed wave (a new decision that extends the `OD-03` boundary) |
| B3 | The layout of validation §21.1 literally (`contracts/openapi`, `contracts/asyncapi`) with the B1 policy |

| Criterion | B1 | B2 | B3 |
|---|---|---|---|
| Pros and cons | Honest to the evidence (only 15 paths are frozen by a fixture); free to fix wave 1 | Safer for later consumers; freezes unvalidated names | Matches the text of §21.1; mixes AWBMS and `legacy/` conventions |
| Security | Unchanged | Slower correction of a flawed security shape | Unchanged |
| Performance | none | none | none |
| Maintainability | Small compatibility surface | Large surface to preserve | Same as B1 |
| Scalability | Scales by adding consumers | Compatibility cost grows with every operation | Same as B1 |
| Accessibility | n/a | n/a | n/a |
| SEO | none | none | none |
| UI/UX | Consumers learn what is stable | Consumers get more stability | Same as B1 |
| Compatibility | Exactly ADR-0008 and ADR-0013 | Goes beyond them; needs an ADR | Same as B1 |
| Operational complexity | One check on 15 paths | A breaking-change check on every path | Same as B1 |
| Long-term | Can be extended per consumer | Hard to loosen later | Needs a later move if a second contract family appears |

### 14.3 Group C — Error envelope and status mapping

| Option | What it is |
|---|---|
| **C1 (recommended)** | The legacy-compatible superset of [section 2.2](#22-envelope-and-error-shape) with the status mapping of [section 4](#4-mapping-of-algorithm-outcomes-to-http-and-error-codes) |
| C2 | Legacy envelope on the 15 paths, a problem-details style body (RFC 9457) on every other route |
| C3 | One new envelope for all routes; the legacy shape kept under a compatibility window (`REQ-048`) on the 15 |

| Criterion | C1 | C2 | C3 |
|---|---|---|---|
| Pros and cons | One shape; keeps consumers working; inherits the legacy `success` flag | Standard shape for new routes; two shapes in one API | Clean; migration work for the consumer |
| Security | One audited shape that cannot leak internals | Two shapes to audit | One shape, plus a window with two |
| Performance | none | none | none |
| Maintainability | One serializer | Two serializers | Two for the window, then one |
| Scalability | Additive codes | Same | Same |
| Accessibility | Coded errors support localised messages by the consumer | Same | Same |
| SEO | none | none | none |
| UI/UX | Consumers keep their handling | Different handling per area | A change for the consumer |
| Compatibility | Satisfies `REQ-047` and `REQ-049` unchanged | Satisfies both; breaks the "one envelope" of `REQ-049` | Needs a compatibility window |
| Operational complexity | Lowest | Higher | Highest during the window |
| Long-term | The `success` flag stays forever | Two shapes forever | A clean end state |

### 14.4 Group D — Limits and carriers (`SO-01`, `SO-02`, rest of `PD-19`)

`[D]` D1 was chosen in [ADR-0018](../adr/0018-step-8-contract-decisions.md); [ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md) point 5 narrows it for credential-free routes: they, and any request with no credential, use the 16 KiB anonymous limit, and the 128 KiB standard limit applies only with a credential. The table below is the record of the original options.

| Option | What it is |
|---|---|
| **D1 (recommended)** | `B-STD` 128 KiB, `B-CONTENT` 1 MiB, deadlines 5, 10 and 15 s, header limits as [section 5.2](#52-limits); the tenant header is an optional cross-check, the legacy header is an accepted alias on legacy credentials |
| D2 | Tighter: `B-STD` 64 KiB, `B-CONTENT` 512 KiB; no legacy header alias |
| D3 | Keep the numbers open until `VG-09` measures |

| Criterion | D1 | D2 | D3 |
|---|---|---|---|
| Pros and cons | Matches the legacy default; leaves room for rich posts | Smaller abuse surface; risk of refusing real posts | No guess; the contract cannot state a limit |
| Security | Bounded body and time (`REQ-028`) | Tighter bound | An unbounded class until measured |
| Performance | Bounded memory per request | Lower | Unknown |
| Maintainability | Four classes | Same | Placeholders to revisit |
| Scalability | Per-request cost bounded | Lower cost | Unknown |
| Accessibility | n/a | n/a | n/a |
| SEO | none | none | none |
| UI/UX | Editors can post long articles | May block long posts | None |
| Compatibility | Consumer unchanged | The alias removal needs a consumer change | None |
| Operational complexity | Low | Low | Revisit after `VG-09` |
| Long-term | Easy to adjust by contract version | Same | Delays the contract test for limits (`ALG-01.V2`) |

## 15. Hand-off to step 9

Step 9 (cross-spec review and Definition of Ready, owner decision) can check against this draft that:

- the 15 consumer paths and their `x-awbms-compatibility` entries match the frozen fixture, and `SC-2` has a tool decision (group A);
- every `complete` operation has a gate that can test it: `VG-05` (parity), `VG-06` and `VG-07` (the vectors `AZV-01`…`AZV-47`), `VG-08` (route set equals contract set), `VG-11` (idempotency and events) and `VG-14` (subject requests);
- the findings `F8-01` to `F8-14` are routed to their documents and the open items of [section 12](#12-assumptions-and-open-items) have an owner;
- wave 2 and the non-consumer part of wave 3 are detailed before the wave that needs them, or are explicitly accepted as outline for Definition of Ready;
- the consumer obligations are walked through with the real consumer screens (`SC-3`, `SC-4`) before step 4 is complete for each slice; `SC-6` is recorded, the walkthroughs are human activities this document does not perform.

## 16. Changes in v0.2.0

`[R]` The owner decided on 2026-12-10 ([ADR-0021](../adr/0021-decisions-on-sc-2-re-review-and-test-strategy-findings.md)) to apply its points 1 to 8, and the findings of the [security and privacy re-review](../security/AWBMS-SECURITY-PRIVACY-REREVIEW.md) with no decision pending, in one alignment change (`#134`). Both contract files moved to `0.2.0-draft`. `[D]` marks a change that an ADR point decides, `[R]` a change that applies a proposed disposition.

**Consumer paths unchanged `[F]`.** Before and after the change the OpenAPI file has 91 paths and 118 operations, the mock fixture has 118 operations, and the 15 consumer paths carry 24 operations and 166 examples; no path, method, status code, response field name or example of the 15 paths was removed or changed. The example-replay checks of `crates/verification/tests/contract_mock.rs` read the fixture and are therefore unaffected.

| Item | Status | What changed | Where |
|---|---|---|---|
| `U1` | Applied `[D]` (point 1) | `BlogContentJson` allows keys other than `blocks` (`additionalProperties: true`), with the data class, the limit, the untrusted-on-output note and `THR-047` in its description; `CO-09` covers them; the change is additive (`REQ-047`) | OpenAPI schema `BlogContentJson`, [6](#6-contract-versioning-and-compatibility-policy), [7](#7-obligations-on-the-consumer-adr-0013-group-b) |
| `RR-01` | Applied `[D]` (point 2) | `listEmailMessages` states that no response field carries a variable or a token; the AsyncAPI descriptions of `tokenCiphertext` and of the info block say that the ciphertext is removed from the stored payload once the mail consumer copied it | OpenAPI `listEmailMessages`, AsyncAPI, [10](#10-events-asyncapi) |
| `RR-02` | Applied `[D]` (point 3) | `updateEmailTemplate` requires `email:template.manage` and, for a security-purpose template, `email:template.manage-security`; it declares step-up, `CO-04` and `THR-012`; mechanism and reasons in [matrix §5.1](../security/AWBMS-AUTHORIZATION-MATRIX.md#51-permission-catalogue-proposed) | OpenAPI `updateEmailTemplate`, [3.3](#33-permission-keys-not-used-by-an-http-operation), `A8-11` |
| `RR-03` | Applied `[D]` (point 4) | `signIn` and `verifySecondFactor` declare `brokerCredential` alone (the `{}` alternative is removed); `humanSession` carries the sender constraint; `CO-05` extended; the rotation consequence is open | OpenAPI security schemes, [2.4](#24-security-schemes-per-actor-class), [7](#7-obligations-on-the-consumer-adr-0013-group-b), `A8-12`, `SO-13` |
| `RR-10` | Applied `[D]` (point 5) | `acceptInvitation`, `requestPasswordReset` and `completePasswordReset` move to `B-ANON`; a request with no credential reads at most 16 KiB; `A8-06` settled | OpenAPI `x-awbms-limits`, [5.2](#52-limits), [14.4](#144-group-d--limits-and-carriers-so-01-so-02-rest-of-pd-19) |
| `RR-06` | Applied `[D]` (point 6) | `executeSubjectRequest` states the archive rule (a contract note; the operation is outline) | OpenAPI `executeSubjectRequest` |
| `RR-15` | Applied `[D]` (point 7) | Login authentication and the suspension alert in the common rules and in the row of `tenant suspend` | [9](#9-operator-command-line-req-083) |
| `RR-04` | Applied `[R]` | A tenant mismatch is audited only for a verified credential and counted otherwise | [5.3](#53-tenant-carriers-so-02) |
| `RR-05` | Applied `[R]` | The callback note says the path MAC runs before any budget is charged | OpenAPI `receiveEmailProviderCallback` |
| `RR-11` | Applied `[R]` | `requestPasswordReset` declares the audit operation `identity.password.reset-requested`; `submitSubjectRequest` declares `lifecycle.request.received`; both responses stay neutral | OpenAPI, AsyncAPI description |
| `RR-13` | Applied `[R]` | `acceptInvitation`, `completePasswordReset` and `updateEmailTemplate` trace `THR-012`; the four preflights trace `THR-006`; `createRole`, `updateRole` and `approveRoleGrant` declare `SOD-08` | OpenAPI |
| `RR-18` | Applied `[R]` | `CollectVisitBeaconRequest.path` and `.referrer` state that a query string is stripped and only the referrer host is kept (a statement, not a new constraint, so the consumer path is unchanged) | OpenAPI schema `CollectVisitBeaconRequest` |
| (consequence) | Applied | 92 catalogue keys (80 used by an operation); `info.version` `0.2.0-draft` in both files; the mock fixture is regenerated by `scripts/contracts-extract-examples.py` | [3.3](#33-permission-keys-not-used-by-an-http-operation), [6](#6-contract-versioning-and-compatibility-policy) |

`[F]` Re-run at v0.2.0 with a one-off script kept outside the repository: both files parse as YAML; `python3 -I scripts/contracts-extract-examples.py --check` passes and the fixture is byte-identical to the one of v0.1.3 (no example changed); the operation and path counts and the 15 consumer paths are as stated above; every request and response example validates against its schema (JSON Schema 2020-12, `jsonschema` 4.10.3; 996 schema and example pairs counted per operation, shared error responses included); `BlogContentJson` accepts a key other than `blocks` and still refuses a malformed block; `signIn` and `verifySecondFactor` declare only `brokerCredential`; every operation callable with no credential is `B-ANON` or `B-NONE`; every public or pre-authentication operation has a `THR-` in its trace. The other mechanical checks of [section 1](#1-purpose-scope-and-limits) (reference counts, `date-time` formats) were not re-run, and no OpenAPI validator exists (`A8-01`).
