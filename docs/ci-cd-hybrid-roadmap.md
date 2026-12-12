# Portable CI Rust dan supply-chain artifact AWBMS

## Metadata

- Version: `v1.0.0`
- Last updated: `2026-12-12`
- Changeset: `Rencana CI/CD portabel dan evidence.`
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

## Changelog

### 2026-12-12 - v1.0.0

- Baseline roadmap; belum ada perubahan runtime.
