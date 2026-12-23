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

There is no lint, type check or test suite yet. Until they land, run before opening the pull request:

```bash
python -m compileall -q .
```

and import every module you changed in a Python shell where its dependencies are installed.

## CI

None yet: no workflow runs on pull requests, and `main` has no required checks. When CI lands, this page lists its
jobs and the one summary check `main` requires.
