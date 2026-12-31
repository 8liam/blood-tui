# App and frame

Running an app, what its view is given, keys and the mouse, the theme, layout, and tests.

- [Run an app](#run-an-app)
- [Options](#options)
- [The view](#the-view)
- [Frame](#frame)
- [Focus](#focus)
- [Keys and the mouse](#keys-and-the-mouse)
- [Theme, glyphs and spacing](#theme-glyphs-and-spacing)
- [Layout](#layout)
- [Test an app](#test-an-app)

Signatures on these pages are copied from the source. The first parameter of `Type.method` is the
value before the dot: `Frame.text(mut f: Frame, x: i64, ..)` is called as `f.text(x, ..)`.

## Run an app

```blood
struct App { count: i64 = 0 }

fn view(mut app: App, mut f: btui.Frame) {
    if f.unhandled_key() is .Some(key) {
        if key.text == "+" { app.count += 1; f.take_event() }
        if key.text == "q" { f.stop(); f.take_event() }
    }
    f.text(1, 1, "Count: ${app.count}", f.theme.heading)
    f.text(1, 2, "Press + to count, q to quit.", f.theme.muted)
}

fn main() fails { btui.TerminalError } {
    provide { btui.Live } {
        let app = btui.run(App {}, view)?
        assert app.count >= 0
    }
}
```

An app is a state, a view and options. `run` owns the state, gives it to the view as `mut`, and hands
it back when the view calls `f.stop()`. There are three ways to run one:

| Call | When it returns |
| --- | --- |
| `run` | After `f.stop()`. Ctrl+C, a signal and `f.exit` end the process instead. |
| `run_until_done` | Always, with the exit code and the signal. Use it to clean up. |
| `start` | At once. You call `step` yourself, between other work. |

<!-- functions: run, run_until_done, start -->
- `run<S: std.Storable>(move state: S, view: (mut S, mut Frame) -> (), options: AppOptions = .{}) -> S needs { Live } fails { TerminalError }`<br>Runs an app in the terminal until the view calls `f.stop()`, and gives its state back. The view draws the whole screen, and runs again for every frame that changed. Changes are drawn together: whatever one read of the terminal brings gives one frame. An unhandled Ctrl+C, a signal and `f.exit` put the terminal back and end the process with their exit code.
- `run_until_done<S: std.Storable>(move state: S, view: (mut S, mut Frame) -> (), options: AppOptions = .{}) -> Ended<S> needs { Live } fails { TerminalError }`<br>Runs an app as `run` does, and always comes back: after Ctrl+C, a signal or `f.exit` the caller gets to clean up, then exits with `code`.
- `start<S: std.Storable>(move state: S, view: (mut S, mut Frame) -> (), options: AppOptions = .{}) -> RunningApp<S> needs { Live } fails { TerminalError }`<br>Takes the terminal and draws the first frame. Every step has to be given the same view.
<!-- end -->

`Live` is a layer with every service an app needs. The app's `package.blood` has to allow them:

```blood
Package {
    name: "counter"
    version: "0.1.0"
    ffi: Ffi {}
    deps: [Dep { name: "btui", source: .Path { path: "../btui" }, allow_ffi: true, caps: [.Env, .Process] }]
}
```

A view passed to `run` can use services that `main` provides, such as files.

Taking the terminal over fails with a `TerminalError`.

<!-- cases: TerminalError -->
| Case | Meaning |
| --- | --- |
| `.AlreadyOpen` | This process already has a `Terminal`. It has one set of signals and one screen. |
| `.System(i32)` | The system refused, with its error number. |
<!-- end -->

### Ended

`run_until_done` gives an `Ended`. The terminal is already put back, so you can print.

```blood
struct App {}

fn view(mut app: App, mut f: btui.Frame) { f.text(0, 0, "Press Ctrl+C to stop.") }

fn main() needs { std.sys.Stdio } fails { btui.TerminalError, std.sys.IoError } {
    provide { btui.Live } {
        let ended = btui.run_until_done(App {}, view)?
        std.sys.Stdio.write_out("Stopped with ${ended.code}.\n")?
        std.sys.Process.exit(ended.code)
    }
}
```

<!-- fields: Ended -->
| Field | Type | Meaning |
| --- | --- | --- |
| `state` | `S` | The app's state as it was at the end. |
| `code` | `u8` | 0 after `f.stop()`, what `f.exit` was given, 130 after an unhandled Ctrl+C, or a signal's code. |
| `signal` | `Option<SignalName>` | The signal that ended the app. The terminal is already put back. |
<!-- end -->

<!-- functions: Ended -->
- `Ended.state_or_exit<S>(move ended: Ended<S>) -> S needs { std.sys.Process }`<br>The app's state after `f.stop()`. Anything else that ended it ends the process with its code, as `run` does.
<!-- end -->

There's no signal callback: `run_until_done` returns after a signal, and `signal` says which.

<!-- cases: SignalName -->
`.Hup`, `.Int`, `.Quit`, `.Term`
<!-- end -->

<!-- functions: SignalName -->
- `SignalName.exit_code(name: SignalName) -> u8`<br>The exit code the shell expects of a process the signal ended.
<!-- end -->

### RunningApp

`start` takes the terminal and draws the first frame. Give every `step` the same view, and end with
`finish`, or the terminal isn't given back until the process exits.

```blood
struct App { done: i64 = 0 }

fn view(mut app: App, mut f: btui.Frame) { f.text(0, 0, "${app.done} of 3") }

fn main() fails { btui.TerminalError } {
    provide { btui.Live } {
        let app = btui.start(App {}, view, rows: .Some(1))?
        while app.is_running() && app.state().done < 3 {
            app.update { mut state => state.done += 1 }
            app.step(view, .Some(100.0))
        }
        let ended = btui.RunningApp.finish(move app, view)
        assert ended.code == 0
    }
}
```

<!-- functions: RunningApp -->
- `RunningApp.is_running<S>(app: RunningApp<S>) -> bool`<br>Whether the app goes on: false after `f.stop()`, `f.exit`, an unhandled Ctrl+C or a signal.
- `RunningApp.step<S: std.Storable>(mut app: RunningApp<S>, view: (mut S, mut Frame) -> (), most_ms: Option<f64> = .None) -> bool needs { Live }`<br>Waits for the terminal or a timer, at most `most_ms`, hands on what came, and draws what changed. `Some(0.0)` only looks. True when the terminal sent keys.
- `RunningApp.time<S>(app: RunningApp<S>) -> f64`<br>Milliseconds since the app started.
- `RunningApp.state<S>(app: RunningApp<S>) -> view S`<br>The app's state.
- `RunningApp.update<S>(mut app: RunningApp<S>, change: (mut S) -> ())`<br>Changes the app's state from outside the view. The next step draws it.
- `RunningApp.press<S>(mut app: RunningApp<S>, shortcut: view str)`<br>Presses one key by its shortcut in the next step, as `Frame.send_key` does.
- `RunningApp.snapshot<S: std.Storable>(mut app: RunningApp<S>, view: (mut S, mut Frame) -> ()) -> AgentSnapshot`<br>The app as an agent sees it, as `TestApp.snapshot` gives it.
- `RunningApp.act<S: std.Storable>(mut app: RunningApp<S>, view: (mut S, mut Frame) -> (), steps: [AgentStep], allow: Option<fn(AgentAction, mut S) -> bool> = .None) -> AgentResult`<br>Runs an agent's steps in order, as `TestApp.act` does: for a program that has an agent of its own. The next step of the app shows what they changed.
- `RunningApp.leave_pipe<S>(mut app: RunningApp<S>)`<br>Leaves input that isn't a terminal unread, for whatever reads it next.
- `RunningApp.send<S>(mut app: RunningApp<S>, bytes: [u8])`<br>Types into a memory terminal, for a test: one read for a later step.
- `RunningApp.written<S>(app: RunningApp<S>) -> [u8] from { app }`<br>Everything written to a memory terminal, for a test.
- `RunningApp.finish<S: std.Storable>(move app: RunningApp<S>, view: (mut S, mut Frame) -> ()) -> Ended<S> needs { Live }`<br>Draws the last frame, gives the terminal back, and says how the app ended.
<!-- end -->

## Options

`AppOptions` is the last argument of `run`, `run_until_done` and `start`. Give its fields by name:
`btui.run(App {}, view, mouse: .Motion)`.

<!-- fields: AppOptions -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `streams` | `TerminalStreams` | `.Stdout` | Where keys come from and frames go. |
| `colors` | `Option<ColorDepth>` | `.None` | Colors to draw in; read from the environment unless set. |
| `theme` | `Theme` | `default_theme()` | The styles components draw with. |
| `glyphs` | `GlyphChanges` | `.{}` | The glyphs components draw with, over `default_glyphs`: only the ones the app changes. |
| `spacing` | `SpacingChanges` | `.{}` | The spacing components draw with, over `default_spacing`: only what the app changes. |
| `rows` | `Option<i64>` | `.None` | Draws inline in this many rows below the cursor, under what the terminal already shows, instead of on the alternate screen: a command's prompt or progress. Its last frame stays when the app stops, without its blank rows at the bottom. |
| `fps` | `f64` | `0.0` | Draws this many frames a second while the app runs, for animations and games. Without it, the app draws only when something changes. |
| `held_keys` | `bool` | `false` | Knows which keys are held, for games: `f.is_held("w")`. In a terminal with the kitty keyboard protocol, a key is held from its press to its release. In others it counts as held until a moment after its last press or repeat. Releases, the modifiers alone and the focus never reach components or `f.unhandled_key`. |
| `graphics_passthrough` | `bool` | `false` | Whether a multiplexer in front of the terminal passes the graphics protocol's escapes on: images then go out wrapped for it to pass on. |
| `key_delays` | `KeyReaderOptions` | `.{}` | How long the key reader holds a partial escape sequence. |
| `mouse` | `MouseMode` | `.Off` | How much of the mouse the app takes on the alternate screen. `Motion` takes all of it: a click focuses the part under it and presses an item, and the wheel scrolls the nearest scrollable part under it. `Clicks` leaves out moves and drags. `Off` keeps the terminal's own selection on a plain drag, and the wheel arrives as arrow keys for the focused part. A view can change it while it runs by setting `f.mouse`. |
| `wheel_rows` | `i64` | `3` | Rows a wheel report scrolls a view. |
| `surfaces` | `bool` | `true` | Whether fields, buttons and resting rows are drawn on a surface, a tint of the terminal's background, once the terminal says what that is. |
| `wheel_as_arrows` | `bool` | `false` | Turns wheel reports into the arrow keys for every part: over a `Listbox` it moves the highlight. |
| `agent` | `Option<AgentServer>` | `.None` | Lets AI agents use the app: `yourapp mcp` then serves an MCP server whose `snapshot` and `act` drive the app running in a terminal. |
<!-- end -->

### Streams

<!-- cases: TerminalStreams -->
| Case | Meaning |
| --- | --- |
| `.Stdout` | Keys from stdin, frames to stdout. |
| `.Stderr` | Keys from stdin, frames to stderr: for an app whose stdout is read by another program. |
| `.Memory(MemoryTerminal)` | No system at all: `send` types, `written` is what was drawn, and `wait` moves its own clock instead of sleeping. For tests. |
| `.Files{ input: i32, output: i32 }` | Two open file descriptors of the caller's, which closes them once the terminal is restored: `/dev/tty` for an app whose stdin and stdout are both pipes. |
<!-- end -->

<!-- functions: TerminalStreams -->
- `TerminalStreams.input_is_terminal(streams: TerminalStreams) -> bool needs { std.os.Libc }`<br>Whether keys come from a terminal, and not from a pipe or a file.
- `TerminalStreams.is_plain(streams: TerminalStreams) -> bool needs { std.os.Libc, std.sys.Env }`<br>Whether the output takes nothing but text: it isn't a terminal, or `TERM=dumb`.
<!-- end -->

When the output isn't a terminal, or `TERM=dumb`, frames go out as plain text. A full-screen app
writes only its last frame, and an inline one writes each frame that differs from the one before.

`Memory` holds a `MemoryTerminal`, for a test that needs the bytes. Most tests want
[`test_app`](#test-an-app).

<!-- fields: MemoryTerminal -->
| Field | Type | Default |
| --- | --- | --- |
| `columns` | `i64` | `80` |
| `rows` | `i64` | `24` |
| `input_tty` | `bool` | `true` |
| `output_tty` | `bool` | `true` |
<!-- end -->

### Colors and the mouse

<!-- cases: ColorDepth -->
`.None`, `.Ansi16`, `.Ansi256`, `.Truecolor`
<!-- end -->

Unless `colors` is set, the depth comes from `NO_COLOR`, `COLORTERM` and `TERM`.

<!-- cases: MouseMode -->
`.Off`, `.Clicks`, `.Motion`
<!-- end -->

An inline app never takes the mouse.

### Inline apps

With `rows`, the app draws below the cursor and leaves the terminal's scrollback alone. The view can
print finished lines above its frame, and change how many rows it takes.

```blood
fn chat(mut sent: i64, mut f: btui.Frame) {
    if f.unhandled_key() is .Some(key) && key.name is .Enter {
        sent += 1
        f.print(1) { mut above => above.text(0, 0, "Message sent") }
        f.take_event()
    }
    f.text(0, 0, "> ")
}

test "a sent message goes above the prompt" {
    let app = btui.test_app(0i64, chat, rows: 1)
    app.press("enter")
    assert app.scrollback() == ["Message sent"]
    assert app.screen() == [">"]
}
```

<!-- functions: Frame.print, Frame.set_rows -->
- `Frame.print(mut f: Frame, count: i64, view: (mut Frame) -> ())`<br>Prints `count` rows above an inline app's frame, drawn by `view` at the screen's width in the app's styles, theme, glyphs and spacing. They go to the terminal's scrollback with the next frame. A full-screen app has no scrollback and leaves them out.
- `Frame.set_rows(mut f: Frame, count: i64)`<br>Changes how many rows an inline app takes from the next frame on, up to the screen's.
<!-- end -->

## The view

`view: (mut S, mut Frame) -> ()` draws the whole screen each time. Nothing is kept from the frame
before except each component's state, which the frame keeps under the component's `id`.

The view runs once to draw a frame, and once more for each event that a part or the view hears. In
that extra run drawing is muted, `f.delta` is 0, and only the part that should hear the event sees it.
So a view has to be repeatable:

- Change the app's state from what a component returned, or from `f.unhandled_key()`.
- Step a simulation only when `f.is_drawing()`.

```blood test
let app = btui.test_app((0i64, 0i64), { mut state, mut f =>
    if f.unhandled_key() is .Some(key) && key.text == "+" {
        state.0 += 1
        f.take_event()
    }
    if !f.is_drawing() { return }
    state.1 += 1
    f.text(0, 0, "${state.0} presses")
}, columns: 20, rows: 1)
app.press("+")
assert app.screen() == ["1 presses"]
assert app.state().1 == 2
```

An app draws when a key, the mouse, a resize or a change of state asks for it. Changes from one read
of the terminal share a frame. For anything else, ask:

<!-- functions: Frame.is_drawing, Frame.redraw, Frame.animate, Frame.redraw_after, Frame.waker, Frame.now -->
- `Frame.is_drawing(f: Frame) -> bool`<br>Whether this run of the view draws a frame. The view also runs, without drawing, to hear a key, a click or a change of focus, and an app that steps a simulation or draws a lot can take the event it wants first and return early then.
- `Frame.redraw(mut f: Frame)`<br>Draws again.
- `Frame.animate(mut f: Frame)`<br>Asks for another frame, a sixtieth of a second from now, for something in motion. An app without `fps` draws only when something changes: while a view calls this each frame, it keeps drawing, and it stops once none does.
- `Frame.redraw_after(mut f: Frame, ms: f64)`<br>Asks for a frame `ms` milliseconds from this one, for something that changes by itself: a message that goes away, a clock. The soonest one asked for counts.
- `Frame.waker(mut f: Frame) -> Option<Waker>`<br>What ends the app's wait from another thread, so the view runs again and sees what that thread did. None in a test app, which draws when it's told to.
- `Frame.now(f: Frame) -> f64`<br>Milliseconds from the app's start to this moment: `f.time` that goes on while the view works, to measure what a part of it takes. A test app's clock stands still between two calls.
<!-- end -->

A thread wakes the app with a `Waker`. It can be copied.

<!-- functions: Waker -->
- `Waker.wake(waker: Waker) needs { WakeSys }`<br>Ends the wait in progress, or the next one, with `TerminalEvents.woken`. Many wakes before a wait are one.
<!-- end -->

## Frame

<!-- fields: Frame -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `cells` | `Cells` |  | The screen being drawn. |
| `styles` | `Styles` |  | The styles its cells use. |
| `theme` | `Theme` |  | What components draw with: the app's theme. |
| `glyphs` | `Glyphs` |  | The characters components draw with. |
| `spacing` | `Spacing` |  | The cells components leave between their parts. |
| `rect` | `Rect` |  | The whole screen. |
| `background` | `Option<u32>` | `.None` | The terminal's background as `0xrrggbb`, once it has said what it is. |
| `tint` | `Option<Style>` | `.None` | The tint of the terminal's background that an `Auto` surface is drawn in; none until the background is known, with fewer than every color, and when the app turns `surfaces` off. |
| `cell_size` | `Option<PixelSize>` | `.None` | One cell's size in device pixels, as the terminal reports it. |
| `pixel_size` | `Option<PixelSize>` | `.None` | The screen's size in device pixels. |
| `cursor` | `Option<Cursor>` | `.None` | Where the cursor shows, or none to hide it. A text input sets it while focused. |
| `time` | `f64` | `0.0` | Milliseconds from the app's start to this frame: what an animation is drawn at. |
| `delta` | `f64` | `0.0` | Milliseconds since the frame before, 0 for the first and while the view hears an event: how far a game moves things. |
| `fps` | `f64` | `0.0` | The frames the terminal got in the last second, measured. Always 0 in a test app. |
| `pointer_x` | `i64` | `-1` | The cell the mouse was last at, in an app with `mouse`; -1 for both until it moves. |
| `pointer_y` | `i64` | `-1` | Its row. |
| `mouse` | `bool` | `false` | Whether the app wants the mouse captured now. It starts from the app's `mouse` option; set it while drawing to switch capture after the frame. |
| `wheel_rows` | `i64` | `3` | Rows a wheel report scrolls a view, from the app's `wheel_rows`. |
| `graphics` | `bool` | `false` | Whether images are drawn with the kitty graphics protocol. |
| `graphics_out` | `std.bytes.Bytes` | `std.bytes.Bytes.new()` | What images send the terminal before the frame: their data and placements. |
| `drag_bounds` | `Option<Rect>` | `.None` | Inside these bounds, only the last drag in a read moves the selection. |
| `generation` | `u64` | `0` | How many frames were drawn: it changes every frame. |
<!-- end -->

`PixelSize` is a `width` and a `height`. `cells` and `styles` are on [Cells and styles](cells.md).

<!-- fields: PixelSize -->
| Field | Type |
| --- | --- |
| `width` | `i64` |
| `height` | `i64` |
<!-- end -->

### Draw text

Styles can be given by name: `f.text(0, 0, "Saved", bold: true)`. `clip` is the rect the text may
not leave.

<!-- functions: Frame.text, Frame.text_in, Frame.write, Frame.write_in, Frame.spaces_in, Frame.cut_in, Frame.paint, Frame.width, Frame.link -->
- `Frame.text(mut f: Frame, x: i64, y: i64, value: view str, move style: Style = .{})`<br>Writes one line of text at a point of the frame, clipped to it.
- `Frame.text_in(mut f: Frame, clip: Rect, x: i64, y: i64, value: view str, move style: Style = .{})`<br>Writes one line of text clipped to `clip`.
- `Frame.write(mut f: Frame, x: i64, y: i64, value: view str, move style: Style = .{}) -> i64`<br>Writes text as `text` does, and gives the column after it: where the next word goes.
- `Frame.write_in(mut f: Frame, clip: Rect, x: i64, y: i64, value: view str, move style: Style = .{}) -> i64`<br>Writes text as `text_in` does, and gives the column after it.
- `Frame.spaces_in(mut f: Frame, clip: Rect, x: i64, y: i64, count: i64, move style: Style = .{}) -> i64`<br>Writes `count` spaces in `style`, clipped to `clip`, and gives the column after them.
- `Frame.cut_in(mut f: Frame, clip: Rect, x: i64, y: i64, value: view str, columns: i64, move style: Style = .{}) -> i64`<br>Writes text cut to `columns` with an ellipsis, clipped to `clip`, and gives the column after it.
- `Frame.paint(mut f: Frame, rect: Rect, move style: Style = .{})`<br>Fills a rect of the frame with spaces in `style`: a background.
- `Frame.width(f: Frame, value: view str) -> i64`<br>The columns a text takes on this screen.
- `Frame.link(mut f: Frame, url: view str) -> u32`<br>A handle for a style's `link`: text drawn with it opens `url`.
<!-- end -->

```blood view
let x = f.write(0, 0, "Read the ")
let url = f.link("https://example.com/docs")
f.text(x, 0, "docs", underline: true, link: url)
```

### Control the app

<!-- functions: Frame.stop, Frame.exit, Frame.send_key, Frame.send_text, Frame.copy_text, Frame.paste_framed, Frame.send_input, Frame.take_input -->
- `Frame.stop(mut f: Frame)`<br>Stops the app: `run` draws once more, puts the terminal back and returns the state.
- `Frame.exit(mut f: Frame, code: u8)`<br>Stops the app and ends the process with an exit code. `run_until_done` returns it instead.
- `Frame.send_key(mut f: Frame, shortcut: view str)`<br>Presses one key by its shortcut once this frame is drawn: `"down"`, `"enter"`, `"ctrl+k"`. For an app that drives itself, as a demo does.
- `Frame.send_text(mut f: Frame, text: view str)`<br>Types text, one key for each character, once this frame is drawn.
- `Frame.copy_text(mut f: Frame, text: view str)`<br>Puts text on the system clipboard, through the terminal: it works over SSH too. Some terminals ask first, or need it turned on.
- `Frame.paste_framed(f: Frame) -> bool`<br>Whether the terminal says where a paste starts and ends. When it can't, as with a plain output, a key on its own may have been pasted, and shouldn't approve anything alone.
- `Frame.send_input(mut f: Frame, bytes: [u8])`<br>Hands the app bytes as if the terminal had sent them, in one read, once this frame is drawn: a click, a paste, or a key as a terminal writes it. For an app that drives itself, as a demo does.
- `Frame.take_input(mut f: Frame) -> std.bytes.Bytes`<br>The bytes the terminal sent for the key being delivered, once: the whole read goes to the first key that asks, and the others in it get none. A key made by `send_key` has none either, nor one that only waiting gave, like a lone Escape. For an app that shows what a terminal sends.
<!-- end -->

## Focus

Tab and Shift+Tab move the focus between the parts that take keys, in the order they're drawn. A
part's id is its component's id and the part's name: an input with `id: "name"` has the part
`name/field`. Each of these takes either id.

<!-- functions: Frame.focused_id, Frame.has_focus, Frame.focus, Frame.focus_gained, Frame.focus_lost -->
- `Frame.focused_id(f: Frame) -> view str`<br>The id of the part with the focus, or `""` when none has it.
- `Frame.has_focus(f: Frame, id: view str) -> bool`<br>Whether a component, by its id, or one of its parts, by the part's, has the focus.
- `Frame.focus(mut f: Frame, id: view str) -> bool`<br>Moves the focus to a part by its id, or to a component's id for its first part that takes keys. False when it isn't drawn, takes no keys, or a dialog keeps it out.
- `Frame.focus_gained(mut f: Frame, id: view str) -> Option<FocusDetails>`<br>Why and where a component got the focus, when it just did. Ask each time the view runs, with the component's id or a part's.
- `Frame.focus_lost(mut f: Frame, id: view str) -> Option<FocusDetails>`<br>Why a component lost the focus, when it just did.
<!-- end -->

```blood test
let app = btui.test_app("", { mut hint, mut f =>
    let (top, bottom, status) = btui.rows3(f.rect, 1, 1, 1)
    let _ = btui.input(mut f, top, id: "name")
    let _ = btui.input(mut f, bottom, id: "email")
    if f.focus_gained("email") is .Some(details) { hint = "email by ${details.reason}" }
    f.text(0, status.y, hint)
}, columns: 20, rows: 3)
assert app.focused() == "name/field"
app.press("tab")
assert app.screen()[2] == "email by tab"
```

<!-- fields: FocusDetails -->
| Field | Type | Meaning |
| --- | --- | --- |
| `id` | `str` | The component's id. |
| `part` | `str` | The part that gained or lost the focus: `id/part`. |
| `reason` | `str` | `auto`, `tab`, `shift-tab`, `click`, `programmatic`, `restore` or `removed`. |
<!-- end -->

`auto_focus`, `tab_index` and `focusable` are options of every component that takes keys: see
[Shared options](components.md#shared-options). While a dialog is open, the focus stays in it.

## Keys and the mouse

A key goes to the part with the focus, then to the parts around it, then to an open layer. What none
of them takes reaches the view:

<!-- functions: Frame.unhandled_key, Frame.is_held, Frame.window_focus -->
- `Frame.unhandled_key(mut f: Frame) -> Option<Key>`<br>A key no part took, for the app's own shortcuts. Call `f.take_event()` when it was one.
- `Frame.is_held(f: Frame, base: view str) -> bool`<br>Whether a key is down now, by its `base`: `"w"`, `"space"`, `"up"`, `"shift"`. Only an app with `held_keys` knows.
- `Frame.window_focus(mut f: Frame) -> Option<bool>`<br>Whether the window just got the focus (`true`) or lost it, as a terminal reports it while the mouse is on or the app has `held_keys`. An app that shows another program's screen can pass the report on to it.
<!-- end -->

`f.unhandled_key()` gives nothing while a modal layer, such as a dialog, is open. An unhandled Ctrl+C
ends the app, and an unhandled Ctrl+Z suspends it.

<!-- fields: Key -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `name` | `KeyName` | `.Char` | Which key it is. |
| `text` | `str` | `""` | The character typed, the pasted text, or the reply. |
| `base` | `str` | `""` | The key whatever its modifiers make it type: `a` for a and A, `space`, or the key's name. |
| `event` | `KeyEvent` | `.Press` | Whether it went down, repeats, or came up. |
| `ctrl` | `bool` | `false` |  |
| `alt` | `bool` | `false` |  |
| `shift` | `bool` | `false` |  |
| `newline` | `Option<NewlineByte>` | `.None` | Which byte a `Newline` came from. |
| `mouse` | `Option<Mouse>` | `.None` | The report of a `Mouse` key. |
| `alone` | `bool` | `false` | The only key in its read: a keystroke of its own, never part of a burst of input. |
<!-- end -->

Match a shortcut with `matches_shortcut`, which leaves the case and order of modifiers to btui.

```blood view
if f.unhandled_key() is .Some(key) && btui.matches_shortcut(key, "ctrl+k") {
    f.focus("search")
    f.take_event()
}
```

<!-- functions: matches_shortcut, key_name_of, KeyName -->
- `matches_shortcut(key: Key, shortcut: view str) -> bool`<br>Whether a key is the one a shortcut like `"ctrl+k"`, `"alt+enter"`, `"shift+tab"` or `"ctrl+space"` names. Allocates nothing.
- `key_name_of(text: str) -> Option<KeyName>`<br>The key a lowercase name stands for.
- `KeyName.text(name: KeyName) -> view str from {}`<br>The key's lowercase name, as shortcuts and `Key.base` spell it.
<!-- end -->

`KeyName` is one of:

<!-- cases: KeyName -->
`.Char`, `.Enter`, `.Newline`, `.Tab`, `.Backspace`, `.Delete`, `.Insert`, `.Escape`, `.Up`, `.Down`, `.Left`, `.Right`, `.Home`, `.End`, `.PageUp`, `.PageDown`, `.F1`, `.F2`, `.F3`, `.F4`, `.F5`, `.F6`, `.F7`, `.F8`, `.F9`, `.F10`, `.F11`, `.F12`, `.Copy`, `.Paste`, `.Reply`, `.Shift`, `.Ctrl`, `.Alt`, `.Focus`, `.Blur`, `.Mouse`
<!-- end -->

<!-- cases: KeyEvent -->
`.Press`, `.Repeat`, `.Release`
<!-- end -->

<!-- cases: NewlineByte -->
`.Cr`, `.Lf`
<!-- end -->

### Mouse

A mouse report is a `Key` named `Mouse` with its `mouse` set. Components handle their own: set the
app's `mouse` option and they take clicks, drags and the wheel.

<!-- fields: Mouse -->
| Field | Type |
| --- | --- |
| `action` | `MouseAction` |
| `button` | `MouseButton` |
| `x` | `i64` |
| `y` | `i64` |
<!-- end -->

`MouseAction`:

<!-- cases: MouseAction -->
`.Press`, `.Release`, `.Drag`, `.Move`, `.ScrollUp`, `.ScrollDown`, `.ScrollLeft`, `.ScrollRight`
<!-- end -->

`MouseButton`:

<!-- cases: MouseButton -->
`.Left`, `.Middle`, `.Right`, `.None`
<!-- end -->

### Key delays

<!-- fields: KeyReaderOptions -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `escape_delay_ms` | `i64` | `25` | How long a lone Esc waits for the rest of a sequence before it comes as `Escape`. Zero gives it at the end of its read, so a split sequence can't arrive. |
| `sequence_delay_ms` | `i64` | `250` | How long an unfinished CSI, SS3, OSC or APC waits for its rest before it's dropped. A started paste waits for its end however long it takes. Zero drops it at the end of its read. |
<!-- end -->

## Theme, glyphs and spacing

Components draw by role, so changing a role changes every component that uses it.

```blood
struct App {}

fn view(mut app: App, mut f: btui.Frame) {
    let rect = f.rect
    let _ = btui.button(mut f, rect, label: "Save")
}

fn main() fails { btui.TerminalError } {
    let theme = btui.Theme { primary: .{ fg: .Rgb(0xff5f00), bold: true }, ..btui.default_theme() }
    provide { btui.Live } {
        btui.run(App {}, view, theme: theme, glyphs: .{ border: .Some(.Double) }, spacing: .{ padding: .Some(2) })?
        ()
    }
}
```

One component can differ from the app with its `look`: see [Look](components.md#look).

### Theme

A `Theme` has a [`Style`](cells.md#style) for each role.

<!-- values: Theme = default_theme -->
| Field | `default_theme` | Meaning |
| --- | --- | --- |
| `primary` | `.{ fg: .Index(6), bold: true }` | What asks or acts now: a prompt's mark, a spinner, a progress bar, a top heading. |
| `success` | `.{ fg: .Index(2), bold: true }` | What's done: an answered prompt, a finished spinner. |
| `destructive` | `.{ fg: .Index(1), bold: true }` | What failed or is wrong: a canceled prompt, an answer that doesn't check out. |
| `muted` | `.{ dim: true }` | What's secondary: placeholders, hints, scroll tracks, rules, list markers. |
| `highlight` | `.{ fg: .Index(6), inverse: true }` | The item the keys are on, in a focused list. |
| `selected` | `.{ bold: true }` | The item that's chosen. |
| `code` | `.{ fg: .Index(3) }` | Inline code and code blocks. |
| `link` | `.{ fg: .Index(4), underline: true }` | Links. |
| `heading` | `.{ bold: true }` | Headings. |
| `border` | `.{}` | A dialog's border. |
| `found` | `.{ fg: .Index(0), bg: .Index(3) }` | Text that matches a search. |
| `disabled` | `.{ dim: true }` | What can't be used now: a disabled control or its label. |
| `hover` | `.{ underline: true }` | What the pointer is over. |
| `active` | `.{ fg: .Index(6), bold: true, underline: true }` | What's being pressed, or is the current one of a set. |
| `warning` | `.{ fg: .Index(3), bold: true }` | What needs attention without having failed. |
| `info` | `.{ fg: .Index(4) }` | What's worth knowing: a hint or a count. |
| `selection` | `.{ bg: .Index(8) }` | The highlight for selected text and chosen rows or cells. |
| `focus_border` | `.{ fg: .Index(6), bold: true }` | The border of the part with the focus. |
| `surface` | `.Auto` | The background of what's raised. `Auto`, as `default_theme` has it, needs a terminal that says what its background is. |
<!-- end -->

`Theme {}` sets no role, so it draws everything plain. Start from `default_theme()` to change one.

`surface` is one of:

<!-- cases: Surface -->
| Case | Meaning |
| --- | --- |
| `.Unset` | None in an app's theme; the app's own in an instance's changes. |
| `.Auto` | A tint of the terminal's background once the terminal says what that is. |
| `.Own(Style)` | The app's own, on any terminal. |
<!-- end -->

<!-- functions: default_theme, classic_theme, classic, merge_themes, merge_styles, focus_style, instance_style, Style.attributes, Style.is_unset -->
- `default_theme() -> Theme`<br>The theme an app draws with unless it's given one. Its colors are the terminal's own palette, so they follow the terminal's light or dark theme. Change a role with `Theme { primary: .{ fg: .Rgb(0xff5f00), bold: true }, ..btui.default_theme() }`.
- `classic_theme() -> Theme`<br>The theme apps drew with before this look: an inverse highlight and a bold open tab.
- `classic() -> Classic`<br>The look before this one: `classic_theme` and `classic_glyphs`.
- `merge_themes(theme: Theme, over: Theme) -> Theme`<br>A theme over another: each role in `over` keeps its settings from `theme` that it doesn't set.
- `merge_styles(under: Style, over: Style) -> Style`<br>One style over another: each of `over`'s settings takes the place of `under`'s.
- `focus_style(role: Style, highlight: Style) -> Style`<br>A role under the focus highlight: the highlight's settings win, and the result is never dim unless the highlight itself is, so a dim role such as `muted` can't dim the highlight's own background and text.
- `instance_style(part: Style, instance: Style) -> Style`<br>An instance's `style` over what a part draws with. Its settings take the place of the part's, except a background the part sets itself, such as a highlight's or a selection's: that stays, so a list on a colored surface still shows where it is.
- `Style.attributes(s: Style) -> u8`<br>A style's attributes as bits: `BOLD \| DIM`.
- `Style.is_unset(s: Style) -> bool`<br>Whether nothing in the style is set.
<!-- end -->

<!-- functions: Frame.surface, surface_of, surface_for, background_from -->
- `Frame.surface(mut f: Frame) -> Option<Style>`<br>The surface to draw something raised on, or none: the theme's own, or a tint of the terminal's background. The view is drawn again when the terminal says what its background is.
- `surface_of(theme: Theme, tint: Option<Style>) -> Option<Style>`<br>The surface a theme draws raised things on, or none: its own, or for `Auto` the tint of the terminal's background. A view asks with `f.surface()`, so it's drawn again once the background is known.
- `surface_for(background: u32) -> Style`<br>The surface for a background given as `0xrrggbb`: the background a step toward white when it's dark, and toward black when it's light, so text that reads on one reads on the other.
- `background_from(reply: view str) -> Option<u32>`<br>A terminal's background as `0xrrggbb`, from its answer about it, `11;rgb:1e1e/1e1e/2e2e`. None when it isn't that answer.
<!-- end -->

`classic()` gives a `Classic`:

<!-- fields: Classic -->
| Field | Type |
| --- | --- |
| `theme` | `Theme` |
| `glyphs` | `Glyphs` |
<!-- end -->

### Glyphs

<!-- values: Glyphs = default_glyphs, ascii_glyphs, classic_glyphs -->
| Field | `default_glyphs` | `ascii_glyphs` | `classic_glyphs` | Meaning |
| --- | --- | --- | --- | --- |
| `checked` | `◼` | `[x]` | `◼` | A checked box, in a `CheckboxGroup`. |
| `unchecked` | `◻` | `[ ]` | `◻` | An unchecked box, in a `CheckboxGroup`. |
| `radio_on` | `◉` | `(*)` | `◉` | The chosen item, in a `RadioGroup`. |
| `radio_off` | `○` | `( )` | `○` | The items that aren't chosen, in a `RadioGroup`. |
| `switch_on` | `━━●` | `[on ]` | `[●]` | A `Switch` that is on. |
| `switch_off` | `○──` | `[off]` | `[ ]` | A `Switch` that is off. |
| `expanded` | `▾` | `v` | `▾` | Before a `Tree` node whose children are shown. |
| `collapsed` | `▸` | `>` | `▸` | Before a `Tree` node whose children are hidden. |
| `select_open` | `▴` | `v` | `▾` | After a `Select`'s field while its list is open. |
| `select_closed` | `▾` | `>` | `▸` | After a `Select`'s field while its list is closed. |
| `selected` | `✓` | `*` | `●` | Before the chosen item in a `Select`'s list. |
| `check` | `✓` | `*` |  | After a chosen row in a `Listbox`, at its right edge. Nothing when it's "". |
| `slider_filled` | `━` | `=` | `━` | A `Slider`'s track before its knob. One cell. |
| `slider_empty` | `─` | `-` | `─` | A `Slider`'s track after its knob. One cell. |
| `slider_knob` | `●` | `O` | `●` | A `Slider`'s knob. One cell. |
| `scroll_thumb` | `┃` | `#` | `┃` | The part of a `ScrollArea`'s bar that is in view. One cell. |
| `scroll_track` | `` | `\|` | `│` | The rest of a `ScrollArea`'s bar. One cell. |
| `button_start` | `[` | `[` | `[` | Before a `Button`'s label and its padding. |
| `button_end` | `]` | `]` | `]` | After a `Button`'s label and its padding. |
| `border` | `.Rounded` | `.Ascii` | `.Rounded` | A `Dialog`'s border. |
<!-- end -->

`border` is a `GlyphBorder`:

<!-- cases: GlyphBorder -->
`.Rounded`, `.Single`, `.Double`, `.Heavy`, `.Ascii`, `.None`
<!-- end -->

The `glyphs` option takes a `GlyphChanges`: the same fields, each an `Option`, so an app names only
what it changes. `changes()` turns a whole set into one:

```blood
fn options() -> btui.AppOptions { btui.AppOptions { glyphs: btui.ascii_glyphs().changes() } }
```

<!-- functions: default_glyphs, ascii_glyphs, classic_glyphs, merge_glyphs, Glyphs.changes -->
- `default_glyphs() -> Glyphs`<br>The glyphs components draw with unless they're given others.
- `ascii_glyphs() -> Glyphs`<br>Glyphs from the characters every terminal and font has, for where the default ones don't draw.
- `classic_glyphs() -> Glyphs`<br>The glyphs components drew with before this look, or the whole look with `classic`.
- `merge_glyphs(glyphs: Glyphs, over: GlyphChanges) -> Glyphs`<br>Glyphs over others: each one `over` gives takes the place of `glyphs`'s.
- `Glyphs.changes(glyphs: Glyphs) -> GlyphChanges`<br>The whole set as changes, for an app or an instance that draws with all of it: `glyphs: btui.ascii_glyphs().changes()`.
<!-- end -->

### Spacing

<!-- fields: Spacing -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `gap` | `i64` | `1` | Between a mark and its label: a checkbox, a radio mark, a switch, a tree's marker, a select's arrow and its list's mark, and a slider's label and value. |
| `padding` | `i64` | `1` | Either side of a `Button`'s label, a tab's, and a `Listbox` row's. |
| `indent` | `i64` | `2` | What each level of a `Tree` moves its rows in. |
| `column_gap` | `i64` | `1` | Between a `Table`'s columns. |
<!-- end -->

The `spacing` option takes a `SpacingChanges`: the same fields, each an `Option`.

<!-- functions: default_spacing, merge_spacing -->
- `default_spacing() -> Spacing`<br>The spacing components draw with unless they're given another.
- `merge_spacing(spacing: Spacing, over: SpacingChanges) -> Spacing`<br>Spacing over another: each one `over` gives takes the place of `spacing`'s, from 0 up.
<!-- end -->

## Layout

A layout is rects: split the screen, and give each part to a component. A positive size is that many
cells. A negative one is a share of what's left, so `-2` is twice `-1`.

```blood view
let (header, body, footer) = btui.rows3(f.rect, 1, -1, 1)
let (side, main) = btui.columns2(body, 24, -1, 1)
f.text(header.x, header.y, "Files")
f.paint(side, bg: .Index(8))
f.text_in(main, main.x, main.y, "Contents")
f.text(footer.x, footer.y, "q to quit", f.theme.muted)
```

Blood refuses `f.rect` beside `mut f` in one call, so copy it first: `let rect = f.rect`.

The functions that give a tuple allocate nothing. `split` takes any number of parts.

<!-- functions: rows2, rows3, rows4, columns2, columns3, columns4, split, split_sizes -->
- `rows2(rect: Rect, first: i64, second: i64, gap: i64 = 0) -> (Rect, Rect)`<br>Two parts of a rect, one above the other, as `split` makes them. It allocates nothing.
- `rows3(rect: Rect, first: i64, second: i64, third: i64, gap: i64 = 0) -> (Rect, Rect, Rect)`<br>Three parts of a rect, one above the other.
- `rows4(rect: Rect, first: i64, second: i64, third: i64, fourth: i64, gap: i64 = 0) -> (Rect, Rect, Rect, Rect)`<br>Four parts of a rect, one above the other.
- `columns2(rect: Rect, first: i64, second: i64, gap: i64 = 0) -> (Rect, Rect)`<br>Two parts of a rect, side by side, as `split` makes them. It allocates nothing.
- `columns3(rect: Rect, first: i64, second: i64, third: i64, gap: i64 = 0) -> (Rect, Rect, Rect)`<br>Three parts of a rect, side by side.
- `columns4(rect: Rect, first: i64, second: i64, third: i64, fourth: i64, gap: i64 = 0) -> (Rect, Rect, Rect, Rect)`<br>Four parts of a rect, side by side.
- `split(rect: Rect, direction: Direction, sizes: [i64], gap: i64 = 0) -> Vec<Rect>`<br>Splits a rect into rows or columns. A positive size is that many cells, and a negative one a share of what's left: the last share takes the rounding. Parts never pass the rect's end.
- `split_sizes(rect: Rect, direction: Direction, sizes: [SplitSize], gap: i64 = 0) -> Vec<Rect>`<br>Splits a rect by cells, percentages, shares and limits. Gaps are taken out first, then cells, then percentages of the space left, then `grow` shares divide the rest. Limits clamp each part, and the last parts shrink so the result never passes the rect.
<!-- end -->

`Direction` says which way to split:

<!-- cases: Direction -->
`.Rows`, `.Columns`
<!-- end -->

`split_sizes` takes a `SplitSize` for each part:

<!-- fields: SplitSize -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `cells` | `Option<i64>` | `.None` | A number of cells. |
| `percent` | `f64` | `0.0` | A share of the rect after its gaps, 0 to 100. |
| `min` | `i64` | `0` | The fewest cells it takes. |
| `max` | `Option<i64>` | `.None` | The most cells it takes. |
| `grow` | `f64` | `0.0` | Its share of the space left over. |
<!-- end -->

```blood test
let whole = btui.Rect { columns: 100, rows: 10 }
let parts = btui.split_sizes(whole, .Columns, [
    btui.SplitSize { percent: 25.0, max: .Some(20) },
    btui.SplitSize { grow: 1.0 },
])
assert parts[0].columns == 20
assert parts[1].columns == 80
```

<!-- functions: align, inset, pad, center, Rect.contains -->
- `align(rect: Rect, options: AlignOptions = .{}) -> Rect`<br>A rect of `width` by `height` aligned inside another, clipped to it.
- `inset(rect: Rect, vertical: i64, horizontal: i64) -> Rect`<br>The rect inside another, by `vertical` rows and `horizontal` columns on each side.
- `pad(rect: Rect, padding: i64) -> Rect`<br>The rect inside another, by `padding` cells on every side.
- `center(rect: Rect, columns: i64, rows: i64) -> Rect`<br>A rect of `columns` by `rows` centered in another: where a dialog goes.
- `Rect.contains(rect: Rect, x: i64, y: i64) -> bool`<br>Whether a cell is in the rect.
<!-- end -->

<!-- fields: AlignOptions -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `width` | `Option<i64>` | `.None` | Its columns. The parent's unless set. |
| `height` | `Option<i64>` | `.None` | Its rows. The parent's unless set. |
| `horizontal` | `Align` | `.Start` | Where it goes from left to right. |
| `vertical` | `Align` | `.Start` | Where it goes from top to bottom. |
<!-- end -->

`Align` places a rect along each direction:

<!-- cases: Align -->
`.Start`, `.Center`, `.End`
<!-- end -->

To place a rect beside another, as a menu does, use [`position_rect`](behaviors.md#position).

## Test an app

`test_app` runs a view on a screen in memory. Press keys, then read the screen and the state.

```blood
struct Counter { count: i64 = 0 }

fn counter(mut app: Counter, mut f: btui.Frame) {
    let rect = f.rect
    if btui.button(mut f, rect, id: "add", label: "Add").pressed { app.count += 1 }
}

test "Enter presses the button" {
    let app = btui.test_app(Counter {}, counter, columns: 12, rows: 1, mouse: .Motion)
    assert app.screen() == ["[ Add ]"]
    app.press("enter")
    app.click(3, 0)
    assert app.state().count == 2
    app.close()
}
```

The view is a stored function here, so it can't capture anything or use services. At least one
option is needed: `columns:` or `rows:` will do.

<!-- functions: test_app -->
- `test_app<S: std.Storable>(move state: S, view: fn(mut S, mut Frame) -> (), options: TestOptions<S>) -> TestApp<S>`<br>Runs an app on a screen of its own.
<!-- end -->

<!-- fields: TestOptions -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `columns` | `i64` | `80` | The screen's width. |
| `rows` | `i64` | `24` | The screen's height. |
| `graphics` | `bool` | `false` | Draws images as a terminal with the kitty graphics protocol would get them. |
| `background` | `Option<u32>` | `.None` | The terminal's background as `0xrrggbb`, as a terminal that says what it is would. |
| `cell_size` | `Option<PixelSize>` | `.None` | One cell's size in device pixels, as the terminal would report it. |
| `pixel_size` | `Option<PixelSize>` | `.None` | The screen's size in device pixels, as the terminal would report it. |
| `keys` | `Option<fn(Key, mut S, mut Frame) -> bool>` | `.None` | Hears a key no part took, before `f.unhandled_key` does. True when it took it. `run` has no such option. |
| `colors` | `ColorDepth` | `.Truecolor` | Colors to draw in. |
| `theme` | `Theme` | `default_theme()` | As `AppOptions.theme`. |
| `glyphs` | `GlyphChanges` | `.{}` | As `AppOptions.glyphs`. |
| `spacing` | `SpacingChanges` | `.{}` | As `AppOptions.spacing`. |
| `fps` | `f64` | `0.0` | The frames a second that `advance` draws. |
| `on_focus_change` | `Option<fn(bool, mut S) -> ()>` | `.None` | Hears that the window got the focus or lost it. `run` has no such option: ask `f.window_focus`. |
| `key_delays` | `KeyReaderOptions` | `.{}` | As `AppOptions.key_delays`. |
| `mouse` | `MouseMode` | `.Off` | As `AppOptions.mouse`. |
| `wheel_rows` | `i64` | `3` | As `AppOptions.wheel_rows`. |
| `surfaces` | `bool` | `true` | As `AppOptions.surfaces`. |
| `wheel_as_arrows` | `bool` | `false` | As `AppOptions.wheel_as_arrows`. |
<!-- end -->

There's no `held_keys` option. A press counts as held for 500 ms of the app's clock:

```blood test
let app = btui.test_app(false, { mut held, mut f => held = f.is_held("w") }, rows: 1, fps: 10.0)
app.press("w")
app.advance(100.0)
assert app.state()
app.advance(600.0)
assert !app.state()
```

<!-- functions: TestApp -->
- `TestApp.state<S>(app: TestApp<S>) -> view S`<br>The app's state.
- `TestApp.update<S: std.Storable>(mut app: TestApp<S>, change: (mut S) -> ())`<br>Changes the app's state from outside the view, as a finished download would, and draws again.
- `TestApp.settle<S: std.Storable>(mut app: TestApp<S>)`<br>Draws now what changed.
- `TestApp.redraw<S>(mut app: TestApp<S>)`<br>Marks the screen as out of date, so the next look at it draws.
- `TestApp.input<S: std.Storable>(mut app: TestApp<S>, data: view str)`<br>Sends what the terminal would: `"\r"`, `"\u{1b}[B"`, a bracketed paste.
- `TestApp.press<S: std.Storable>(mut app: TestApp<S>, shortcut: view str)`<br>Presses one key by its shortcut: `"down"`, `"enter"`, `"space"`, `"ctrl+k"`, `"x"`.
- `TestApp.type_text<S: std.Storable>(mut app: TestApp<S>, text: view str)`<br>Types text one keystroke at a time.
- `TestApp.click<S: std.Storable>(mut app: TestApp<S>, x: i64, y: i64)`<br>Clicks the left button on a cell, counted from 0 at the top left: a press and a release, as the terminal sends them. Parts take the mouse in an app run with `mouse`.
- `TestApp.wheel<S: std.Storable>(mut app: TestApp<S>, x: i64, y: i64, down: bool)`<br>Turns the mouse wheel once over a cell: up, or down.
- `TestApp.screen<S: std.Storable>(mut app: TestApp<S>) -> Vec<str>`<br>The screen as lines of text, without trailing spaces.
- `TestApp.print<S: std.Storable>(mut app: TestApp<S>, count: i64, view: (mut Frame) -> ())`<br>Prints `count` rows above the app, drawn by `view` as `Frame.print` draws them, and keeps what they say for `scrollback`.
- `TestApp.scrollback<S>(app: TestApp<S>) -> view Vec<str>`<br>What the app printed above its frame: every line, oldest first.
- `TestApp.find<S: std.Storable>(mut app: TestApp<S>, text: view str) -> Option<Point>`<br>Where `text` first is on the screen, from the top, as the cell it starts at: what `click` takes.
- `TestApp.cell<S: std.Storable>(mut app: TestApp<S>, x: i64, y: i64) -> TestCell`<br>A cell of the screen, counted from 0 at the top left: its text and style.
- `TestApp.advance<S: std.Storable>(mut app: TestApp<S>, ms: f64)`<br>Moves the app's clock on by `ms` and draws: with `fps`, or after a frame that called `animate` or whose `redraw_after` passed, a frame as the timer would; otherwise only what changed.
- `TestApp.graphics<S>(mut app: TestApp<S>) -> Vec<u8>`<br>What images sent the terminal, and empties it: their data and placements.
- `TestApp.copied<S>(app: TestApp<S>) -> view Vec<str>`<br>What the app put on the clipboard, oldest first.
- `TestApp.focus<S: std.Storable>(mut app: TestApp<S>, id: view str) -> bool`<br>Moves the focus to a part by its id, or to a component's id for its first part that takes keys. False when it isn't drawn, takes no keys, or a dialog keeps it out.
- `TestApp.focused<S>(app: TestApp<S>) -> view str`<br>The id of the part with the focus.
- `TestApp.stopped<S>(app: TestApp<S>) -> Option<u8>`<br>The code the app stopped with, once it did.
- `TestApp.frame<S>(app: TestApp<S>) -> view Frame`<br>The frame as it was last drawn: its cursor, its rect, its theme.
- `TestApp.resize<S: std.Storable>(mut app: TestApp<S>, columns: i64, rows: i64, pixels: Pixels = .{})`<br>Changes the screen's size, as a terminal would: the screen's pixel report describes the old window, so it's dropped unless given again. A cell's report still holds and gives the new screen's size.
- `TestApp.snapshot<S: std.Storable>(mut app: TestApp<S>) -> AgentSnapshot`<br>The app as an agent sees it: its components with their state, items and actions, and the screen as text. Components drawn with `agent: .Hidden` aren't listed, and the values of ones with `agent: .Secret` read `"[redacted]"`.
- `TestApp.act<S: std.Storable>(mut app: TestApp<S>, steps: [AgentStep], allow: Option<fn(AgentAction, mut S) -> bool> = .None) -> AgentResult`<br>Runs an agent's steps in order, through each component's own actions or its keys, up to the first that fails. Every change has the source `agent`. `allow` can refuse a step before it runs, and keeps its keys and the focus from every other component it refuses.
- `TestApp.close<S>(mut app: TestApp<S>)`<br>Gives back what the app's components keep. A program with one test app doesn't need it.
<!-- end -->

`find` gives a `Point`, `cell` a `TestCell`, and `resize` takes `Pixels`.

<!-- fields: Point -->
| Field | Type |
| --- | --- |
| `x` | `i64` |
| `y` | `i64` |
<!-- end -->

<!-- fields: TestCell -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `text` | `str` | `""` | The cell's character, or `""` for the right half of a wide one. |
| `fg` | `Color` | `.Default` |  |
| `bg` | `Color` | `.Default` |  |
| `bold` | `bool` | `false` |  |
| `dim` | `bool` | `false` |  |
| `italic` | `bool` | `false` |  |
| `underline` | `bool` | `false` |  |
| `inverse` | `bool` | `false` |  |
| `strikethrough` | `bool` | `false` |  |
| `link` | `str` | `""` | The URL it links to, or `""`. |
<!-- end -->

<!-- fields: Pixels -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `cell_size` | `Option<PixelSize>` | `.None` | One cell's size. |
| `pixel_size` | `Option<PixelSize>` | `.None` | The whole screen's size. |
<!-- end -->

<!-- functions: mouse_report -->
- `mouse_report(code: i64, x: i64, y: i64, end: view str) -> str`<br>A mouse report as the terminal sends it (SGR), for a cell counted from 0.
<!-- end -->
