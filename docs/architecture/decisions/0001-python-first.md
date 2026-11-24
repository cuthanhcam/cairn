# ADR-0001: Python-first local framework

Date: 2026-11-24. Status: Proposed. Owner: cuthanhcam. Implementation: none.

## Context

Cairn targets computational workflows, traceability, and evaluation. The maintainer can use Python, .NET, and Rust, but no workload measurements or validated remote requirements justify all three immediately. The original foundation ADR was also proposed.

## Options

1. Python SDK and runtime in one package.
2. Python SDK with .NET coordinator immediately.
3. Python SDK with Rust engine immediately.

## Proposed decision

Choose option 1, sequential local execution, SQLite metadata, and filesystem artifacts. Keep executor/storage/serialization boundaries explicit. Evaluation has a specialized result schema but shares task execution and remains optional.

## Consequences

Fewer deployment/serialization boundaries support discovery. Accept single-machine coordination. Do not promise distributed recovery, untrusted execution, exactly-once effects, or performance leadership. Versioned manifests and importable entrypoints preserve an expansion route.

.NET is an optional future control plane; Rust needs profiling. Do not create empty language projects to reserve these choices.

## Review and revisit

Review after user discovery and M0 IO/version spikes. Supersede if shared runs are required, contention is measured, hashing/serialization dominates runtime, or .NET task users become primary. Record actual acceptance evidence; do not silently promote Proposed to Accepted.
