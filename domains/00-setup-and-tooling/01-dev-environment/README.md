---
kind: lesson
id: "00.01"
title: Development environment
lang: en
status: ready
description: Verify Git, uv, and the selected Python interpreter, then record a reproducible smoke check.
domain_id: "00"
target_depth: L3
prerequisites: []
tags: [setup, python, reproducibility]
---

# Development environment

[Tiếng Việt](README.vi.md)

## Learning outcomes

- Identify the checkout root and the interpreter used by Cairn.
- Set up the locked environment and reproduce a small computation inside it.
- Explain what the Python version selector and dependency lockfile each control.

## Run the checks

Open a terminal at the repository root, which contains [`.python-version`](../../../.python-version) and [`uv.lock`](../../../uv.lock). Use the installed Git and uv.

```shell
git --version
uv --version
git rev-parse --show-toplevel
uv sync --locked
uv run --locked python --version
uv run --locked python -c "import sys; from math import hypot; assert sys.prefix != sys.base_prefix; assert hypot(3, 4) == 5.0; print('Environment check passed')"
```

Expect Git to identify this checkout, Python to report `3.15.x`, and the final command to print `Environment check passed`. In PowerShell, run `$LASTEXITCODE` immediately after the final command to verify exit code `0`. In a POSIX shell, use `echo $?`.

`.python-version` selects the default Python version for the repository. `uv.lock` records resolved package versions. `uv sync --locked` prepares the environment from that lockfile and reports an error when it needs to change. Check the current directory and the error message before changing configuration.

## Reference output

Use the [environment checklist](outputs/environment-checklist.md) when verifying a fresh checkout or a different interpreter.

## Completion evidence

Record the repository root, Python and uv versions, smoke-check command, result, and exit code. Explain why two checkouts can use the same dependency versions even if the Python patch release differs. Predict the result of `hypot(5, 12)` before changing and rerunning the check.

Continue to [01.01 Linear algebra intuition](../../01-math-foundations/01-linear-algebra-intuition/README.md) after verifying the setup.
