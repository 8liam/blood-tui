# blood-tui

Terminal apps in [Blood](https://github.com/anomalyco/blood), compiled to one native executable. The package is called `btui`.

This is an unofficial port of [vercel-labs/tui](https://github.com/vercel-labs/tui) 0.5.3, a TypeScript library. Vercel doesn't make, review or endorse it. You write a `view` that draws the whole screen from your state. btui handles keys, paste, the mouse, focus, Unicode widths, and sends the terminal only the cells that changed.

Both Blood and tui are experimental. btui is pinned to Blood 0.0.28, runs on macOS and Linux, and its API will change.

## Build an app

```blood
namespace my_app

struct App {
    fruits: Vec<btui.ListboxItem> = [.{ value: "Apple" }, .{ value: "Banana" }, .{ value: "Cherry" }]
    picked: str = "nothing yet"
}

fn view(mut app: App, mut f: btui.Frame) {
    let (list, footer) = btui.rows2(f.rect, -1, 1)
    let fruits = btui.listbox(mut f, list, id: "fruits", items: app.fruits)
    if fruits.changed is .Some(change) { app.picked = change.value.clone() }
    f.text(0, footer.y, "Picked: ${app.picked}", f.theme.muted)
}

pub fn main() fails { btui.TerminalError } {
    provide { btui.Live } { let _ = btui.run(App {}, view)? }
}
```

The arrow keys move through the list, Enter picks a fruit, and Ctrl+C quits. A component returns what happened to it, and the view changes the state. There are no callbacks.

The same view runs in a test, with no terminal:

```blood more
test "enter picks a fruit" {
    let app = btui.test_app(App {}, view, columns: 20, rows: 6)
    app.press("down")
    app.press("enter")
    assert app.state().picked == "Banana"
}
```

## Install

btui isn't in a registry. Add it to a package from git:

```console
$ blood pkg add https://github.com/8liam/blood-tui.git --branch main --path btui --allow-ffi --caps Env --caps Process
```

[Installation](docs/guide/installation.md) has the two lines to add to `package.blood`, and [Quick start](docs/guide/quick-start.md) builds, runs and tests a small chat.

## Try the examples

```console
$ git clone https://github.com/8liam/blood-tui.git
$ cd blood-tui
$ blood build launcher.main -o btui
$ ./btui
```

`btui` lists the 45 examples: chats, tables, a million-line log, a fluid simulation, a first-person shooter. `./btui hello` runs one. The same command creates, builds, runs and checks your own projects: `btui init`, `build`, `run`, `check` and `doctor`. See [Command line](docs/reference/cli.md).

A larger app is in [`showcase/pulse`](showcase/pulse/README.md): a system monitor for macOS that draws the computer as a beating heart. `blood run --release pulse.main` starts it.

## What's in it

- Components: button, input, textarea, switch, checkbox and radio groups, slider, tabs, listbox, select, table, tree, scroll area, dialog and form. The behaviors under them are public, so you can build your own.
- `btui.prompt`: text, password, select, multiselect, confirm, spinner and progress prompts below the cursor.
- Drawing: canvas, shaders, charts, sparklines, images, Markdown.
- Springs, transitions, search and filtering, keymaps, and helpers for games.
- An MCP server that lets an agent read a running app and act on it. See [Agents](docs/guide/guides/agents.md).

## Parity with tui

| | Upstream has | Done | Partial | Missing | Not applicable |
|---|---:|---:|---:|---:|---:|
| [Test cases](parity/tests.md) | 1180 | 1127 | 13 | 0 | 40 |
| [Exports](parity/exports.md) | 318 | 315 | 0 | 0 | 3 |
| [Component parts and methods](parity/parts.md) | 44 | 44 | 0 | 0 | 0 |
| [Options and props](parity/props.md) | 714 | 680 | 0 | 0 | 34 |
| [Examples](parity/examples.md) | 45 | 45 | 0 | 0 | 0 |
| [Commands](parity/commands.md) | 10 | 10 | 0 | 0 | 0 |

`tools/parity.py` writes that table from upstream's sources and this repository's test results. Every row in [parity](parity/README.md) names what proves it, or says why it isn't done. A test case counts when the test of the same name passed. An export or a prop counts when the name exists: whether it behaves the same is for the tests to say. The screens of the 45 examples are recorded from upstream and compared with the ports cell by cell. `tools/component_diff` sends the same random keys, clicks and pastes to upstream's components and to these, and compares every cell, event and cursor. Other scripts in `tools/` do the same for keys, prompts, drawing, Markdown and terminal output.

What differs:

- Cursors and marks count UTF-8 bytes. Upstream counts UTF-16 units.
- A view runs again for each event, so anything else it does, such as writing a file, happens more often than upstream.
- Components return events in place of calling back. When one input causes two, such as a highlight and a selection, their order isn't told.
- `cancel` stops a change the user makes. It does nothing for one the program makes while drawing.
- A view that crashes puts the terminal back and exits with 101. Upstream exits with 1.
- What exists only for npm, Node.js or scriptc has no port, such as downloading a compiler, running in a browser, or `build --static`.
- `tree_from_paths` sorts by code point and doesn't know a locale's order.
- Kitty graphics and passing them through tmux are tested by their bytes, and haven't been seen in a real terminal.

## Performance

Measured on an Apple silicon Mac against upstream's own native build with scriptc, and upstream under Node.js 26. Each program is upstream's own and its port, measured by upstream's script in the same pseudo-terminal. Medians:

| | btui | upstream, scriptc | upstream, Node.js |
|---|---:|---:|---:|
| Start to first frame, `hello` | 1.94 ms | 2.02 ms | 71.9 ms |
| Start to exit after one frame, `hello` | 2.18 ms | 2.47 ms | 74.1 ms |
| Memory while idle, `hello` | 2.7 MB | 3.7 MB | 101.1 MB |
| Executable, `hello` | 1.12 MB | 1.71 MB | |
| A frame of 10,000 rows scrolling | 12.6 us | 15.0 us | 25.8 us |
| A frame of a chat, one cell changed | 40.3 us | 65.1 us | 106.2 us |
| A frame of a chat, every row changed | 85.5 us | 124.8 us | 184.8 us |

The time to the first frame is a tie: most of it is the system starting a process. So is CPU use while an app animates, about 1% for both. [bench/RESULTS.md](bench/RESULTS.md) has every number with its spread, and `bench/measure.py` measures them again.

## Documentation

- [Guide](docs/guide/README.md): concepts, and a page for each kind of work.
- [Reference](docs/reference/components.md): every public item, checked against the source.
- [Agent skill](skills/btui/SKILL.md): teaches a coding agent to write btui apps.
- [Decisions](docs/DECISIONS.md): why the port is shaped as it is, and what it uses of Blood's own packages.
- [Compiler problems](docs/COMPILER.md): what stopped working code on Blood 0.0.28, with small programs.

## Work on it

```console
$ tools/setup.sh        # clones upstream at the pinned commit into .upstream
$ blood test
$ python3 tools/pty_check.py
$ python3 tools/run_examples.py
$ python3 tools/parity.py write --run
$ node tools/component_diff/run.mjs
```

[Porting](docs/PORTING.md) has the conventions, and [Progress](docs/PROGRESS.md) what is left.

## License

Apache-2.0, as upstream. [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) lists what is ported and changed, and the Unicode, font and map data. Each ported file names its source in its first line.
