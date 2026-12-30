# Contributor guides

Technical guides for contributors and maintainers of the `br-utils-py` monorepo. Start with [`CONTRIBUTING.md`](../CONTRIBUTING.md) for setup and workflow; use the guides below for the conventions behind each part of the repository.

| Guide | Covers |
| ----- | ------ |
| [Architecture](architecture.md) | Package archetypes, import namespaces, `src/` layout, class/options/exception patterns, dependency direction |
| [Aggregator packages](aggregator-packages.md) | `cpf-utils`, `cnpj-utils`, and `br-utilities` façade structure and delegation |
| [Domain parity](domain-parity.md) | CPF ↔ CNPJ pairing and intentional divergences |
| [Packaging](packaging.md) | `pyproject.toml` anatomy, build/clean commands, versioning, publishing |
| [Lint and format](lint-and-format.md) | Shared Ruff/Black configuration, `python run lint`, pre-commit hooks |
| [Testing](testing.md) | pytest-describe specs, file roles, style, running tests |
| [Docstrings](docstrings.md) | PEP 257 conventions, `Raises:`, attribute docstrings, cross-references |
| [Changelogs](changelogs.md) | Changelog entries, SemVer decisions, formatting, conciseness |
| [README authoring](readme-authoring.md) | Package README structure, badges, Portuguese parity, footer templates |
| [Dependencies](dependencies.md) | Dependency policy, internal direction, PyPI version constraints |
| [CI and release](ci-and-release.md) | CI matrix, release workflow, local validation commands |
| [Public API changes](public-api.md) | What counts as public API and the artifacts to update together |
| [New package](new-package.md) | Step-by-step checklist for scaffolding a new package |
