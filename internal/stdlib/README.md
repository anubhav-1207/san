# `internal/stdlib`

Native functions and modules exposed to San programs.

- **Responsibilities:** implement built-ins (math, strings, arrays, I/O, time,
  random, etc.) in Go and expose them under the names San expects.
- **What belongs here:** Go implementations of native operations and the
  registration glue that makes them callable. Keep language syntax and runtime
  evaluation in their own packages.
- **Interaction:** functions are registered into `environment` for the
  interpreter and into the VM's native/callable table. They accept and return
  `value.Value` values.

Group related built-ins in subpackages only when a group grows large enough to
justify it; start with files in this package.
