# `cmd` — executables

This directory holds one subdirectory per binary built from this module.

- **Responsibilities:** process startup, command-line flags, filesystem/stdio
  handling, exit codes, and wiring together the library packages.
- **What belongs here:** small `package main` entry points. Keep parsing,
  evaluation, and compilation logic in `internal/` so it stays testable and
  reusable by other entry points (CLI, REPL, future test harnesses).
- **Interaction:** binaries in `cmd/` may import `internal/` packages; nothing
  else should depend on `cmd/`.

Currently: [`san/`](san/README.md), the San command-line tool.
