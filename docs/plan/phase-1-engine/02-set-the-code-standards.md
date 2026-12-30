# Set the code standards

Let tools check the code from the start, because a later change would reformat every file.

This step belongs to [phase 1: engine](README.md).

## Tasks

1. [ ] Write a [decision record](../../decisions/README.md) for the C++ version and the code style.
2. [ ] Add a `clang-format` file, and check the format on each pull request.
3. [ ] Add `clang-tidy`, and treat compiler warnings as errors.
4. [ ] Run the tests with memory and thread checkers on each pull request.
5. [ ] Add `docs/rules/code.md` with only the rules that tools cannot check.

## Done when

A pull request with a wrong format, a warning, or a memory error fails its checks. The `main` ruleset requires those
checks.
