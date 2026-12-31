# Customizing components

A component keeps its keys, focus, selection and clicks however it looks. You can change four things, from the smallest to the largest:

| What | For the whole app | For one component |
|---|---|---|
| Colors | `theme` | `look: .{ theme: .. }`, `style` |
| Characters | `glyphs` | `look: .{ glyphs: .. }` |
| Cells between parts | `spacing` | `look: .{ spacing: .. }` |
| Layout and content | | A part with a body, such as `content_with` |

[Components](../concepts/components.md#colors-characters-and-spacing) shows the app's options.

## One component

`look` changes names for one component. What you leave out comes from the app:

```blood
struct App { files: Vec<btui.TreeItem> = [.{ value: "src", children: [.{ value: "main", label: "main.blood" }] }] }

fn view(mut app: App, mut f: btui.Frame) {
    let screen = f.rect
    let theme = btui.Theme { highlight: .{ fg: .Rgb(0x000000), bg: .Rgb(0xffd75f) } }
    let marks = btui.GlyphChanges { expanded: .Some("-"), collapsed: .Some("+") }
    let _ = btui.tree(mut f, screen, id: "files", items: app.files, default_expanded: ["src"], look: .{
        theme: .Some(theme)
        glyphs: .Some(marks)
        spacing: .{ indent: .Some(3) }
    })
}

test "the tree has its own marks and colors" {
    let app = btui.test_app(App {}, view, columns: 20, rows: 3)
    assert app.screen()[0].starts_with("- src")
    assert app.screen()[1].contains("main.blood")
    assert app.cell(3, 0).bg == .Rgb(0xffd75f)
}
```

`theme` and `glyphs` are borrowed, so put them in variables first. A `Theme` with only some roles changes only those.

`style` goes over everything the component draws: `style: .{ bg: .Rgb(0x1f2a44) }` gives a field a background. A background that a role sets, such as the highlight's, stays.

A slider also takes `format`, a function from the value to its text, and `show_value: false`. A scroll area takes `scrollbar: false`.

## The glyphs

| Component | Glyphs |
|---|---|
| Checkbox group | `checked`, `unchecked` |
| Radio group | `radio_on`, `radio_off` |
| Switch | `switch_on`, `switch_off` |
| Tree | `expanded`, `collapsed` |
| Select | `select_open`, `select_closed`, `selected` |
| Listbox | `check` |
| Slider | `slider_filled`, `slider_empty`, `slider_knob` |
| Scroll area | `scroll_thumb`, `scroll_track` |
| Button | `button_start`, `button_end` |
| Dialog | `border`: `.Rounded`, `.Single`, `.Double`, `.Heavy`, `.Ascii` or `.None` |

A glyph can be several characters, or `""`. A part of a slider or a scroll bar is one cell.

## A row of your own

`content_with` hands you the rect of a list. Draw each item with `item_with`, and it keeps its click and its highlight. An item can have any rect, so rows can be two high:

```blood
struct Mail { items: Vec<btui.ListboxItem> = [.{ value: "ada", label: "Ada" }, .{ value: "alan", label: "Alan" }], opened: str = "" }

const ITEM_ROWS: i64 = 2

fn mail_view(mut app: Mail, mut f: btui.Frame) {
    let screen = f.rect
    let list = btui.Listbox.root(mut f, id: "mail", items: app.items) { mut f, list =>
        list.content_with(mut f, screen) { mut f, part =>
            let fit = part.rect.rows / ITEM_ROWS
            let first = list.settle(mut f, fit)
            for row in 0..std.num.min(fit, app.items.len().to_i64() - first) {
                let item = app.items[(first + row).to_u64()]
                let rect = btui.Rect { y: part.rect.y + row * ITEM_ROWS, rows: ITEM_ROWS, ..part.rect }
                list.item_with(mut f, rect, item) { mut f, part =>
                    f.paint(part.rect, part.style)
                    f.text(part.rect.x + 1, part.rect.y, item.label, part.style)
                    f.text(part.rect.x + 1, part.rect.y + 1, "from ${item.value}", btui.merge_styles(f.theme.muted, part.style))
                }
            }
        }
    }
    if list.changed is .Some(change) { app.opened = change.value }
}

test "a click on the second line of an item picks it" {
    let app = btui.test_app(Mail {}, mail_view, columns: 20, rows: 4, mouse: .Motion)
    assert app.screen()[3] == " from alan"
    app.click(2, 3)
    assert app.state().opened == "alan"
}
```

- `list.settle(mut f, rows)` gives the first item to draw, so that the highlighted one is in view. Pass how many items fit.
- `part.style` is the style the part has now: highlighted, chosen, disabled. Draw with it, or the keyboard's place can't be seen.
- `part.focused` says whether the part has the focus.

`listbox`, `table`, `tree`, `checkbox_group`, `radio_group`, `select` and `tabs` have such items. A table also has `table.header(mut f, rect)`, and a tree gives its visible rows with `tree.rows(mut f)`.

Other parts take a body too: `Button.content_with`, `Switch.content_with`, `Slider.content_with` with `slider.track(mut f, rect)`, `Input.field_with`, `Textarea.field_with`, `Tabs.list_with` and `ScrollArea.viewport_with`.

```blood view
let screen = btui.Rect { columns: 30, rows: 2 }
let _ = btui.Slider.root(mut f, id: "volume", default_value: .Some(40.0)) { mut f, slider =>
    slider.content_with(mut f, screen) { mut f, part =>
        let (label, track) = btui.rows2(part.rect, 1, 1)
        f.text(label.x, label.y, "Volume", part.style)
        slider.track(mut f, track)
    }
}
```

A click or a drag on the track still sets the value.

## A whole set of glyphs

`btui.ascii_glyphs()` is a full set in plain ASCII, for a console or a font without the default characters. The `glyphs` option takes changes, so call `changes()` on it:

```blood
fn wrap_view(mut _app: (), mut f: btui.Frame) {
    let screen = f.rect
    let _ = btui.switch(mut f, screen, id: "wrap", label: "Wrap", default_checked: true)
}

test "the switch is drawn in ascii" {
    let app = btui.test_app((), wrap_view, columns: 20, rows: 1, glyphs: btui.ascii_glyphs().changes())
    assert app.screen()[0].contains("[on ]")
}
```

`btui.classic().glyphs.changes()` does the same for the look tui had before 0.5.

## A component of your own

If drawing isn't enough, make a component with the calls btui's own use. This one counts its presses:

```blood
struct TapState { count: btui.Value<i64> }

fn tap(mut f: btui.Frame, rect: btui.Rect, id: view str) -> Option<btui.Change<i64>> {
    let root = f.open_root("tap", id: id)
    let state = f.take_state(root) { => TapState { count: btui.Value.new(0) } }
    let part = f.open_part(root, rect, name: "content", focusable: true, keys: true, press: true)
    let pressed = part.hears is .Press || (part.hears is .Keys && f.event_key().name is .Enter)
    if pressed {
        let next = state.count.stored + 1
        let _ = f.set_value(root, mut state.count, next, name: "count", reason: "press")
        f.take_event()
    }
    f.text(rect.x, rect.y, "Tapped ${state.count.stored}", part.style)
    part.close(mut f)
    let change = state.count.take_change()
    f.put_state(root, move state)
    change
}

struct Taps { total: i64 = 0 }

fn taps_view(mut app: Taps, mut f: btui.Frame) {
    let (first, second) = btui.rows2(f.rect, 1, 1)
    if tap(mut f, first, "one") is .Some(change) { app.total += change.value }
    let _ = tap(mut f, second, "two")
}

test "each one counts for itself" {
    let app = btui.test_app(Taps {}, taps_view, columns: 20, rows: 2, mouse: .Motion)
    app.press("enter")
    app.click(0, 1)
    assert app.screen() == ["Tapped 1", "Tapped 1"]
    assert app.state().total == 1
}
```

- `open_root` names the component and its instance. `take_state` lends its kept state, and `put_state` gives it back.
- `open_part` makes a rect that takes the focus, keys and clicks. `part.hears` says what this run of the view asks it to handle.
- `set_value` changes a value and records why. `take_change` hands that to the caller, who can cancel it.
- Close each part, and give the state back on every path.
