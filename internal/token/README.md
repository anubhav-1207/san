# `internal/token`

Shared vocabulary between the scanner and everything that consumes source
locations.

- **Responsibilities:** define token kinds, token values and source positions
  (offset/line/column).
- **What belongs here:** data types and predicates for classifying tokens.
  Do not put scanning rules or syntax decisions here.
- **Interaction:** `lexer` emits tokens; `parser` consumes them; `ast`,
  `interpreter` and `compiler` use positions for diagnostics.

Keep this package free of dependencies on other `internal` packages.
