# `internal/lexer`

Lexical analysis: turn San source text into a stream of tokens.

- **Responsibilities:** recognize identifiers, keywords, literals, operators,
  punctuation, comments and whitespace; report lexical errors with positions.
- **What belongs here:** scanning state, character classification and token
  emission. No AST construction, no semantic checks.
- **Interaction:** consumes raw source from the CLI or REPL and feeds `token`
  values to `parser`. Reuse `token.Pos` for all diagnostics.

Adding a new literal form or keyword should not require changes outside this
package and `token`.
