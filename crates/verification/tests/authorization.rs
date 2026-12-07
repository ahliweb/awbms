//! Isolated authorization evidence, not production identity or policy code.

use std::{env, error::Error};

use sqlx::{PgPool, Postgres, Transaction, postgres::PgPoolOptions};

#[derive(Clone, Copy, PartialEq, Eq)]
enum Role {
    Viewer,
    Editor,
}

#[derive(Clone, Copy, PartialEq, Eq)]
enum Action {
    Read,
    Create,
    Update,
    Delete,
}

struct Actor<'a> {
    tenant: &'a str,
    id: &'a str,
    role: Role,
    region: &'a str,
    clearance: i32,
}

struct Resource<'a> {
    tenant: &'a str,
    owner: &'a str,
    region: &'a str,
    sensitivity: i32,
    blocked: bool,
}

// Synthetic trusted inputs only. Production must resolve these server-side.
fn permits(actor: Option<&Actor<'_>>, action: Action, resource: &Resource<'_>) -> bool {
    let Some(actor) = actor else {
        return false;
    };
    if actor.tenant.is_empty()
        || actor.id.is_empty()
        || actor.tenant != resource.tenant
        || resource.blocked
        || actor.region != resource.region
        || actor.clearance < resource.sensitivity
    {
        return false;
    }
    match action {
        Action::Read => true,
        Action::Create | Action::Update | Action::Delete => {
            actor.role == Role::Editor && actor.id == resource.owner
        }
    }
}

#[test]
fn rust_policy_is_default_deny_and_checks_role_and_attributes() {
    let editor = Actor {
        tenant: "tenant-a",
        id: "alice",
        role: Role::Editor,
        region: "north",
        clearance: 1,
    };
    let viewer = Actor {
        role: Role::Viewer,
        ..editor
    };
    let own = Resource {
        tenant: "tenant-a",
        owner: "alice",
        region: "north",
        sensitivity: 0,
        blocked: false,
    };
    for action in [Action::Read, Action::Create, Action::Update, Action::Delete] {
        assert!(!permits(None, action, &own));
        assert!(permits(Some(&editor), action, &own));
        assert_eq!(permits(Some(&viewer), action, &own), action == Action::Read);
    }
    for resource in [
        Resource {
            tenant: "tenant-b",
            ..own
        },
        Resource {
            region: "south",
            ..own
        },
        Resource {
            sensitivity: 2,
            ..own
        },
        Resource {
            blocked: true,
            ..own
        },
    ] {
        assert!(!permits(Some(&editor), Action::Read, &resource));
        assert!(!permits(Some(&editor), Action::Update, &resource));
    }
    let other = Resource {
        owner: "bob",
        ..own
    };
    assert!(permits(Some(&editor), Action::Read, &other));
    assert!(!permits(Some(&editor), Action::Update, &other));
    assert!(!permits(Some(&editor), Action::Delete, &other));
}

async fn begin<'a>(
    pool: &'a PgPool,
    tenant: &str,
    actor: &str,
) -> Result<Transaction<'a, Postgres>, sqlx::Error> {
    let mut tx = pool.begin().await?;
    sqlx::query(
        "SELECT set_config('app.current_tenant_id', $1, true), \
         set_config('app.current_actor_id', $2, true)",
    )
    .bind(tenant)
    .bind(actor)
    .execute(&mut *tx)
    .await?;
    Ok(tx)
}

async fn visible(tx: &mut Transaction<'_, Postgres>) -> Result<Vec<String>, sqlx::Error> {
    sqlx::query_scalar("SELECT id FROM awbms_authz_probe ORDER BY id")
        .fetch_all(&mut **tx)
        .await
}

fn assert_privilege_denial(error: &sqlx::Error) {
    assert_eq!(
        error.as_database_error().and_then(|e| e.code()).as_deref(),
        Some("42501")
    );
}

