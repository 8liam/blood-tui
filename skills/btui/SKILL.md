---
name: btui
description: Build terminal apps in Blood with btui. Use when writing, changing or debugging a Blood program that uses btui.run and a view function, its components, keys, paste, mouse, layout, prompts, animation, games, images, the agent server or btui.test_app, or when package.blood depends on btui.
---

# btui

btui is a Blood package for terminal apps, an unofficial port of vercel-labs/tui 0.5.3. An app is a state value and a view function that draws the whole screen from it. It targets Blood 0.0.28.

## Set up

```console
$ blood new my-app
$ cd my-app
$ blood pkg add https://github.com/8liam/blood-tui.git --branch main --path btui --allow-ffi --caps Env --caps Process
```

The command doesn't write `toolchain` or `ffi`. Add them, so that `package.blood` reads:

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

- `package does not declare capability .Ffi` means that `ffi: Ffi {}` is missing.
- In a workspace, `toolchain` goes in `workspace.blood`. A member can't have it.
- Blood ships another library named `tui`. Don't mix them up.

## An app

```blood
struct App {
    fruits: Vec<btui.ListboxItem> = [.{ value: "apple", label: "Apple" }, .{ value: "banana", label: "Banana" }]
    query: str = ""
    picked: str = ""
}

fn view(mut app: App, mut f: btui.Frame) {
    let (search, results, status) = btui.rows3(f.rect, 1, -1, 1)
    let input = btui.input(mut f, search, id: "search", label: "Search", value: .Some(app.query), placeholder: "Filter fruit")
    if input.changed is .Some(change) { app.query = change.value }

    let shown: Vec<btui.ListboxItem> = []
    for fruit in app.fruits {
        if btui.find_match(fruit.label, app.query) is .Some(_) || app.query.is_empty() { shown.push(fruit.clone()) }
    }
    let list = btui.listbox(mut f, results, id: "fruits", label: "Fruit", items: shown)
    if list.changed is .Some(change) { app.picked = change.value }

    f.text(status.x, status.y, "Picked: ${app.picked}", f.theme.muted)
    if f.unhandled_key() is .Some(key) && btui.matches_shortcut(key, "escape") { f.stop() }
}

pub fn main() fails { btui.TerminalError } {
    provide { btui.Live } {
        btui.run(App {}, view)?
        ()
    }
}

test "typing filters the list and enter picks" {
    let app = btui.test_app(App {}, view, columns: 30, rows: 6)
    app.type_text("ban")
    app.press("tab")
    app.press("enter")
    assert app.state().picked == "banana"
}
```

Work in this order: write the view, write a test with `btui.test_app`, run `blood check` and `blood test`, then `blood run` in a terminal. You can't see a full-screen app through a pipe, so read `app.screen()` in tests.

## What trips people in Blood

- Text is built with interpolation: `"$name"`, `"${app.count + 1}"`. There is no `+` for strings. A dollar sign is `$$`.
- There are no imports. Write `btui.listbox` in full.
- `let` variables can be changed. A `mut` parameter needs `mut` at the call too: `btui.input(mut f, ..)`.
- Labels after the other arguments fill the last options struct: `btui.run(App {}, view, fps: 60.0)`. An `Option` needs `.Some(..)`: `value: .Some(app.query)`.
- The last expression of a function is its result. End `main` with `()` when the state isn't `()`. If a view ends with a component call, write `let _ = btui.scroll_area(..)`.
- A closure stored in a field, such as a validator, can't capture variables. So a component returns events and there are no `on_change` props.
- The app's state can't hold a function either. That rules out a `btui.Keymap` in the state: make it in `main` and let the closure you pass to `btui.run` capture it.
- Use `f.rect` in a variable first. `btui.listbox(mut f, f.rect, ..)` is refused with `aliased_call_arguments`:

```blood ignore
let _ = btui.listbox(mut f, f.rect, id: "files")   // refused
let screen = f.rect
let _ = btui.listbox(mut f, screen, id: "files")   // fine
```

- A body closure can't change `app` while the call's props borrow from it, such as `items: app.items` (`live_view`). Write to a local in the body and copy it to `app` afterwards. Props that only copy, such as `open: .Some(app.asking)`, are fine.
- `UseUninit` on a local that a closure assigned is a compiler bug in 0.0.28. Use `now.clone()` where you move it.
- `match`, `test`, `copy`, `clone`, `region`, `fail`, `linear` and `recur` are keywords. That is why it's `theme.found`, `btui.ease_linear` and `spin.fail_with`.
- `test_app` needs at least one label, such as `columns: 40`.
- Sizes and cells are `i64`, indexes and lengths `u64`, colors `u32` or `.Rgb(0x58a6ff)`. Convert with `.to_i64()` and `.to_u64()`.

