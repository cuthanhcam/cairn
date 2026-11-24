# Local storage contract demonstration

Status: runnable adapter demonstration. There is no task executor yet: this script explicitly coordinates two steps to demonstrate the IO and commit APIs.

From the repository root:

```sh
uv run python examples/storage/demo.py
```

Expected: a new run UUID, state succeeded, two succeeded tasks and two attempts. The second step reads the first step's committed artifact through TaskContext. Both outputs have identical bytes and share one content file; their metadata links remain distinct. Repeating creates another run without retries or cache reuse.

Data remains under ignored .cairn/: metadata.sqlite, artifacts/sha256/, staging/. An optional --root argument selects a different data directory; use only trusted local directories and trusted code. Staging directories may remain empty after publication; nothing is garbage-collected automatically.

Use [the local storage contract](../../docs/development/local-storage.md) for API boundaries and [ADR-0003](../../docs/architecture/decisions/0003-local-storage.md) for atomic publication and failure semantics. Do not open multiple coordinating writers or treat this demo as crash-resumable execution.
