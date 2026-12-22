# Testing

There are no tests yet. The first pull request that adds one sets up what this page describes, and updates it.

## Where and how

- Tests go in `tests/`, one file per module (`tests/test_finance.py` for `finance.py`, `tests/bbg/` for the
  package), written for `pytest`.
- Test through the public functions, not private details (rule 10).
- Nothing real happens in a test: no network, no Outlook, no keyring, no dialog, no Bloomberg session, no mouse or
  keyboard. Replace them with fakes or `monkeypatch` at the import the module uses (`finance.requests.get`,
  `credentials.keyring`, `prompt.easygui`, `prompt.input`).
- Pure logic first: `finance.cross()`, `prompt.query_yes_no()` with a fake `input`, `Request.set_flag()` and
  `apply_overrides()` with a fake blpapi request, `XmlHelper` with fake elements.
- `blpapi` and `win32com` cannot be installed everywhere: a test for `bbg/` or `email.py` fakes the module in
  `sys.modules` before importing the tool.

## Commands

From the repository root, once the first test lands:

```bash
pytest
```

Not `python -m pytest`: it puts the repository root on `sys.path`, where `email.py` shadows the standard `email`
package, and pytest fails to start.
