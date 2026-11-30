# `internal/value`

Runtime representation of San values.

- **Responsibilities:** define how numbers, strings, booleans, null, arrays,
  callables and other runtime objects are represented, compared and displayed.
- **What belongs here:** value types, truthiness and conversion helpers used
  by execution. AST literals from `ast` are syntax; values here exist at run
  time.
- **Interaction:** used by `environment`, `interpreter`, `vm` and `stdlib` so
  both execution backends share one object model.

This package should not parse source or decide how values are bound to names.
