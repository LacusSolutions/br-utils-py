---
id: packaging
title: Packaging, build, and publish
scope: packages/*/pyproject.toml, scripts/build.py, scripts/publish.py, scripts/version.py
triggers:
  - editing a package pyproject.toml
  - changing build-system, setuptools config, or dynamic version
  - building, versioning, or publishing a package
  - configuring pytest or coverage in pyproject.toml
---

# packaging

Manage `pyproject.toml`, builds, versioning, and publishing for `br-utils-py` packages using the [packaging guide](../docs/packaging.md). All paths are relative to the repo root.

## Repository constraints

- Every package uses the **setuptools** build backend with `src/` layout; the build is driven by `python run build`; do not hand-roll `setup.py` or invoke `setuptools`/`build` directly.
- **Do not run `python run publish`**: publishing to PyPI is the developer's responsibility (see [CI harness](ci-release.md)).
- `[project].version` is **dynamic**, read from the package's `__version__`. Source keeps `__version__ = "0.0.0"`; the real version is injected at build time from the release version. Do not hardcode a real version in source.
- Do not commit build artifacts (`dist/`, `build/`, `*.egg-info/`). They are ignored.
- Changes to `name`, `requires-python`, or runtime `dependencies` are **public API**: coordinate through [public API harness](public-api.md) and add a CHANGELOG entry. Changes to `[tool.*]` blocks (pytest, coverage) are dev-only.

## Checklist

- [ ] `[project].name` matches the intended PyPI distribution name
- [ ] `dynamic = ["version"]` set; `[tool.setuptools.dynamic.version].attr` points at `<namespace>.__version__`
- [ ] Source `__version__` left as `"0.0.0"` (no hardcoded real version)
- [ ] `requires-python = ">=3.10,<4.0"` and matching `classifiers`
- [ ] `[tool.setuptools.packages.find].where = ["src/"]`
- [ ] Runtime `dependencies` follow [dependency harness](dependencies.md); dev tools stay in `requirements-dev.txt`
- [ ] `python run build <pkg>` succeeds; artifacts land in `dist/`
- [ ] Public-API-relevant `pyproject.toml` changes have a CHANGELOG entry

## Package-level overrides

Before applying this harness, check whether the target package defines `packages/<pkg>/AGENTS.md` or `packages/<pkg>/.agents/`. If either exists and contradicts this file on the same topic, **follow the package-level instruction** (see [`README.md`](README.md#instruction-precedence)).

## Reference

| Concern | Path |
|---------|------|
| Canonical leaf config | `packages/cnpj-gen/pyproject.toml` |
| Foundation config (namespace pkg) | `packages/commons/pyproject.toml` |
| Build implementation | `scripts/build.py` |
| Version injection | `scripts/version.py` |
| Publish implementation | `scripts/publish.py` |
| Full guide | [Packaging guide](../docs/packaging.md) |