## When the view runs

The view runs once to draw. It also runs once for each event, with drawing muted, so that components can hear it. So:

- Act on an event where the component returns it, and change the state there. The app draws again by itself.
- Never count frames or start work without a check. After the components, write `if !f.is_drawing() { return }` before costly drawing or a game's ticks.
- An app without `fps` draws only after an event. `f.animate()` asks for the next frame, `f.redraw_after(1000.0)` for a later one, and `f.redraw()` for one now.
- Another thread wakes the app with a `btui.Waker` from `f.waker()`. The view itself must not block.

## Components

| Function | Event to read |
|---|---|
| `button` | `pressed` |
| `input`, `textarea` | `changed`, `submitted` with `submits: true` |
| `switch`, `slider`, `radio_group`, `tabs` | `changed` |
| `checkbox_group` | `changed`, a `Vec<str>` |
| `select` | `changed`, `open_changed` |
| `listbox`, `table` | `changed`, `highlighted`, `selected_values_changed` |
| `tree` | `changed`, `highlighted`, `expanded_changed` |
| `scroll_area` | `offset_changed` |
| `Dialog.root` | `open_changed` |
| `Form.root` | `submitted`, `changed`, `canceled` |

Each one is called as `btui.name(mut f, rect, id: .., label: ..)`. Except for `pressed`, an event is an `Option`: `if list.changed is .Some(change) { .. change.value .. }`.

- Give each one an `id` that stays the same. Its state is kept under it.
- Pass `value` to own the value, and store each change. Pass `default_value` to let the component keep it.
- `change.cancel(mut f)` refuses a change.
- A component left out of a frame loses its state. Keep calling `Dialog.root` with `open: .Some(false)`.
- The first part drawn that takes the focus gets it. Draw the input before the list, or set `auto_focus: true`. Tab moves on.

[references/components.md](references/components.md) lists the props, the handles, the frame, the options and the test app.

## Keys and mouse

The focused part gets a key first, then the rest of an open dialog. What nobody took comes to the view:

<!-- blood
struct App { count: i64 = 0 }
-->

```blood view
if f.unhandled_key() is .Some(key) {
    if btui.matches_shortcut(key, "ctrl+s") {
        app.count += 1
        f.take_event()
    } else if key.text == "q" {
        f.stop()
    }
}
```

- Call `f.take_event()` when you used a key. Without it the app takes the key as not handled: Ctrl+C then ends the app and Ctrl+Z suspends it.
- `key.text` is what was typed and is empty for named keys. Compare those with `btui.matches_shortcut(key, "up")` or `key.name is .Up`.
- A paste is one key with `key.name is .Paste` and all its text. `key.alone` is false for a letter that came with others in one read.
- Behind an open dialog, `f.unhandled_key()` gives nothing.
- The mouse is off unless you pass `mouse: .Clicks` or `mouse: .Motion`. It works only on the full screen, not with `rows`.
- For a key table and a help line, use `btui.Keymap`.

## Layout

`btui.rows2(rect, 1, -1)`, `rows3`, `rows4`, `columns2`, `columns3` and `columns4` divide a rect. A positive size is cells, a negative one a share of the rest. A last argument is the gap. `btui.inset(rect, vertical, horizontal)` and `btui.center(rect, columns, rows)` do what they say. `btui.split` takes a list and allocates.

`f.text(x, y, value, style)` writes a line, `f.paint(rect, style)` fills a rect, and `btui.draw_box(mut f.cells, rect, title: "Files")` draws a border and gives the rect inside.

Text is measured in columns, not bytes: `btui.width_of("漢字")` is 4. Use `btui.truncate` and `btui.wrap`. Slice a string only where `btui.prefix_end` says.

## Prompts

`btui.prompt.text`, `select`, `multiselect` and `confirm` ask below the cursor and return an `Option`, `.None` after Ctrl+C or Escape. `spinner` and `progress` take a body. Recipes are in [references/patterns.md](references/patterns.md#a-prompt-flow).

## Common mistakes

- Passing `value` and not storing the change. The component keeps the old value.
- Expecting `btui.run` to return after Ctrl+C. It ends the process with code 130. `btui.run_until_done` returns the state, the code and the signal.
- Drawing on stdout in a program whose output is data. Pass `streams: .Stderr`.
- Setting `fps` for something that moves only sometimes.
- Building items or strings that don't change in every frame.
- Painting a background without setting the theme's `surface`. See [references/design.md](references/design.md).

## References

- [Components](references/components.md): props, events, handles, the frame, app options, the test app.
- [Recipes](references/patterns.md): a chat, a dialog, a form, a prompt flow, a background task, an animation, an agent.
- [Design](references/design.md): surfaces, colors, spacing, streams, and how to check a screen.
