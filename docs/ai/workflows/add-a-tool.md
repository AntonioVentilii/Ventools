# Add a tool

A new module at the root, as `credentials.py`, `finance.py` and the others were added.

1. Check [`reusability.md`](../reusability.md): if a tool already covers the concern, add the function there
   instead.
2. Name the module for what it does, and not like a standard library module (`email.py` is the example not to
   follow).
3. Write plain functions with type hints and a Google docstring ([`patterns.md`](../patterns.md)). A module that
   is also a script runs under `if __name__ == '__main__':`.
4. Import nothing from the other root modules ([`structure.md`](../structure.md#which-way-imports-point)).
5. A new third-party package goes in [`requirements.txt`](../../../requirements.txt), after Antonio's yes.
6. Add the module to the layout in [`AGENTS.md`](../../../AGENTS.md) and its functions to
   [`reusability.md`](../reusability.md). [`structure.md`](../structure.md) changes only if the tool changes where a
   kind of code goes or which way imports point.
7. Add its tests in `tests/` ([`testing.md`](../testing.md)) and run the local gates
   ([`pr-and-ci.md`](../pr-and-ci.md)).
