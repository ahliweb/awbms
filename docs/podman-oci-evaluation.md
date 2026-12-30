# OCI packaging and rootless Podman evaluation

**PROPOSED; NOT_RUN.** [#159](https://github.com/ahliweb/awbms/issues/159), 2026-12-30. Git baseline dcc70c0199ba34c96fb13176fe4227265f2fde59. The canonical scripts/ci.sh and [CI roadmap](ci-cd-hybrid-roadmap.md) remain authoritative. This is a nonbinding research note, not an ADR, register amendment or new release gate. OCI packaging is not established release evidence.

| Candidate | Evidence required | Status |
| --- | --- | --- |
| Rust OCI build | pinned Rust/Cargo.lock, base digest/architecture/ABI, reproducible semantic output, no secret layers | NOT_RUN |
| Test database | disposable PostgreSQL fixture, schema/RLS/ABAC negative tests, readiness/DNS | NOT_RUN |
| Runtime | non-root identity, UID/GID, mount permissions, restrictive capabilities, limits, health/exit | NOT_RUN |
| Supply chain | digest, SBOM, signature/provenance tied to verified source SHA | NOT_RUN |
| Recovery | restart, failure exit, cleanup, independent backup/restore and rollback | NOT_RUN |

Rootless is not a sandbox: untrusted CI in disposable VM. No global alias, raw socket, privileged bypass, host or live data mutation. Keep hosted runners and approved CI gates; record engine/provider versions, artifact platform/digest, exact SHA, redacted exit/log, resource usage and cleanup. Benchmark before making performance claims. If packaging is approved, amend existing decision and gate registers through their workflow; independently review and open atomic implementation issues. No runtime or release claim here.

## References / Referensi

- [Podman CLI](https://docs.podman.io/en/latest/markdown/podman.1.html)
- [Compose provider](https://docs.podman.io/en/latest/markdown/podman-compose.1.html)
- [Podman API service](https://docs.podman.io/en/latest/markdown/podman-system-service.1.html)
- [Quadlet](https://docs.podman.io/en/latest/markdown/podman-systemd.unit.5.html)
- [OCI specification](https://github.com/opencontainers/image-spec)
- [Rootless Docker](https://docs.docker.com/engine/security/rootless/)
- [GitHub runner requirements](https://docs.github.com/en/actions/hosting-your-own-runners/managing-self-hosted-runners/about-self-hosted-runners)
