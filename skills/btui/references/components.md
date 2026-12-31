# Components, frame and test app

For Blood 0.0.28. Every component has a short function, `btui.listbox(mut f, rect, props..)`, and a root with a body, `btui.Listbox.root(mut f, props..) { mut f, list => .. }`. Both return the events. `Dialog` and `Form` have only the root.

## Props they share

| Prop | Type | What it does |
|---|---|---|
| `id` | `str` | Names the instance and keeps its state |
| `label` | `str` | Its name for agents |
| `disabled` | `bool` | Takes no keys, clicks or focus |
| `auto_focus` | `bool` | Takes the focus when nothing has it |
| `tab_index` | `Option<i64>` | Tab order. Negative leaves it out |
| `focusable` | `bool` | `false` leaves it out of Tab, and the wheel still works |
| `style` | `btui.Style` | Over what the component draws |
| `look` | `btui.Look` | This instance's `theme`, `glyphs`, `spacing` |
| `agent` | `.Open`, `.Secret`, `.Hidden` | What agents see |

A `Dialog` has no focus props, and a `Form` only `focusable`.

## Each component

`Change<T>` has `value`, `reason`, `source`, `key`, and `cancel(mut f)`.

| Component | Its own props | Events |
|---|---|---|
| `button` | | `pressed: bool`, `key` |
| `input` | `value`, `default_value`, `placeholder`, `submits`, `read_only`, `selectable`, `error`, `description`, `required`, `max_length` in UTF-16 units, `marks`, `suggestion`, `history` | `changed: Change<str>`, `submitted`, `key` |
| `textarea` | As `input`, and `submit_shortcut` | As `input` |
| `switch` | `checked`, `default_checked` | `changed: Change<bool>` |
| `slider` | `value`, `default_value`, `min`, `max`, `step`, `format`, `show_value` | `changed: Change<f64>` |
| `radio_group` | `items`, `value`, `default_value`, `highlighted`, `default_highlighted`, `loops`, `typeahead`, `space_selects` | `changed: Change<str>`, `highlighted` |
| `checkbox_group` | As `radio_group` with a list as `value`, and `submits` | `changed: Change<Vec<str>>`, `highlighted`, `submitted` |
| `select` | As `radio_group`, and `open`, `default_open`, `placeholder` | `changed: Change<str>`, `highlighted`, `open_changed` |
| `tabs` | `items`, `value`, `default_value`, `loops` | `changed: Change<str>` |
| `listbox` | As `radio_group`, and `activation`, `selection_mode`, `selected_values`, `default_selected_values`, `wheel_as_arrows`, `anchor` | `changed`, `highlighted`, `selected_values_changed` |
| `table` | As `listbox` without `activation`, with `columns` and `rows` for `items` | As `listbox` |
| `tree` | `items`, `expanded`, `default_expanded`, `value`, `highlighted`, `loops`, `typeahead`, `space_selects`, `wheel_as_arrows`, `anchor` | `changed`, `highlighted`, `expanded_changed` |
| `scroll_area` | `lines`, `total`, `selectable`, `scrollbar`, `offset`, `default_offset`, `anchor`, `stick_to_end`, `wheel_rows`, `wheel_as_arrows` | `offset_changed: Change<i64>` |
| `Dialog` | `open`, `default_open`, `title`, `keys`, `dismissible` | `open_changed: Change<bool>` |
| `Form` | `fields`, `values`, `default_values`, `submits`, `cancels` | `changed`, `submitted`, `canceled` |

With `selection_mode: .Multiple`, a list uses `selected_values` in place of `value` and `changed`.

## Items

```blood
struct App {
    items: Vec<btui.ListboxItem> = [.{ value: "a", label: "Item A" }, .{ value: "b" }]
    columns: Vec<btui.TableColumn> = [.{ label: "Step" }, .{ label: "Time", width: .Some(8), align: .Right }]
    rows: Vec<btui.TableRow> = [.{ value: "build", cells: ["build", "1.2 s"] }]
    nodes: Vec<btui.TreeItem> = [.{ value: "src", children: [.{ value: "main", label: "main.blood" }] }]
}

fn view(mut app: App, mut f: btui.Frame) {
    let (first, second, third) = btui.rows3(f.rect, 2, 3, -1)
    let _ = btui.listbox(mut f, first, id: "items", items: app.items)
    let _ = btui.table(mut f, second, id: "runs", columns: app.columns, rows: app.rows)
    let _ = btui.tree(mut f, third, id: "files", items: app.nodes, default_expanded: ["src"])
}
```

`value` must be unique in its list. A `label` left out shows the value.

## Handles

In the body of a root, the handle has questions and actions. Each takes `mut f`:

