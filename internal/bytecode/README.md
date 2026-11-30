# `internal/bytecode`

Bytecode format shared by the compiler and VM.

- **Responsibilities:** define opcodes, instruction encoding/decoding, chunk
  layout and constant storage.
- **What belongs here:** the instruction set contract and serialization
  helpers. No AST traversal and no execution engine.
- **Interaction:** `compiler` emits chunks in this format; `vm` reads and
  executes them. Adding an opcode should be a coordinated change to this
  package, the compiler and the VM.

Document operand widths and stack effects alongside each opcode.
