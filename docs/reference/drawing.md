# Drawing

Boxes, meters, charts, pixels, shaders and images. For text, see [Draw text](app.md#draw-text).

Each function draws in a rect of the frame and leaves the rest alone. None takes keys or the mouse.

## Box

```blood view
let muted = f.styles.style(f.theme.muted)
let whole = f.rect
let inside = btui.draw_box(mut f.cells, whole, title: "Files", style: muted)
f.text_in(inside, inside.x, inside.y, "README.md")
```

`draw_box` takes the cells and a style's id, where the other functions here take the frame and a
`Style`.

<!-- functions: draw_box -->
- `draw_box(mut cells: Cells, rect: Rect, options: BoxOptions = .{}) -> Rect`<br>Draws a border around `rect`, with an optional title in its top edge, and returns the rect inside it.
<!-- end -->

<!-- fields: BoxOptions -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `border` | `Border` | `.Rounded` | The lines it draws. |
| `style` | `u32` | `0` | A style's id, from `f.styles.style`. |
| `title` | `view str` | `""` | Text in its top edge. |
| `title_style` | `Option<u32>` | `.None` | The title's style, or the border's. |
<!-- end -->

<!-- cases: Border -->
`.Rounded`, `.Single`, `.Double`, `.Heavy`, `.Ascii`
<!-- end -->

## Meter

```blood view
let bar = btui.Rect { rows: 1, ..f.rect }
btui.draw_meter(mut f, bar, 0.4)
```

<!-- functions: draw_meter -->
- `draw_meter(mut f: Frame, rect: Rect, value: f64, options: MeterOptions = .{})`<br>A bar filled from the left to `value`, from 0 to 1, in eighths of a cell: progress, a quota, CPU or memory, health. It fills every row of `rect`.
<!-- end -->

<!-- fields: MeterOptions -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `style` | `Option<Style>` | `.None` | The filled part. The theme's `primary` by default. |
| `track` | `Option<Style>` | `.None` | The rest. The theme's `muted` by default. |
<!-- end -->

## Sparkline

<!-- blood
struct App { latency: Vec<f64> }
-->
```blood view
let row = btui.Rect { rows: 1, ..f.rect }
btui.draw_sparkline(mut f, row, app.latency, max: .Some(100.0))
```

<!-- functions: draw_sparkline -->
- `draw_sparkline(mut f: Frame, rect: Rect, values: [f64], options: SparklineOptions = .{})`<br>A number's recent history as bars, one value for each column with the newest at the right: latency, throughput, prices. Only the last values that fit are shown, and they rise in eighths of a cell through every row of `rect`.
<!-- end -->

<!-- fields: SparklineOptions -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `min` | `f64` | `0.0` | The value at the bottom. |
| `max` | `Option<f64>` | `.None` | The value at the top. The largest shown by default. |
| `style` | `Option<Style>` | `.None` | The theme's `primary` by default. |
<!-- end -->

## Chart

```blood
struct App { chart: btui.Chart, cpu: Vec<f64>, memory: Vec<f64> }

fn percent(value: f64) -> str { "${value.floor().to_i64()}%" }

fn view(mut app: App, mut f: btui.Frame) {
    let rect = f.rect
    let series = [
        btui.ChartSeries { values: app.cpu },
        btui.ChartSeries { values: app.memory, style: .Some(f.theme.muted) },
    ]
    app.chart.draw(mut f, rect, series: series, min: .Some(0.0), max: .Some(100.0), format: .Some(percent))
}
```

A chart draws lines, with labels at the top and bottom of its axis. It has no legend, no labels along
the bottom, and no bars.

<!-- functions: Chart -->
- `Chart.new() -> Chart`<br>A chart with nothing drawn yet. Keep it in the app's state.
- `Chart.draw(mut chart: Chart, mut f: Frame, rect: Rect, options: ChartOptions)`<br>Draws the series in `rect`. The labels are left out when the rect has one row or is too narrow for them.
<!-- end -->

<!-- fields: ChartOptions -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `series` | `[ChartSeries]` |  | The lines, each drawn over the ones before. |
| `min` | `Option<f64>` | `.None` | The value at the bottom. The smallest shown by default. |
| `max` | `Option<f64>` | `.None` | The value at the top. The largest shown by default. |
| `format` | `Option<fn(f64) -> str>` | `.None` | How the axis writes a value. Up to two decimals by default. |
<!-- end -->

`ChartSeries`:

<!-- fields: ChartSeries -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `values` | `[f64]` |  | The values, spread evenly across the chart. One that isn't a number is a gap. |
| `style` | `Option<Style>` | `.None` | Its line's style. The theme's `primary` by default. |
<!-- end -->

## Canvas

```blood
struct App { canvas: btui.Canvas }

fn view(mut app: App, mut f: btui.Frame) {
    let rect = f.rect
    app.canvas.resize(rect.columns, rect.rows)
    app.canvas.circle(10.0, 10.0, 6.0, 0xffaa00)
    app.canvas.line(0.0, 0.0, 20.0, 20.0, 0xffffff)
    btui.draw_canvas(mut f, rect, app.canvas)
}
```

Make the canvas with `btui.Canvas.new()` and keep it in the app's state. A color is `0xrrggbb`.

<!-- cases: CanvasMode -->
`.Blocks`, `.Braille`
<!-- end -->

<!-- functions: Canvas, draw_canvas -->
- `Canvas.new(mode: CanvasMode = .Blocks) -> Canvas`<br>A canvas with no pixels, until `resize` gives it some.
- `Canvas.resize(mut canvas: Canvas, columns: i64, rows: i64)`<br>Sizes the canvas to `columns` by `rows` cells, and empties it. It keeps its memory where that's enough. A size no screen can have is no cells.
- `Canvas.clear(mut canvas: Canvas, color: i64 = NO_PIXEL)`<br>Sets every pixel to `color`, or empties them all.
- `Canvas.get(canvas: Canvas, x: f64, y: f64) -> i64`<br>A pixel's color, or `NO_PIXEL` when it's empty or outside.
- `Canvas.set(mut canvas: Canvas, x: f64, y: f64, color: i64)`<br>Sets a pixel to `color`, or empties it with `NO_PIXEL`.
- `Canvas.line(mut canvas: Canvas, x0: f64, y0: f64, x1: f64, y1: f64, color: i64)`<br>A line from one pixel to another, both ends included. It's cut to the canvas first, so one reaching far outside costs only what it shows.
- `Canvas.rect(mut canvas: Canvas, x: f64, y: f64, width: f64, height: f64, color: i64)`<br>A filled rectangle of `width` by `height` pixels.
- `Canvas.circle(mut canvas: Canvas, x: f64, y: f64, radius: f64, color: i64)`<br>A filled circle around a point.
- `draw_canvas(mut f: Frame, rect: Rect, canvas: Canvas)`<br>Puts a canvas on the screen at `rect`'s top left, as far as both reach. A cell with no pixels set is left as it was, so text or a background drawn first shows through.
<!-- end -->

<!-- fields: Canvas -->
| Field | Type | Meaning |
| --- | --- | --- |
| `mode` | `CanvasMode` |  |
| `width` | `i64` | Pixels across. |
| `height` | `i64` | Pixels down. |
<!-- end -->

<!-- consts: NO_PIXEL -->
| Constant | Type | Value | Meaning |
| --- | --- | --- | --- |
| `NO_PIXEL` | `i64` | `-1` | What `Canvas.get` gives for a pixel with no color, and what `set` takes to empty one. |
<!-- end -->

## Shader

```blood view
let rect = f.rect
btui.draw_shader(mut f, rect) { x, y, time => btui.rgb((x * 0.1 + time).sin(), 0.2, y * 0.05) }
```

A shader moves only when frames are drawn. Give the app an `fps`, or ask for the next frame in the
view.

<!-- functions: draw_shader, rgb -->
- `draw_shader(mut f: Frame, rect: Rect, shade: (f64, f64, f64) -> u32)`<br>Fills `rect` with a shader: `shade` is called for every pixel of every frame, two to a cell, one above the other, so the rect is `columns` pixels across and `rows * 2` down. It gets where the pixel is, from the rect's top left, and the frame's time in seconds, and gives a color, `0xrrggbb`. Colors are kept in the cells' styles at 32 levels a channel, dithered, so a full screen of them adds no styles and allocates nothing.
- `rgb(red: f64, green: f64, blue: f64) -> u32`<br>A color from red, green and blue, each 0 to 1 and clamped: what a shader usually returns.
<!-- end -->

## Image

```blood
struct App { photo: btui.Image }

fn red_square() -> btui.Image {
    let pixels: Vec<u8> = []
    for _ in 0..16 * 16 {
        for byte in [0xffu8, 0, 0, 0xff] { pixels.push(byte) }
    }
    btui.Image.new(pixels, 16, 16)
}

fn view(mut app: App, mut f: btui.Frame) {
    let rect = f.rect
    btui.draw_image(mut f, rect, mut app.photo)
}
```

`Image` takes pixels. btui doesn't read image files. `f.graphics` says whether images are drawn as
images or in half blocks. `run` decides it from the environment.

<!-- functions: Image, draw_image, update_image, free_image -->
- `Image.new(move pixels: Vec<u8>, width: i64, height: i64) -> Image`<br>An image of `width` by `height` pixels. `pixels` has 4 bytes for each.
- `draw_image(mut f: Frame, rect: Rect, mut image: Image)`<br>Draws an image in `rect`, as large as fits with its shape kept. In a terminal with the kitty graphics protocol's placeholders, such as kitty and Ghostty, it's the image itself, sent once: its cells are text, so what's drawn over them covers it. Elsewhere it's drawn in half blocks.
- `update_image(mut image: Image, move update: ImageUpdate = .{})`<br>Says an image's pixels changed, optionally giving it other pixels and another size. The next `draw_image` sends them under the same id, so the terminal replaces the picture it has instead of keeping both.
- `free_image(mut f: Frame, mut image: Image)`<br>Frees the terminal's copy of an image that won't be drawn again, such as one for a size the window no longer has. Drawing it later sends it again.
<!-- end -->

<!-- fields: Image -->
| Field | Type | Meaning |
| --- | --- | --- |
| `width` | `i64` |  |
| `height` | `i64` |  |
| `pixels` | `Vec<u8>` | Changed in place, they need `update_image` to be drawn. |
<!-- end -->

`ImageUpdate`:

<!-- fields: ImageUpdate -->
| Field | Type | Default |
| --- | --- | --- |
| `pixels` | `Option<Vec<u8>>` | `.None` |
| `width` | `Option<i64>` | `.None` |
| `height` | `Option<i64>` | `.None` |
<!-- end -->

## Graphics support

`run` calls `graphics_of` itself. Inside tmux it draws half blocks unless the
[option](app.md#options) `graphics_passthrough` is on. `passthrough_of` finds out whether it can be:

```blood
fn images_in_tmux(env: btui.TerminalEnv) -> bool needs { std.sys.Process } {
    btui.passthrough_of(env) { args => btui.ask_tmux(args) }
}
```

<!-- functions: graphics_of, passthrough_of, ask_tmux, push_passthrough -->
- `graphics_of(env: TerminalEnv) -> bool`<br>Whether the terminal draws images with the kitty graphics protocol's placeholders: kitty, Ghostty and Rex do, and nothing inside tmux or screen, which don't pass it on. See `passthrough_of` for tmux.
- `passthrough_of(env: TerminalEnv, ask: ([str]) -> str) -> bool`<br>Inside tmux, whether the terminal tmux draws for takes the graphics protocol and tmux passes it on: since 3.3, and only with `allow-passthrough` on. The pane's own TERM names tmux, not the terminal a client draws in, so tmux is asked for it, for this pane and its set of options. `ask` is `ask_tmux`, unless a test answers instead.
- `ask_tmux(args: [str]) -> str needs { std.sys.Process }`<br>What tmux answers a command with, or `""` when it isn't there or fails.
- `push_passthrough(mut out: std.bytes.Bytes, bytes: [u8])`<br>Adds the graphics protocol's escapes in `bytes` to `out` as tmux passes them on: tmux drops an APC it doesn't know, so each escape is wrapped in a DCS of its own, with every ESC in it doubled. What isn't an escape is left out.
<!-- end -->

<!-- fields: TerminalEnv -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `term` | `str` | `""` | `TERM`. |
| `term_program` | `str` | `""` | `TERM_PROGRAM`. |
| `tmux` | `str` | `""` | `TMUX`, set inside tmux. |
| `tmux_pane` | `str` | `""` | `TMUX_PANE`, the pane the app is in. |
<!-- end -->
