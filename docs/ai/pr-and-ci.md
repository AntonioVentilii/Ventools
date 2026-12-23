# Pull requests and CI

## Pull requests

- One purpose per pull request, and pull requests side by side from `main` rather than stacked: rules 2 and 3 of
  the [code standard](./code-standard.md#2-scoped).
- **Title**: a Conventional Commit, `type: description` or `type(scope): description`, as in
  `refactor: split bbg.py file in subfiles in folder bbg`. Types: `feat`, `fix`, `refactor`, `docs`, `test`, `ci`,
  `chore`. Write it for someone who uses the tools.
- **Body**: what changes and why, how it was verified, and anything left for later. The repository is public:
  nothing about a security or money problem ([`governance.md`](./governance.md#security)).
- A change to what a tool does updates [`README.md`](../../README.md) or these docs in the same pull request.

## Local gates

Install `requirements-dev.txt` in full first: mypy finds different errors when a runtime dependency is missing. Then
run before opening the pull request, and fix what fails:

```bash
make all
```

`make format` applies the formatting that `make check-format` checks. `make duplication` needs Node (`npx`).

## CI

[`checks.yml`](../../.github/workflows/checks.yml) runs on every pull request to `main` and every push to it. Each job
runs the target of the [`Makefile`](../../Makefile) that covers it:

| Job | Target | What it checks |
| --- | ------ | -------------- |
| `format` | `make check-format` | `ruff format` |
| `lint` | `make lint` | `ruff check`: idioms, commented-out code, boolean flags, bare `Exception`, complexity and argument limits |
| `typecheck` | `make typecheck` | `mypy` in strict mode |
| `test` | `make test` | `pytest`, on the oldest and the newest supported Python |
| `limits` | `make limits` | [`check_limits.py`](../../.github/scripts/check_limits.py): file length (rule 9) and dashes (rule 14) |
| `duplication` | `make duplication` | `jscpd` on the Python code |
| `checks-pass` | | fails unless every job above succeeded |

`main` takes changes only through a pull request, squash merged. It requires `checks-pass` on a branch up to date with
`main`, CodeQL without high alerts and every review thread resolved. A new job is added to the `needs` of
`checks-pass`, so it becomes required without touching the branch rules.

## Baselines

The code from before the gate does not meet every rule yet. What it still breaks is listed once, next to the setting:
the `per-file-ignores`, the mypy overrides and the format `exclude` in [`pyproject.toml`](../../pyproject.toml),
`FILE_LINES_BASELINE` in `check_limits.py` and the `threshold` in [`.jscpd.json`](../../.jscpd.json). These lists only
shrink: a pull request that cleans a file removes its entry, and none adds one to get to green (rule 11).
