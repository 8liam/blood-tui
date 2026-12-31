# Motion

An app draws only when something changes. This page covers what changes by itself: things that slide, spinners, clocks, and work on other threads.

## Springs and transitions

A `Spring` or a `Transition` is a number on its way to a target. Keep it in the state, send it somewhere with `to`, and ask where it is with `update`:

```blood
struct App { panel: btui.Spring }

fn view(mut app: App, mut f: btui.Frame) {
    if f.unhandled_key() is .Some(key) && key.text == " " {
        app.panel.to(if app.panel.target == 0.0 { 30.0 } else { 0.0 })
        f.take_event()
    }
    let width = app.panel.update(mut f).round().to_i64()
    f.paint(btui.Rect { columns: width, rows: f.rect.rows }, bg: .Rgb(0x1f2a44))
}

test "space opens the panel" {
    let app = btui.test_app(App { panel: btui.Spring.new() }, view, columns: 40, rows: 2)
    app.press("space")
    for _ in 0..200 { app.advance(16.0) }
    assert app.cell(29, 0).bg == .Rgb(0x1f2a44)
    assert !app.state().panel.moving
}
```

While it moves, `update` asks for the next frame. Once it rests, the app sleeps again, so you don't need `fps`.

A spring keeps its speed when the target changes on the way. `stiffness`, `damping` and `mass` tune it: `btui.Spring.new(0.0, stiffness: 300.0)`.

A transition takes a set time: `btui.Transition.new(0.0, duration: 200.0)`. `update` takes the curve, `ease_out` unless you pass another: `app.fade.update(mut f, .Some(btui.ease_in_out))`. The curve isn't an option of `new`, as it is in tui, because a value in the state can't hold a function.

`set` puts either one somewhere at once.

## A spinner

Pick a character by `f.time`, and call `f.animate()` for as long as it should turn:

```blood
const FRAMES: [str; 10] = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]

struct Work { busy: bool = true }

fn work_view(mut app: Work, mut f: btui.Frame) {
    if !app.busy {
        f.text(0, 0, "Done")
        return
    }
    f.animate()
    let frame = (f.time / 80.0).to_u64() % FRAMES.len()
    f.text(0, 0, "${FRAMES[frame]} Working")
}
```

`f.animate()` asks for one more frame, a sixtieth of a second later. A view that stops calling it stops drawing.

## Text that streams in

Keep the whole text and draw the part that is due:

```blood
struct Reply { text: str = "The build finished. Three tests passed." }

fn reply_view(mut app: Reply, mut f: btui.Frame) {
    let end = btui.prefix_end(app.text, (f.time / 24.0).to_u64())
    if end < app.text.len() { f.animate() }
    f.text(0, 0, app.text[..end])
}

test "the reply grows" {
    let app = btui.test_app(Reply {}, reply_view, columns: 40, rows: 1)
    app.advance(240.0)
    assert app.screen()[0] == "The build"
}
```

`btui.prefix_end` cuts between characters. A plain `text[..n]` traps when `n` falls inside one. For Markdown, give the visible part to `Markdown.lines` and draw it with `btui.draw_lines`.

## A clock

`f.redraw_after(ms)` asks for a frame later. An app that updates each second sleeps in between:

```blood view
f.text(0, 0, "Running for ${(f.time / 1000.0).to_i64()} s")
f.redraw_after(1000.0)
```

If several places ask, the soonest counts. A view that also runs for keys can ask again each time. It costs nothing.

For something that should happen once after a while, keep the time in the state and compare it with `f.time`:

<!-- blood
struct App { message: str = "", until: f64 = 0.0 }
-->

```blood view
if f.unhandled_key() is .Some(key) && key.text == "s" {
    app.message = "Saved"
    app.until = f.time + 2000.0
    f.take_event()
}
if f.time < app.until {
    f.text(0, 0, app.message, f.theme.success)
    f.redraw_after(app.until - f.time)
}
```

## Another thread

The view runs on one thread, and a slow call in it stops the app. Do slow work in a task, send the result through a channel, and wake the app with a `Waker`:

```blood
struct Download { lines: Vec<str> = [], started: bool = false }

pub fn main() fails { btui.TerminalError } {
    provide { btui.Live, std.tasks.PoolTasks } {
        let results: std.sync.Channel<str> = std.sync.Channel.new(0)
        let wakers: std.sync.Channel<btui.Waker> = std.sync.Channel.new(1)
        let ended = scope {
            let work = fork { download(wakers, results) }
            let ended = try btui.run_until_done(Download {}) { mut app, mut f =>
                if !app.started && f.waker() is .Some(waker) {
                    app.started = true
                    let _ = wakers.try_send(waker)
                }
                while results.try_recv() is .Ok(line) { app.lines.push(line) }
                let _ = btui.scroll_area(mut f, btui.Rect { columns: 40, rows: 10 }, id: "log", lines: app.lines)
            }
            std.sync.Channel.close(wakers)
            std.tasks.Task.join_ok(move work)
            ended
        }
        std.sync.Channel.release(move results)
        std.sync.Channel.release(move wakers)
        let _ = ended?
    }
}

fn download(wakers: std.sync.Channel<btui.Waker>, results: std.sync.Channel<str>) needs { std.tasks.Tasks, btui.WakeSys } {
    let waker = wakers.recv() catch { _ => return }
    for part in 1..=5 {
        std.tasks.sleep(std.time.millis(500)) ?? ()
        let _ = results.try_send("part $part")
        waker.wake()
    }
}
```

`f.waker()` is `.None` in a test app, which draws when it's told to. `run_until_done` returns after Ctrl+C as well, so the program can wait for its tasks. `run` would end the process.

## A frame rate

With `fps: 60.0`, the app draws 60 frames a second whatever happens. Use it for something that always moves. `f.delta` is the time since the last frame, and `f.fps` the rate the terminal really got. [Games](games.md) builds on this.
