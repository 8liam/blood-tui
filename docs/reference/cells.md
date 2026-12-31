# Cells and styles

The screen as a grid of cells, the styles they're drawn in, and the terminal under them.

An app draws with [`Frame`](app.md#frame), whose `cells` and `styles` are the values here. Use them on
their own to draw off screen, to write a frame loop, or to test what a function draws.

```blood test
let cells = btui.Cells.new(8, 2)
let styles = btui.Styles.new()
let red = styles.style(fg: btui.hex("#ff0000"), bold: true)
let _ = cells.write(0, 0, "Total 42", red)
assert cells.row_text(0) == "Total 42"
assert cells.row_text(1) == "        "
```

## Rect

<!-- fields: Rect -->
| Field | Type | Default |
| --- | --- | --- |
| `x` | `i64` | `0` |
| `y` | `i64` | `0` |
| `columns` | `i64` | `0` |
| `rows` | `i64` | `0` |
<!-- end -->

Everything that draws in a rect leaves the cells outside it alone. To split one, see
[Layout](app.md#layout).

## Style

```blood view
f.text(0, 0, "Saved", fg: .Rgb(0x30a14e), bold: true)
f.text(0, 1, "Warning", bg: .Index(3), italic: true)
```

<!-- fields: Style -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `fg` | `Color` | `.Unset` | The text's color. |
| `bg` | `Color` | `.Unset` | The background's color. |
| `bold` | `bool` | `false` |  |
| `dim` | `bool` | `false` |  |
| `italic` | `bool` | `false` |  |
| `underline` | `bool` | `false` |  |
| `inverse` | `bool` | `false` |  |
| `strikethrough` | `bool` | `false` |  |
| `off` | `u8` | `0` | Attribute bits a merge turns off. |
| `link` | `u32` | `0` | A URL's handle from `Styles.link` or `Frame.link`, or 0 for none. |
<!-- end -->

<!-- cases: Color -->
`.Unset`, `.Default`, `.Index(u8)`, `.Rgb(u32)`
<!-- end -->

The palette has 256 colors: 0 to 15 are the terminal's own, and the rest are fixed. A terminal with fewer
colors than a style asks for gets the closest one it has. With `NO_COLOR` it gets the attributes
alone.

`hex` is `.Default` for text that isn't a color, so a typo draws in the terminal's color.

<!-- functions: hex -->
- `hex(text: view str) -> Color`<br>The color `#rrggbb` names, in either case. Anything else is the terminal's default.
<!-- end -->

The attribute bits, for `Style.off` and `Styles.attributes`, are `BOLD`, `DIM`, `ITALIC`, `UNDERLINE`,
`INVERSE` and `STRIKETHROUGH`. A style with `off: btui.BOLD` turns bold off in a style it's merged
over.

<!-- consts: BOLD, DIM, ITALIC, UNDERLINE, INVERSE, STRIKETHROUGH -->
| Constant | Type | Value | Meaning |
| --- | --- | --- | --- |
| `BOLD` | `u8` | `1` | The attribute bits, for `Style.off` and `Styles.attributes`: `BOLD \| DIM`. |
| `DIM` | `u8` | `2` | The bit for dim text. |
| `ITALIC` | `u8` | `4` | The bit for italic text. |
| `UNDERLINE` | `u8` | `8` | The bit for underlined text. |
| `INVERSE` | `u8` | `16` | The bit for swapped text and background colors. |
| `STRIKETHROUGH` | `u8` | `32` | The bit for text with a line through it. |
<!-- end -->

## Styles

A cell holds the id of a style. `Styles` is the table of them. Style 0 is the terminal's default.

<!-- functions: Styles, packed_color -->
- `Styles.new() -> Styles`<br>A table with only the terminal's default style in it.
- `Styles.generation(styles: Styles) -> u64`<br>How many times the table started over, as it does when it fills: ids from before a start are gone. Link handles stay.
- `Styles.link_count(styles: Styles) -> u64`<br>How many URLs are kept.
- `Styles.style(mut styles: Styles, move style: Style = .{}) -> u32`<br>The id of a style, the same one however often it's asked for until the table starts over.
- `Styles.colors(mut styles: Styles, fg: i64, bg: i64) -> u32`<br>The style of two colors and nothing else, each `0xrrggbb` or -1 for the terminal's default: what a canvas draws each cell with, without a style to read.
- `Styles.link(mut styles: Styles, url: view str) -> u32`<br>The handle of a URL, for `Style.link`, or 0 when there's nothing in it to open. Control characters would end the link's escape sequence early, so they're left out, and URLs that are the same without them share a handle. A handle outlives the styles that use it: it stays good until `MOST_LINKS` newer URLs have come, and then opens nothing.
- `Styles.link_url(styles: Styles, handle: u32) -> view str`<br>The URL a handle from `link` opens, or "" for none.
- `Styles.rgb(fg: u32, bg: u32, fg_threshold: f64 = 0.5, bg_threshold: f64 = 0.5) -> u32`<br>The style of two colors, each `0xrrggbb`, kept in the id itself at 32 levels a channel: for colors that change every frame, like a shader's, since it never adds a style. Each color's channels round up from its threshold, 0 to 1, of the way between two levels: 0.5, the default, rounds to the nearest, and a dither varies it from cell to cell.
- `packed_color(id: u32, background: bool) -> u32`<br>A packed style id's color, `0xrrggbb`: its text's, or its background's.
<!-- end -->

<!-- fields: Styles -->
| Field | Type | Meaning |
| --- | --- | --- |
| `foregrounds` | `Vec<i64>` | Each style's text color: `DEFAULT_COLOR`, a palette index, or `RGB \| 0xrrggbb`. |
| `backgrounds` | `Vec<i64>` | Each style's background, as `foregrounds` has it. |
| `attributes` | `Vec<u8>` | Each style's attribute bits: `BOLD \| DIM`. |
| `links` | `Vec<u32>` | Each style's link handle, or 0: see `Styles.link_url`. |
<!-- end -->

<!-- consts: DEFAULT_COLOR, RGB, PACKED, MOST_STYLES, MOST_LINKS -->
| Constant | Type | Value | Meaning |
| --- | --- | --- | --- |
| `DEFAULT_COLOR` | `i64` | `-1` | The terminal's own color, in a style's columns. |
| `RGB` | `i64` | `0x100_0000` | Set in a style's column when the rest of it is `0xrrggbb` and not a palette index. |
| `PACKED` | `u32` | `0x8000_0000` | A style id with this bit has its two colors in it, 5 bits a channel: see `Styles.rgb`. |
| `MOST_STYLES` | `u64` | `0x1_0000` | The most styles a table keeps: an app that draws content in ever-new colors, like truecolor text that never repeats, would otherwise grow it for as long as it runs. |
| `MOST_LINKS` | `u64` | `0x1_0000` | The most URLs kept at once. The oldest one makes way for a new one past that. |
<!-- end -->

## Cells

<!-- functions: Cells, picture_of -->
- `Cells.new(columns: i64, rows: i64) -> Cells`<br>An empty screen. A negative size, or one with more than `MAX_CELLS` cells, leaves it no cells.
- `Cells.reset(mut cells: Cells, columns: i64, rows: i64)`<br>Makes the screen this size and empty, in the memory it has where that's enough. A resize isn't drawing, so it happens while the screen is muted too.
- `Cells.clear(mut cells: Cells)`<br>Empties the screen for the next frame.
- `Cells.write(mut cells: Cells, x: i64, y: i64, text: view str, style: u32 = 0, right: i64 = std.i64.MAX, left: i64 = 0) -> i64`<br>Writes one line of `text` at column `x` of row `y`, in `style`, clipped to `left` and `right` (exclusive) and the screen. Returns the column after the last cell written. A cluster that starts before `left` is left out. A wide character that would cross the right edge is left out and its cell filled with a space.
- `Cells.set_cell(mut cells: Cells, x: i64, y: i64, code_point: u32, style: u32 = 0)`<br>Sets one cell to a single-width character, without the work of `write`: what a canvas, meter or sparkline draws with, cell by cell. Outside the screen it does nothing.
- `Cells.set_cluster(mut cells: Cells, x: i64, y: i64, cluster: view str, style: u32 = 0)`<br>Sets one cell to a character of several code points kept as they are, one cell wide: what an image's placeholders are drawn with. A cluster holding a control code is drawn as one replacement character. Outside the screen it does nothing.
- `Cells.fill(mut cells: Cells, rect: Rect, style: u32 = 0)`<br>Fills a rectangle with spaces in `style`, mending the wide characters it cuts in two.
- `Cells.push_cell_text(cells: Cells, mut out: str, at: u64)`<br>Adds the text of the cell at `at`, counted row by row, to `out`: nothing for the right half of a wide character or past the screen, and U+FFFD for a code with no character behind it.
- `Cells.row_text(cells: Cells, y: i64) -> str`<br>The text of row `y`, as a person would read it: for tests and agents. Off the screen, it's "".
- `picture_of(code_point: u32) -> u32`<br>The character a control code is drawn as, so it never reaches the terminal.
<!-- end -->

<!-- fields: Cells -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `columns` | `i64` |  |  |
| `rows` | `i64` |  |  |
| `chars` | `Vec<u32>` |  | Each cell's code point, or `CLUSTER \| index`. |
| `styles` | `Vec<u32>` |  | Each cell's style id. |
| `widths` | `Vec<u8>` |  | Each cell's width: 0 for the right half of a wide character. |
| `cluster_text` | `std.bytes.Bytes` |  | Cluster text end to end; cluster `i` ends at byte `cluster_ends[i]`. |
| `cluster_ends` | `Vec<u32>` |  |  |
| `ambiguous_width` | `i64` | `1` | Columns an ambiguous-width character takes: 1, or 2. |
| `muted` | `bool` | `false` | While true, every drawing function measures as usual and writes nothing. The app loop sets it for the passes that only deliver an event. |
<!-- end -->

<!-- consts: SPACE, CLUSTER, MAX_CELLS -->
| Constant | Type | Value | Meaning |
| --- | --- | --- | --- |
| `SPACE` | `u32` | `0x20` | What an empty cell holds in `Cells.chars`. |
| `CLUSTER` | `u32` | `0x8000_0000` | Set in `Cells.chars` when the rest of it is a cluster's index and not a code point. |
| `MAX_CELLS` | `i64` | `16_777_216` | The most cells a screen holds. A larger one is made empty. |
<!-- end -->

A wide character takes two cells. Drawing over one half of it clears the other. Control characters are
drawn as pictures, such as `␛`, and never reach the terminal.

Text handed to `write` is one line. To wrap it, see [`wrap`](text.md#wrap-and-cut).

## Cursor

`f.cursor` takes one, to show the terminal's cursor in a cell.

<!-- fields: Cursor -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `x` | `i64` | `0` |  |
| `y` | `i64` | `0` |  |
| `shape` | `Option<CursorShape>` | `.None` | The terminal's own unless set. |
| `blink` | `bool` | `true` | Whether it blinks. It counts only with a `shape`. |
<!-- end -->

<!-- cases: CursorShape -->
`.Block`, `.Underline`, `.Bar`
<!-- end -->

## Renderer

```blood test
let styles = btui.Styles.new()
let renderer = btui.Renderer.new(colors: .Ansi256)
let cells = btui.Cells.new(5, 1)
let _ = cells.write(0, 0, "hello")
renderer.render(cells, styles)
assert renderer.bytes().len() > 0
```

A `Renderer` compares each frame with the one before and writes the bytes for the cells that changed.
`run` has one of its own.

<!-- fields: RendererOptions -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `colors` | `ColorDepth` | `.Truecolor` | How many colors the terminal shows. |
| `inline` | `bool` | `false` | Whether it draws below the cursor. |
| `plain` | `bool` | `false` | Whether it writes text alone. |
<!-- end -->

<!-- functions: Renderer -->
- `Renderer.new(options: RendererOptions = .{}) -> Renderer`<br>A renderer for one terminal, which has drawn nothing yet.
- `Renderer.bytes(renderer: Renderer) -> [u8]`<br>The bytes the last `render` or `leave` wrote. They are good until the next of either.
- `Renderer.render(mut renderer: Renderer, next: Cells, styles: Styles, cursor: Option<Cursor> = .None)`<br>Writes the bytes that turn the terminal's screen into `next`, with the cursor at `cursor` (shown) or hidden. Read them with `bytes`.
- `Renderer.shape_bytes(mut renderer: Renderer, cursor: Option<Cursor>) -> str`<br>The bytes that change the cursor's shape to the one `cursor` asks for, or "" when the terminal already has it. The app writes them before the frame, whose own bytes carry no shape. They are the caller's own: the frame that follows leaves them alone.
- `Renderer.shape_reset(mut renderer: Renderer) -> str`<br>The bytes that give back a cursor shape the app set, for a fullscreen screen that `leave` doesn't end itself. "" when no shape was set.
- `Renderer.print(mut renderer: Renderer, move block: Cells)`<br>Queues a block of cells to print above an inline frame, in the terminal's scrollback, with the next frame. A full-screen frame has no scrollback, and a plain app writes its own text.
- `Renderer.leave(mut renderer: Renderer)`<br>Inline, writes the bytes that leave the last frame on screen and put the cursor on the line under it, as a command's output would: the blank rows at its bottom are cleared, so a frame drawn shorter at its end, like a prompt's answer, takes only its own lines. Read them with `bytes`.
- `Renderer.shape_set(renderer: Renderer) -> bool`<br>Whether the app set the cursor's shape, so the terminal's own must be given back.
- `Renderer.leave_bytes(mut renderer: Renderer) -> [u8]`<br>The bytes `leave` would write now, without leaving: what to write if the app ends before the next frame.
- `Renderer.invalidate(mut renderer: Renderer)`<br>Draws everything next time: after the terminal was cleared, or the colors changed.
- `Renderer.resize(mut renderer: Renderer, columns: i64)`<br>After the terminal changed size: draws everything next time. Inline, it also works out where the frame starts now, as a terminal that wraps its lines again at the new width has moved them: each row longer than the new width takes more rows.
<!-- end -->

### Color depth

<!-- cases: ColorDepth -->
`.None`, `.Ansi16`, `.Ansi256`, `.Truecolor`
<!-- end -->

<!-- functions: color_depth_of, rgb_to_256, rgb_to_16 -->
- `color_depth_of(env: EnvView) -> ColorDepth`<br>The color depth the environment asks for.
- `rgb_to_256(rgb: u32) -> u8`<br>The palette index, 16 to 255, that looks most like `0xrrggbb`.
- `rgb_to_16(rgb: u32) -> u8`<br>The basic color, 0 to 15, that looks most like `0xrrggbb`.
<!-- end -->

`EnvView`:

<!-- fields: EnvView -->
| Field | Type | Default |
| --- | --- | --- |
| `no_color` | `str` | `""` |
| `colorterm` | `str` | `""` |
| `term` | `str` | `""` |
<!-- end -->

## Terminal

`Terminal` takes over the terminal without the rest of an app: no view, no frames. `run` is made with it.

```blood
fn wait_for_key() -> bool needs { btui.Live } fails { btui.TerminalError } {
    let terminal = btui.Terminal.open()?
    defer btui.Terminal.restore(move terminal)
    terminal.write("Press a key")
    let events = btui.TerminalEvents.new()
    while events.keys.is_empty() && !events.closed && events.signal is .None {
        terminal.wait(.None, mut events)
    }
    !events.keys.is_empty()
}
```

A process can have one `Terminal` at a time. There's no Windows console support.

<!-- fields: TerminalOptions -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `streams` | `TerminalStreams` | `.Stdout` | Where keys come from and frames go. |
| `inline` | `bool` | `false` | Keeps the main screen, for an app drawn in the rows below the cursor. |
| `key_events` | `bool` | `false` | Asks for every key's press, repeat and release: what a game needs to know a key is held. |
| `mouse` | `MouseMode` | `.Off` | How much of the mouse to ask for. |
| `key_delays` | `KeyReaderOptions` | `.{}` | How long the key reader holds a partial escape sequence. |
| `plain` | `Option<bool>` | `.None` | Writes nothing but the frames' text. Unset, it's plain when the output isn't a terminal or `TERM=dumb`. |
<!-- end -->

<!-- functions: Terminal -->
- `Terminal.open(options: TerminalOptions = .{}) -> Terminal needs { Live } fails { TerminalError }`<br>Takes the terminal over. Call `restore` when done: `defer Terminal.restore(move terminal)`.
- `Terminal.restore(move terminal: Terminal) needs { Live }`<br>Puts the terminal back. After a signal, a wait has done it already.
- `Terminal.size(terminal: Terminal) -> ScreenSize`<br>The screen's size in cells.
- `Terminal.is_plain(terminal: Terminal) -> bool`<br>Whether the terminal takes nothing but the frames' text.
- `Terminal.cell_size(terminal: Terminal) -> Option<PixelSize>`<br>One cell's size in pixels, once the terminal has said.
- `Terminal.pixel_size(terminal: Terminal) -> Option<PixelSize>`<br>The screen's size in pixels, once the terminal has said.
- `Terminal.paste_framed(terminal: Terminal) -> bool`<br>Whether the terminal says where a paste starts and ends. When it can't, a lone key may be pasted.
- `Terminal.waker(terminal: Terminal) -> Waker`<br>Ends this terminal's waits from another thread.
- `Terminal.now_ns(terminal: Terminal) -> u64`<br>The time `wait` measures with: the system's, or a memory terminal's own.
- `Terminal.write(mut terminal: Terminal, bytes: [u8]) needs { Live }`<br>Writes a frame as it is, all of it, however slowly the terminal takes it. A signal, a stop or a terminal that went away ends it early, and the next wait says which.
- `Terminal.copy_text(mut terminal: Terminal, text: str) needs { Live }`<br>Puts text on the system clipboard, through the terminal: it works over SSH too. Some terminals ask first, or need it turned on.
- `Terminal.ask_background(mut terminal: Terminal) needs { Live }`<br>Asks for the terminal's background color. The answer comes as a `Reply` key.
- `Terminal.set_mouse(mut terminal: Terminal, mode: MouseMode) needs { Live }`<br>Changes how much of the mouse the terminal sends, while the app runs.
- `Terminal.set_restore(mut terminal: Terminal, bytes: [u8]) needs { Live }`<br>What to write as the terminal is given back, before the modes: `CURSOR_DEFAULT`, or an inline frame's end. A trap or a stop signal writes it too when it's at most 32 bytes.
- `Terminal.suspend(mut terminal: Terminal) needs { Live }`<br>Puts the terminal back and stops the process, as Ctrl+Z does in a shell, until it's continued. The next wait takes the terminal again and says `resumed`.
- `Terminal.wait(mut terminal: Terminal, timeout_ns: Option<u64>, mut events: TerminalEvents) needs { Live }`<br>Waits for input, a resize, a signal, a waker or a held key's deadline, or until `timeout_ns` has passed: `Some(0)` only looks, and `None` waits as long as it takes. Uses no CPU while it waits.
- `Terminal.send(mut terminal: Terminal, bytes: [u8])`<br>Types into a memory terminal: one read for a later wait.
- `Terminal.resize_memory(mut terminal: Terminal, size: ScreenSize, mut events: TerminalEvents)`<br>Resizes a memory terminal, and adds what a wait would say to `events`.
- `Terminal.written(terminal: Terminal) -> [u8] from { terminal }`<br>Everything written to a memory terminal since `clear_written`.
- `Terminal.clear_written(mut terminal: Terminal)`<br>Forgets what `written` gives, so the next look has only what's new.
<!-- end -->

<!-- consts: CURSOR_DEFAULT -->
| Constant | Type | Value | Meaning |
| --- | --- | --- | --- |
| `CURSOR_DEFAULT` | `str` | `"\x1b[0 q"` | The terminal's default cursor shape (DECSCUSR 0), for an app that set one. |
<!-- end -->

`ScreenSize`:

<!-- fields: ScreenSize -->
| Field | Type |
| --- | --- |
| `columns` | `i64` |
| `rows` | `i64` |
<!-- end -->

`TerminalStreams`, `MemoryTerminal`, `TerminalError`, `SignalName` and `Live` are on
[App and frame](app.md#options).

### TerminalEvents

<!-- fields: TerminalEvents -->
| Field | Type | Meaning |
| --- | --- | --- |
| `keys` | `Vec<Key>` | The keys, pastes and replies one read gave, without the terminal's answers about its size. |
| `input` | `std.bytes.Bytes` | The bytes of the read that gave the keys. None for a key that only waiting gave, like a lone Escape. |
| `resized` | `bool` | The terminal changed size: `Terminal.size` has the new one. |
| `resumed` | `bool` | The terminal was taken back after a suspend: draw everything again. |
| `woken` | `bool` | Another thread asked for a turn with `Waker.wake`. |
| `pixels` | `bool` | The terminal said its size in pixels, or a resize changed it. |
| `signal` | `Option<SignalName>` | A signal asked the app to end. The terminal is already put back: clean up, then exit with `SignalName.exit_code`. |
| `ended` | `bool` | Input that isn't a terminal reached its end: no more keys come. |
| `watched` | `bool` | The descriptor `watch_terminal` got is ready. |
| `closed` | `bool` | The terminal is gone. Nothing more is read or written: end the app. |
<!-- end -->

<!-- functions: TerminalEvents -->
- `TerminalEvents.new() -> TerminalEvents`<br>Events with nothing in them, for the first wait.
- `TerminalEvents.clear(mut events: TerminalEvents)`<br>Forgets what the last wait brought, and keeps the room it used.
- `TerminalEvents.is_empty(events: TerminalEvents) -> bool`<br>Whether the wait brought nothing: its time was up.
<!-- end -->

### KeyReader

```blood test
let reader = btui.KeyReader.new()
let keys: Vec<btui.Key> = []
reader.read("a\x1b[A", mut keys)
assert keys[0].text == "a"
assert keys[1].name is .Up
```

A `KeyReader` turns the bytes a terminal sends into [`Key`](app.md#keys-and-the-mouse)s.

<!-- functions: KeyReader -->
- `KeyReader.new(options: KeyReaderOptions = .{}) -> KeyReader`<br>A reader that holds nothing yet.
- `KeyReader.read(mut reader: KeyReader, bytes: [u8], mut out: Vec<Key>)`<br>Appends the keys in one read to `out`. Reading ordinary keys allocates nothing once `out` has grown.
- `KeyReader.flush_delay(reader: KeyReader) -> i64`<br>How many ms to wait after a read before calling `flush`, or 0 when nothing waits.
- `KeyReader.flush(mut reader: KeyReader, mut out: Vec<Key>)`<br>Releases what a read held back: a lone Esc becomes `Escape`, a held SS3 introducer Alt+Shift+O, and an unfinished sequence is dropped. A paste that's still arriving is left alone.
<!-- end -->

### Plain output

A plain app writes the text of its frames and no escape sequences.

<!-- functions: plain_output -->
- `plain_output(term: Option<str>, is_tty: bool) -> bool`<br>Whether output has to be plain: no terminal to draw on, or one that can't take escape sequences.
<!-- end -->
