# Recipes

The compiler checks each recipe against the package, and the tests in them run.

## A chat with a log

```blood
struct Chat { messages: Vec<str> = [], draft: str = "" }

fn chat_view(mut app: Chat, mut f: btui.Frame) {
    let (log, entry) = btui.rows2(f.rect, -1, 1)
    let input = btui.input(mut f, entry, id: "message", label: "Message", value: .Some(app.draft), submits: true)
    if input.changed is .Some(change) { app.draft = change.value }
    if input.submitted is .Some(sent) {
        if !sent.value.trim().is_empty() { app.messages.push(sent.value.trim()) }
        app.draft = ""
    }
    let _ = btui.scroll_area(mut f, log, id: "log", label: "Log", lines: app.messages, stick_to_end: true)
}

test "enter sends the message" {
    let app = btui.test_app(Chat {}, chat_view, columns: 20, rows: 4)
    app.type_text("hello")
    app.press("enter")
    assert app.screen()[0] == "hello"
}
```

The input is drawn first, so it has the focus, though it's at the bottom.

## Ask before deleting

```blood
struct Files { asking: bool = false, deleted: bool = false }

fn files_view(mut app: Files, mut f: btui.Frame) {
    let box = btui.center(f.rect, 30, 4)
    if btui.button(mut f, btui.Rect { columns: 12, rows: 1 }, id: "delete", label: "Delete").pressed { app.asking = true }
    let dialog = btui.Dialog.root(mut f, id: "sure", title: "Delete 3 files?", open: .Some(app.asking)) { mut f, dialog =>
        dialog.content(mut f, box) { mut f, part =>
            let (yes, no) = btui.rows2(part.rect, 1, 1)
            if btui.button(mut f, yes, id: "yes", label: "Yes").pressed {
                app.deleted = true
                app.asking = false
            }
            if btui.button(mut f, no, id: "no", label: "No").pressed { app.asking = false }
        }
    }
    if dialog.open_changed is .Some(change) { app.asking = change.value }
}

test "escape closes the dialog" {
    let app = btui.test_app(Files {}, files_view, columns: 40, rows: 8)
    app.press("enter")
    app.press("escape")
    assert !app.state().asking && !app.state().deleted
    app.press("enter")
    app.press("enter")
    assert app.state().deleted
}
```

Draw the dialog last. The body may change `app` here because the props only copy from it.

## A form

```blood
struct Signup { email: str = "" }

fn check_email(value: view str, _all: [btui.FormValue]) -> Option<str> {
    if value.contains("@") { .None } else { .Some("Needs an @") }
}

fn signup_view(mut app: Signup, mut f: btui.Frame) {
    let screen = f.rect
    let fields: Vec<btui.FormField> = [.{ name: "email", label: .Some("Email"), required: true, validate: .Some(check_email) }]
    let form = btui.Form.root(mut f, id: "signup", fields: fields) { mut f, form => form.content(mut f, screen) }
    if form.submitted is .Some(sent) { app.email = sent.values[0].value.clone() }
}

test "the form checks the address" {
    let app = btui.test_app(Signup {}, signup_view, columns: 30, rows: 5)
    app.type_text("ada")
    app.press("enter")
    assert app.find("Needs an @") is .Some(_)
    app.type_text("@example.com")
    app.press("enter")
    assert app.state().email == "ada@example.com"
}
```

## A prompt flow

```blood
pub fn main() -> u8 fails { btui.TerminalError, std.sys.IoError } {
    provide { btui.Live, std.sys.SystemStdio } {
        let templates: Vec<btui.ListboxItem> = [.{ value: "app", label: "App" }, .{ value: "api", label: "API" }]
        let .Some(name) = btui.prompt.text("Project name", placeholder: "my-app", streams: .Stderr)? else { return 130 }
        let .Some(template) = btui.prompt.select("Template", templates, streams: .Stderr)? else { return 130 }
        btui.prompt.spinner("Installing", streams: .Stderr) { mut spin =>
            spin.wait(500.0)
            spin.stop("Installed")
        }?
        std.sys.Stdio.write_out("$name ($template)\n")?
        0
    }
}
```

The prompts draw on stderr, so stdout has only the answer. With a pipe as input, each prompt reads one line.

## An animation

```blood
struct Panel { width: btui.Spring }

fn panel_view(mut app: Panel, mut f: btui.Frame) {
    if f.unhandled_key() is .Some(key) && key.text == " " {
        app.width.to(if app.width.target == 0.0 { 20.0 } else { 0.0 })
        f.take_event()
    }
    let columns = app.width.update(mut f).round().to_i64()
    f.paint(btui.Rect { columns, rows: 1 }, bg: .Rgb(0x1f2a44))
}

test "the panel opens" {
    let app = btui.test_app(Panel { width: btui.Spring.new() }, panel_view, columns: 30, rows: 1)
    app.press("space")
    for _ in 0..200 { app.advance(16.0) }
    assert app.cell(19, 0).bg == .Rgb(0x1f2a44)
}
```

`update` asks for frames while the spring moves. Don't set `fps` for it.

## Work on another thread

```blood
struct Job { lines: Vec<str> = [], started: bool = false }

pub fn main() fails { btui.TerminalError } {
    provide { btui.Live, std.tasks.PoolTasks } {
        let results: std.sync.Channel<str> = std.sync.Channel.new(0)
        let wakers: std.sync.Channel<btui.Waker> = std.sync.Channel.new(1)
        let ended = scope {
            let work = fork { fetch(wakers, results) }
            let ended = try btui.run_until_done(Job {}) { mut app, mut f =>
                if !app.started && f.waker() is .Some(waker) {
                    app.started = true
                    let _ = wakers.try_send(waker)
                }
                while results.try_recv() is .Ok(line) { app.lines.push(line) }
                let screen = f.rect
                let _ = btui.scroll_area(mut f, screen, id: "log", lines: app.lines)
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

fn fetch(wakers: std.sync.Channel<btui.Waker>, results: std.sync.Channel<str>) needs { std.tasks.Tasks, btui.WakeSys } {
    let waker = wakers.recv() catch { _ => return }
    std.tasks.sleep(std.time.millis(500)) ?? ()
    let _ = results.try_send("done")
    waker.wake()
}
```

Use `run_until_done`, since `run` ends the process on Ctrl+C before the task is joined.

## Let an agent use the app

```blood
struct Open { items: Vec<btui.ListboxItem> = [.{ value: "readme" }, .{ value: "license" }], file: str = "" }

fn open_view(mut app: Open, mut f: btui.Frame) {
    let screen = f.rect
    let list = btui.listbox(mut f, screen, id: "files", label: "Files", items: app.items)
    if list.changed is .Some(change) { app.file = change.value }
}

pub fn main() fails { btui.TerminalError } {
    provide { btui.Live } {
        btui.run(Open {}, open_view, agent: .Some(btui.AgentServer { name: "files", allow: { step => step.component != "dialog" } }))?
        ()
    }
}

test "an agent picks a file" {
    let app = btui.test_app(Open {}, open_view, columns: 20, rows: 4)
    let result = app.act([btui.AgentStep { component_id: "files", action: "select", args: ["license"] }])
    assert result.ok
    assert app.state().file == "license"
}
```

While the app runs in a terminal, `files mcp` serves its `snapshot` and `act` tools over MCP. `allow` decides each step before it runs. Set `agent: .Secret` on a component to hide its value.
