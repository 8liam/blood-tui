# Testing

`btui.test_app` runs an app on a screen in memory. It needs no terminal, so it runs in CI under `blood test`.

```blood
struct App {
    fruits: Vec<btui.ListboxItem> = [.{ value: "apple" }, .{ value: "banana" }, .{ value: "cherry" }]
    picked: str = ""
}

fn view(mut app: App, mut f: btui.Frame) {
    let screen = f.rect
    let list = btui.listbox(mut f, screen, id: "fruits", items: app.fruits)
    if list.changed is .Some(change) { app.picked = change.value }
}

test "picking a fruit" {
    let app = btui.test_app(App {}, view, columns: 20, rows: 3, mouse: .Motion)
    assert app.screen() == [" apple", " banana", " cherry"]
    app.press("down")
    assert app.cell(1, 1).inverse
    let .Some(at) = app.find("cherry") else { return }
    app.click(at.x, at.y)
    assert app.state().picked == "cherry"
}
```

Each key is drawn before the next one is sent, so what you read is always the current screen.

## Send

| Call | What it does |
|---|---|
| `press("ctrl+k")` | One key by its name |
| `type_text("hello")` | Text, one key at a time |
| `input("\u{1b}[200~pasted\u{1b}[201~")` | The bytes a terminal would send. This is a paste |
| `click(x, y)`, `wheel(x, y, true)` | The mouse, on a cell counted from 0. The wheel goes down for `true`. The app needs `mouse: .Motion` or `.Clicks` |
| `advance(16.0)` | Moves the clock by milliseconds, and draws what is due |
| `resize(100, 40)` | Changes the screen's size |
| `focus("search")` | Moves the focus |
| `update { mut app => .. }` | Changes the state from outside, as a finished download would |

## Read

| Call | What it gives |
|---|---|
| `screen()` | The screen as lines, without spaces at their ends |
| `find("text")` | The cell where the text starts, or `.None` |
| `cell(x, y)` | One cell's text, colors, attributes and link |
| `state()` | The app's state |
| `focused()` | The id of the part with the focus, such as `"fruits/content"` |
| `copied()` | What went to the clipboard |
| `scrollback()` | What an inline app printed above its frame |
| `stopped()` | The exit code once the app stopped, or `.None` |
| `frame()` | The last frame: its cursor, its rect, its theme |

## Options

`test_app` takes labels as `run` does: `fps`, `theme`, `glyphs`, `spacing`, `mouse`, `wheel_rows`. It has some of its own: `columns` and `rows` for the screen, 80 by 24 unless set, `colors`, `background` for what the terminal says its background is, and `cell_size`, `pixel_size` and `graphics` for images. Give it at least one label. Without any, Blood 0.0.28 refuses the call with `argument_arity_mismatch`.

## What a tested view can't do

`test_app` stores the view. A stored function can't capture a variable or use a service, so a view that reads files can't be tested this way. Split it: let `main` hand the data to the state, or put the part that needs the service in the closure you give `btui.run`, and test the rest.

```blood
struct Notes { lines: Vec<str> = [] }

fn notes_view(mut app: Notes, mut f: btui.Frame) {
    for index in 0..app.lines.len() { f.text(0, index.to_i64(), app.lines[index]) }
}

test "the view draws the notes it is given" {
    let app = btui.test_app(Notes { lines: ["one", "two"] }, notes_view, columns: 10, rows: 2)
    assert app.screen() == ["one", "two"]
}
```

## Time

An animation moves only when `advance` says so:

```blood
struct Panel { width: btui.Transition }

fn panel_view(mut app: Panel, mut f: btui.Frame) {
    let width = app.width.update(mut f)
    f.text(0, 0, "${width.round().to_i64()}")
}

test "the panel is open after its transition" {
    let app = btui.test_app(Panel { width: btui.Transition.new(0.0, duration: 200.0) }, panel_view, columns: 10, rows: 1)
    app.update { mut app => app.width.to(30.0) }
    app.advance(100.0)
    app.advance(150.0)
    assert app.screen()[0] == "30"
}
```

## A real terminal

A test app has no terminal, so it can't tell you whether an app restores one. Run the program under a pseudo-terminal for that. This repository does so with Python in [tools/pty_check.py](../../../tools/pty_check.py).
