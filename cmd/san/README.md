# `cmd/san` — San CLI

Entry point for the `san` executable.

- **Responsibilities:** parse arguments, choose run/compile/REPL mode, read
  input files, report diagnostics to the user, and set process exit status.
- **What belongs here:** CLI wiring and I/O only. Language rules belong in the
  `internal/` packages, and reusable prompt/printing logic belongs in
  `internal/repl`.
- **Interaction:** drives the lexer/parser for source input and selects either
  the tree-walking interpreter or the bytecode compiler/VM as the execution
  backend.

`main.go` is intentionally a placeholder; no command behavior is implemented
yet.
