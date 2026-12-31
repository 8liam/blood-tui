# Installation

btui is a Blood package. There is no registry: your package depends on this repository by git.

## Install Blood

btui needs Blood 0.0.28. Get it from the [Blood releases](https://github.com/anomalyco/blood/releases), or, with another version installed:

```console
$ blood toolchain install 0.0.28
```

Blood is young and its syntax changes between versions, so pin the version in your package. The next section does.

## Add btui to a package

Create a package, or go to the root of yours:

```console
$ blood new my-app
$ cd my-app
```

Then add btui:

```console
$ blood pkg add https://github.com/8liam/blood-tui.git --branch main --path btui --allow-ffi --caps Env --caps Process
```

The command writes a `Dep` to `package.blood`, and the commit it found to `package.lock`. Commit both files. `blood pkg update btui` moves to the branch's newest commit.

Two lines are left for you to add to `package.blood`: `toolchain` and `ffi`. The whole file is then:

```blood
Package {
    name: "my_app"
    version: "0.1.0"
    toolchain: "0.0.28"
    entry: "my_app.main"
    ffi: Ffi {}
    deps: [Dep { name: "btui", source: .Git { url: "https://github.com/8liam/blood-tui.git", branch: "main", path: "btui" }, caps: [.Env, .Process], allow_ffi: true }]
}
```

| Setting | Why |
|---|---|
| `ffi: Ffi {}` | Your `main` provides `btui.Live`, which reaches the C library. Without it the compiler says `package does not declare capability .Ffi` |
| `allow_ffi: true` | btui restores the terminal after a crash through C code |
| `caps: [.Env, .Process]` | btui reads `TERM` and the color variables, and handles signals and suspending |
| `path: "btui"` | The package is in a folder of the repository |

If your package has a `caps` list of its own, that list needs `.Env` and `.Process` too. In a workspace, `toolchain` goes in `workspace.blood` instead: a member's `package.blood` can't have it.

## Check that it works

Put this in `main.blood`:

```blood
namespace my_app

fn view(mut _app: (), mut f: btui.Frame) {
    f.text(0, 0, "btui works. Press q to quit.")
    if f.unhandled_key() is .Some(key) && key.text == "q" { f.stop() }
}

pub fn main() fails { btui.TerminalError } {
    provide { btui.Live } {
        btui.run((), view)?
    }
}
```

```console
$ blood run
```

Press `q`. The terminal comes back as it was.

## Build an executable

```console
$ blood build --release -o my_app
$ ./my_app
```

The result is one native executable. The `.gitignore` that `blood new` wrote already leaves it out.

## What the package holds

One dependency gives you two namespaces:

| Namespace | What it holds |
|---|---|
| `btui` | The app loop, components, layout, drawing, motion, Markdown and the test app |
| `btui.prompt` | Prompts, spinners and progress bars |

Blood has no imports. Write the whole name, `btui.listbox`.

Blood also ships a package named `tui`. It is another library and shares no code with btui.

## The agent skill

[skills/btui](../../skills/btui/SKILL.md) teaches a coding agent to write btui apps. Copy the folder to where your agent looks for skills, such as `.claude/skills/btui`.

Next: [Quick start](quick-start.md).
