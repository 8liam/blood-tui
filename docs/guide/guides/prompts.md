# Prompts

`btui.prompt` asks questions in the rows below the cursor, as a command does. The answers stay in the terminal's scrollback.

```blood
priv const CANCELED: u8 = 130

fn check_name(value: view str) -> Option<str> {
    if value.contains(" ") { .Some("No spaces") } else { .None }
}

pub fn main() -> u8 fails { btui.TerminalError, std.sys.IoError } {
    provide { btui.Live, std.sys.SystemStdio } {
        let templates: Vec<btui.ListboxItem> = [
            .{ value: "app", label: "App" },
            .{ value: "api", label: "API" },
        ]
        let asked = btui.prompt.text("Project name", placeholder: "my-app", validate: .Some(check_name))?
        let .Some(name) = asked else { return CANCELED }
        let .Some(template) = btui.prompt.select("Template", templates)? else { return CANCELED }
        let .Some(install) = btui.prompt.confirm("Install dependencies?")? else { return CANCELED }
        if install {
            btui.prompt.spinner("Installing") { mut spin =>
                spin.wait(1000.0)
                spin.stop("Installed")
            }?
        }
        std.sys.Stdio.write_out("$name ($template)\n")?
        0
    }
}
```

Each prompt gives an `Option`. It is `.None` when someone pressed Ctrl+C or Escape, so check each answer before you ask the next question. The `?` after the call passes on a `btui.TerminalError`, which is a different thing: the terminal couldn't be used.

| Function | Gives | Options of its own |
|---|---|---|
| `text(message)` | `Option<str>` | `placeholder`, `default_value`, `validate` |
| `select(message, items)` | `Option<str>` | `default_value`, `visible` |
| `multiselect(message, items)` | `Option<Vec<str>>` | `default_values`, `visible`, `required` |
| `confirm(message)` | `Option<bool>` | `default_value`, `true` unless set |

A list shows 7 items at once unless you set `visible`, and typed letters find one. In a multiselect, Space checks an item. A `y` inside a paste never answers a `confirm`.

Enter on an empty `text` gives `default_value`. The placeholder is only a hint: without a default, the answer is `""`.

## Spinners and progress

Both take a body and hand it something to report with. Blood has no event loop that could draw while your code works, so the spinner turns when you say so:

```blood main
let files = ["a.txt", "b.txt", "c.txt"]
btui.prompt.progress("Uploading", files.len().to_f64()) { mut bar =>
    let done: f64 = 0.0
    for file in files {
        bar.wait(50.0)
        done += 1.0
        bar.update(done, "Uploaded $file")
    }
    bar.stop("Uploaded ${files.len()} files")
}?
```

- `spin.tick()` draws the next frame of a spinner if it's due. Call it between two pieces of work.
- `wait(ms)` waits and keeps drawing.
- `update` changes the message, and a bar's value.
- `stop(message)` ends with a check mark and `fail_with(message)` with a cross. Without either, the line goes away.

A spinner stands still during one long call. Ctrl+C while it works ends the program with code 130.

## Pipes

When standard input isn't a terminal, each prompt reads one line of it, up to the end of that line and no further. The same program works in a script:

```console
$ printf 'my-app\napi\nn\n' | ./create
```

When the output isn't a terminal, a spinner writes only its last line.

To keep stdout for data, draw on stderr with `streams: .Stderr`:

```blood main
let name = btui.prompt.text("Project name", streams: .Stderr)?
if name is .Some(answer) { std.sys.Stdio.write_out("$answer\n")? }
```

## Prompts of your own

A prompt is an app with `rows`. `btui.run(state, view, rows: .Some(3))` draws yours in three rows below the cursor, with the same components. Its last frame stays on the screen.

`btui.prompt.text_prompt`, `select_prompt`, `multiselect_prompt` and `confirm_prompt` give the prompts as values, for a test or for an app that draws one itself:

```blood test
let app = btui.test_app(btui.prompt.confirm_prompt("Install?"), { mut p, mut f => p.draw(mut f) }, columns: 40, rows: 1)
app.press("n")
assert app.state().answer() == .Some(false)
```
