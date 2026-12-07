# RBAC + ABAC + FORCE RLS verification spike

- Status: proposed isolated verification only, not a production authorization implementation.
- Date: 2026-12-08.
- Tracker: [#91](https://github.com/ahliweb/awbms/issues/91).
- Lifecycle: step 3 technical evidence input; step 6 normative matrix requires ERD and preceding steps; Gate 9 and Gate 15 remain human decisions.

The accepted [Master Blueprint](../architecture/AWBMS-MASTER-BLUEPRINT.md) already mandates default-deny role and attribute authorization, separation of duties and PostgreSQL isolation. This spike tests a small subset with synthetic identities only; it does not establish full legacy parity or change any verification gate.

## Design

Application decision: trusted actor context, action and resource attributes -> role AND tenant AND region AND clearance AND no explicit deny; mutations additionally require editor and ownership. The database independently checks membership rows and the same attributes, applies a restrictive tenant fence and per-command policies. Both tables use ENABLE and FORCE ROW LEVEL SECURITY. Runtime role has no membership mutation grants or sensitive-column update grants; tenant-owner composite FK protects linkage.

| Actor | Read | Create | Update/delete |
| --- | --- | --- | --- |
| Missing or wrong tenant | deny | deny | deny |
| Viewer | allowed rows in own region/clearance | deny | deny |
| Editor | allowed rows in own region/clearance | own, in scope | own, in scope |
| Explicitly blocked resource | deny | deny | deny |

No global admin bypass; the fixture has no global-role concept.

## Executable evidence

- [Rust integration and unit test](../../crates/verification/tests/authorization.rs)
- [Synthetic SQL fixture](../../tests/fixtures/vg04_rls.sql)
- Existing [verification workflow](../../.github/workflows/verification.yml) prepares this fixture and runs workspace tests.

Run against a disposable PostgreSQL instance only, using the existing fixture preparation and test DB environment:

```sh
psql "$ADMIN_DATABASE_URL" -f tests/fixtures/vg04_rls.sql
CI=true cargo test --workspace --test authorization --locked
cargo fmt --all --check
cargo clippy --workspace --all-targets --locked -- -D warnings
scripts/check-docs.sh
```

The database test refuses missing test URL when CI=true, and explicitly skips outside CI if no URL is set. Tests use a single pooled connection and verify empty context after rollback and commit, catalogue flags and least-privilege role, positive/negative SELECT/INSERT/UPDATE/DELETE, denied membership tampering and denied ownership modification. Rust unit vectors exercise role, owner, region, clearance, tenant and blocked status. CI status must be recorded separately; no claimed results from this document.

## Threat boundary and remaining work

Custom PostgreSQL GUCs are context carriers, not credentials. A caller capable of arbitrary SQL as the app role can change them, so FORCE RLS does not defend against complete runtime-role compromise. Bind values from authenticated server-side identity, disallow arbitrary SQL, use parameterized queries, isolate credentials and connections, and review any stronger session binding before production. No real authentication, membership revocation, policy DSL, multi-role resolution, SoD, decision audit, worker roles, session assurance or product migrations are implemented by this spike. Explicit deny in this fixture is a row attribute, not the complete future policy engine. PostgreSQL superusers and BYPASSRLS roles still bypass RLS; table owners can alter policies. Separate migration/owner/app/worker roles and catalog checks are mandatory in product design.

Production work remains tracked in #12, #13 and #22, subject to #63 review, #89 legacy delta and Gate 9. Adopt no additional policy engine until requirements and benchmark justify it. Map the eventual normative access matrix to ISO/IEC 27001 and 27002 access control, ISO/IEC 27005 risk, ISO/IEC 27701 privacy and UU 27/2022 PDP; no certification or legal compliance claimed.

References: [NIST SP 800-162](https://csrc.nist.gov/pubs/sp/800/162/upd2/final), [PostgreSQL row security](https://www.postgresql.org/docs/18/ddl-rowsecurity.html), [CREATE POLICY](https://www.postgresql.org/docs/18/sql-createpolicy.html).
