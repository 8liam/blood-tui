# Design

## Colors

- The default theme uses the terminal's 16 colors and follows a light or dark terminal. Keep it unless the app needs its own look.
- An app that paints its background must set every role it uses, and `surface`, or fields and buttons are tinted for the terminal's background.
- Use a color for a meaning: `success`, `warning`, `destructive`, `info`. Put it on the value and leave the label in `muted`.
- Say it in words or with a mark too. Not every terminal has colors.

```blood
const BACK: u32 = 0x0d1117
const PAGE: btui.Style = .{ bg: .Rgb(BACK), fg: .Rgb(0xc9d1d9) }

fn theme() -> btui.Theme {
    btui.Theme {
        primary: .{ fg: .Rgb(0x58a6ff), bold: true }
        success: .{ fg: .Rgb(0x3fb950) }
        muted: .{ fg: .Rgb(0x8b949e) }
        highlight: .{ bg: .Rgb(0x1f6feb), fg: .Rgb(0xffffff) }
        surface: .Own(btui.surface_for(BACK))
        ..btui.default_theme()
    }
}

fn view(mut _app: (), mut f: btui.Frame) {
    f.paint(f.rect, PAGE)
    let page = btui.inset(f.rect, 1, 2)
    let (main, side) = btui.columns2(page, -3, -1, 2)
    f.text(main.x, main.y, "Deploys", btui.merge_styles(PAGE, f.theme.heading))
    f.text(main.x, main.y + 2, "Ready", btui.merge_styles(PAGE, f.theme.success))
    f.text(side.x, side.y, "Nothing selected", btui.merge_styles(PAGE, f.theme.muted))
}

pub fn main() fails { btui.TerminalError } {
    provide { btui.Live } {
        btui.run((), view, theme: theme())?
    }
}

test "text keeps the page's background" {
    let app = btui.test_app((), view, columns: 60, rows: 8, theme: theme())
    assert app.cell(2, 1).bg == .Rgb(BACK)
    assert app.screen()[3].contains("Ready")
}
```

`f.text` replaces a cell's whole style. On a painted surface, merge the surface's style under the text's.

## Space

- Give one pane most of the width.
- Leave a cell or more around the page, a gap between panes, and a cell inside a border.
- Draw one level of border. Don't put a box in a box.
- Align labels left and numbers right: `align: .Right` in a `TableColumn`.

## Parts

| Call | For |
|---|---|
| `btui.draw_box(mut f.cells, rect, title: ..)` | A group. Gives the rect inside |
| `btui.draw_meter(mut f, rect, 0.72)` | One value from 0 to 1. One row high |
| `btui.draw_sparkline(mut f, rect, values, min: 0.0, max: .Some(10.0))` | The last values |
| `Chart.draw` | Lines with an axis. Keep the `btui.Chart.new()` in the state |
| `btui.draw_canvas` | Shapes in pixels or braille dots |
| `btui.draw_shader` | A color for each pixel of one part of the screen |

## Streams

- If the program's output is data, draw with `streams: .Stderr` and write the data to stdout after `btui.run_until_done` returns.
- For `--json`, draw nothing.
- Prompts read lines when the input is a pipe. An app of your own can ask `streams.input_is_terminal()`.

## Check the screen

1. Write a test at 80 by 24 and one at a narrow size, and look at `app.screen()` with `dbg`.
2. Check a color with `app.cell(x, y).fg` or `.bg`.
3. Run it in a real terminal. When a row is too narrow, shorten the label and keep the value.
