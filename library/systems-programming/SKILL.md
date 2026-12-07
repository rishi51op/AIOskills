---
name: systems-programming
description: c cpp c++ rust go golang memory concurrency threads pointers cmake cargo ffi performance low-level
---
# Systems Programming

## Workflow
1. Define memory ownership and concurrency model.
2. design zero-overhead data layouts.
3. compile with strict warnings and sanitizers.
4. profile CPU and memory behavior.
5. verify cross-platform builds.

## When to Use
- Writing high-performance CLI tools, engines, native modules, or services in Rust, Go, C, or C++
- Diagnosing memory leaks, data races, deadlocks, or ABI/FFI bugs

## Core Practices & Standards
- Enable strict compiler warnings (`-Wall -Wextra`, `clippy`, `go vet`) and run sanitizers (ASan/TSan) or race detectors (`go test -race`).
- Prefer clear ownership/RAII, bounded buffers, and explicit error propagation over unsafe shortcuts.
- Benchmark before micro-optimizing and verify endianness/word-size assumptions.

## Deliverables & Verification Checklist
- [ ] Clean compile with strict warnings and zero sanitizer/race errors
- [ ] Benchmarks confirm performance targets without memory leaks
- [ ] Cross-platform build instructions verified

## GitHub Skill Research Queries
Use `python manager.py search "<query>" --online` or `python manager.py ensure "<query>" --online` to discover deeper community skills on GitHub:
- `rust systems programming skill`
- `cpp golang concurrency skill`

Use only available tools and authorized resources. Report missing dependencies and unverified results. Never claim execution without evidence.
