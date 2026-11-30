# `internal/environment`

Name resolution and scope storage for San programs.

- **Responsibilities:** represent bindings of names to runtime values, scope
  chains, declaration/assignment semantics and lookup rules (including San's
  dynamic scoping behavior).
- **What belongs here:** scope data structures and lookup/bind operations.
  No expression evaluation and no bytecode execution.
- **Interaction:** stores `value.Value` objects for `interpreter`; the VM can
  use it for globals or mirrored scope state. `stdlib` registers native
  functions through it.

Keep error reporting positional by passing token/source information from the
caller.
