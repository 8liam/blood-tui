# Components

A component is a function that draws in a rect and returns what happened to it. The view acts on that:

```blood
struct App {
    fruits: Vec<btui.ListboxItem> = [
        .{ value: "apple", label: "Apple" },
        .{ value: "banana", label: "Banana" },
        .{ value: "cherry", label: "Cherry" },
    ]
    picked: str = ""
}

fn view(mut app: App, mut f: btui.Frame) {
    let (body, footer) = btui.rows2(f.rect, -1, 1)
    let list = btui.listbox(mut f, body, id: "fruits", label: "Fruit", items: app.fruits)
    if list.changed is .Some(change) { app.picked = change.value }
    f.text(footer.x, footer.y, "Picked: ${app.picked}", f.theme.muted)
}

test "enter picks the highlighted fruit" {
    let app = btui.test_app(App {}, view, columns: 20, rows: 5)
    app.press("down")
    app.press("enter")
    assert app.state().picked == "banana"
}
```

tui calls back instead (`onValueChange`). Blood can't store a closure that captures, so btui returns events.

The labels after the rect fill the component's props, a struct such as `btui.ListboxProps`. Leave out what you don't need.

## The components

| Function | Parts | What it does |
|---|---|---|
| `button` | `content` | An action. Enter, Space or a click sets `pressed` |
| `input` | `field`, `message` | One line of text, edited as in a shell |
| `textarea` | `field`, `message` | Several lines. Shift+Enter starts a line when Enter submits |
| `switch` | `content` | On or off |
| `checkbox_group` | `content`, `item` | Any number of items. Space checks |
| `radio_group` | `content`, `item` | One of several. The arrows choose |
| `slider` | `content`, `track` | A number in a range |
| `select` | `content`, `item` | One item from a list that opens under the field |
| `tabs` | `list`, `item` | One open tab. Left and Right move |
| `listbox` | `content`, `item` | Picks one item, or several |
| `table` | `content`, `header`, `item` | Rows and columns, with rows to pick |
| `tree` | `content`, `item` | Nested nodes that fold |
| `scroll_area` | `viewport` | Content taller than its rect |
| `Dialog.root` | `content` | A box over everything else |
| `Form.root` | `content` | Labeled fields that are checked on submit |

`Dialog` and `Form` have no short function, since they always need a body.

## Parts

The short function draws the root and its one part. Call `root` yourself to use the component's handle, or to draw the content your own way:

<!-- blood
struct App { fruits: Vec<btui.ListboxItem> = [], now: str = "" }
-->

```blood view
let screen = f.rect
let now = ""
let list = btui.Listbox.root(mut f, id: "fruits", items: app.fruits) { mut f, list =>
    list.content(mut f, screen)
    now = list.current(mut f)
}
app.now = now.clone()
if list.changed is .Some(change) { f.copy_text(change.value) }
```

The handle has the component's questions and actions: `list.current(mut f)`, `list.select(mut f, "apple")`, `input.clear(mut f)`. Each part has a form that takes a body, such as `content_with`. [Customizing components](../guides/customizing.md) uses those.

The body puts its answer in a local variable because it can't change `app` here: `items` borrows from `app` until the call ends. The compiler calls this `live_view`. It isn't refused when the props only copy from `app`, such as `open: .Some(app.asking)` in the dialog below. The `.clone()` steps around a compiler bug: without it, 0.0.28 says `UseUninit` here.

## Ids and kept state

`id` tells two components of a kind apart and keeps their state: the highlight, the scroll offset, the cursor. Use an id that stays the same.

A component left out of a frame starts over when it's drawn again. To hide a dialog, keep calling `Dialog.root` with `open: .Some(false)`. To bring back a list you did leave out, keep its `value` and `highlighted` in your state.

## Controlled or not

Each piece of state can be yours or the component's:

| State | Yours | The component's, starting at | Event |
|---|---|---|---|
| Value | `value` | `default_value` | `changed` |
| Several values | `selected_values` | `default_selected_values` | `selected_values_changed` |
| On or off | `checked` | `default_checked` | `changed` |
| Highlight | `highlighted` | `default_highlighted` | `highlighted` |
| Open | `open` | `default_open` | `open_changed` |
| Folded nodes | `expanded` | `default_expanded` | `expanded_changed` |
| Scroll offset | `offset` | `default_offset` | `offset_changed` |

