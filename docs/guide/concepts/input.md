# Input

A key goes to the part with the focus first. If nothing takes it, the view can ask for it with `f.unhandled_key()`:

```blood
struct App { last: str = "" }

fn view(mut app: App, mut f: btui.Frame) {
    f.text(0, 0, "Last key: ${app.last}")
    if f.unhandled_key() is .Some(key) {
        app.last = "${key.name.text()} ${key.text}"
        f.take_event()
    }
}

pub fn main() fails { btui.TerminalError } {
    provide { btui.Live } {
        btui.run(App {}, view)?
        ()
    }
}
```

`f.take_event()` says the key was handled. Leave it out for a key you didn't use. Ctrl+C ends an app that didn't take it, with exit code 130, and Ctrl+Z suspends one.

Ask at the end of the view, after the components. The order in which handlers hear a key doesn't depend on where the view asks, but a `return` above a component keeps events from it.

## The key

| Field | What it is |
|---|---|
| `name` | `.Char`, `.Enter`, `.Up`, `.Backspace`, `.F1`, `.Paste`, `.Mouse` and so on |
| `text` | The character typed or the text pasted. Empty for the other named keys |
| `base` | The key without its modifiers: a and A are both `"a"`, and the space bar is `"space"` |
| `ctrl`, `alt`, `shift` | The modifiers held |
| `mouse` | The action, button and cell of a mouse key |
| `alone` | Whether it was the only key in its read. A `y` in a burst of input isn't |

`btui.matches_shortcut` compares a key with a name such as `"ctrl+k"`, `"alt+enter"` or `"shift+tab"`:

```blood test
let reader = btui.KeyReader.new()
let keys: Vec<btui.Key> = []
reader.read("\u{1b}[A", mut keys)
assert btui.matches_shortcut(keys[0], "up")
assert !btui.matches_shortcut(keys[0], "ctrl+up")
```

For more than a few shortcuts, use a [keymap](keybindings.md).

A paste is one key with `name: .Paste` and all of its text, so pasted text never acts as shortcuts.

## Partial sequences

A read can end inside an escape sequence. The reader keeps the start and joins it with the next read. A lone Esc waits 25 ms for a rest that may come. Any other unfinished sequence is dropped after 250 ms. The `key_delays` option changes both, as `escape_delay_ms` and `sequence_delay_ms`.

## Text fields

`btui.input` is one line and `btui.textarea` several. Both edit like a shell: Ctrl+A and Ctrl+E go to the ends, Ctrl+W deletes a word, Ctrl+U and Ctrl+K delete to the start and the end.

```blood
struct Form { name: str = "" }

fn name_view(mut app: Form, mut f: btui.Frame) {
    let screen = f.rect
    let input = btui.input(mut f, screen, id: "name", label: "Name", value: .Some(app.name), placeholder: "Name")
    if input.changed is .Some(change) { app.name = change.value }
}

test "typing changes the state" {
    let app = btui.test_app(Form {}, name_view, columns: 20, rows: 1)
    app.type_text("Ada")
    assert app.state().name == "Ada"
    assert app.screen()[0] == "Ada"
}
```

Without `submits: true`, a field leaves Enter to the app. `input.key` is a key the field heard and didn't use, for a field with keys of its own, such as Up in an empty field.

## Focus

The first part drawn that takes keys has the focus. A `scroll_area` takes keys, so draw the input before the log. The order you draw in has nothing to do with where things are on the screen.

- `auto_focus: true` asks for the focus when nothing has it yet.
- Tab and Shift+Tab move the focus. `tab_index` puts a component earlier, and a negative one leaves it out of Tab's way.
- `focusable: false` keeps a component from ever taking the focus. The wheel still scrolls it.
- `disabled: true` also stops clicks and the wheel.
- `f.focus("search")` moves the focus, by a component's id or a part's. `f.focused_id()` says where it is, such as `"search/field"`, and `f.has_focus("search")` answers for a component.

`f.focus_gained(id)` and `f.focus_lost(id)` tell the view about a move once, with the reason: `auto`, `tab`, `shift-tab`, `click`, `programmatic`, `restore` or `removed`.

```blood
struct Fields { heard: Vec<str> = [] }

fn fields_view(mut app: Fields, mut f: btui.Frame) {
    let (search, body) = btui.rows2(f.rect, 1, 1)
    let _ = btui.input(mut f, search, id: "search")
    let _ = btui.input(mut f, body, id: "body")
    if f.focus_gained("body") is .Some(why) { app.heard.push("body by ${why.reason}") }
}

test "tab moves the focus" {
    let app = btui.test_app(Fields {}, fields_view, columns: 24, rows: 2)
    app.press("tab")
    assert app.focused() == "body/field"
    assert app.state().heard == ["body by tab"]
}
```

An open `Dialog` takes the focus and keeps the keys inside. When it closes, the focus goes back to where it was.

## The mouse

The `mouse` option has three modes:

| `mouse` | The app gets | A plain drag selects text in the terminal | The wheel goes to |
|---|---|---|---|
| `.Off`, the default | Nothing | Yes | The focused part, as arrow keys |
| `.Clicks` | Clicks and the wheel | No | The part under the pointer |
| `.Motion` | Clicks, moves, drags and the wheel | No | The part under the pointer |

A click focuses the part under it and presses the item under it: a list row, a tab, a button. While an app has the mouse, most terminals still select text with Shift held. iTerm2 and Terminal.app use Option.

With `.Off`, the terminal turns the wheel into arrow keys if it supports that. A list's highlight then moves with the wheel. Use `.Clicks` when the wheel should scroll the view and leave the highlight alone.

A view changes the mode while it runs by setting `f.mouse`. Set it to `false` while a log is open, and the user can select its text. The mouse is only taken on the alternate screen, never by an inline app with `rows`.

A press that no part takes reaches `f.unhandled_key()` as a `.Mouse` key:

```blood
struct Board { x: i64 = -1, y: i64 = -1 }

fn board_view(mut app: Board, mut f: btui.Frame) {
    f.text(0, 0, "Clicked ${app.x},${app.y}")
    if f.unhandled_key() is .Some(key) && key.mouse is .Some(mouse) && mouse.action is .Press {
        app.x = mouse.x
        app.y = mouse.y
        f.take_event()
    }
}

test "a click on the board" {
    let app = btui.test_app(Board {}, board_view, columns: 20, rows: 2, mouse: .Motion)
    app.click(5, 1)
    assert app.screen()[0] == "Clicked 5,1"
}
```

`f.pointer_x` and `f.pointer_y` are the cell the pointer was last at, or -1.

## The wheel

The wheel scrolls the nearest scrollable part under the pointer by three rows. The `wheel_rows` option changes that for the app, and the same prop for one scroll area. When that part is at its end, the part around it scrolls. `wheel_as_arrows: true` makes the wheel move a list's highlight.

## Held keys

With `held_keys: true`, `f.is_held("w")` says whether a key is down. Terminals with the kitty keyboard protocol report when a key is let go. In others a key counts as held for half a second after its last press or repeat. [Games](../guides/games.md) uses this.

`f.window_focus()` says when the window gained or lost the focus, in an app with the mouse or held keys.
