---
id: dependencies
title: Dependency policy
scope: packages/*/pyproject.toml, requirements-dev.txt
triggers:
  - adding a new PyPI dependency
  - adding a dev dependency or changing requirements-dev.txt
  - changing runtime dependency constraints
  - deciding whether a dependency is allowed
  - exploring the internal dependency graph
  - identifying downstream packages affected by a dep change
---

# dependencies

Manage dependencies in the `br-utils-py` monorepo following the policy in the [dependency guide](../docs/dependencies.md). All paths are relative to the repo root.

## Repository constraints

### Hard rules

- **Always ask the developer** before adding any new runtime or dev dependency to any package or the root. Do not assume approval is implied by any task description.
- Follow the strict **dependency direction**: upstream packages must not depend on downstream ones:

```
commons → {cpf,cnpj}-dv → {cpf,cnpj}-{fmt,gen,val} → {cpf,cnpj}-utils → br-utilities
```

Reverse edges (e.g. `commons` importing from `cnpj-fmt`) are forbidden.

- Shared dev tooling lives in the root `requirements-dev.txt`; do not add per-package dev dependencies. Each package's `pyproject.toml` `dependencies` lists only its **runtime** deps.
- Internal dependencies reference **published PyPI versions**, not path/editable references. (The `python require` helper installs them editable locally, but the declared constraint targets the published distribution.)

### When developer approval is NOT needed

Bumping an **already-declared internal dependency** to a new published range that mirrors what a sibling package uses (e.g. raising `cnpj-dv>=2.0.0,<2.1.0` to `>=2.1.0,<2.2.0` across packages) is safe to replicate without explicit approval. Verify the existing declaration before updating.

## Before changing dependencies

1. Check the target package `pyproject.toml` `[project].dependencies`.
2. Check `requirements-dev.txt` to confirm shared dev tooling is not already available.
3. Identify downstream packages affected by an internal dep bump.
4. Confirm the proposed edge respects the dependency direction in the [dependency guide](../docs/dependencies.md#dependency-direction-reference).
5. If approval is needed, stop and ask; do not speculatively add the dependency.

## Version constraints and inspection

Follow the [PyPI versioning conventions](../docs/dependencies.md#internal-dependencies-pypi-versioning) and inspect the internal graph with `scripts/discover.py` / `python require <pkg>` as described in the [guide](../docs/dependencies.md#inspecting-internal-dependencies).

## Changelog

Adding or bumping a runtime constraint in `[project].dependencies` is user-facing and requires a CHANGELOG entry (see [changelog harness](changelogs.md)). Changing `requirements-dev.txt` or `[tool.*]`/dev-only config does not.

## Package-level overrides

Before applying this harness, check whether the target package defines `packages/<pkg>/AGENTS.md` or `packages/<pkg>/.agents/`. If either exists and contradicts this file on the same topic, **follow the package-level instruction** (see [`README.md`](README.md#instruction-precedence)).

## Reference

| Concern | Path |
|---------|------|
| Internal dependency resolver | `scripts/discover.py` |
| Dependency closure install | `python require [pkg]` |
| Root dev tooling | `requirements-dev.txt` |
| Package runtime deps | `packages/<pkg>/pyproject.toml` `[project].dependencies` |
| Full guide | [Dependency guide](../docs/dependencies.md) |
