---
id: domain-parity
title: CPF ↔ CNPJ domain parity
scope: packages/cpf-*/src/, packages/cnpj-*/src/
triggers:
  - porting a CPF feature to CNPJ (or vice versa)
  - reviewing a PR that touches cpf-* and cnpj-* symmetrically
  - checking whether a CNPJ counterpart exists for a CPF change
  - deciding whether a divergence is intentional
---

# domain-parity

Use this harness when a change touches CPF packages and you need to determine whether the symmetric CNPJ package requires the same change, or vice versa. Pairing, intentional divergences, and comparison paths are documented in the [domain parity guide](../docs/domain-parity.md). All paths are relative to the repo root.

## Repository constraints

- **Same generation.** CPF and CNPJ packages in Python both use options classes with property setters, full exception hierarchies, and `pytest-describe` specs. There is no migration asymmetry; parity is the default expectation.
- **Always check the counterpart.** When you change a `cpf-*` package, verify whether the `cnpj-*` counterpart needs the same change (and vice versa).
- Do **not** silently skip the counterpart: either apply the symmetric change or document why it doesn't apply.
- Intentional divergences are cataloged in the [guide](../docs/domain-parity.md#intentional-divergences-not-bugs); they are not bugs.

## Parity workflow

1. Identify the counterpart from the pairing table in the [guide](../docs/domain-parity.md#package-pairing).
2. Check if the same issue or feature applies to the counterpart (same archetype, same `src/` structure per [architecture guide](../docs/architecture.md)).
3. If parity applies → open or note a corresponding change for the counterpart.
4. If divergence is intentional → no action needed; note it in the CHANGELOG body if user-visible.
5. If unsure → ask the developer.

## Symmetry checklist

- [ ] Same change in the main class if logic is symmetric
- [ ] Same change in the options class if a new option is added (respecting divergences)
- [ ] Same new exception class in `br_utils_commons.exceptions`, re-exported from the package `exceptions.py`, if a new failure case is introduced
- [ ] Same `Raises:` section in docstrings per [docstring harness](docstrings.md)
- [ ] Same spec cases per [unit-test harness](unit-tests.md)
- [ ] Both packages in the CHANGELOG entries if user-facing per [changelog harness](changelogs.md)
- [ ] Both READMEs updated per [README harness](readme-docs.md) if options or defaults change

## Package-level overrides

Before applying this harness, check whether the target package defines `packages/<pkg>/AGENTS.md` or `packages/<pkg>/.agents/`. If either exists and contradicts this file on the same topic, **follow the package-level instruction** (see [`README.md`](README.md#instruction-precedence)).
