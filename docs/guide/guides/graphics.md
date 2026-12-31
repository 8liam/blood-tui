# Shaders and images

`btui.draw_shader` asks a function for the color of every pixel in a rect. A cell holds two pixels, one above the other:

```blood
fn view(mut _app: (), mut f: btui.Frame) {
    let screen = f.rect
    btui.draw_shader(mut f, screen) { x, y, time =>
        btui.rgb(0.5 + 0.5 * (x / 9.0 + time).sin(), 0.5 + 0.5 * (y / 7.0 - time).sin(), 0.8)
    }
}

pub fn main() fails { btui.TerminalError } {
    provide { btui.Live } {
        btui.run((), view, fps: 60.0)?
    }
}
```

`x` and `y` count pixels from the rect's top left, so the rect is `columns` wide and `rows * 2` high. `time` is in seconds. `btui.rgb` takes channels from 0 to 1 and gives a `u32`, `0xrrggbb`.

The colors are kept at 32 levels a channel with a dither, inside the cells themselves. A screen of new colors in each frame adds nothing to the style table and allocates nothing.

`draw_shader` runs the function on one thread, for every pixel of every frame. Keep it to one part of the screen, and look at `f.fps` in a real terminal. [earth.blood](../../../examples/earth.blood), [maze.blood](../../../examples/maze.blood), [fluid.blood](../../../examples/fluid.blood) and [shader.blood](../../../examples/shader.blood) each draw a whole scene this way.

## Canvas

For shapes, use a `btui.Canvas`. It keeps its pixels between frames, so hold it in the state:

```blood
struct App { canvas: btui.Canvas }

fn circle_view(mut app: App, mut f: btui.Frame) {
    let screen = f.rect
    app.canvas.resize(screen.columns, screen.rows)
    app.canvas.line(0.0, 0.0, 19.0, 9.0, 0x454545)
    app.canvas.circle(10.0, 5.0, 3.0, 0x3291ff)
    btui.draw_canvas(mut f, screen, app.canvas)
}

test "the middle of the circle has its color" {
    let app = btui.test_app(App { canvas: btui.Canvas.new() }, circle_view, columns: 20, rows: 5)
    assert app.cell(10, 2).fg == .Rgb(0x3291ff)
}
```

`resize` empties the canvas. `btui.Canvas.new(.Braille)` packs 2 by 4 dots in a cell, with one color for each cell, which suits thin lines.

## Images

`btui.Image.new(pixels, width, height)` takes 4 bytes for each pixel: red, green, blue and alpha. `btui.draw_image` draws it as large as fits, with its shape kept:

```blood
struct Picture { image: btui.Image }

fn gradient() -> btui.Image {
    let pixels: Vec<u8> = []
    for y in 0u64..32 {
        for x in 0u64..64 {
            pixels.push((x * 4).to_u8())
            pixels.push((y * 8).to_u8())
            pixels.push(160)
            pixels.push(255)
        }
    }
    btui.Image.new(move pixels, 64, 32)
}

fn picture_view(mut app: Picture, mut f: btui.Frame) {
    let screen = f.rect
    btui.draw_image(mut f, screen, mut app.image)
}

test "an image is drawn in half blocks" {
    let app = btui.test_app(Picture { image: gradient() }, picture_view, columns: 20, rows: 5)
    assert app.cell(1, 1).text == "▀"
}
```

In kitty, Ghostty and Rex the terminal draws the image itself, through the kitty graphics protocol. It is sent once. Its cells are text, so a dialog drawn over it covers it. Other terminals get half blocks.

Inside tmux an app draws half blocks too, unless you turn on `graphics_passthrough` and tmux passes the escapes on. `btui.passthrough_of` finds out whether it does.

btui reads pixels, not files. Blood's own `image` package decodes PNG and JPEG.

After you change the pixels, call `btui.update_image(mut app.image)`. `btui.free_image` drops the terminal's copy of one you won't draw again.

## The terminal's pixels

A terminal scales an image to its cells. To draw at the real resolution, make the image `rect.columns * cell.width` by `rect.rows * cell.height` pixels:

```blood view
let line = match f.cell_size {
    .Some(cell) => "${f.rect.columns * cell.width} by ${f.rect.rows * cell.height} pixels"
    .None => "This terminal doesn't say how big a cell is"
}
f.text(0, 0, line)
```

`f.cell_size` is one cell in device pixels, and `f.pixel_size` the screen. Both are `.None` until the terminal answers, and some never do. Keep the image until the size changes. [image.blood](../../../examples/image.blood) does this for a Mandelbrot set.

A test sets them with `cell_size` or `pixel_size`.
