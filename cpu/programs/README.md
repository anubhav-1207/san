# `cpu/programs` — SAN-16 assembly samples

`.sasm` source programs for the historical SAN-16 CPU.

- **Responsibilities:** provide nontrivial sample workloads (sorting, primes,
  recursion, bit operations, I/O) for the CPU design.
- **What belongs here:** assembly source only. Generated files and tooling
  output do not belong in this directory.
- **Interaction:** programs target the ISA documented in
  [`../docs/ISA.md`](../docs/ISA.md). The Python assembler that consumed them was
  removed in the Go rewrite; these files are retained as reference material.
