# Governance

## Truth hierarchy

Highest wins:

1. The code on `main`.
2. CI: the checks `main` requires ([`pr-and-ci.md`](./pr-and-ci.md#ci)).
3. `CODEOWNERS` (none: Antonio reviews everything).
4. These pages.
5. [`AGENTS.md`](../../AGENTS.md) and the [code standard](./code-standard.md).
6. Tool layers: [`CLAUDE.md`](../../CLAUDE.md) and any other.

A contradiction is a bug in the lower source: stop and ask, or fix the lower one in its own change.

## Protected paths

Read freely; change only when the task asks for it.

| Path | Why |
| ---- | --- |
| [`requirements.txt`](../../requirements.txt) | What every project using Ventools installs. A new runtime dependency needs Antonio's yes (rule 12). |
| [`init_project.bat`](../../init_project.bat), [`submodule_manager.py`](../../submodule_manager.py) | They run in other projects' folders: they reset venvs and check out submodule branches there. |
| [`checks.yml`](../../.github/workflows/checks.yml), [`check_limits.py`](../../.github/scripts/check_limits.py), [`pyproject.toml`](../../pyproject.toml), [`.jscpd.json`](../../.jscpd.json), [`Makefile`](../../Makefile), [`requirements-dev.txt`](../../requirements-dev.txt) | The quality gate: its limits only get stricter ([`pr-and-ci.md`](./pr-and-ci.md#baselines)). |
| [`LICENSE`](../../LICENSE) | MIT; never change it. |
| [`code-standard.md`](./code-standard.md) | A change to a rule is a pull request of its own. |

The rules of `main` live in the repository settings, not in a file. Only Antonio changes them.

## What an agent may do without asking

- Change the modules and these docs within the scope of the task, keeping every public name and signature.
- Add tests that act on nothing real ([`testing.md`](./testing.md)).
- Add or tighten a quality check in CI.

## What an agent must ask about first

- Merging anything: Antonio merges every pull request by hand.
- A change to the public API: a module, function, class or argument renamed or removed, a changed default or
  return value, a different exception a caller may catch.
- Deleting a file, a function, a dependency or a configuration.
- A new runtime dependency, a new top-level folder or package.
- Permissions, tokens and secrets: workflow `permissions:`, repository secrets.
- Running anything that acts for real: sending an email, writing to the keyring, opening a Bloomberg session,
  moving the mouse.

## Security

The repository is public. A security problem or a way to lose money (a leaked secret, a wrong rate or amount) is
never described in a pull request, an issue or a comment: tell Antonio privately. He decides how it lands.

## Meta-update map

Update the page in the same pull request as the change that makes it stale.

| When the change | Update |
| --------------- | ------ |
| adds, moves, renames or splits a module | the layout in [`AGENTS.md`](../../AGENTS.md) |
| changes where a kind of code goes or which way imports point | [`structure.md`](./structure.md) |
| adds a shared function, class, constant or type | [`reusability.md`](./reusability.md) |
| adds or changes a pattern, or removes an anti-pattern | [`patterns.md`](./patterns.md) |
| adds or changes a runtime dependency | [`requirements.txt`](../../requirements.txt), the commands in [`AGENTS.md`](../../AGENTS.md) |
| changes how tests are written or run | [`testing.md`](./testing.md) |
| adds or changes a CI check, a limit or a local command | [`pr-and-ci.md`](./pr-and-ci.md), the commands in [`AGENTS.md`](../../AGENTS.md) |
| adds a kind of change worth a recipe | a page under [`workflows/`](./workflows/) and a line in [`README.md`](./README.md) |
| changes a rule of the standard | [`code-standard.md`](./code-standard.md): a pull request of its own |
