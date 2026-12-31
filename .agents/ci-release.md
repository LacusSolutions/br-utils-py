---
id: ci-release
title: CI and release awareness
scope: .github/workflows/
triggers:
  - editing CI or release workflow files
  - understanding the build and test pipeline
  - verifying local changes before claiming done
  - investigating a CI failure
---

# ci-release

This harness documents CI and release workflow expectations for agents; details live in the [CI and release guide](../docs/ci-and-release.md). Agents do **not** run releases or publish. All paths are relative to the repo root.

## Repository constraints

- **Do not run** `python run release`, `python run publish`, create GitHub Releases, or push git tags. Only the developer (via the release workflow) does that.
- CI workflow edits must stay within `.github/workflows/`.
- Do not add secrets, tokens, or credentials to workflow files.
- Before claiming any implementation task is done, validate locally with the commands below.
- Workflow file changes are dev-only and do **not** require a CHANGELOG entry.
- Edit `.github/workflows/*.yml` only when adding a job/check required by tooling, bumping a pinned action version (pinned by SHA) after developer approval, or fixing a broken step.
- Release dependencies before dependents: `commons`, `*-dv`/`*-fmt`, `*-gen`/`*-val`, domain aggregators, then `br-utilities`. The release workflow publishes one package per run and does not verify PyPI dependency availability.

## Local validation commands

Run these from the repo root before declaring any implementation task complete:

```bash
# One package — CI-equivalent
python run lint <pkg>
python run test <pkg>

# Everything
python run lint
python run test
```

If any command fails, fix the issue before marking the task done.

## Reference

| Concern | Path |
|---------|------|
| CI entry | `.github/workflows/ci.yml` |
| Reusable lint workflow | `.github/workflows/.lint.yml` |
| Reusable test workflow | `.github/workflows/.test.yml` |
| Release workflow | `.github/workflows/release.yml` |
| Subtree sync | `.github/workflows/subtrees-sync.yml` |
| CLI router | `run` (`python run lint`, `python run test`, `python run release`, …) |
| Changelog harness | [`changelogs.md`](changelogs.md) |
| Full guide | [CI and release guide](../docs/ci-and-release.md) |