The ones that are yours are options: `value: .Some(app.name)`. If you pass `value` and never store the change, the component keeps showing the old value.

## A change

An event is an `Option<btui.Change<T>>`:

- `value` is the new value.
- `reason` says why: `item-press`, `list-navigation`, `input-change`, `escape-key`, `imperative` and others.
- `source` is `.Keyboard`, `.Mouse`, `.Paste`, `.Programmatic` or `.Agent`.
- `key` is the key behind it, if there was one.

`change.cancel(mut f)` stops a change. The component goes back to how it was:

```blood
struct Code { text: str = "" }

fn code_view(mut app: Code, mut f: btui.Frame) {
    let screen = f.rect
    let input = btui.input(mut f, screen, id: "code")
    if input.changed is .Some(change) {
        if change.value.len() > 4 { change.cancel(mut f) } else { app.text = change.value }
    }
}

test "the fifth character is refused" {
    let app = btui.test_app(Code {}, code_view, columns: 10, rows: 1)
    app.type_text("12345")
    assert app.screen()[0] == "1234"
    assert app.state().text == "1234"
}
```

Cancel works while an event is delivered. It does nothing for a change that the view itself made while drawing.

## Picking several

`listbox` and `table` take `selection_mode: .Multiple`. Then `selected_values` and `selected_values_changed` take the place of `value` and `changed`.

```blood
struct Files {
    items: Vec<btui.ListboxItem> = [.{ value: "readme" }, .{ value: "license" }, .{ value: "source" }]
    selected: Vec<str> = []
}

fn files_view(mut app: Files, mut f: btui.Frame) {
    let screen = f.rect
    let list = btui.listbox(mut f, screen, id: "files", items: app.items, selection_mode: .Multiple, selected_values: .Some(app.selected))
    if list.selected_values_changed is .Some(change) { app.selected = change.value }
}

test "space toggles and shift extends" {
    let app = btui.test_app(Files {}, files_view, columns: 20, rows: 3)
    app.press("space")
    app.press("shift+down")
    assert app.state().selected == ["readme", "license"]
}
```

| Key or click | What it does |
|---|---|
| Space, Enter | Toggles the highlighted item |
| Shift with an arrow, Home, End or a page key | Extends from the item chosen last |
| Ctrl+A | Selects all, in a `listbox` |
| Click | Selects only that item |
| Ctrl+click, Shift+click | Toggles it, or extends to it |

## Letters and Space in a list

A list uses typed letters to find an item and Space to pick. If the app wants those keys, set `typeahead: false` and `space_selects: false`. The list then leaves them to `f.unhandled_key()`.

## Dialogs

While a dialog is open, no key or click reaches anything behind it, `f.unhandled_key()` included. Its buttons are ordinary components drawn in the body:

```blood
struct Files2 { asking: bool = false, deleted: bool = false }

fn dialog_view(mut app: Files2, mut f: btui.Frame) {
    let box = btui.center(f.rect, 30, 5)
    if btui.button(mut f, btui.Rect { columns: 12, rows: 1 }, id: "delete", label: "Delete").pressed { app.asking = true }
    let dialog = btui.Dialog.root(mut f, id: "sure", title: "Delete 3 files?", open: .Some(app.asking), keys: true) { mut f, dialog =>
        dialog.content(mut f, box) { mut f, part =>
            let (yes, no) = btui.rows2(part.rect, 1, 1)
            let sure = btui.button(mut f, yes, id: "yes", label: "Yes").pressed
            let typed = f.first_key(part) is .Some(key) && key.text == "y"
            if typed { f.take_event() }
            if sure || typed {
                app.deleted = true
                app.asking = false
            }
            if btui.button(mut f, no, id: "no", label: "No").pressed { app.asking = false }
        }
    }
    if dialog.open_changed is .Some(change) { app.asking = change.value }
}

test "y answers the dialog and escape closes it" {
    let app = btui.test_app(Files2 {}, dialog_view, columns: 40, rows: 8)
    app.press("enter")
    app.press("escape")
    assert !app.state().asking
    app.press("enter")
    app.press("y")
    assert app.state().deleted && !app.state().asking
    assert app.focused() == "delete/content"
}
```

`open_changed` tells you about Escape. With `keys: true`, `f.first_key(part)` hears each key before the dialog's own parts do. Draw a dialog last: what is drawn last is on top.

