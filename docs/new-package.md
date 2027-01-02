# Scaffold a new package

Step-by-step checklist for adding a new package to the `br-utils-py` monorepo. Adding a package is a rare, high-blast-radius operation. All paths are relative to the `python/` repository root.

## Prerequisites

- **Maintainer approval is required** before adding any new package or dependency. Stop and confirm before starting. See [Dependencies](dependencies.md).
- Identify the archetype (DV / Val / Fmt / Gen / Foundation / Aggregator); it determines the `src/` layout. See [Architecture](architecture.md).
- Identify the canonical sibling to clone from (table below).

## Clone-from table

| New package type | Clone from |
| ---------------- | ---------- |
| `{domain}-fmt` | `cnpj-fmt` |
| `{domain}-val` | `cnpj-val` |
| `{domain}-gen` | `cnpj-gen` |
| `{domain}-dv` | `cnpj-dv` |
| `{domain}-utils` (aggregator) | `cnpj-utils` |
| `br-*` (multi-domain aggregator) | `br-utilities` |
| Foundation utility | `commons` |

## Step 1: Create the directory structure

The import namespace is the underscored distribution name (e.g. `cnpj-gen` → `cnpj_gen`, `br-utils-commons` → `br_utils_commons`); a top aggregator uses its own namespace (`br-utilities` → `br_utils`).

```
packages/<pkg>/
  src/<import_ns>/
    __init__.py
    <domain>_<role>.py          # main class (or <domain>_check_digits.py for DV)
    <domain>_<role>_options.py  # Val/Fmt/Gen only
    <import_ns>.py              # snake_case helper (Val/Fmt/Gen only)
    exceptions.py
    types.py
  tests/
    __init__.py
    conftest.py                 # if shared fixtures are needed
    <module>.spec.py
    exceptions.spec.py
  pyproject.toml
  run
  README.md
  README.pt.md
  CHANGELOG.md
  LICENSE
```

## Step 2: `pyproject.toml`

Copy from the sibling package of the same archetype and update all package-specific fields (`name`, `description`, `keywords`, `dependencies`, dynamic-version `attr`). Follow [Packaging](packaging.md) for the full anatomy. Confirm:

- `dynamic = ["version"]` and `[tool.setuptools.dynamic.version].attr = "<import_ns>.__version__"`.
- `requires-python = ">=3.10,<4.0"` and the Python 3.10–3.14 classifiers.
- `[tool.setuptools.packages.find].where = ["src/"]`.
- The pytest and coverage `[tool.*]` blocks copied verbatim.
- Runtime `dependencies` respect [dependency direction](dependencies.md#dependency-direction-reference).

## Step 3: `run` script

Copy the sibling's `run` script and change only the `PACKAGE_NAME` constant. It routes `lint`/`test`/`build`/`clean`/`publish` to the monorepo root `run`.

## Step 4: Implement `src/`

Follow [Architecture](architecture.md):

- Choose the archetype layout (DV / Val / Fmt / Gen / Foundation / Aggregator).
- Implement the main class with `__slots__` and `from __future__ import annotations`.
- Add custom exception classes under the shared CPF/CNPJ roots in `br_utils_commons.exceptions`, then re-export them from the package's `exceptions.py` with the same `__all__`.
- Write the snake_case helper for Val/Fmt/Gen.
- Write `types.py` (`Literal`/`TypedDict`/`TypeAlias`).
- Export the public API from `__init__.py` with sorted `__all__` and `__version__ = "0.0.0"`.
- Add docstrings per [Docstrings](docstrings.md).

## Step 5: Add `tests/`

Follow [Testing](testing.md): main class spec, options spec, helper spec, and `exceptions.spec.py`, using nested `describe_*` / `it_*`.

## Step 6: Install and verify

```bash
python require <pkg>          # install the package + its internal deps (editable)
python run lint <pkg>
python run test <pkg>
python run build <pkg>        # smoke-build the wheel/sdist
```

CI discovers the package automatically once it has a `run` script and `tests/` directory (see [CI and release](ci-and-release.md)).

## Step 7: README and CHANGELOG

- Write `README.md` and `README.pt.md` per [README authoring](readme-authoring.md).
- Create `CHANGELOG.md` with a `## 1.0.0` section (heading `# <dist-name>`) per [Changelogs](changelogs.md).

## Final checklist

- [ ] Directory structure matches the archetype
- [ ] `pyproject.toml`: correct `name`, dynamic version `attr`, `requires-python`, `src/` find, pytest config
- [ ] `run` script present with correct `PACKAGE_NAME`
- [ ] `src/` implemented per [Architecture](architecture.md); `__all__` + `__version__` in `__init__.py`
- [ ] `tests/` implemented per [Testing](testing.md)
- [ ] Internal `dependencies` respect dependency direction
- [ ] `python require <pkg>` succeeds
- [ ] `python run lint <pkg>` passes
- [ ] `python run test <pkg>` passes
- [ ] `python run build <pkg>` succeeds
- [ ] `README.md` and `README.pt.md` written
- [ ] `CHANGELOG.md` created with initial `## 1.0.0` section
- [ ] New folder name added to the conventional-commit scope list in `.pre-commit-config.yaml`
