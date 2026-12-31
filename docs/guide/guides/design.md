# Design

This page is about screens that are easy to read, and programs that behave in a pipe.

## Three surfaces

Use one color for the screen, one for panels on it, and one for what lies over both:

```blood
const PAGE: btui.Style = .{ bg: .Rgb(0x0d1117), fg: .Rgb(0xc9d1d9) }
const PANEL: btui.Style = .{ bg: .Rgb(0x161b22), fg: .Rgb(0xc9d1d9) }
const OVERLAY: btui.Style = .{ bg: .Rgb(0x21262d), fg: .Rgb(0xf0f6fc) }

fn view(mut _app: (), mut f: btui.Frame) {
    f.paint(f.rect, PAGE)
    let panel = btui.Rect { x: 2, y: 1, columns: f.rect.columns - 4, rows: 6 }
    f.paint(panel, PANEL)
    f.text(panel.x + 1, panel.y + 1, "Builds", btui.merge_styles(PANEL, f.theme.heading))
    f.text(panel.x + 1, panel.y + 2, "All checks passed", btui.merge_styles(PANEL, f.theme.success))
    let dialog = btui.Rect { x: 4, y: 4, columns: 24, rows: 3 }
    f.paint(dialog, OVERLAY)
    f.text(dialog.x + 1, dialog.y + 1, "Delete this build?", OVERLAY)
}

test "text keeps the panel's background" {
    let app = btui.test_app((), view, columns: 40, rows: 10)
    assert app.cell(3, 2).bg == .Rgb(0x161b22)
}
```

Text replaces the whole style of its cells, background included. On a painted surface, put the surface's style under the text's with `btui.merge_styles`.

A step of a few levels between two colors can't be seen on many screens. Where two surfaces touch, leave a gap or draw a border.

An app that paints its own background should also set the theme's `surface`, or its fields and buttons are tinted for the terminal's background instead of yours:

```blood view
let surface = btui.surface_for(0x0d1117)
f.paint(btui.Rect { columns: 20, rows: 1 }, surface)
```

`btui.surface_for` makes a tint for a background. Give it to the app as `btui.Theme { surface: .Own(btui.surface_for(0x0d1117)), ..btui.default_theme() }`.

## Color means something

The theme has a role for each meaning: `success`, `warning`, `destructive`, `info`, and `primary` for what matters most now. Put the color on the value that carries the meaning, and leave the label plain:

```blood view
f.text(1, 1, "Disk", f.theme.muted)
f.text(6, 1, "91% full", f.theme.warning)
```

The default theme uses the terminal's own 16 colors. They follow the user's choice of light or dark, but you can't know what they look like. An app that paints its background should set every role it uses:

```blood
fn my_theme() -> btui.Theme {
    btui.Theme {
        primary: .{ fg: .Rgb(0x58a6ff), bold: true }
        success: .{ fg: .Rgb(0x3fb950) }
        warning: .{ fg: .Rgb(0xd29922) }
        destructive: .{ fg: .Rgb(0xf85149) }
        muted: .{ fg: .Rgb(0x8b949e) }
        highlight: .{ bg: .Rgb(0x1f6feb), fg: .Rgb(0xffffff) }
        border: .{ fg: .Rgb(0x30363d) }
        surface: .Own(btui.surface_for(0x0d1117))
        ..btui.default_theme()
    }
}
```

Some people can't tell your colors apart, and some terminals have none. Say it in words too, or with a mark such as `✓`.

## Space

One pane should have most of the screen:

```blood
fn deploys_view(mut _app: (), mut f: btui.Frame) {
    let page = btui.inset(f.rect, 1, 2)
    let (main, side) = btui.columns2(page, -3, -1, 2)
    let border = f.styles.style(f.theme.border)
    let title_style = f.styles.style(f.theme.heading)
    let body = btui.draw_box(mut f.cells, main, title: "Deploys", style: border, title_style: .Some(title_style))
    let (header, rows) = btui.rows2(btui.inset(body, 0, 1), 1, -1)
    f.text(header.x, header.y, "Status", f.theme.muted)
    f.text(rows.x, rows.y, "Ready", f.theme.success)
    f.text(side.x, side.y, "Details", f.theme.heading)
    f.text(side.x, side.y + 2, "No deploy selected", f.theme.muted)
}
```

- Leave a cell or more around the page, and one between panes.
- Leave a cell inside a border.
- Align labels left and numbers right. A `TableColumn` takes `align: .Right`.
- Don't put a box in a box. A heading and a gap separate as well.

## Parts that show numbers

```blood
struct Stats { chart: btui.Chart, latency: Vec<f64> = [3.0, 5.0, 4.0, 8.0, 6.0, 9.0, 7.0] }

fn stats_view(mut app: Stats, mut f: btui.Frame) {
    let (meter, trend, graph) = btui.rows3(f.rect, 1, 1, -1)
    btui.draw_meter(mut f, meter, 0.72, style: .Some(f.theme.success))
    btui.draw_sparkline(mut f, trend, app.latency, min: 0.0, max: .Some(10.0))
    app.chart.draw(mut f, graph, series: [btui.ChartSeries { values: app.latency }])
}
```

- `draw_meter` shows one value from 0 to 1. It fills every row of its rect, so give it one. Write the number beside it.
- `draw_sparkline` shows the last values, one for each column, newest at the right. Set `min` and `max` to compare two of them.
- `Chart` draws lines with an axis, for when a sparkline is too small. Start it with `btui.Chart.new()` and keep it in the state.
- `table` lines up text in columns and handles the keys.

## Keep stdout for data

Draw on stderr if the program's output goes to another program:

```blood
struct Pick { items: Vec<btui.ListboxItem> = [.{ value: "main" }, .{ value: "docs" }], picked: str = "" }

fn pick_view(mut app: Pick, mut f: btui.Frame) {
    let screen = f.rect
    let list = btui.listbox(mut f, screen, id: "branch", items: app.items)
    if list.changed is .Some(change) {
        app.picked = change.value
        f.stop()
    }
}

pub fn main() -> u8 fails { btui.TerminalError, std.sys.IoError } {
    provide { btui.Live, std.sys.SystemStdio } {
        let ended = btui.run_until_done(Pick {}, pick_view, streams: .Stderr)?
        if ended.code != 0 { return ended.code }
        std.sys.Stdio.write_out("${ended.state.picked}\n")?
        0
    }
}
```

`branch=$(pick)` then shows the list on the terminal and puts the choice in the variable. `run_until_done` returns the state and the exit code, 130 after Ctrl+C.

Prompts take the same option. For a `--json` flag, draw nothing and write only the JSON.

## When the input is a pipe

[Prompts](prompts.md#pipes) read lines when the input isn't a terminal. For an app of your own, ask first:

```blood main
let streams: btui.TerminalStreams = .Stderr
if !streams.input_is_terminal() {
    std.sys.Stdio.write_err_bytes("pick needs a terminal\n")?
}
```

## Look at it

1. Run the app at 80 by 24 and in a wide window. See that nothing is cut off and the columns line up.
2. Print `app.screen()` in a test at both sizes. It shows the spacing, and `app.cell(x, y)` the colors.
3. Look at it on a light terminal and a dark one.

When a row is too narrow, shorten the label and keep the value.
