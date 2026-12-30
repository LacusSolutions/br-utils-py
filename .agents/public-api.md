---
id: public-api
title: Public API change coordination
scope: packages/*/src/, packages/*/tests/, packages/*/README.md, packages/*/CHANGELOG.md
triggers:
  - adding, removing, or renaming a public class or function
  - changing a function, method, or constructor signature
  - adding or changing options or defaults
  - changing __all__ or a package's exported surface
  - behavior changes visible to package consumers
  - reviewing a PR that modifies the public API
---

# public-api

This is a meta-checklist harness. When a change touches the public API of any `packages/*` package, use this file as the coordination checklist: it ties together the specialized harnesses that each govern one artifact type. The definition of a public API change, decision flow, and aggregator cascade are in the [public API guide](../docs/public-api.md). All paths are relative to the repo root.

## What counts as a public API change

A change is public-API if it affects anything a downstream PyPI consumer would observe (exports, signatures, options/defaults, exceptions, import paths, or `pyproject.toml` `dependencies`/`name`/`requires-python`). Changes that are **not** public-API: specs, CI configs, private (`_`-prefixed) helpers, `[tool.*]` config, `requirements-dev.txt`, `.gitignore`. See the [guide](../docs/public-api.md#what-counts-as-a-public-api-change) for the full list.

## Coordinated artifacts checklist

For every public API change, work through the following in order:

| # | Artifact | Harness |
|---|----------|---------|
| 1 | Source (`src/`) changes + `exceptions.py` + `types.py` + `__all__` | [package-arch](package-arch.md) |
| 2 | Docstrings on all changed/new symbols | [docstrings](docstrings.md) |
| 3 | Behavior specs | [unit-tests](unit-tests.md) |
| 4 | README update (options table, usage example) | [readme-docs](readme-docs.md) |
| 5 | CHANGELOG entry | [changelogs](changelogs.md) |
| 6 | `pyproject.toml` `dependencies` / `requires-python` (if changed) | [packaging](packaging.md), [dependencies](dependencies.md) |
| 7 | Domain parity check (if `cpf-*` / `cnpj-*`) | [domain-parity](domain-parity.md) |
| 8 | Aggregator cascade (if a sub-package changed) | [aggregator-package](aggregator-package.md) |

> There is no separate "distribution test" step; the import contract is validated by importing from the package namespace in the behavior specs plus lint. When a symbol is added/removed, update the package's `__all__` and any spec that imports it.

## Before starting

1. Identify all packages affected (direct change + any aggregator that wraps the changed package).
2. For each affected package, run through the 8-step checklist above.
3. Do not mark a task complete until every artifact step is verified or explicitly skipped with a reason.

## Checklist

- [ ] All `src/` changes implemented per [package-arch](package-arch.md)
- [ ] `__all__` updated for added/removed exports
- [ ] Docstrings updated on all changed symbols per [docstrings](docstrings.md)
- [ ] Behavior specs added or updated in `tests/`
- [ ] README updated if an option, default, or public behavior changed
- [ ] CHANGELOG entry added unless the change is entirely dev-only
- [ ] `pyproject.toml` `dependencies` / `requires-python` updated if needed
- [ ] Domain parity check done if the change is in `cpf-*` or `cnpj-*`
- [ ] Aggregator packages updated if a new symbol needs re-exporting or delegating

## Package-level overrides

Before applying this harness, check whether the target package defines `packages/<pkg>/AGENTS.md` or `packages/<pkg>/.agents/`. If either exists and contradicts this file on the same topic, **follow the package-level instruction** (see [`README.md`](README.md#instruction-precedence)).
