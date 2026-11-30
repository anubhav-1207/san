# `internal` — implementation packages

Go's `internal` rule keeps these packages private to this module: binaries in
`cmd/` can import them, but external projects cannot. They are not a stable
public API.

Each subdirectory owns one stage or one shared runtime concern:

```text
source -> token -> ast -> interpreter          (tree-walking backend)
                       \-> compiler -> bytecode -> vm
```

| Package | Role |
| --- | --- |
| `token` | Token kinds, source spans and literal payloads |
| `lexer` | Source text to token stream |
| `parser` | Token stream to AST |
| `ast` | Syntax tree node definitions |
| `value` | Runtime value representations |
| `environment` | Name bindings and scope chains |
| `interpreter` | Direct AST evaluation |
| `bytecode` | Instruction set and chunk format |
| `compiler` | AST to bytecode lowering |
| `vm` | Bytecode execution |
| `stdlib` | Native functions exposed to San programs |
| `repl` | Interactive read/eval/print loop |

Dependencies should flow toward data-only packages (`token`, `ast`, `value`,
`bytecode`); avoid cycles between execution backends. Add new stages as their
own packages with a `README.md` and a `doc.go`.
