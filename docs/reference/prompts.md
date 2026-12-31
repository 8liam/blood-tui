# Prompts

Questions a command asks below the cursor, one at a time. They're in the namespace `btui.prompt`.

```blood
fn setup() -> u8 needs { btui.Live } fails { btui.TerminalError } {
    let .Some(name) = btui.prompt.text("Project name", default_value: "my-app")? else { return 130 }
    let .Some(install) = btui.prompt.confirm("Install dependencies?")? else { return 130 }
    if install {
        btui.prompt.spinner("Installing") { mut spin =>
            spin.wait(500.0)
            spin.stop("Installed $name")
        }?
    }
    0
}
```

Each function takes the terminal, asks, and gives it back. The answer stays on the screen as one line.
The result is `.None` when Ctrl+C or Escape cancels the question.

Call them outside an app: a process has one terminal at a time. For a program whose stdout is data,
use `streams: .Stderr`. See [Streams](app.md#streams) for `TerminalStreams`.

Enter answers only when it came as a keystroke of its own, so pasted text can't answer a question.

## text

<!-- functions: prompt.text -->
- `prompt.text(message: view str, options: TextOptions = .{}) -> Option<str> needs { btui.Live } fails { btui.TerminalError }`<br>Asks for a line of text below the cursor. Gives the answer, or `None` when it's canceled with Ctrl+C or Escape.
<!-- end -->

<!-- fields: prompt.TextOptions -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `placeholder` | `view str` | `""` | Drawn dimmed while nothing is typed. The default when it's empty. |
| `default_value` | `view str` | `""` | The answer when Enter is pressed on nothing. |
| `validate` | `Option<fn(view str) -> Option<str>>` | `.None` | A problem with the answer, shown under it until it changes, or `None` when it's fine. |
| `theme` | `btui.Theme` | `btui.default_theme()` | The styles it draws with. |
| `streams` | `btui.TerminalStreams` | `.Stdout` | Where it draws: stdout, or stderr to keep stdout for data. |
<!-- end -->

`validate` returns what's wrong with the answer:

```blood
fn no_spaces(value: view str) -> Option<str> {
    if value.contains(" ") { .Some("No spaces") } else { .None }
}

fn ask() -> Option<str> needs { btui.Live } fails { btui.TerminalError } {
    btui.prompt.text("Name", validate: .Some(no_spaces))?
}
```

There's no prompt that hides what's typed.

## confirm

<!-- functions: prompt.confirm -->
- `prompt.confirm(message: view str, options: ConfirmOptions = .{}) -> Option<bool> needs { btui.Live } fails { btui.TerminalError }`<br>Asks a yes or no question below the cursor: y, n, or Enter for the default. Gives the answer, or `None` when it's canceled with Ctrl+C or Escape.
<!-- end -->

<!-- fields: prompt.ConfirmOptions -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `default_value` | `bool` | `true` | The answer when Enter is pressed. |
| `theme` | `btui.Theme` | `btui.default_theme()` | The styles it draws with. |
| `streams` | `btui.TerminalStreams` | `.Stdout` | Where it draws: stdout, or stderr to keep stdout for data. |
<!-- end -->

## select

```blood
fn ask() -> Option<str> needs { btui.Live } fails { btui.TerminalError } {
    let templates = [
        btui.ListboxItem { value: "app", label: "App" },
        btui.ListboxItem { value: "api", label: "API" },
    ]
    btui.prompt.select("Template", templates, default_value: "api")?
}
```

<!-- functions: prompt.select -->
- `prompt.select(message: view str, items: [btui.ListboxItem], options: SelectOptions = .{}) -> Option<str> needs { btui.Live } fails { btui.TerminalError }`<br>Asks for one of a list of items below the cursor: the arrow keys and typed letters move, Enter picks. Gives the item's value, or `None` when it's canceled with Ctrl+C or Escape.
<!-- end -->

<!-- fields: prompt.SelectOptions -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `default_value` | `view str` | `""` | The value of the item highlighted first. |
| `visible` | `i64` | `DEFAULT_VISIBLE` | How many items show at once. The list scrolls past them. |
| `theme` | `btui.Theme` | `btui.default_theme()` | The styles it draws with. |
| `streams` | `btui.TerminalStreams` | `.Stdout` | Where it draws: stdout, or stderr to keep stdout for data. |
<!-- end -->

## multiselect

<!-- functions: prompt.multiselect -->
- `prompt.multiselect(message: view str, items: [btui.ListboxItem], options: MultiselectOptions = .{}) -> Option<Vec<str>> needs { btui.Live } fails { btui.TerminalError }`<br>Asks for any number of a list of items below the cursor: Space checks one, Enter submits. Gives the checked items' values, or `None` when it's canceled with Ctrl+C or Escape.
<!-- end -->

<!-- fields: prompt.MultiselectOptions -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `default_values` | `[str]` | `[]` | The items checked first, by their values. |
| `visible` | `i64` | `DEFAULT_VISIBLE` | How many items show at once. The list scrolls past them. |
| `required` | `bool` | `false` | Whether Enter waits for at least one item. |
| `theme` | `btui.Theme` | `btui.default_theme()` | The styles it draws with. |
| `streams` | `btui.TerminalStreams` | `.Stdout` | Where it draws: stdout, or stderr to keep stdout for data. |
<!-- end -->

<!-- consts: prompt.DEFAULT_VISIBLE -->
| Constant | Type | Value | Meaning |
| --- | --- | --- | --- |
| `prompt.DEFAULT_VISIBLE` | `i64` | `7` | How many items a list shows at once unless it's told. |
<!-- end -->

## spinner

<!-- functions: prompt.spinner, prompt.Spinner -->
- `prompt.spinner<T>(message: view str, options: LineOptions = .{}, body: (mut Spinner) -> T fails E) -> T needs { btui.Live } fails { btui.TerminalError, E }`<br>Shows a spinner and a message below the cursor while `body` works, and gives what `body` gives. The spinner turns when the body calls `tick` or `wait`. It ends with `stop` or `fail_with`, and without a line when the body returns or fails first. Ctrl+C meanwhile ends the program with 130.
- `prompt.Spinner.tick(mut spin: Spinner) needs { btui.Live }`<br>Draws the spinner if its next frame is due. Call it between two pieces of work.
- `prompt.Spinner.wait(mut spin: Spinner, ms: f64) needs { btui.Live }`<br>Waits `ms` milliseconds while the spinner turns.
- `prompt.Spinner.update(mut spin: Spinner, message: view str) needs { btui.Live }`<br>Changes the message.
- `prompt.Spinner.stop(mut spin: Spinner, message: view str = "") needs { btui.Live }`<br>Ends with ✔ and `message`, or without a line when it's empty.
- `prompt.Spinner.fail_with(mut spin: Spinner, message: view str) needs { btui.Live }`<br>Ends with ✖ and `message`.
<!-- end -->

`prompt.LineOptions`:

<!-- fields: prompt.LineOptions -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `theme` | `btui.Theme` | `btui.default_theme()` | The styles it draws with. |
| `streams` | `btui.TerminalStreams` | `.Stdout` | Where it draws: stdout, or stderr to keep stdout for data. |
<!-- end -->

The spinner doesn't turn on its own: a body that works for a long time without `tick` or `wait` leaves it
still.

## progress

```blood
fn upload(files: [str]) needs { btui.Live } fails { btui.TerminalError } {
    btui.prompt.progress("Uploading", files.len().to_f64()) { mut bar =>
        for i in 0..files.len() { bar.update((i + 1).to_f64(), files[i]) }
        bar.stop("Uploaded ${files.len()} files")
    }?
}
```

<!-- functions: prompt.progress, prompt.Progress -->
- `prompt.progress<T>(message: view str, max: f64, options: LineOptions = .{}, body: (mut Progress) -> T fails E) -> T needs { btui.Live } fails { btui.TerminalError, E }`<br>Shows a progress bar and a message below the cursor while `body` works towards `max`, and gives what `body` gives. It ends as `spinner` does.
- `prompt.Progress.update(mut bar: Progress, value: f64, message: view str = "") needs { btui.Live }`<br>How much is done, out of `max`, and a new message unless it's empty.
- `prompt.Progress.wait(mut bar: Progress, ms: f64) needs { btui.Live }`<br>Waits `ms` milliseconds, and hears Ctrl+C and a resize meanwhile.
- `prompt.Progress.stop(mut bar: Progress, message: view str = "") needs { btui.Live }`<br>Ends with ✔ and `message`, or without a line when it's empty.
- `prompt.Progress.fail_with(mut bar: Progress, message: view str) needs { btui.Live }`<br>Ends with ✖ and `message`.
<!-- end -->

## Draw or test a prompt

```blood test
let app = btui.test_app(btui.prompt.text_prompt("Name"), { mut p, mut f => p.draw(mut f) }, columns: 20, rows: 2)
app.type_text("my-app")
app.press("enter")
assert app.state().answer() == .Some("my-app")
```

Each question is also a small app, to test it or to draw it in an app of your own. It stops the app
that draws it when it's done.

<!-- functions: prompt.text_prompt, prompt.TextPrompt, prompt.confirm_prompt, prompt.ConfirmPrompt, prompt.select_prompt, prompt.SelectPrompt, prompt.multiselect_prompt, prompt.MultiselectPrompt -->
- `prompt.text_prompt(message: view str, options: TextOptions = .{}) -> TextPrompt`<br>A question for a line of text that isn't answered yet.
- `prompt.TextPrompt.rows(_p: TextPrompt) -> i64`<br>The rows it takes.
- `prompt.TextPrompt.status(p: TextPrompt) -> PromptStatus`<br>Whether it's still asking.
- `prompt.TextPrompt.answer(p: TextPrompt) -> Option<str>`<br>The answer, once there is one.
- `prompt.TextPrompt.draw(mut p: TextPrompt, mut f: btui.Frame, validate: Option<fn(view str) -> Option<str>> = .None)`<br>Draws it, and takes its keys. It stops the app once it's answered or canceled. `validate` is `TextOptions.validate`: an app's state can't hold a function.
- `prompt.confirm_prompt(message: view str, options: ConfirmOptions = .{}) -> ConfirmPrompt`<br>A yes or no question that isn't answered yet.
- `prompt.ConfirmPrompt.rows(_p: ConfirmPrompt) -> i64`<br>The rows it takes.
- `prompt.ConfirmPrompt.status(p: ConfirmPrompt) -> PromptStatus`<br>Whether it's still asking.
- `prompt.ConfirmPrompt.answer(p: ConfirmPrompt) -> Option<bool>`<br>The answer, once there is one.
- `prompt.ConfirmPrompt.draw(mut p: ConfirmPrompt, mut f: btui.Frame)`<br>Draws it, and takes its keys. It stops the app once it's answered or canceled.
- `prompt.select_prompt(message: view str, items: [btui.ListboxItem], options: SelectOptions = .{}) -> SelectPrompt`<br>A question for one item that isn't answered yet.
- `prompt.SelectPrompt.rows(p: SelectPrompt) -> i64`<br>The rows it takes: the question's, and one for each item shown.
- `prompt.SelectPrompt.status(p: SelectPrompt) -> PromptStatus`<br>Whether it's still asking.
- `prompt.SelectPrompt.answer(p: SelectPrompt) -> Option<str>`<br>The chosen item's value, once it's answered.
- `prompt.SelectPrompt.draw(mut p: SelectPrompt, mut f: btui.Frame)`<br>Draws it, and takes its keys. It stops the app once it's answered or canceled.
- `prompt.multiselect_prompt(message: view str, items: [btui.ListboxItem], options: MultiselectOptions = .{}) -> MultiselectPrompt`<br>A question for any number of items that isn't answered yet.
- `prompt.MultiselectPrompt.rows(p: MultiselectPrompt) -> i64`<br>The rows it takes: the question's, and one for each item shown.
- `prompt.MultiselectPrompt.status(p: MultiselectPrompt) -> PromptStatus`<br>Whether it's still asking.
- `prompt.MultiselectPrompt.answer(p: MultiselectPrompt) -> Option<Vec<str>>`<br>The checked items' values, once it's answered.
- `prompt.MultiselectPrompt.draw(mut p: MultiselectPrompt, mut f: btui.Frame)`<br>Draws it, and takes its keys. It stops the app once it's answered or canceled.
<!-- end -->

`prompt.PromptStatus`:

<!-- cases: prompt.PromptStatus -->
`.Asking`, `.Done`, `.Canceled`
<!-- end -->
