# Orcapod reference analysis

Status: local source inspection, not execution/performance assessment. Reviewed: 2026-11-24.

Checkout: `ref/orcapod`, commit `4da90a2e4622fd9935285af8136ae2f7da8336f0`. Upstream: [walkerlab/orcapod](https://github.com/walkerlab/orcapod). The ignored checkout is unnecessary for reading or checking maintained Cairn documents.

| Inspected source | Observation | Cairn implication |
| --- | --- | --- |
| Cargo.toml, pyproject.toml | Rust with UniFFI/maturin and Docker-related dependency | Cross-language/container boundaries have packaging costs |
| src/lib.rs | Model/store/orchestrator/graph/validation/operator/runner boundaries; binding constraints documented | Preserve responsibilities without adopting FFI prematurely |
| src/model/mod.rs | Pod/PodJob/PodResult/Pipeline identities; sorted map serialization helpers | Separate definition/invocation/result; specify canonicalization |
| src/store/mod.rs | Model save/load/list/delete trait | Keep persistence contracts independent from execution |
| README.md | Rust checks and Python smoke/agent commands | Cross-language behavior needs explicit verification if adopted |

Adopt the design questions about identity, execution, results, and storage ownership. Adapt them to Cairn's Run/TaskRun/Attempt and immutable artifacts. Defer Rust, bindings, Docker orchestration, and distributed communication until justified.

Cairn's evaluation schema is its own proposal. This inspection does not establish that upstream lacks comparable capabilities. No upstream tests, security audit, benchmarks, or parity assessment were performed, and no code was copied. Cargo.toml has an MIT-style license declaration; actual license files and notice obligations must be reviewed before any future reuse.
