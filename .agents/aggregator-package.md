---
id: aggregator-package
title: Aggregator package implementation
scope: packages/cpf-utils/src/, packages/cnpj-utils/src/, packages/br-utilities/src/
triggers:
  - implementing or changing an aggregator package
  - adding a method or option to CpfUtils, CnpjUtils, or BrUtils
  - reviewing aggregator src/ structure
  - updating cpf-utils or cnpj-utils after a sub-package API change
---

# aggregator-package

Implement and maintain the three aggregator packages (`cpf-utils`, `cnpj-utils`, `br-utilities`) that bundle leaf packages into a unified API. Patterns and examples are in the [aggregator guide](../docs/aggregator-packages.md). All paths are relative to the repo root.

## Repository constraints

- Aggregator packages are **thin wrappers**: they delegate to leaf-package instances and add no new business logic.
- Aggregators depend on leaf packages via their published PyPI versions; leaf packages must not depend on aggregators (see [dependency harness](dependencies.md)).
- Aggregator specs import from the leaf-package namespaces (`from cnpj_fmt import ...`).
- Constructor components are keyword-only and accept an instance, an `*Options` instance, a `Mapping`, or `None`.
- Property setters fully re-resolve their component; default singletons are exported from `__init__.py`.
- Docstrings on the façade list every exception that the composed components can raise (see [docstring harness](docstrings.md)).

## Aggregator cascade after a leaf API change

1. Add or thread the new option through the façade constructor / method kwargs.
2. Extend the `Raises:` docstring sections for any new exceptions.
3. Add a delegation method if the leaf gains a new method.
4. Re-export any new public symbol from the aggregator's `__init__.py` and `__all__` (and, for `br-utilities`, from `cpf/__init__.py` or `cnpj/__init__.py`).
5. Update the aggregator's `README.md` options table.
6. Add a CHANGELOG entry per [changelog harness](changelogs.md), including an `Updated dependencies` group.

## Checklist

- [ ] Façade constructor accepts instance / `*Options` / `Mapping` / `None` per component (keyword-only)
- [ ] All delegation methods call component methods directly (no added logic)
- [ ] Property setters fully re-resolve their component
- [ ] Default singleton exported from `__init__.py`
- [ ] Docstrings list every `Raises:` from all composed components
- [ ] New leaf symbols re-exported through the aggregator (and `br_utils.cpf` / `br_utils.cnpj`)
- [ ] CHANGELOG entry added if public API changed
- [ ] README options table reflects component option changes
- [ ] Specs validate delegation behavior

## Package-level overrides

Before applying this harness, check whether the target package defines `packages/<pkg>/AGENTS.md` or `packages/<pkg>/.agents/`. If either exists and contradicts this file on the same topic, **follow the package-level instruction** (see [`README.md`](README.md#instruction-precedence)).

## Reference

| Concern | Canonical file |
|---------|---------------|
| Domain aggregator class | `packages/cnpj-utils/src/cnpj_utils/cnpj_utils.py` |
| Top aggregator façade | `packages/br-utilities/src/br_utils/br_utils.py` |
| Top aggregator re-exports | `packages/br-utilities/src/br_utils/__init__.py`, `cnpj/__init__.py`, `cpf/__init__.py` |
| Full guide | [Aggregator packages guide](../docs/aggregator-packages.md) |
