# `internal/ast`

Definitions for the San abstract syntax tree.

- **Responsibilities:** model expressions, statements, declarations and
  program structure as plain data. Nodes carry source positions from `token`.
- **What belongs here:** node structs, interfaces and walk/visitor helpers.
  Do not add evaluation rules or parsing logic.
- **Interaction:** `parser` builds nodes; `interpreter` and `compiler` consume
  them. Keeping nodes free of behavior lets both backends traverse the same
  tree.

Prefer small, explicit node types over a single generic node with many optional
fields.