#[tokio::test]
async fn postgres_enforces_role_attributes_and_tenant_fence() -> Result<(), Box<dyn Error>> {
    let database_url = match env::var("AWBMS_TEST_DATABASE_URL") {
        Ok(value) => value,
        Err(_) if env::var("CI").as_deref() == Ok("true") => {
            return Err("required PostgreSQL verification URL missing in CI".into());
        }
        Err(_) => {
            eprintln!("local PostgreSQL authorization spike skipped: no test database URL");
            return Ok(());
        }
    };
    // A single physical connection proves context reuse on this pool.
    let pool = PgPoolOptions::new()
        .max_connections(1)
        .connect(&database_url)
        .await?;

    let (superuser, bypass, create_role): (bool, bool, bool) = sqlx::query_as(
        "SELECT rolsuper, rolbypassrls, rolcreaterole FROM pg_roles WHERE rolname = current_user",
    )
    .fetch_one(&pool)
    .await?;
    assert!(!superuser && !bypass && !create_role);
    let protected: i64 = sqlx::query_scalar(
        "SELECT count(*) FROM pg_class WHERE oid IN \
         ('awbms_authz_probe'::regclass, 'awbms_authz_membership'::regclass) \
         AND relrowsecurity AND relforcerowsecurity \
         AND pg_get_userbyid(relowner) <> current_user",
    )
    .fetch_one(&pool)
    .await?;
    assert_eq!(protected, 2);

    let mut tx = pool.begin().await?;
    assert!(visible(&mut tx).await?.is_empty());
    tx.rollback().await?;

    let mut tx = begin(&pool, "tenant-a", "alice").await?;
    assert_eq!(
        visible(&mut tx).await?,
        vec!["a-internal", "a-other", "a-own"]
    );
    let changed =
        sqlx::query("UPDATE awbms_authz_probe SET payload = 'updated' WHERE id = 'a-own'")
            .execute(&mut *tx)
            .await?;
    assert_eq!(changed.rows_affected(), 1);
    // `a-internal` is also owned by alice within her region and clearance, so it
    // stays editable; every other tenant-a row must be untouched.
    let permitted =
        sqlx::query("UPDATE awbms_authz_probe SET payload = 'updated' WHERE id = 'a-internal'")
            .execute(&mut *tx)
            .await?;
    assert_eq!(permitted.rows_affected(), 1);
    let denied = sqlx::query(
        "UPDATE awbms_authz_probe SET payload = 'denied' \
         WHERE id NOT IN ('a-own', 'a-internal')",
    )
    .execute(&mut *tx)
    .await?;
    assert_eq!(denied.rows_affected(), 0);
    let denied =
        sqlx::query("DELETE FROM awbms_authz_probe WHERE id NOT IN ('a-own', 'a-internal')")
            .execute(&mut *tx)
            .await?;
    assert_eq!(denied.rows_affected(), 0);
    let inserted = sqlx::query(
        "INSERT INTO awbms_authz_probe VALUES ('tenant-a', 'new', 'alice', 'north', 1, false, 'test')",
    )
    .execute(&mut *tx)
    .await?;
    assert_eq!(inserted.rows_affected(), 1);
    let deleted = sqlx::query("DELETE FROM awbms_authz_probe WHERE id = 'new'")
        .execute(&mut *tx)
        .await?;
    assert_eq!(deleted.rows_affected(), 1);
    tx.rollback().await?;

    let mut tx = pool.begin().await?;
    assert!(visible(&mut tx).await?.is_empty());
    tx.commit().await?;

    let mut tx = begin(&pool, "tenant-a", "bob").await?;
    assert_eq!(visible(&mut tx).await?, vec!["a-other", "a-own"]);
    let denied = sqlx::query("UPDATE awbms_authz_probe SET payload = 'denied'")
        .execute(&mut *tx)
        .await?;
    assert_eq!(denied.rows_affected(), 0);
    let denied = sqlx::query("DELETE FROM awbms_authz_probe")
        .execute(&mut *tx)
        .await?;
    assert_eq!(denied.rows_affected(), 0);
    tx.commit().await?;

    let mut tx = pool.begin().await?;
    assert!(visible(&mut tx).await?.is_empty());
    tx.rollback().await?;

    let mut tx = begin(&pool, "tenant-b", "alice").await?;
    assert!(visible(&mut tx).await?.is_empty());
    tx.rollback().await?;

    let mut tx = begin(&pool, "tenant-b", "carol").await?;
    assert_eq!(visible(&mut tx).await?, vec!["b-own"]);
    tx.rollback().await?;

    for (tenant, actor, statement) in [
        (
            "tenant-a",
            "alice",
            "INSERT INTO awbms_authz_probe VALUES ('tenant-b', 'bad', 'carol', 'north', 0, false, 'test')",
        ),
        (
            "tenant-a",
            "alice",
            "INSERT INTO awbms_authz_probe VALUES ('tenant-a', 'bad', 'alice', 'south', 0, false, 'test')",
        ),
        (
            "tenant-a",
            "alice",
            "INSERT INTO awbms_authz_probe VALUES ('tenant-a', 'bad', 'alice', 'north', 2, false, 'test')",
        ),
        (
            "tenant-a",
            "alice",
            "INSERT INTO awbms_authz_probe VALUES ('tenant-a', 'bad', 'bob', 'north', 0, false, 'test')",
        ),
        (
            "tenant-a",
            "bob",
            "INSERT INTO awbms_authz_probe VALUES ('tenant-a', 'bad', 'bob', 'north', 0, false, 'test')",
        ),
        (
            "tenant-a",
            "alice",
            "UPDATE awbms_authz_membership SET role_name = 'editor' WHERE actor_id = 'bob'",
        ),
        (
            "tenant-a",
            "alice",
            "UPDATE awbms_authz_probe SET owner_id = 'bob' WHERE id = 'a-own'",
        ),
    ] {
        let mut tx = begin(&pool, tenant, actor).await?;
        let error = sqlx::query(statement)
            .execute(&mut *tx)
            .await
            .expect_err("unauthorized mutation must be rejected");
        assert_privilege_denial(&error);
        tx.rollback().await?;
    }

    Ok(())
}
