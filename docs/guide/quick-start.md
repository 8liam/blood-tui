# Quick start

This page builds a chat: an input at the bottom, and a log above it that stays at its newest line.

## 1. Create the project

```console
$ blood new my-app
$ cd my-app
$ blood pkg add https://github.com/8liam/blood-tui.git --branch main --path btui --allow-ffi --caps Env --caps Process
```

Open `package.blood` and add the `toolchain` and `ffi` lines:

```blood
Package {
    name: "my_app"
    version: "0.1.0"
    toolchain: "0.0.28"
    entry: "my_app.main"
    ffi: Ffi {}
    deps: [Dep { name: "btui", source: .Git { url: "https://github.com/8liam/blood-tui.git", branch: "main", path: "btui" }, caps: [.Env, .Process], allow_ffi: true }]
}
```

[Installation](installation.md) says what each setting is for.

## 2. Write the app

Replace `main.blood` with this:

```blood
namespace my_app

struct App {
    messages: Vec<str> = []
    draft: str = ""
}

fn view(mut app: App, mut f: btui.Frame) {
    let (log, entry) = btui.rows2(f.rect, -1, 1)
    let input = btui.input(mut f, entry, id: "message", label: "Message", value: .Some(app.draft), placeholder: "Type a message", submits: true)
    if input.changed is .Some(change) { app.draft = change.value }
    if input.submitted is .Some(sent) {
        let text = sent.value.trim()
        if !text.is_empty() { app.messages.push(text) }
        app.draft = ""
    }
    let _ = btui.scroll_area(mut f, log, id: "log", label: "Log", lines: app.messages, stick_to_end: true)
}

pub fn main() fails { btui.TerminalError } {
    provide { btui.Live } {
        btui.run(App {}, view)?
        ()
    }
}
```

Run it:

```console
$ blood run
```

Type a message and press Enter. Ctrl+C ends the app and puts the terminal back.

How it works:

- `App` is all the state. `btui.run` owns it and hands it to `view`.
- `view` draws the whole screen each time it runs. `rows2` splits the screen into a log that takes what's left, `-1`, and one row for the input.
- `btui.input` returns what happened. The view stores the new text in `app.draft`, which it passes back as `value` in the next frame.
- The input is drawn before the log because the first part that takes keys gets the focus.
- `let _ =` drops the events of the scroll area. A function's last expression is its result, and `view` has none.
- `run` gives back the state. The `()` after it says that `main` has no result.

## 3. Test it without a terminal

`btui.test_app` runs the same `view` on a screen in memory. Add this at the end of `main.blood`:

```blood more
test "a message goes to the log" {
    let app = btui.test_app(App {}, view, columns: 20, rows: 4)
    app.type_text("hello")
    app.press("enter")
    assert app.screen()[0] == "hello"
    assert app.state().draft == ""
}
```

```console
$ blood test
```

## 4. Build it

```console
$ blood build --release -o my_app
$ ./my_app
```

## Next

- [Rendering model](concepts/rendering-model.md): when the view runs.
- [Components](concepts/components.md): the rest of the components.
- [Testing](guides/testing.md): clicks, time and colors in a test.
- [Examples](guides/examples.md): larger programs to read.
