# Patterns

The patterns the code uses today. Follow them in new code; the anti-patterns at the end are in the code but are
not to be copied.

## Root modules: functions with typed signatures and Google docstrings

A tool is a module of plain functions, with type hints and a docstring that has `Args:`, `Returns:` and, where it
raises, `Raises:`. Example: `credentials()` in [`credentials.py:10`](../../credentials.py), `cross()` in
[`finance.py:15`](../../finance.py). Optional arguments default to `None` and are resolved inside the function
([`email.py:29`](../../email.py)).

## bbg: a request class and a response class per Bloomberg request type

Each request type is a pair in its own module:

- a `Request` subclass ([`bbg/request.py:1`](../../bbg/request.py)) that keeps its arguments, builds the blpapi
  request in `get_bbg_request(svc, session)`, creates its response in `new_response()`, and fills it from each
  event in `on_event(evt, is_final)`. Example: `ReferenceDataRequest` in
  [`bbg/reference_data.py:30`](../../bbg/reference_data.py).
- a response class that collects the data and returns it with `as_frame()` (a pandas `DataFrame`) and, where it
  fits, `as_map()`. Example: `ReferenceDataResponse` in [`bbg/reference_data.py:9`](../../bbg/reference_data.py).

`Terminal.execute()` ([`bbg/terminal.py:44`](../../bbg/terminal.py)) owns the session: it opens it, sends the
request, routes `PARTIAL_RESPONSE` and `RESPONSE` events to `on_event`, raises the collected security and field
errors unless the request ignores them, and stops the session once it has started (a session whose `start()` fails
is not stopped). Each request type has a `get_*` entry point
on `Terminal` that builds the request and calls `execute()`
([`bbg/terminal.py:73`](../../bbg/terminal.py)).

Optional boolean request fields go through `Request.set_flag()`, which sets the field only when the value is not
`None`; field overrides go through `Request.apply_overrides()` ([`bbg/request.py:39`](../../bbg/request.py)).
Reading a blpapi element into a Python value goes through `XmlHelper` ([`bbg/utils.py:17`](../../bbg/utils.py)).

## Scripts: a `__main__` guard

A module that is also a script runs its steps under `if __name__ == '__main__':`
([`submodule_manager.py:70`](../../submodule_manager.py)), so importing it does nothing.

## Anti-patterns

In the code today; do not copy them. Each is fixed in its own pull request.

- **`and` / `or` for control flow.** `self.type and request.set(...)` ([`bbg/eqs.py:52`](../../bbg/eqs.py)),
  `request.has_exception and request.raise_exception()` ([`bbg/terminal.py:68`](../../bbg/terminal.py)) and
  `is_single_sid and [sids] or list(sids)` ([`bbg/historical_data.py:67`](../../bbg/historical_data.py)). Write an
  `if` or a conditional expression.
- **List comprehensions run for their side effects**: `[request.append('securities', sec) for sec in self.sids]`
  ([`bbg/historical_data.py:103`](../../bbg/historical_data.py)). Write a `for` loop.
- **Bare `Exception`** raised for every failure ([`bbg/terminal.py:47`](../../bbg/terminal.py),
  [`bbg/request.py:24`](../../bbg/request.py), [`bbg/utils.py:44`](../../bbg/utils.py)): a caller cannot catch one
  kind (rule 6).
- **`assert` to check arguments** ([`bbg/historical_data.py:64`](../../bbg/historical_data.py)): asserts vanish
  under `python -O`.
- **Commented-out code** ([`email.py:77`](../../email.py), [`stay_up.py:38`](../../stay_up.py), the string-literal
  block in [`bbg/utils.py:75`](../../bbg/utils.py)) (rule 9).
- **Magic values**: blpapi data type numbers in `XmlHelper.as_value()` ([`bbg/utils.py:70`](../../bbg/utils.py)),
  Outlook item types `0` and `1` ([`email.py:33`](../../email.py), [`email.py:68`](../../email.py)), the 4 minute
  interval written twice in [`stay_up.py`](../../stay_up.py) (rule 5).
- **Boolean flag parameters** that switch behaviour: `auto_send` and `transform_body` in `create_email()`,
  `open_question` in `dialog_prompt()`, `use_local_profile` in `firefox()` (rule 9).
- **Copies with small edits**: the session options set three times in [`bbg/terminal.py`](../../bbg/terminal.py)
  (`_create_session`, `check_session`, `SyncSubscription._init`); `on_tick_data` and `on_bar_data` in the intraday
  modules; `as_frame()` in [`bbg/eqs.py`](../../bbg/eqs.py) and [`bbg/reference_data.py`](../../bbg/reference_data.py)
  (rule 9).
- **pandas APIs that no longer exist**: `pd.Panel` ([`bbg/historical_data.py:19`](../../bbg/historical_data.py)),
  `DataFrame.reindex_axis` ([`bbg/reference_data.py:26`](../../bbg/reference_data.py)), `pd.datetime`
  ([`bbg/utils.py:92`](../../bbg/utils.py)). Those paths fail on a current pandas.
- **A module named like the standard library**: [`email.py`](../../email.py) shadows the standard `email` package
  for any code run from the repository root. Renaming it is an API change: ask first.
- **`print` for status inside library functions** ([`webdriver.py:117`](../../webdriver.py)): a caller cannot
  silence it. Scripts may print; library code returns or logs.
