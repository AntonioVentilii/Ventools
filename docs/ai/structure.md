# Structure

The layout is flat: one module per tool at the root, and one package, [`bbg/`](../../bbg/), for the one tool that
outgrew a single file. The full list is in [`AGENTS.md`](../../AGENTS.md#layout).

## Where new code goes

| New code | Goes in |
| -------- | ------- |
| a function for a tool that exists | that tool's module (`finance.py` for currencies, `webdriver.py` for browsers, and so on) |
| a new tool | a new module at the root, named for what it does ([`workflows/add-a-tool.md`](./workflows/add-a-tool.md)) |
| a Bloomberg request type | its own module in `bbg/`, plus an entry point on `Terminal` ([`workflows/add-a-bloomberg-request.md`](./workflows/add-a-bloomberg-request.md)) |
| a blpapi element helper | `XmlHelper` in [`bbg/utils.py`](../../bbg/utils.py) |
| a tool's module that passes the size limits | a package of the same name ([`workflows/split-a-module.md`](./workflows/split-a-module.md)) |
| a test | `tests/`, one file per module ([`testing.md`](./testing.md)) |

A new root module must not take the name of a standard library module: `email.py` already shadows the standard
`email` package when the repository root is the working directory ([`patterns.md`](./patterns.md#anti-patterns)).

## Which way imports point

- The root modules are independent: none imports another. Keep it so; a helper two tools need gets its own module.
- Inside `bbg/`, imports are absolute (`from bbg.request import Request`). They point one way:
  `terminal` imports the request modules, the request modules import `request` and `utils`, `utils` imports
  `logger`, and `request` and `logger` import nothing from the package. A request module never imports another
  request module or `terminal`.
- [`bbg/__init__.py`](../../bbg/__init__.py) exports `Terminal` and `LocalTerminal`: that is the package's public
  surface.
