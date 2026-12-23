# Split a module

When a tool's module grows past the size limits, it becomes a package of the same name, as `bbg.py` became
[`bbg/`](../../../bbg/) in `refactor: split bbg.py file in subfiles in folder bbg`.

1. Create the folder with the module's name and move each concern to its own file inside it. Imports inside the
   package are absolute (`from bbg.request import Request`).
2. Keep every public name importable from where it was: export it from the package's `__init__.py`. Callers'
   imports must keep working; a name that cannot keep its place is an API change and needs Antonio's yes.
3. Make the dependencies point one way, with no cycles, and write that direction in
   [`structure.md`](../structure.md).
4. Move the code as it is: a split is one purpose, so fixes and renames go in their own pull requests.
5. Update the layout in [`AGENTS.md`](../../../AGENTS.md) and the paths in [`reusability.md`](../reusability.md)
   and [`patterns.md`](../patterns.md).
