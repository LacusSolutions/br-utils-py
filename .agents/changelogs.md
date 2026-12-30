---
id: changelogs
title: Changelog entries
scope: packages/*/CHANGELOG.md
triggers:
  - creating or editing a CHANGELOG.md entry
  - deciding whether a change needs a changelog entry
  - choosing a SemVer bump level
  - reviewing changelog entries before release
---

# changelogs

Maintain `packages/<pkg>/CHANGELOG.md` files following the rules in the [changelog guide](../docs/changelogs.md). All `git tag` and SemVer lookups must run from inside the Python subrepo (`cd python/`); the workspace root is not a Git repo.

> The workspace changelog rule and hook ([`changelog-keeper.md`](../../.agents/rules/python/changelog-keeper.md) and [`changelog-package.md`](../../.agents/rules/python/changelog-package.md)) automate this at the end of turns that touch `python/`. This harness is the tool-agnostic version of those rules; keep the two consistent.

## Repository constraints

- `packages/<pkg>/CHANGELOG.md` files are the **only** files agents create or edit in this workflow.
- Do **not** run `python run release`, `python run publish`, create GitHub Releases, or push git tags. Only the developer does that.
- Do **not** edit released sections; once tagged, history is immutable.
- Do **not** edit the top-level `# <dist-name>` heading.

## Workflow

Follow [the full workflow](../docs/changelogs.md): determine the latest released tag, inspect the top of `CHANGELOG.md`, skip dev-only changes, choose the SemVer bump, and match the section format and conciseness rules. Agent reminders:

- The heading and tag prefix use the **PyPI distribution name** (`commons` → `br-utils-commons`, `br-utilities` → `br-utilities`).
- If the top section is greater than the latest released tag, append/refine it (promote the version if a more severe change arrives) instead of creating a new one.
- Skip entries for test-only, CI, lint, dev-dependency, or other dev-only changes.
- One sentence per bullet, bold topic or commit short-SHA first, ≤ 8 bullets per version section.

## Package-level overrides

Before applying this harness, check whether the target package defines `packages/<pkg>/AGENTS.md` or `packages/<pkg>/.agents/`. If either exists and contradicts this file on the same topic, **follow the package-level instruction** (see [`README.md`](README.md#instruction-precedence)).

## Reference

| Concern | Path |
|---------|------|
| Format reference | `packages/cnpj-gen/CHANGELOG.md` |
| Aggregator format reference | `packages/br-utilities/CHANGELOG.md` |
| Full guide | [Changelog guide](../docs/changelogs.md) |
