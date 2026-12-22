# Reusability

Everything shared that exists, with its path. Search here and in the code before writing something new (rule 4),
and add a line here when you add something others could use.

## Root modules

| Name | Path | What it does |
| ---- | ---- | ------------ |
| `credentials(service_name)` | [`credentials.py`](../../credentials.py) | username and password for a service from the keyring; asks with a dialog and stores them the first time |
| `create_email(html_body, ...)` | [`email.py`](../../email.py) | an Outlook email with recipients and attachments, shown or sent (Windows) |
| `create_meeting(...)` | [`email.py`](../../email.py) | an Outlook meeting invitation, shown or sent (Windows) |
| `cross(c1, c2, sep)` | [`finance.py`](../../finance.py) | the currency pair name for two currencies |
| `fx_rate(from_curr, to_curr, proxies)` | [`finance.py`](../../finance.py) | spot FX rate from the Yahoo Finance chart endpoint |
| `user_agent_headers` | [`finance.py`](../../finance.py) | a browser `User-Agent` header for HTTP requests |
| `dialog_prompt(message, title, open_question)` | [`prompt.py`](../../prompt.py) | a yes/no or free-text dialog |
| `query_yes_no(question, default, use_prompt)` | [`prompt.py`](../../prompt.py) | a yes/no question on the console or in a dialog |
| `firefox(...)` | [`webdriver.py`](../../webdriver.py) | a Selenium Firefox driver, optionally with a copy of the local profile and a download folder |
| `chromedriver_path()`, `geckodriver_path()` | [`webdriver.py`](../../webdriver.py) | download the driver binary and return its path |
| `firefox_profile_path()` | [`webdriver.py`](../../webdriver.py) | the Windows path of the local Firefox profile |
| `CustomHttpClient`, `download_manager()` | [`webdriver.py`](../../webdriver.py) | webdriver-manager download client with the custom proxies |
| `WebdriverType`, `CUSTOM_PROXIES`, `DEFAULT_USER_HOME_CACHE_PATH` | [`webdriver.py`](../../webdriver.py) | driver union type, proxy map, `~/.cache` path |
| `wake_up()`, `run_loop()` | [`stay_up.py`](../../stay_up.py) | keep the machine awake with key presses or mouse moves |
| `init_submodules()`, `checkout_submodule_branch()`, `pull_submodule_branch()` | [`submodule_manager.py`](../../submodule_manager.py) | git submodule steps for the repository in the working directory |

## bbg

| Name | Path | What it does |
| ---- | ---- | ------------ |
| `Terminal(host, port)` | [`bbg/terminal.py`](../../bbg/terminal.py) | runs requests: `get_reference_data`, `get_historical`, `get_intraday_tick`, `get_intraday_bar`, `get_screener`, `check_session`, `execute` |
| `LocalTerminal` | [`bbg/terminal.py`](../../bbg/terminal.py) | a `Terminal` on `localhost:8194` |
| `SyncSubscription` | [`bbg/terminal.py`](../../bbg/terminal.py) | a market data subscription polled into a `DataFrame` |
| `Request` | [`bbg/request.py`](../../bbg/request.py) | base class of every request; `set_flag()`, `apply_overrides()`, error collection |
| `ReferenceDataRequest`, `HistoricalDataRequest`, `IntradayBarRequest`, `IntradayTickRequest`, `EQSRequest` | [`bbg/`](../../bbg/) | one request type each, with its response class |
| `XmlHelper` | [`bbg/utils.py`](../../bbg/utils.py) | blpapi elements to Python values; message, security and node iterators; security and field errors |
| `SecurityError`, `FieldError` | [`bbg/utils.py`](../../bbg/utils.py) | named tuples for the errors Bloomberg returns |
| `debug_event(evt)` | [`bbg/utils.py`](../../bbg/utils.py) | prints an unhandled event |
| `get_logger`, `class_logger`, `instance_logger`, `default_setup`, `LOGGER` | [`bbg/logger.py`](../../bbg/logger.py) | logger helpers and the package logger |
