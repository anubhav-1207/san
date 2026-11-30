# `docs` — language documentation

User-facing and design documentation for San.

- **Responsibilities:** describe syntax, semantics, installation and tutorials.
  These documents are the specification that implementations must match.
- **What belongs here:** prose, guides and design notes. Keep per-package
  engineering notes in the relevant `internal/*/README.md` instead.
- **Interaction:** when semantics change, update these documents together with
  the interpreter and compiler/VM so both backends stay consistent.

Existing documents inherited from the original implementation remain the
language reference for the Go rewrite.
