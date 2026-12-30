---
id: lint-config
title: Lint and format configuration
scope: .ruff.toml, setup.cfg, run, scripts/lint.py, .pre-commit-config.yaml
triggers:
  - changing the shared Ruff configuration
  - changing the shared Black configuration
  - modifying the lint script or run command
  - understanding how lint runs per-package vs root
  - editing pre-commit hooks
---

# lint-config

Manage the lint and format setup for `br-utils-py` packages using the [lint and format guide](../docs/lint-and-format.md). All paths are relative to the repo root.

## Repository constraints

- **Do not duplicate lint config in packages.** Shared config lives in root `.ruff.toml` and `setup.cfg`; the lint logic lives in `scripts/lint.py`. Packages invoke it via `python run lint`.
- **Do not add per-package Ruff or Black config files.** Every package shares the root config.
- Lint and format config changes are **dev-only**; they do not require a CHANGELOG entry.
- **Edit `.ruff.toml` / `setup.cfg` / `scripts/lint.py`** only when the change applies to **all** packages (e.g. adding a Ruff rule family, changing line length).
- **Add a package-level override** only when a package genuinely cannot follow the root config; document the reason alongside the package.

## Checklist

- [ ] No per-package `.ruff.toml`, `ruff.toml`, or Black config added
- [ ] `python run lint <pkg>` passes from the root
- [ ] Config change applies uniformly to all packages
- [ ] No CHANGELOG entry added for lint/format config changes

## Package-level overrides

Before applying this harness, check whether the target package defines `packages/<pkg>/AGENTS.md` or `packages/<pkg>/.agents/`. If either exists and contradicts this file on the same topic, **follow the package-level instruction** (see [`README.md`](README.md#instruction-precedence)).

## Reference

| Concern | Path |
|---------|------|
| Ruff config | `.ruff.toml` |
| Black config | `setup.cfg` |
| Lint implementation | `scripts/lint.py` |
| CLI entry | `run` (`python run lint`) |
| Git hook config | `.pre-commit-config.yaml` |
| Per-package router | `packages/<pkg>/run` |
| Full guide | [Lint and format guide](../docs/lint-and-format.md) |
