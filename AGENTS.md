# AGENTS.md

The entry point for every agent working in this repository. The pages under [`docs/ai/`](./docs/ai/) hold the
detail; this page says where to look.

## What this is

Ventools is a small public collection of Python utilities, one module per tool, written for Antonio's own scripts:
a Bloomberg API wrapper, credentials from the system keyring, Outlook emails and meetings, FX helpers, prompts,
Selenium web drivers, a keep-awake script and a git submodule helper. It is not a package: there is no
`pyproject.toml` and nothing is published. A project uses it by putting this folder on its import path (for
example as a git submodule) and importing the modules by name (`import finance`, `from bbg import LocalTerminal`).

Several tools only work on Windows: [`email.py`](./email.py) drives Outlook through COM,
[`webdriver.py`](./webdriver.py) reads a Windows Firefox profile path, [`init_project.bat`](./init_project.bat) is a
Windows batch file. [`bbg/`](./bbg/) needs a running Bloomberg Terminal or B-PIPE and the `blpapi` package, which
is not in [`requirements.txt`](./requirements.txt).

## Commands

Python 3.10 or newer (`webdriver.py` builds a type union with `|` at import time).

| Command | What it does |
| ------- | ------------ |
| `python -m venv venv` then `pip install -r requirements.txt` | the runtime dependencies (`pywin32` is commented out: install it on Windows for `email.py`) |
| `pip install -r requirements-dev.txt` | the same, plus the pinned tools of the quality gate |
| `make all` | every check CI gates on; `make format` formats the code |
| `init_project.bat` | on Windows, in a project that uses Ventools: creates the venv, installs requirements, updates submodules |
| `python stay_up.py` | runs the keep-awake loop |
| `python submodule_manager.py` | in a project's root: inits its submodules and checks out their branches |

What each check covers: [`docs/ai/pr-and-ci.md`](./docs/ai/pr-and-ci.md).

## Layout

```
bbg/                  Bloomberg API wrapper (package; imports itself as `bbg.`)
  terminal.py         Terminal (session, execute, get_* entry points), LocalTerminal, SyncSubscription
  request.py          Request: the base class every request type extends
  reference_data.py   ReferenceDataRequest / Response
  historical_data.py  HistoricalDataRequest / Response
  intraday_bar.py     IntradayBarRequest / Response
  intraday_tick.py    IntradayTickRequest / Response
  eqs.py              EQSRequest / Response (equity screening)
  utils.py            XmlHelper (blpapi element to Python value), SecurityError, FieldError
  logger.py           logger helpers
credentials.py        credentials(): username and password from the keyring, asked once with a dialog
email.py              create_email(), create_meeting(): Outlook items through COM (Windows)
finance.py            cross(): currency pair name; fx_rate(): spot rate from Yahoo Finance
prompt.py             dialog_prompt(), query_yes_no()
webdriver.py          firefox(), chromedriver_path(), geckodriver_path(): Selenium drivers
stay_up.py            keep-awake script
submodule_manager.py  git submodule helper script
init_project.bat      Windows setup script for a project that uses Ventools
Makefile              the local gates, as CI runs them
pyproject.toml        settings and baselines of ruff, mypy and pytest (no package metadata)
.github/              the CI workflow and the script behind `make limits`
```

Where new code goes and which way imports point: [`docs/ai/structure.md`](./docs/ai/structure.md).

## The code standard

Every change follows [`docs/ai/code-standard.md`](./docs/ai/code-standard.md). Cite a rule by number and name
("rule 5, one value, one place"). What this repository adds to it:

- **Module names are the public API.** Other projects import these modules and functions by name. Renaming or
  removing a module, a function or an argument, or changing what a function returns, needs Antonio's yes first
  ([`docs/ai/governance.md`](./docs/ai/governance.md)).
- **Nothing acts for real in a test or a check.** No email or meeting is sent, no keyring entry is written, no
  Bloomberg session is opened, no mouse moves, no network call: those are run by a person.
- **The repository is public.** A security or money problem is never written in a pull request, an issue or a
  comment: tell Antonio privately.

## Before you start

| You are about to | Read first |
| ---------------- | ---------- |
| add a tool (a new module) | [`docs/ai/workflows/add-a-tool.md`](./docs/ai/workflows/add-a-tool.md) |
| add a Bloomberg request type | [`docs/ai/workflows/add-a-bloomberg-request.md`](./docs/ai/workflows/add-a-bloomberg-request.md) |
| split a module that grew too big | [`docs/ai/workflows/split-a-module.md`](./docs/ai/workflows/split-a-module.md) |
| add a helper, constant or type | [`docs/ai/reusability.md`](./docs/ai/reusability.md) |
| follow or change a pattern | [`docs/ai/patterns.md`](./docs/ai/patterns.md) |
| write or change a test | [`docs/ai/testing.md`](./docs/ai/testing.md) |
| open a pull request | [`docs/ai/pr-and-ci.md`](./docs/ai/pr-and-ci.md) |
| touch dependencies, scripts or repository settings | [`docs/ai/governance.md`](./docs/ai/governance.md) |

## Truth hierarchy

The code on `main` wins, then CI, then these docs; the full order is in
[the code standard](./docs/ai/code-standard.md#truth-hierarchy). A contradiction is a bug in the lower source.

## Keeping these docs true

A pull request that adds a pattern, a shared piece of code, a convention or a workflow updates the matching page
in the same pull request (rule 13). [`docs/ai/governance.md`](./docs/ai/governance.md#meta-update-map) maps each
kind of change to its page.
