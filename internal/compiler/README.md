# `internal/compiler`

Lower San ASTs into bytecode chunks.

- **Responsibilities:** traverse the AST, emit instructions, build constant
  pools and resolve names/call targets into bytecode operands.
- **What belongs here:** code generation and compile-time diagnostics. No
  parsing and no execution.
- **Interaction:** consumes `ast` nodes from `parser`, writes instructions
  defined by `bytecode`, and hands chunks to `vm`. It should preserve the
  semantics implemented in `interpreter`.

Keep emitted code deterministic so bytecode output can be tested and compared.
