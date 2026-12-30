---
id: readme-docs
title: Package README authoring
scope: packages/*/README.md, packages/*/README.pt.md
triggers:
  - creating or updating a package README
  - rewriting or reviewing README.md or README.pt.md
  - editing the root Python repository README
  - PyPI or package documentation
  - translating README to Portuguese (README.pt.md)
---

# readme-docs

Author and maintain `README.md` files under `packages/<pkg>/` following the conventions in the [README authoring guide](../docs/readme-authoring.md). All paths are relative to the repo root.

## Repository constraints

### Root README

The root `README.md` at `python/README.md` documents the `br-utilities` project. Edit it directly.

### Portuguese parity

English `README.md` is the source of truth for structure and content. Any change to a package's `README.md` must be reflected in that package's `README.pt.md` (faithful translation), **except** the English-only elements listed below. Most packages have both; `commons` (foundation) has English only.

**Omit from `README.pt.md` (English `README.md` only):**

- The **badges row** (PyPI / CI / license shields). Keep the cover image (and the foundation H1 title) and optional callouts.
- The **`## Python Support`** section (and its Portuguese heading `## Suporte a Python`). Do not translate or recreate the Python version badge table in Portuguese docs.

### Changelog links

Package `CHANGELOG.md` files are edited manually. READMEs link to the changelog in the footer only (`See [CHANGELOG](./CHANGELOG.md) …`). Do not recap changelog content in the README.

### Package-level overrides

Before applying this harness, check whether the target package defines `packages/<pkg>/AGENTS.md` or `packages/<pkg>/.agents/`. If either exists and contradicts this file, **follow the package-level instruction** (see [`README.md`](README.md#instruction-precedence)).

## Before writing

1. Check for `packages/<pkg>/AGENTS.md` and `packages/<pkg>/.agents/`; apply overrides when present.
2. Read `packages/<pkg>/pyproject.toml` for the PyPI name and description.
3. Read `src/` (and `__all__`) to list public classes, functions, constants, and types accurately.
4. Skim specs in `tests/` for realistic examples.
5. Identify the **package archetype**; section depth depends on it.
6. Check the counterpart package in the other domain (e.g. `cnpj-gen` when documenting `cpf-gen`).

## Workflow checklist

- [ ] Archetype identified (foundation / single-purpose / aggregator)
- [ ] PyPI name matches `pyproject.toml` `[project].name`
- [ ] All public exports documented under `## API` (mirror `__all__`)
- [ ] Python Support versions match `requires-python`
- [ ] Installation shows `pip install <pypi-name>`
- [ ] Quick Start shows the import + realistic output
- [ ] Options table defaults match source `DEFAULT_*` constants
- [ ] Error behavior (raise vs `on_fail`) is explicit
- [ ] Leaf README links present (aggregators)
- [ ] CHANGELOG footer links to `./CHANGELOG.md`
- [ ] `README.pt.md` present (except `commons`) and updated when `README.md` changes
- [ ] `README.pt.md` omits badges row and `## Suporte a Python`
- [ ] Footer boilerplate unchanged

## Reference packages

| Archetype | Canonical example |
|-----------|-------------------|
| Formatter | `packages/cnpj-fmt/README.md` |
| Validator | `packages/cnpj-val/README.md` |
| Generator | `packages/cnpj-gen/README.md` |
| Check digits | `packages/cnpj-dv/README.md` |
| Domain aggregator | `packages/cnpj-utils/README.md` |
| Top-level aggregator | `packages/br-utilities/README.md` |

Templates, section order, badges, and footer boilerplate: [README authoring guide](../docs/readme-authoring.md).
