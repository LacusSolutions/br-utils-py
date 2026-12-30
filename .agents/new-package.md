---
id: new-package
title: Scaffold a new package
scope: packages/
triggers:
  - adding a new package to the monorepo
  - scaffolding a new cpf-*, cnpj-*, or br-* package
  - creating a new workspace member
---

# new-package

Step-by-step checklist for adding a new package to the `br-utils-py` monorepo. Adding a package is a rare, high-blast-radius operation. Follow the full steps in the [new package guide](../docs/new-package.md). All paths are relative to the repo root.

## Prerequisites

- **Developer approval is required** before adding any new package or dependency. Stop and confirm before starting. See [dependency harness](dependencies.md).
- Identify the archetype (DV / Val / Fmt / Gen / Foundation / Aggregator); it determines the `src/` layout. See [package architecture harness](package-arch.md).
- Identify the canonical sibling to clone from (table in the [new package guide](../docs/new-package.md#clone-from-table)).

## Workflow

Follow [the guide](../docs/new-package.md) for the directory structure, `pyproject.toml`, `run` script, `src/` implementation, tests, installation/verification commands, README, and CHANGELOG. Agents must not skip the developer approval prerequisite.

## Final checklist

- [ ] Directory structure matches the archetype
- [ ] `pyproject.toml`: correct `name`, dynamic version `attr`, `requires-python`, `src/` find, pytest config
- [ ] `run` script present with correct `PACKAGE_NAME`
- [ ] `src/` implemented per [package arch](package-arch.md); `__all__` + `__version__` in `__init__.py`
- [ ] `tests/` implemented per [unit tests](unit-tests.md)
- [ ] Internal `dependencies` respect dependency direction
- [ ] `python require <pkg>` succeeds
- [ ] `python run lint <pkg>` passes
- [ ] `python run test <pkg>` passes
- [ ] `python run build <pkg>` succeeds
- [ ] `README.md` and `README.pt.md` written per [readme docs](readme-docs.md)
- [ ] `CHANGELOG.md` created with initial `## 1.0.0` section per [changelogs](changelogs.md)
- [ ] New folder name added to the conventional-commit scope list in `.pre-commit-config.yaml` and root `AGENTS.md`

## Package-level overrides

Before applying this harness, check whether a package-level `AGENTS.md` or `.agents/` directory was created for this package. If so, follow it over this file for any conflicting instructions (see [`README.md`](README.md#instruction-precedence)).
