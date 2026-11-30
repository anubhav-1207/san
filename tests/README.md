# `tests` — language-level test fixtures

San source programs used to validate the implementation.

- **Responsibilities:** hold integration and regression cases expressed in San
  itself, including expected behavior documented by filename or by
  [`repro/README.md`](repro/README.md).
- **What belongs here:** `.san` fixtures and a harness (when one is added) that
  runs them against a backend. Go unit tests live beside the code they test as
  `internal/<package>/*_test.go`.
- **Interaction:** fixtures are consumed by the CLI or a Go test driver; they
  must not import Go packages directly.

The `repro/` subdirectory keeps minimized bug reproductions separate from the
general fixture set.
