# `internal/vm`

Bytecode execution engine for San.

- **Responsibilities:** run compiled chunks, manage the value stack and call
  frames, dispatch opcodes, and report runtime errors.
- **What belongs here:** interpreter-loop machinery and VM state. No source
  parsing, AST walking or code generation.
- **Interaction:** consumes chunks from `compiler` in the format defined by
  `bytecode`, operates on `value` objects and may consult `environment` for
  globals/native bindings. `stdlib` functions are callable from here.

Behavior must stay aligned with `interpreter` so backends are interchangeable.
