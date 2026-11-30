# `internal/parser`

Syntax analysis: build an AST from the lexer's token stream.

- **Responsibilities:** implement the grammar, associate source positions with
  nodes, and report syntax errors with useful locations.
- **What belongs here:** recursive-descent parsing routines, precedence
  handling and syntax diagnostics. No type checking, evaluation or bytecode.
- **Interaction:** takes `token.Token` values from `lexer` and returns nodes
  from `ast`. Both the interpreter and the compiler depend on its output.

Keep parsing deterministic and free of runtime state so the REPL and CLI can
share it.
