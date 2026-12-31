# Commands

Written by `tools/parity.py`. Don't edit it.

| Upstream | Status | Here | Why |
|---|---|---|---|
| tui | done | `the launcher runs a chosen example and returns to the list` | `btui`, and its preview runs in a real pseudo-terminal in `preview_tests.blood` |
| tui <example> | done | `tui <example> runs one directly` | `btui <example>` |
| tui examples [name] | done | `examples lists the examples, and a name runs one` |  |
| tui init [directory] | done | `init, check, build, and run work end to end` | writes `app.blood`, `package.blood` and a test |
| tui build [entry] | done | `init, check, build, and run work end to end` | without scriptc's own `--static`, `--strict` and `--define` |
| tui run [entry] | done | `init, check, build, and run work end to end` |  |
| tui check [entry] | done | `init, check, build, and run work end to end` | `blood check`, so without scriptc's own `--strict`, `--define` and `--explain-dynamic` |
| tui doctor | done | `doctor --json reports the compiler, toolchain, and project` |  |
| tui --help | done | `--help lists the commands` |  |
| tui --version | done | `--version prints the package version` |  |