## Forms

A form draws its fields with labels, checks them on submit, and shows each error under its field:

```blood
struct Profile { saved: Vec<btui.FormValue> = [] }

fn profile_view(mut app: Profile, mut f: btui.Frame) {
    let screen = f.rect
    let fields: Vec<btui.FormField> = [
        .{ name: "name", label: .Some("Name"), required: true },
        .{ name: "slug", label: .Some("Slug"), validate: .Some({ value, _ => if value.contains(" ") { .Some("No spaces") } else { .None } }) },
        .{ name: "bio", label: .Some("Bio"), kind: .Textarea, rows: 2, description: "A short bio." },
    ]
    let form = btui.Form.root(mut f, id: "profile", fields: fields) { mut f, form => form.content(mut f, screen) }
    if form.submitted is .Some(sent) { app.saved = sent.values }
}

test "a form checks its fields before it submits" {
    let app = btui.test_app(Profile {}, profile_view, columns: 30, rows: 12)
    app.press("enter")
    assert app.state().saved.is_empty()
    assert app.find("Required") is .Some(_)
    app.type_text("Ada")
    app.press("enter")
    assert app.state().saved[0].value == "Ada"
}
```

The first invalid field takes the focus. Enter submits from a line and Ctrl+Enter from a textarea. With `cancels: true`, Escape comes back as `canceled`. A field's id is the form's id and its name: `profile:name/field`.

## Trees

```blood
struct Tree {
    items: Vec<btui.TreeItem> = [
        .{ value: "src", children: [.{ value: "app", label: "app.blood" }] },
        .{ value: "readme", label: "README.md" },
    ]
    opened: str = ""
}

fn tree_view(mut app: Tree, mut f: btui.Frame) {
    let screen = f.rect
    let tree = btui.tree(mut f, screen, id: "files", items: app.items, default_expanded: ["src"])
    if tree.changed is .Some(change) { app.opened = change.value }
}

test "down goes into an open branch" {
    let app = btui.test_app(Tree {}, tree_view, columns: 20, rows: 4)
    app.press("down")
    app.press("enter")
    assert app.state().opened == "app"
}
```

Right opens a node or goes to its first child. Left closes it or goes to its parent. `btui.tree_from_paths(["src/app.blood", "README.md"])` builds the items from paths.

## Colors, characters and spacing

Components take their styles from `f.theme`, their characters from glyphs, and the cells between parts from spacing. An app sets each for all its components:

```blood
fn themed(mut _app: (), mut f: btui.Frame) {
    let _ = btui.switch(mut f, btui.Rect { columns: 20, rows: 1 }, id: "wrap", label: "Wrap lines")
}

pub fn main() fails { btui.TerminalError } {
    provide { btui.Live } {
        let theme = btui.Theme { primary: .{ fg: .Rgb(0xff5f00), bold: true }, ..btui.default_theme() }
        btui.run((), themed, theme: theme, glyphs: .{ switch_on: .Some("on "), switch_off: .Some("off") }, spacing: .{ gap: .Some(2) })?
    }
}
```

The default theme uses the terminal's own palette, so it follows a light or a dark terminal.

The theme's roles are `primary`, `success`, `destructive`, `muted`, `highlight`, `selected`, `code`, `link`, `heading`, `border`, `found`, `disabled`, `hover`, `active`, `warning`, `info`, `selection`, `focus_border` and `surface`. `found` is `match` in tui, which is a keyword in Blood.

`btui.classic()` has a `theme` and `glyphs` for the plain look tui had before 0.5: inverse highlights and `[●]` switches. Pass them as `theme: classic.theme` and `glyphs: classic.glyphs.changes()`.

One component changes only itself with `look` and `style`. [Customizing components](../guides/customizing.md) shows both.

## Surfaces

Fields, selects, buttons and dialogs are drawn on a surface: a tint of the terminal's own background. So is the row a list will come back to while the focus is elsewhere. The app asks the terminal for its background after the first frame and draws again when the answer comes. Without an answer, or with fewer than every color, there is no surface, and a button keeps its brackets.

- `surfaces: false` in the app's options turns them off.
- `surface: .Own(.{ bg: .Rgb(0x2a2f3a) })` in the theme sets the color yourself.
- A component whose `style` has a `bg` keeps that.

If your app paints its own background, use one of these.
