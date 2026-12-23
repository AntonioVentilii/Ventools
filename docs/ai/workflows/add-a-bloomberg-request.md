# Add a Bloomberg request type

A new request to the Bloomberg API, following the pair pattern in [`patterns.md`](../patterns.md#bbg-a-request-class-and-a-response-class-per-bloomberg-request-type).

1. Create `bbg/<request_name>.py` with a response class (collects the data, `as_frame()`) and a `Request`
   subclass. Import only `bbg.request` and `bbg.utils` from the package.
2. In the request: keep the arguments in `__init__` (call `Request.__init__` with the service name), build the
   blpapi request in `get_bbg_request()` with `set_flag()` for optional booleans and `apply_overrides()` for
   overrides, create the response in `new_response()`, and fill it in `on_event()` through `XmlHelper`.
3. Add a `get_<name>()` entry point on `Terminal` in [`bbg/terminal.py`](../../../bbg/terminal.py) that builds the
   request and returns `self.execute(req)`.
4. Add the request and its entry point to [`reusability.md`](../reusability.md) and the module to the layout in
   [`AGENTS.md`](../../../AGENTS.md). [`structure.md`](../structure.md) changes only if the request changes where a
   kind of code goes or which way imports point.
5. Test `get_bbg_request()` and `on_event()` with fake blpapi objects ([`testing.md`](../testing.md)); a real
   session is run by a person.
