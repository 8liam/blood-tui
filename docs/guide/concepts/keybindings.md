# Keybindings

A keymap turns keys into named actions. Declare the bindings once, ask the keymap what a key means, and draw its help line.

```blood
struct App {
    editing: bool = true
    done: Vec<str> = []
}

fn keymap() -> btui.Keymap<App> {
    btui.Keymap.new([
        btui.KeyBinding { keys: ["ctrl+k", "f1"], action: "palette", description: "commands" },
        btui.KeyBinding { keys: ["ctrl+s"], action: "save", description: "save", scope: .Some("editor") },
        btui.KeyBinding { keys: ["ctrl+s"], action: "save-all", description: "save all", when: .Some({ app, _ => !app.editing }) },
    ])
}

fn draw(mut app: App, mut f: btui.Frame, keys: btui.Keymap<App>) {
    let scopes: Vec<str> = if app.editing { ["editor"] } else { [] }
    let footer = f.rect
    let _ = btui.draw_help(mut f, footer, keys.help(app, scopes))
    if f.unhandled_key() is .Some(key) && keys.handle(key, app, scopes) is .Some(action) {
        app.done.push(action)
        f.take_event()
    }
}

pub fn main() fails { btui.TerminalError } {
    provide { btui.Live } {
        let keys = keymap()
        btui.run(App {}) { mut app, mut f => draw(mut app, mut f, keys) }?
        ()
    }
}
```

The keymap isn't in `App`. A binding's `when` is a function, and an app's state can't hold one. So `main` makes the keymap, and the closure given to `btui.run` lends it to the view.

A test app stores its view, so that view can't capture. Make the keymap inside it:

```blood more
test "the scope decides what ctrl+s does" {
    let app = btui.test_app(App {}, { mut app, mut f => draw(mut app, mut f, keymap()) }, columns: 46, rows: 1)
    assert app.screen()[0] == "ctrl+k / f1 commands · ctrl+s save"
    app.press("ctrl+s")
    app.update { mut app => app.editing = false }
    app.press("ctrl+s")
    app.press("f1")
    assert app.state().done == ["save", "save-all", "palette"]
}
```

`btui.Keymap<S>` is generic over the value its conditions read. That can be the whole state, as here, or a part of it.

## Bindings

| Field | What it does |
|---|---|
| `keys` | The shortcuts that run the action, named as `btui.matches_shortcut` names them |
| `action` | What `handle` returns |
| `description` | What the help line shows. A binding without one works and isn't listed |
| `when` | A function of the state that says whether the binding applies now. When it says no, the key goes on to the next binding |
| `scope` | Where the binding applies. Without one it applies everywhere |

`when` is a stored function, so it can't capture a variable. Everything it needs has to be in the value you pass.

`action` is text. The compiler can't tell you about a misspelled one, so keep the names in constants once there are more than a few.

## Scopes

`handle(key, state, scopes)` tries the scopes in the order given, then the bindings without a scope. Put the innermost first: with `["dialog", "editor"]`, a dialog's binding wins over an editor's.

`set_scope_enabled("editor", false)` turns a scope off, and `is_scope_enabled` asks. Every scope starts on.

## The help line

`help(state, scopes)` lists the bindings that apply now and have a description. `btui.draw_help` draws them on one line of a rect and cuts the line with an ellipsis. It takes a `separator`, a `style`, and an `empty` text for when there is nothing to show.

A component with the focus hears its keys before `f.unhandled_key()` does. Typing in an `Input` never reaches the keymap, and neither does a key it edits with, such as Ctrl+K while there is text to delete.
