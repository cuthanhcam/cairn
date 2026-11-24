# ADR-0003: Local artifact publication and metadata ownership

Date: 2026-11-24. Status: implemented development baseline. Owner: cuthanhcam. Full runtime integration pending.

## Context and options

Successful metadata must not bind partial or missing artifact bytes. Task implementations need IO without owning scheduling or database state. Options include storing all bytes inside SQLite, ordinary file copying, rename-based publication, or atomic create-if-absent hard links.

## Decision

Keep bytes in a filesystem content store and state/links in SQLite. Domain ArtifactRef and StagedArtifact are frozen value contracts; TaskContext depends only on an IO protocol. One coordinator owns publication and metadata mutations. Worker-side IO can stage outputs but does not commit them.

Use atomic hard-link publication instead of the earlier proposed rename step. Hard-link creation refuses an existing destination on both Windows and Linux; it avoids accidentally overwriting immutable bytes when deduplicating. Verify staged content, create the content name, then remove staging. If content exists, verify it and retain its bytes. Require hard-link support and a shared local filesystem; do not fall back to a visible partial copy.

After publication, verify all refs and commit output links plus terminal attempt/task state in one SQLite transaction. Crashes before publication leave staging; after publication but before commit they leave orphan content with no successful binding. A crash after linking but before removing staging can leave two names for the same complete bytes. Cleanup is explicit future work.

Initialize version 1 schema within BEGIN IMMEDIATE. Reject unknown versions without modifying the database. Store media type/schema on output links, so identical bytes may be interpreted differently. Preserve attempt errors and block dependent pending nodes after failure. No retries or continued scheduling after a failed run.

## Consequences and validation

No partial committed bindings survive transaction rollback. Reverification detects missing/corrupt content before reads and downstream starts. A process outside Cairn can still corrupt/delete files; metadata state alone is not proof of current integrity. Trusted local ownership and one coordinator are caller requirements, not an OS isolation mechanism.

Hard-link/SQLite atomicity does not establish power-loss durability. No fsync policy, remote ownership, multi-process scheduler lock, crash resume or untrusted worker protocol is delivered. The adapter and [demonstration](../../../examples/storage/README.md) are groundwork for B-08, not an implemented executor.

Revisit publication for object storage/non-hard-link filesystems and ownership before multiple coordinating processes. Fault tests simulate staged corruption, missing content, a SQL transaction abort, orphan publication and failed-history persistence; full process-kill recovery remains M2.
