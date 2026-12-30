---
id: unit-tests
title: Package unit tests
scope: packages/*/tests/
triggers:
  - writing or updating unit tests
  - adding test coverage for new behavior
  - fixing failing tests
  - reviewing test changes
  - running package tests
---

# unit-tests

Write and maintain specs under `packages/<pkg>/tests/` using the conventions in the [testing guide](../docs/testing.md). All paths are relative to the repo root.

## Repository constraints

### Runner and style

Tests use **pytest** with **pytest-describe** for BDD-style nesting. Do not add other test frameworks (unittest classes, nose, etc.).

### Location and naming

- Specs live in `tests/` at the package root (never under `src/`).
- Files use the `.spec.py` suffix and are named after the unit under test.
- Specs are organized by behavior, not as a 1:1 mirror of `src/`.
- A `tests/__init__.py` and `tests/conftest.py` may be present for shared fixtures/helpers.

### Imports

- Import from the installed package namespace (e.g. `from cnpj_gen import CnpjGenerator, CnpjGeneratorOptions`). Packages are installed editable via `python require`, so import by distribution namespace, not relative `../src` paths.
- Aggregator specs import from their sub-package namespaces (`from cnpj_fmt import ...`).

### Lint

Specs are linted with the package's other sources by `python run lint`. `tests/**/*.py` has the `ARG` (unused-argument) Ruff rule relaxed. Follow existing patterns in sibling spec files.

### Changelog

Test-only changes are **dev-only**; do not add a changelog entry for spec edits, coverage tooling, or test refactors with no user-facing change.

### Package-level overrides

Before applying this harness, check whether the target package defines `packages/<pkg>/AGENTS.md` or `packages/<pkg>/.agents/`. If either exists and contradicts this file, **follow the package-level instruction** (see [`README.md`](README.md#instruction-precedence)).

## Before writing tests

1. Check for `packages/<pkg>/AGENTS.md` and `packages/<pkg>/.agents/`; apply overrides when present.
2. Read the source file(s) under test and list public behaviors, options, and error paths.
3. Skim existing specs in `packages/<pkg>/tests/`; match structure, naming, and assertion style.
4. Identify the **package archetype** and only create or extend the spec files that archetype uses (see the [testing guide](../docs/testing.md#package-archetypes)).

## Checklist for agents

- [ ] New behavior has at least one focused `it_*` in the appropriate `*.spec.py`.
- [ ] Error paths covered: type errors (`raise`), value failures (`raise`), length failures (`on_fail`), invalid options.
- [ ] Options spec covers defaults and all validation branches.
- [ ] `exceptions.spec.py` verifies inheritance chain, message, and structured attributes.
- [ ] Style matches siblings: nested `describe_*` / `it_*`, imports from the package namespace.
- [ ] `python run test <pkg>` passes.
- [ ] No new test frameworks or dependencies without developer approval.

## Running tests

| Goal | Command |
|------|---------|
| All packages | `python run test` |
| Single package | `python run test cnpj-gen` |
| Quiet / verbose | `python run test -q cnpj-gen` / `python run test -v cnpj-gen` |
| Watch mode | `python run test -w cnpj-gen` |

Full conventions, examples, and error-testing patterns: [Testing guide](../docs/testing.md).
