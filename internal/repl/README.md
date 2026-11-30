# `internal/repl`

Interactive read-eval-print loop for San.

- **Responsibilities:** read input incrementally, decide when a statement is
  complete, drive lex/parse/execute, and print results or diagnostics.
- **What belongs here:** prompt handling, input buffering and display logic.
  Do not implement evaluation, parsing or CLI flag handling.
- **Interaction:** uses `lexer`, `parser` and either `interpreter` or
  `compiler` + `vm`; state such as the active `environment` lives across input
  lines. `cmd/san` starts the loop.

Keep evaluation state in an explicit session object so it can be reset and
tested.
