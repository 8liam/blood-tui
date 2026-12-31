# Command line

`btui` runs the examples, creates projects, and builds, runs and checks an app. Build it from a
checkout of this repository:

```console
$ blood build launcher.main -o btui
$ ./btui
```

Put the executable on your `PATH` to use it anywhere. The examples come from the checkout the
executable is in. If you move it out, set `BTUI_HOME` to the checkout. Everything else works without
one.

## Examples

```console
$ btui
$ btui hello
$ btui examples
$ btui examples hello
```

`btui` opens the example browser in a terminal and prints the list when its output is piped. In a
wide terminal, a pane shows the selected example running. `btui <name>` runs one example, and leaving
it from the browser goes back to the browser. An example is built the first time it runs.

## init

```console
$ btui init [directory]
```

Writes `app.blood`, `app_tests.blood` and `package.blood`, to the current directory unless you name
one. It refuses to replace a file. `--example <name>` starts from one of the examples.

The package depends on btui from GitHub, so fetch and pin it once before the first build:

```console
$ cd my-app
$ blood pkg lock
$ btui run
```

## build

```console
$ btui build [entry] [options]
```

Compiles a native executable. The entry is a file, or a declaration such as `app.main`. Without one,
it's the entry in `package.blood`, then `app.blood`, `src/app.blood`, `src/main.blood` and
`main.blood`. The executable is named after the entry and goes in the current directory.

| Option | What it does |
|---|---|
| `-o`, `--out <path>` | Writes the executable to this path. |
| `--release` | Optimizes for release and strips symbols. The default. |
| `--dev` | Doesn't optimize, for debugging. |
| `--speed` | Optimizes for speed. The executable is larger. |
| `--size` | Optimizes for size. |
| `--no-strip` | Keeps symbols. |
| `--target <triple>` | Compiles for another platform. |
| `--json` | Prints the compiler's report as JSON. |

`--release`, `--dev`, `--speed` and `--size` can't be combined.

## run

```console
$ btui run [entry] [options] [-- <args>]
```

Builds the app in a private temporary directory, runs it in this terminal, and removes the directory
when it ends. Arguments after `--` go to the app. The build isn't optimized unless you pass
`--release` or `--speed`. The exit code is the app's.

## check

```console
$ btui check [path] [options]
```

Typechecks the project, then lints it. A path checks one file or declaration. `--no-lint` stops after
the types, and so does `--json`, which prints the compiler's report.

## doctor

```console
$ btui doctor
btui doctor

  btui       0.1.0
  Blood      0.0.28 (pinned 0.0.28)
             /home/you/.blood/bin/blood
  Toolchain  clang 21.0.0 (linux-x64)
  Terminal   xterm-256color, truecolor, 120x40 (TTY)
  Colors     24-bit
  Images     drawn with blocks

All checks passed.
```

Reports the compiler, the native toolchain, the project and what the terminal can show. It exits with
1 when something an app needs is missing, such as dependencies that `blood pkg lock` hasn't fetched. `--json` prints the same as one object.

## The compiler

`btui` uses the first of these: the one `BTUI_BLOOD` names, `blood` on `PATH`, and
`~/.blood/bin/blood`. It skips a `PATH` entry that's relative or inside the current directory, so a
tool planted in a project never runs.

## Exit codes

| Code | Meaning |
|---|---|
| 0 | The command finished. |
| 1 | The command failed, or a check or build found a problem. |
| 130 | The app ended on Ctrl+C. |

`build`, `run` and `check` return the compiler's exit code when it fails, and `run` returns the app's.

## What upstream's tool has and this one doesn't

- `--static`, `--strict`, `--define` and `--explain-dynamic`: they are options of upstream's compiler.
- A compiler download. Blood's installer does that.
- `btui dev` and `btui test` only name the commands to use: `btui run` and `blood test`.
