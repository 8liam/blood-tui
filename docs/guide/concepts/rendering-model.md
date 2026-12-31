# Rendering model

A btui app draws its whole screen from its state. You never move a cursor or patch a cell.

```blood
struct App { count: i64 = 0 }

fn view(mut app: App, mut f: btui.Frame) {
    f.text(0, 0, "Count: ${app.count}")
    f.text(0, 1, "Press + to count, q to quit", f.theme.muted)
    if f.unhandled_key() is .Some(key) {
        match key.text {
            "+" => { app.count += 1 }
            "q" => { f.stop() }
            _ => { return }
        }
        f.take_event()
    }
}

pub fn main() needs { std.sys.Stdio } fails { btui.TerminalError, std.sys.IoError } {
    provide { btui.Live } {
        let app = btui.run(App {}, view)?
        std.sys.Stdio.write_out("Counted to ${app.count}\n")?
    }
}
```

`btui.run` owns the state, passes it to the view, and gives it back after `f.stop()`.

## The view runs more than once

The view runs for two reasons:

- To draw. The screen starts empty, and what the view writes is the next frame.
- To hear an event. A key, a click or a focus change is meant for one part or for the app. Drawing is off, and only the target sees the event.

A key that something handles costs at least two runs: one to deliver it and one to draw. When the first part asked leaves the key alone, the view runs again for the next one in line. It also draws again when the frame it drew moved the focus.

So a view has to be repeatable. Change state because of an event, or, for motion, only while the view draws. `f.is_drawing()` tells the runs apart. A view that steps a simulation or draws a lot hears its keys first and then returns:

<!-- blood
struct App { frames: i64 = 0 }
-->

```blood view
if f.unhandled_key() is .Some(key) && key.text == "q" { f.stop() }
if !f.is_drawing() { return }
app.frames += 1
f.text(0, 0, "Frame ${app.frames}")
```

Don't return early above a component. A component hears its events where the view draws it, so a view that returns first never delivers them.

This is the main difference from tui, where a component keeps a callback from the last frame and calls it. Here a handler reads the current state every time, at the cost of the extra run.

## The frame

| Field or method | What it is |
|---|---|
| `f.rect` | The whole screen: `x`, `y`, `columns`, `rows` |
| `f.text(x, y, text, style)` | Writes one line. `f.write` does the same and gives the column after it |
| `f.paint(rect, style)` | Fills a rect with a background |
| `f.cells`, `f.styles` | The cells, and the table of styles they point into |
| `f.theme` | The styles components draw with |
| `f.cursor` | Where the terminal's cursor shows, or `.None`. A focused input sets it |
| `f.time`, `f.delta` | Milliseconds since the app started, and since the last frame. `delta` is 0 while the view hears an event |
| `f.fps` | Frames the terminal got in the last second. Always 0 in a test app |
| `f.copy_text(text)` | Puts text on the system clipboard, through the terminal |

`f.text` takes a style's settings as labels, or a whole style:

```blood view
f.text(0, 0, "Ready", bold: true)
f.text(0, 1, "Failed", fg: .Rgb(0xf85149), bold: true)
f.text(0, 2, "Press q to quit", f.theme.muted)
```

## When a frame is drawn

An app without `fps` sleeps until something happens. It draws after:

- an event that something handled
- a resize
- `f.animate()`, a sixtieth of a second later
- `f.redraw_after(ms)`, that many milliseconds later
- `f.redraw()`, right after this run
- a `Waker` from another thread

An event counts as handled when a component used it or the view called `f.take_event()`. A view that changes state without calling it won't see the change until the next frame.

With `fps`, the app draws that many frames a second:

<!-- blood
struct App { at: f64 = 0.0 }
-->

```blood
fn moving(mut app: App, mut f: btui.Frame) {
    if !f.is_drawing() { return }
    app.at += f.delta / 40.0
    f.text(app.at.to_i64() % std.num.max(1, f.rect.columns), 0, "●", f.theme.primary)
}

pub fn main() fails { btui.TerminalError } {
    provide { btui.Live } {
        btui.run(App {}, moving, fps: 30.0)?
        ()
    }
}
```

[Motion](../guides/motion.md) covers springs, timers and threads.

## Several keys in one read

One read from the terminal can bring a burst of keys. They are handled in order. A run of arrow keys, page keys or wheel reports that a component takes is drawn once, at the end. A key that types, acts, or changes a controlled value is drawn before the next one.

<!-- blood
struct Log { lines: Vec<str> }
fn log_view(mut app: Log, mut f: btui.Frame) {
    let screen = f.rect
    let _ = btui.scroll_area(mut f, screen, id: "log", lines: app.lines)
}
-->

```blood test
let lines: Vec<str> = ["line $n" for n in 0..100]
let app = btui.test_app(Log { lines: lines }, log_view, columns: 20, rows: 5)
let before = app.frame().generation
app.input("\u{1b}[B\u{1b}[B\u{1b}[B")
assert app.screen()[0].starts_with("line 3")
assert app.frame().generation == before + 1
```

Three Down keys scrolled three rows and drew one frame.

## What reaches the terminal

After the first frame, the renderer writes only the cells that changed. It wraps them in synchronized output, so a terminal that supports it never shows half a frame. When the output is a pipe, a file or `TERM=dumb`, only the text of the frame is written.

`btui.run` uses the alternate screen. With `rows: .Some(3)` the app draws in three rows below the cursor, and its last frame stays in the scrollback.

## Lower down

`btui.Renderer`, `btui.Cells` and `btui.Styles` work without an app. This draws one frame to bytes:

```blood test
let styles = btui.Styles.new()
let accent = styles.style(bold: true)
let cells = btui.Cells.new(20, 3)
let inside = btui.draw_box(mut cells, btui.Rect { columns: 20, rows: 3 }, title: "Hello")
let _ = cells.write(inside.x, inside.y, "inside", accent)
let renderer = btui.Renderer.new()
renderer.render(cells, styles)
assert renderer.bytes().len() > 0
assert cells.row_text(1).contains("inside")
```

`btui.Terminal` takes over the terminal and reads keys. Use `btui.run` unless you have to own the loop: it adds focus, components and the test app. `btui.start` sits between the two. It runs an app a step at a time, for a program that does its own work between frames.
