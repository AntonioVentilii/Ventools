# Testing

Only [`finance.py`](../../finance.py) has tests so far: [`tests/test_finance.py`](../../tests/test_finance.py).

## Where and how

- Tests go in `tests/`, one file per module (`tests/test_finance.py` for `finance.py`, `tests/bbg/` for the
  package), written for `pytest`. Each test folder has an `__init__.py`: that is what makes pytest put the
  repository root on the import path, so a test can `import finance`.
- Test through the public functions, not private details (rule 10).
- Nothing real happens in a test: no network, no Outlook, no keyring, no dialog, no Bloomberg session, no mouse or
  keyboard. Replace them with fakes or `monkeypatch` at the import the module uses (`finance.requests.get`,
  `credentials.keyring`, `prompt.easygui`). `prompt.py` reads the built-in `input`: patch `builtins.input`.
- Pure logic first: `finance.cross()`, `prompt.query_yes_no()` with a fake `input`, `Request.set_flag()` and
  `apply_overrides()` with a fake blpapi request, `XmlHelper` with fake elements.
- `blpapi` and `pywin32` cannot be installed everywhere: a test fakes what the tool imports in `sys.modules` before
  importing it. For `bbg/` that is `blpapi`; for `email.py` it is `pythoncom`, `win32com` and `win32com.client`.
- `import email` gives the standard library package, which `pytest` has already loaded: a test for `email.py` loads
  the file by its path with `importlib.util.spec_from_file_location`.

## Commands

From the repository root (`make test` runs the same):

```bash
pytest
```

Not `python -m pytest`: it puts the repository root on `sys.path`, where `email.py` shadows the standard `email`
package, and pytest fails to start.
