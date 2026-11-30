# `internal/interpreter`

Tree-walking execution of San ASTs.

- **Responsibilities:** evaluate expressions and statements directly,
  implement control flow and calls, and surface runtime errors with source
  positions.
- **What belongs here:** dispatch over `ast` nodes, evaluation helpers and
  control-flow signals. Use `value` for data and `environment` for scopes.
- **Interaction:** consumed by the CLI/REPL as the reference backend. Its
  behavior is the semantic baseline that `compiler` + `vm` must reproduce.

Do not duplicate parsing or lexical logic here; receive a ready AST from
`parser`.
