\set ON_ERROR_STOP on

DROP TABLE IF EXISTS awbms_authz_probe;
DROP TABLE IF EXISTS awbms_authz_membership;
DROP TABLE IF EXISTS awbms_vg04_probe;
DROP ROLE IF EXISTS awbms_app_vg04;

CREATE ROLE awbms_app_vg04
  LOGIN
  PASSWORD 'awbms_vg04_ci_password'
  NOSUPERUSER
  NOCREATEDB
  NOCREATEROLE
  NOINHERIT
  NOBYPASSRLS;

CREATE TABLE awbms_vg04_probe (
  id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  tenant_id text NOT NULL,
  payload text NOT NULL
);

ALTER TABLE awbms_vg04_probe ENABLE ROW LEVEL SECURITY;
ALTER TABLE awbms_vg04_probe FORCE ROW LEVEL SECURITY;

CREATE POLICY awbms_vg04_probe_tenant_isolation
  ON awbms_vg04_probe
  USING (tenant_id = current_setting('app.current_tenant_id', true))
  WITH CHECK (tenant_id = current_setting('app.current_tenant_id', true));

GRANT SELECT, INSERT, UPDATE, DELETE ON awbms_vg04_probe TO awbms_app_vg04;
GRANT USAGE, SELECT ON SEQUENCE awbms_vg04_probe_id_seq TO awbms_app_vg04;

INSERT INTO awbms_vg04_probe (tenant_id, payload)
VALUES
  ('tenant-a', 'visible-only-to-a'),
  ('tenant-b', 'visible-only-to-b');

-- Isolated authorization spike, synthetic data only. No production migration.
CREATE TABLE awbms_authz_membership (
  tenant_id text NOT NULL,
  actor_id text NOT NULL,
  role_name text NOT NULL CHECK (role_name IN ('viewer', 'editor')),
  region text NOT NULL,
  clearance integer NOT NULL CHECK (clearance BETWEEN 0 AND 2),
  PRIMARY KEY (tenant_id, actor_id)
);

CREATE TABLE awbms_authz_probe (
  tenant_id text NOT NULL,
  id text NOT NULL,
  owner_id text NOT NULL,
  region text NOT NULL,
  sensitivity integer NOT NULL CHECK (sensitivity BETWEEN 0 AND 2),
  blocked boolean NOT NULL DEFAULT false,
  payload text NOT NULL,
  PRIMARY KEY (tenant_id, id),
  FOREIGN KEY (tenant_id, owner_id)
    REFERENCES awbms_authz_membership (tenant_id, actor_id)
);

INSERT INTO awbms_authz_membership VALUES
  ('tenant-a', 'alice', 'editor', 'north', 1),
  ('tenant-a', 'bob', 'viewer', 'north', 0),
  ('tenant-b', 'carol', 'editor', 'north', 2);

INSERT INTO awbms_authz_probe VALUES
  ('tenant-a', 'a-own', 'alice', 'north', 0, false, 'synthetic'),
  ('tenant-a', 'a-other', 'bob', 'north', 0, false, 'synthetic'),
  ('tenant-a', 'a-region', 'alice', 'south', 0, false, 'synthetic'),
  ('tenant-a', 'a-sensitive', 'alice', 'north', 2, false, 'synthetic'),
  ('tenant-a', 'a-blocked', 'alice', 'north', 0, true, 'synthetic'),
  ('tenant-a', 'a-internal', 'alice', 'north', 1, false, 'synthetic'),
  ('tenant-b', 'b-own', 'carol', 'north', 0, false, 'synthetic');

ALTER TABLE awbms_authz_membership ENABLE ROW LEVEL SECURITY;
ALTER TABLE awbms_authz_membership FORCE ROW LEVEL SECURITY;
ALTER TABLE awbms_authz_probe ENABLE ROW LEVEL SECURITY;
ALTER TABLE awbms_authz_probe FORCE ROW LEVEL SECURITY;

CREATE POLICY membership_self ON awbms_authz_membership
  FOR SELECT TO awbms_app_vg04
  USING (
    tenant_id = NULLIF(current_setting('app.current_tenant_id', true), '')
    AND actor_id = NULLIF(current_setting('app.current_actor_id', true), '')
  );

-- Restrictive tenant fence cannot be widened by another permissive policy.
CREATE POLICY probe_tenant_fence ON awbms_authz_probe AS RESTRICTIVE
  FOR ALL TO awbms_app_vg04
  USING (tenant_id = NULLIF(current_setting('app.current_tenant_id', true), ''))
  WITH CHECK (tenant_id = NULLIF(current_setting('app.current_tenant_id', true), ''));

CREATE POLICY probe_read ON awbms_authz_probe
  FOR SELECT TO awbms_app_vg04
  USING (
    NOT blocked AND EXISTS (
      SELECT 1 FROM awbms_authz_membership m
      WHERE m.tenant_id = awbms_authz_probe.tenant_id
        AND m.role_name IN ('viewer', 'editor')
        AND m.region = awbms_authz_probe.region
        AND m.clearance >= awbms_authz_probe.sensitivity
    )
  );

CREATE POLICY probe_create ON awbms_authz_probe
  FOR INSERT TO awbms_app_vg04
  WITH CHECK (
    NOT blocked AND EXISTS (
      SELECT 1 FROM awbms_authz_membership m
      WHERE m.tenant_id = awbms_authz_probe.tenant_id
        AND m.role_name = 'editor'
        AND m.actor_id = awbms_authz_probe.owner_id
        AND m.region = awbms_authz_probe.region
        AND m.clearance >= awbms_authz_probe.sensitivity
    )
  );

CREATE POLICY probe_update ON awbms_authz_probe
  FOR UPDATE TO awbms_app_vg04
  USING (
    NOT blocked AND EXISTS (
      SELECT 1 FROM awbms_authz_membership m
      WHERE m.tenant_id = awbms_authz_probe.tenant_id
        AND m.role_name = 'editor'
        AND m.actor_id = awbms_authz_probe.owner_id
        AND m.region = awbms_authz_probe.region
        AND m.clearance >= awbms_authz_probe.sensitivity
    )
  )
  WITH CHECK (
    NOT blocked AND EXISTS (
      SELECT 1 FROM awbms_authz_membership m
      WHERE m.tenant_id = awbms_authz_probe.tenant_id
        AND m.role_name = 'editor'
        AND m.actor_id = awbms_authz_probe.owner_id
        AND m.region = awbms_authz_probe.region
        AND m.clearance >= awbms_authz_probe.sensitivity
    )
  );

CREATE POLICY probe_delete ON awbms_authz_probe
  FOR DELETE TO awbms_app_vg04
  USING (
    NOT blocked AND EXISTS (
      SELECT 1 FROM awbms_authz_membership m
      WHERE m.tenant_id = awbms_authz_probe.tenant_id
        AND m.role_name = 'editor'
        AND m.actor_id = awbms_authz_probe.owner_id
        AND m.region = awbms_authz_probe.region
        AND m.clearance >= awbms_authz_probe.sensitivity
    )
  );

REVOKE ALL ON awbms_authz_membership, awbms_authz_probe FROM PUBLIC;
GRANT SELECT ON awbms_authz_membership TO awbms_app_vg04;
GRANT SELECT, INSERT, DELETE ON awbms_authz_probe TO awbms_app_vg04;
GRANT UPDATE (payload) ON awbms_authz_probe TO awbms_app_vg04;
