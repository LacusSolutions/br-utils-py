---
id: docstrings
title: Docstring conventions
scope: packages/*/src/**/*.py
triggers:
  - adding or updating docstrings
  - documenting a new class, function, method, or constant
  - reviewing docstrings on a changed API
  - adding Raises, Args, or Returns sections
---

# docstrings

Write and maintain docstrings for all exported and internal API symbols across `br-utils-py` packages following the [docstring guide](../docs/docstrings.md). All paths are relative to the repo root.

## Repository constraints

- **All public symbols get docstrings**: modules, exported classes, methods, functions, constants, and exception classes.
- Follow **PEP 257**. Use one-line summaries where sufficient; multi-line docstrings with a summary line, blank line, then body.
- Do **not** narrate implementation steps or restate what the code obviously does. Document intent, behavior, constraints, and what can go wrong.
- Tone: concise and user-facing, as if writing PyPI package documentation.
- Follow the reference implementations: `packages/cnpj-gen/src/cnpj_gen/cnpj_generator.py`, `cnpj_generator_options.py`, `types.py`, and `packages/commons/src/br_utils_commons/exceptions.py`.

## Before writing docstrings

1. Read the symbol's source and any related options and exceptions modules.
2. Identify: what it does, what can go wrong (exceptions raised or `on_fail` invoked), what options control behavior.
3. Skim docstrings in sibling modules in the same package; match style and verbosity.

## Checklist

- [ ] Every source module has a module docstring
- [ ] Every exported class, method, and function has a docstring
- [ ] `Raises:` lists every propagating exception with concrete class name + trigger
- [ ] `on_fail`-based failures (Fmt / Val) are mentioned where relevant
- [ ] Constants and `DEFAULT_*` values have attribute docstrings
- [ ] `Literal` / `TypedDict` / `TypeAlias` definitions documented
- [ ] Identifiers use double-backtick reST style; cross-refs use `:class:` / `:meth:` / `:data:`
- [ ] No narration of obvious code

## Package-level overrides

Before applying this harness, check whether the target package defines `packages/<pkg>/AGENTS.md` or `packages/<pkg>/.agents/`. If either exists and contradicts this file on the same topic, **follow the package-level instruction** (see [`README.md`](README.md#instruction-precedence)).

## Reference

| Concern | Canonical example |
|---------|-------------------|
| Class + method docstrings | `packages/cnpj-gen/src/cnpj_gen/cnpj_generator.py` |
| Options class with attribute docstrings | `packages/cnpj-gen/src/cnpj_gen/cnpj_generator_options.py` |
| Exception hierarchy docstrings | `packages/commons/src/br_utils_commons/exceptions.py` |
| Type aliases + TypedDict | `packages/cnpj-gen/src/cnpj_gen/types.py` |
| Doctest examples | `packages/commons/src/br_utils_commons/describe_type.py` |
| Full guide | [Docstring guide](../docs/docstrings.md) |