| Handle | Methods |
|---|---|
| `Input`, `Textarea` | `value`, `set_value`, `clear`, `submit`, `has_selection`, `selected_text` |
| `Listbox`, `Table` | `current`, `highlight`, `select`, `toggle`, `is_selected`, `selected_values`, `settle` |
| `Tree` | `current`, `value`, `select`, `highlight`, `expand`, `collapse`, `toggle`, `is_expanded`, `rows`, `settle` |
| `Select` | `value`, `current`, `is_open`, `open`, `close`, `select`, `highlight` |
| `RadioGroup` | `value`, `current`, `select`, `highlight` |
| `CheckboxGroup` | `value`, `checked`, `current`, `toggle`, `highlight`, `submit` |
| `Tabs` | `value`, `open` |
| `Switch` | `is_on`, `set_checked`, `toggle` |
| `Slider` | `value`, `set_value`, `step_by` |
| `Button` | `press` |
| `ScrollArea` | `offset`, `total`, `scroll_to`, `scroll_to_start`, `scroll_to_end`, `is_at_start`, `is_at_end`, `selected_text` |
| `Dialog` | `is_open`, `set_open` |
| `Form` | `value`, `values`, `error`, `errors`, `set_value`, `submit`, `cancel` |

The part to draw is `content(mut f, rect)`. For fields it's `field`, for tabs `list`, for a scroll area `viewport`. Each has a form with a body for drawing your own: `content_with`, `field_with`, `list_with`, `viewport_with`. In it, draw items with `item` or `item_with` and use `part.style`.

```blood view
let screen = f.rect
let _ = btui.Input.root(mut f, id: "name", placeholder: "Name") { mut f, input =>
    input.field(mut f, screen)
    if f.unhandled_key() is .Some(key) && btui.matches_shortcut(key, "ctrl+l") {
        input.clear(mut f)
        f.take_event()
    }
}
```

## Frame

| Member | What it is |
|---|---|
| `f.rect` | The screen's rect: `x`, `y`, `columns`, `rows` |
| `f.time`, `f.delta` | Milliseconds since the start, and since the last frame |
| `f.fps` | Frames a second the terminal really got |
| `f.theme` | The theme's roles |
| `f.text`, `f.text_in` | Write a line, or inside a clip rect |
| `f.write`, `f.write_in` | The same, and return the column after it |
| `f.paint(rect, style)` | Fill a rect |
| `f.width(text)` | Columns of a text |
| `f.unhandled_key()`, `f.take_event()` | A key nobody took, and saying that you did |
| `f.is_drawing()` | Whether this run draws |
| `f.redraw()`, `f.animate()`, `f.redraw_after(ms)` | Ask for a frame |
| `f.stop()`, `f.exit(code)` | End the app |
| `f.focus(id)`, `f.has_focus(id)`, `f.focused_id()` | The focus |
| `f.copy_text(text)` | To the clipboard |
| `f.is_held("left")` | A held key, with the option `held_keys: true` |
| `f.print(rows) { mut p => .. }`, `f.set_rows(n)` | For an inline app |
| `f.waker()` | Wakes the app from another thread |

A style is `btui.Style` or `.{ fg: .Rgb(0x58a6ff), bold: true }`. Labels work too: `f.text(0, 0, "Hi", bold: true)`.

## App options

`btui.run(state, view, ..)` takes `fps`, `mouse` (`.Off`, `.Clicks`, `.Motion`), `rows` for an inline app, `theme`, `glyphs`, `spacing`, `surfaces`, `streams` (`.Stdout`, `.Stderr`, files), `held_keys`, `wheel_rows`, `wheel_as_arrows`, `colors`, `key_delays`, `graphics_passthrough` and `agent`.

| Function | Use it for |
|---|---|
| `btui.run` | An app that is the program |
| `btui.run_until_done` | Doing something after it. Gives `Ended` with `state`, `code`, `signal` |
| `btui.start` | Running it a step at a time in your own loop |

## Theme roles

`primary`, `success`, `destructive`, `warning`, `info`, `muted`, `highlight`, `selected`, `selection`, `code`, `link`, `heading`, `border`, `focus_border`, `found`, `disabled`, `hover`, `active`, `surface`.

## Test app

`btui.test_app(state, view, columns: 40, rows: 10)`. The view must not capture variables or need a service.

| Send | Read |
|---|---|
| `press("ctrl+k")`, `type_text("hi")`, `input(bytes)` | `screen()`, `find("text")`, `cell(x, y)` |
| `click(x, y)`, `wheel(x, y, down)` with a `mouse` option | `state()`, `focused()`, `copied()` |
| `advance(ms)`, `resize(columns, rows)`, `focus(id)` | `stopped()`, `scrollback()`, `frame()` |
| `update { mut app => .. }`, `act(steps)` | `snapshot()` |
