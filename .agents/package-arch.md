---
id: package-arch
title: Package implementation architecture
scope: packages/*/src/**/*.py
triggers:
  - implementing or changing package source code
  - adding a new class, exception, or option
  - designing or reviewing src/ layout
  - adding error handling (raising vs on_fail)
  - changing or adding snake_case helper functions
  - working on the exceptions or types modules
---

# package-arch

Follow the repeatable implementation architecture in the [architecture guide](../docs/architecture.md) when adding or changing source code in any `packages/*` package. All paths are relative to the repo root.

## Single generation

The Python monorepo has **one current generation**: CPF and CNPJ are symmetric modern implementations. There is no legacy pattern to avoid. Use the CNPJ packages as the canonical reference for every archetype.

## Repository constraints

- Source must live under `src/<import_namespace>/`; specs live under `tests/` (not under `src/`).
- Public API is exported from `__init__.py` with a sorted `__all__` and `__version__ = "0.0.0"`.
- Use type hints and `from __future__ import annotations`; guard type-only imports under `TYPE_CHECKING`.
- Options are classes with property setters (not dataclasses); defaults are `DEFAULT_*` constants with attribute docstrings.
- Upstream packages must not import downstream ones (see [dependency direction](../docs/architecture.md#dependency-direction)).

## Checklist

- [ ] `src/<ns>/` layout matches the archetype (DV / Val / Fmt / Gen / Foundation / Aggregator)
- [ ] `from __future__ import annotations` at the top; type-only imports under `TYPE_CHECKING`
- [ ] Public API exported from `__init__.py` with sorted `__all__` and `__version__ = "0.0.0"`
- [ ] `__slots__` on service classes with fixed attributes
- [ ] snake_case helper present for Val/Fmt/Gen; class is the primary entry point for DV
- [ ] Options are classes with property setters (not dataclasses); defaults as `DEFAULT_*` constants
- [ ] Type errors raise `*TypeError`; value failures raise `*Exception`; length/normalization failures use `on_fail`
- [ ] `exceptions.py` re-exports exception classes defined in `br_utils_commons.exceptions` with structured attributes
- [ ] `types.py` holds `Literal`/`TypedDict`/`TypeAlias` definitions
- [ ] Docstrings on all exported symbols per [docstring harness](docstrings.md)
- [ ] Tests per [unit-test harness](unit-tests.md)

## Package-level overrides

Before applying this harness, check whether the target package defines `packages/<pkg>/AGENTS.md` or `packages/<pkg>/.agents/`. If either exists and contradicts this file on the same topic, **follow the package-level instruction** (see [`README.md`](README.md#instruction-precedence)).

## Reference

| Archetype | Canonical package |
|-----------|------------------|
| DV | `cnpj-dv` |
| Fmt | `cnpj-fmt` |
| Val | `cnpj-val` |
| Gen | `cnpj-gen` |
| Foundation | `commons` |
| Aggregator | `cnpj-utils` |
| Top aggregator | `br-utilities` |

Full layout, patterns, and examples: [Architecture guide](../docs/architecture.md).
