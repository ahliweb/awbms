# Portable CI Rust dan supply-chain artifact AWBMS

## Metadata

- Version: `v1.1.0`
- Last updated: `2026-12-12`
- Changeset: `Integrasi DevSecOps dan batas penggunaan Ansible.`
- Tipe: `referensi`

Status: usulan implementasi. Pelacak: https://github.com/ahliweb/awbms/issues/141.

## Lingkup P1

Audit stack aktual dan ADR; bila Rust berlaku, cargo fmt/clippy/test/build --locked, audit/cargo-deny, Postgres integration dan migration rehearsal; gunakan synthetic data. Isolated DB/build engine, artifact digest/SBOM/provenance/signing sesuai release, rollback dan compatibility API. Public hosted CI untuk PR tidak dipercaya; entrypoint portable, evidence exact SHA, no credential leakage. Jangan memaksakan perubahan stack dari dokumen ini.

## Kontrak dan acceptance

Review AGENTS/ADR, issue dan pipeline; gunakan entrypoint kanonik yang sama di CI lokal dan hosted. Catat dependency pin, exit status, resource profile, exact SHA, pipeline digest, test report dan artifact digest jika relevan. NOT_RUN bukan verified. Test failure/retry; check wajib SUCCESS, approval manusia sesuai kebijakan, release lock dan rollback. Tidak mengubah workflow/host/secret dalam PR docs ini. Update indeks dan changelog.

## Referensi

- [GitHub secure use](https://docs.github.com/en/actions/reference/security/secure-use)
- [NIST SSDF](https://csrc.nist.gov/pubs/sp/800/218/final)
- [SLSA](https://slsa.dev/)

## Ansible dan DevSecOps (validasi 2026-12-12)

Ansible di sisi operator untuk provisioning database/runner dan deploy artifact backend bila sesuai ADR, bukan pengganti Cargo atau migrasi kanonik. Uji API auth, permission, RLS, SQL injection, migration/restore, dependency dan Rust unsafe review bila applicable; test data sintetis, health dan rollback.

DevSecOps end-to-end: threat model/data classification, review, secret/SAST/SCA dan IaC lint sesuai ekosistem, pin dependency/toolchain, SBOM/provenance/signing sesuai artifact, negative/integration/security test, release gate dan least privilege deployment, monitoring/drift/CVE/incident/rollback. Reuse pipeline kanonik dan kontrol existing; tidak menambah scanner redundan. Jika memakai Ansible, operator memakai reviewed role/inventory dan pinned isolated EE; check mode bukan sandbox, preview credential read-only, approval bound to plan/target/digest, no free-form shell/extra-vars, no secrets from PR. Uji syntax/lint, idempotence dua run dan postcondition. Bukti exact SHA/toolchain/policy/artifact digest, NOT_RUN bukan verified. Tidak ada runtime atau deployment lewat dokumen ini.

Referensi: [Ansible check mode](https://docs.ansible.com/projects/ansible/latest/playbook_guide/playbooks_checkmode.html), [SSDF](https://csrc.nist.gov/pubs/sp/800/218/final), [SLSA](https://slsa.dev/).

## Changelog

### 2026-12-12 - v1.1.0

- Rencana DevSecOps/Ansible dan acceptance criteria.

### 2026-12-12 - v1.0.0

- Baseline roadmap; belum ada perubahan runtime.
