# Performance

A view describes the whole screen in each frame. btui compares the cells with what the terminal shows and sends the ones that changed. This page says what costs time in that, and how to measure it.

There are no numbers here yet. When they have been measured on an idle machine, they will be in `bench/RESULTS.md`. tui's own numbers don't apply to btui.

## When a view runs

The view runs once to draw. It runs once more for each key or mouse event, with drawing muted, so that components can hear it. So work that only the screen needs belongs after this line:

```blood view
let _ = btui.input(mut f, btui.Rect { columns: 20, rows: 1 }, id: "search")
if !f.is_drawing() { return }
btui.draw_shader(mut f, btui.Rect { y: 2, columns: 20, rows: 4 }) { x, y, time => btui.rgb(x / 20.0, y / 8.0, time.sin().abs()) }
```

Everything that hears events must come before it, and so must every component. `draw_shader` already does nothing in a muted run. Your own loops don't know about it.

An app without `fps` draws only when something happened. Don't set `fps` for one spinner: `f.animate()` and `f.redraw_after(ms)` stop when you stop calling them.

## What allocates

btui keeps its buffers from frame to frame. The tests in this repository check that many parts, such as lists, shaders and the filter, allocate nothing on a second draw. Your view can still do it:

- Building a list of items or a string in each frame allocates. Keep them in the state, and build them when they change.
- `btui.split` returns a `Vec`. `rows2`, `rows3`, `rows4`, `columns2`, `columns3` and `columns4` don't allocate.
- `Markdown.lines` keeps what it laid out, so keep the `Markdown` in the state.
- Give a `scroll_area` a `total` and draw only the rows in view. See [Long lists](long-lists.md).

A test can count:

```blood
struct App { rows: Vec<str> = ["one", "two", "three"] }

fn view(mut app: App, mut f: btui.Frame) {
    let screen = f.rect
    let _ = btui.scroll_area(mut f, screen, id: "log", lines: app.rows)
}

test "drawing again allocates nothing" {
    let app = btui.test_app(App {}, view, columns: 20, rows: 3)
    app.redraw()
    let before = std.perf.heap_allocs()
    app.redraw()
    assert std.perf.heap_allocs() == before
}
```

## Measure in a terminal

`f.fps` is the rate the terminal really got. Show it while you work on something that moves:

```blood view
f.text(0, 0, "${f.fps.round().to_i64()} fps", f.theme.muted)
```

Build with `blood build --release` before you judge the speed.

## The benchmarks

`bench/measure.py` runs the same programs in btui, in tui's native build and in tui under Node.js, in one pseudo-terminal harness: time to the first frame, time to exit, memory, busy time, frames, rendering and file sizes.

```console
$ tools/setup.sh
$ python3 bench/measure.py --upstream DIR --quick
```

`DIR` is a copy of tui with its dependencies installed. `--only first,memory` picks some of the measurements, and `--write` puts the tables in `bench/RESULTS.md`. Leave `--quick` out for numbers you want to keep, and let the machine do nothing else.
