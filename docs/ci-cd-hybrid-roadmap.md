# Portable CI Rust dan supply-chain artifact AWBMS

## Metadata

- Version: `v1.3.0`
- Last updated: `2026-12-12`
- Changeset: `Entrypoint kanonik scripts/ci.sh ada (2026-12-12): verification.yml memanggilnya; baris roadmap diperbarui. SBOM, signing, rollback, Ansible tetap belum ada.`
- Tipe: `referensi`

Status: usulan implementasi. Pelacak: https://github.com/ahliweb/awbms/issues/141.

## Lingkup P1

Audit stack aktual dan ADR; bila Rust berlaku, cargo fmt/clippy/test/build --locked, audit/cargo-deny, Postgres integration dan migration rehearsal; gunakan synthetic data. Isolated DB/build engine, artifact digest/SBOM/provenance/signing sesuai release, rollback dan compatibility API. Public hosted CI untuk PR tidak dipercaya; entrypoint portable, evidence exact SHA, no credential leakage. Jangan memaksakan perubahan stack dari dokumen ini.

## Kontrak dan acceptance

Review AGENTS/ADR, issue dan pipeline; gunakan entrypoint kanonik yang sama di CI lokal dan hosted. Catat dependency pin, exit status, resource profile, exact SHA, pipeline digest, test report dan artifact digest jika relevan. NOT_RUN bukan verified. Test failure/retry; check wajib SUCCESS, approval manusia sesuai kebijakan, release lock dan rollback. Tidak mengubah workflow/host/secret dalam PR docs ini. Update indeks dan changelog.

## Kondisi nyata (diverifikasi 2026-12-12 terhadap `main`)

Sumber: `.github/workflows/`, `tools/ci/`, `scripts/`, `docs/adr/`. Dokumen ini tidak mengubahnya.

| Pernyataan | Status | Bukti |
| --- | --- | --- |
| Stack Rust, toolchain dipin `1.98.0`, `--locked` | Ada | `verification.yml` (job `vg03-vg04`): `cargo fmt --check`, `check`, `clippy -D warnings`, `doc`, `test` (all targets dan doc), `git diff --exit-code -- Cargo.lock` |
| Integrasi Postgres dengan data sintetis | Ada | service `postgres:18.7` di `verification.yml`; kredensial CI adalah nilai uji, bukan rahasia |
| `cargo-deny` dan `cargo-audit` terpin | Ada | job `supply-chain` (`cargo-deny@0.22.0`, `cargo-audit@0.23.0`), plus jadwal mingguan RustSec |
| Leg keamanan: gitleaks terpin dan OpenGrep dengan baseline | Ada | `keamanan.yml`, `tools/ci/sast/`; audit dependensi sengaja tidak diduplikasi di sana |
| Provenance artefak bukti | Sebagian | hanya `vg01-freeze.yml` (`actions/attest-build-provenance` atas `frozen.sha256`); bukan artefak rilis backend |
| Runner | GitHub-hosted | semua job `runs-on: ubuntu-latest` atau `ubuntu-24.04`; repo publik memakai runner GitHub-hosted, tidak ada runner lokal |
| Entrypoint kanonik yang sama di CI lokal dan hosted | Ada (2026-12-12) | `scripts/ci.sh` (`toolchain`, `verify`, `supply-chain`, `live-db`, `all`); `verification.yml` memanggilnya, jadi lokal dan hosted memakai satu jalur. Workflow hanya menyisakan yang spesifik runner: checkout, service PostgreSQL, setup Bun, aksi pemasang cargo-deny/cargo-audit, dan unggah artefak. Bukti jalan lokal penuh: `NOT_RUN` (butuh PostgreSQL dan sumber `.legacy/` terpin) |
| SBOM, penandatanganan artefak rilis, rollback dan kompatibilitas API | Belum ada | tidak ada workflow rilis backend; hanya disebut sebagai syarat di dokumen arsitektur |
| Terapan Ansible | Belum ada | tidak ada playbook, role, atau inventory di repo; seluruh bagian Ansible di bawah adalah usulan |
| Bukti jalan check pada kepala PR | Dicatat per run | lihat tabel check PR; run bukan bukti runtime Ansible atau deployment |

Item acceptance di issue yang belum terpenuhi (bukti digest rilis, uji kegagalan, runbook) berstatus `NOT_RUN`, bukan terverifikasi.

## Referensi

- [GitHub secure use](https://docs.github.com/en/actions/reference/security/secure-use)
- [NIST SSDF](https://csrc.nist.gov/pubs/sp/800/218/final)
- [SLSA](https://slsa.dev/)

## Ansible dan DevSecOps (validasi 2026-12-12)

Ansible di sisi operator untuk provisioning database/runner dan deploy artifact backend bila sesuai ADR, bukan pengganti Cargo atau migrasi kanonik. Uji API auth, permission, RLS, SQL injection, migration/restore, dependency dan Rust unsafe review bila applicable; test data sintetis, health dan rollback.

DevSecOps end-to-end: threat model/data classification, review, secret/SAST/SCA dan IaC lint sesuai ekosistem, pin dependency/toolchain, SBOM/provenance/signing sesuai artifact, negative/integration/security test, release gate dan least privilege deployment, monitoring/drift/CVE/incident/rollback. Reuse pipeline kanonik dan kontrol existing; tidak menambah scanner redundan. Jika memakai Ansible, operator memakai reviewed role/inventory dan pinned isolated EE; check mode bukan sandbox, preview credential read-only, approval bound to plan/target/digest, no free-form shell/extra-vars, no secrets from PR. Uji syntax/lint, idempotence dua run dan postcondition. Bukti exact SHA/toolchain/policy/artifact digest, NOT_RUN bukan verified. Tidak ada runtime atau deployment lewat dokumen ini.

Referensi: [Ansible check mode](https://docs.ansible.com/projects/ansible/latest/playbook_guide/playbooks_checkmode.html), [SSDF](https://csrc.nist.gov/pubs/sp/800/218/final), [SLSA](https://slsa.dev/).

## Changelog

### 2026-12-12 - v1.3.0

- Entrypoint kanonik `scripts/ci.sh` ditambahkan dan dipanggil `verification.yml`; baris tabel kondisi nyata diubah dari Belum ada menjadi Ada.

### 2026-12-12 - v1.2.0

- Menambah bagian kondisi nyata terverifikasi terhadap workflow dan skrip; menandai entrypoint lokal, SBOM, signing, rollback, dan Ansible sebagai belum ada.

### 2026-12-12 - v1.1.0

- Rencana DevSecOps/Ansible dan acceptance criteria.

### 2026-12-12 - v1.0.0

- Baseline roadmap; belum ada perubahan runtime.
