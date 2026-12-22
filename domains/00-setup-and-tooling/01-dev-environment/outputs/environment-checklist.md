---
kind: reference
id: environment-checklist
title: Cairn environment checklist
lang: en
status: ready
description: Verify the checkout, locked dependencies, Python version, and isolated execution in a fresh Cairn environment.
derived_from: ["lesson:00.01"]
publish: false
---

# Cairn environment checklist

Use this checklist when setting up a fresh checkout or switching interpreters. Run
the commands from the repository root.

| Check | Command | Pass condition |
| --- | --- | --- |
| Checkout | `git rev-parse --show-toplevel` | Git reports the intended Cairn checkout. |
| Tooling | `git --version` and `uv --version` | Both commands report versions and exit successfully. |
| Locked dependencies | `uv sync --locked` | The environment syncs without a lockfile update. |
| Interpreter | `uv run --locked python --version` | The project default reports Python 3.15.x. |
| Isolation and computation | Run the smoke check below. | It reports `Environment check passed` and exits with code 0. |

```shell
uv run --locked python -c "import sys; from math import hypot; assert sys.prefix != sys.base_prefix; assert hypot(3, 4) == 5.0; print('Environment check passed')"
```

For a repeatable record, keep the checkout path, tool versions, command, exit code,
and observed result together. In PowerShell, read `$LASTEXITCODE` immediately after
the command. In a POSIX shell, use `echo $?`.
