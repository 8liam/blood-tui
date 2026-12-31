# Components

The options, events, parts and keys of each built-in component.

- Buttons and choices: [Button](#button), [Switch](#switch), [Slider](#slider),
  [RadioGroup](#radiogroup), [CheckboxGroup](#checkboxgroup)
- Lists: [Listbox](#listbox), [Select](#select), [Table](#table), [Tree](#tree), [Tabs](#tabs)
- Text: [Input](#input), [Textarea](#textarea), [Form](#form)
- Containers: [ScrollArea](#scrollarea), [Dialog](#dialog)

## Use a component

<!-- blood
struct App { fruits: Vec<btui.ListboxItem>, picked: str = "" }
-->
```blood view
let rect = f.rect
let list = btui.listbox(mut f, rect, id: "fruits", items: app.fruits)
if list.changed is .Some(change) { app.picked = change.value.clone() }
```

`btui.listbox` draws a list in a rect and returns what happened to it in this run of the view: a
`ListboxEvents`, whose fields are empty in most runs. There are no callbacks. Read the events and
change the app's state.

### Keep or give a value

Most components have a value that works in one of two ways:

- Leave `value` out and the component keeps it, from `default_value`. It keeps it as long as it's
  drawn in every frame. Left out of one, it starts over.
- Give `value: .Some(app.picked)` and the app keeps it. The component then shows what it's given, so
  store the change or nothing happens.

The same goes for `open`, `checked`, `highlighted`, `selected_values`, `expanded` and `offset`.

### Changes

An event about a value is an `Option<Change<T>>`.

<!-- fields: Change -->
| Field | Type | Meaning |
| --- | --- | --- |
| `value` | `T` | The new value. |
| `reason` | `str` | Why it changed: `list-navigation`, `item-press`, `escape-key`, `input-change`... |
| `source` | `ChangeSource` | What the user or the program did it with. |
| `key` | `Option<Key>` | The key behind it, if one was. |
<!-- end -->

`reason` is a text. Each component's events say which ones they have. `imperative` is a change that a
program or an agent made with a method.

<!-- cases: ChangeSource -->
`.Keyboard`, `.Mouse`, `.Paste`, `.Programmatic`, `.Agent`
<!-- end -->

`cancel` refuses a change. What else the event did stands.

<!-- functions: Change, ChangeSource -->
- `Change.cancel<T>(change: Change<T>, mut f: Frame)`<br>Stops the change: the component is put back as it was, and everything else the event did still happens.
- `ChangeSource.text(source: ChangeSource) -> view str from {}`<br>The source as upstream spells it: `keyboard`, `mouse`, `paste`, `programmatic` or `agent`.
<!-- end -->

```blood test
let app = btui.test_app("", { mut name, mut f =>
    let rect = f.rect
    let input = btui.input(mut f, rect, id: "name")
    if input.changed is .Some(change) {
        if change.value.len() > 3 { change.cancel(mut f) } else { name = change.value.clone() }
    }
}, columns: 10, rows: 1)
app.type_text("abcdef")
assert app.screen() == ["abc"]
assert app.state() == "abc"
```

### Shared options

Every component takes these. The tables below leave out the ones that mean the same everywhere, and
say when a component lacks one.

<!-- fields: RootProps -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `id` | `view str` | `""` | Tells two of the same component apart, and keeps each one's state. Agents call it by it. |
| `label` | `view str` | `""` | What it's called, for agents: `"Search"`, `"Files"`. |
| `agent` | `Privacy` | `.Open` | What agents see of it. |
| `look` | `Look` | `.{}` |  |
| `style` | `Style` | `.{}` | A style for this instance's content, over the role styles it's drawn with. A background a role sets itself, such as a highlight's, stays over this style's `bg`. |
| `auto_focus` | `bool` | `false` | Takes the focus when nothing else does: the first frame, or after the focused part goes. |
| `tab_index` | `Option<i64>` | `.None` | Where it goes in Tab order, lower first. Parts of components without one come after those with one, in draw order. A negative value leaves it out; `focus` still reaches it. |
| `focusable` | `bool` | `true` | Whether its parts take the focus. False leaves them out of Tab order and `focus`, and they take no keys, while the wheel under them still scrolls them. |
| `disabled` | `bool` | `false` | Takes no keys, is skipped by Tab and `focus`, takes no clicks, and the wheel under it does nothing. `focusable: false` leaves the wheel working. |
<!-- end -->

Give an `id` to a component whose place in the view can change. Without one it's named after its
kind and the order it's drawn in: `input`, `input#2`.

`Privacy` says what agents see: `.Secret` shows them `[redacted]` for its values, and `.Hidden` leaves
the component out.

<!-- cases: Privacy -->
`.Open`, `.Secret`, `.Hidden`
<!-- end -->

### Look

`look` changes the theme, glyphs and spacing of one component. Name only what differs.

<!-- fields: Look -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `theme` | `Option<view Theme>` | `.None` | Roles to draw with: each one keeps the settings from the app's theme that it doesn't set. |
| `glyphs` | `Option<view GlyphChanges>` | `.None` | The characters to draw with, over the app's. |
| `spacing` | `SpacingChanges` | `.{}` | The spacing to draw with, over the app's. |
<!-- end -->

```blood view
let rect = f.rect
let danger = btui.Theme { primary: f.theme.destructive }
let _ = btui.button(mut f, rect, label: "Delete", look: .{ theme: .Some(danger) })
```

### Parts

The function in lower case draws the whole component. To draw it yourself, start it with `root` and
draw its parts in the body. A part with `_with` in its name takes a body that draws what's inside it.

<!-- blood
struct App { fruits: Vec<btui.ListboxItem>, picked: str = "" }
-->
```blood view
let rect = f.rect
let list = btui.Listbox.root(mut f, id: "fruits", items: app.fruits) { mut f, list =>
    list.content_with(mut f, rect) { mut f, content =>
        let first = list.settle(mut f, content.rect.rows)
        for row in 0..content.rect.rows {
            let index = (first + row).to_u64()
            if index >= app.fruits.len() { break }
            let line = btui.Rect { y: content.rect.y + row, rows: 1, ..content.rect }
            list.item_with(mut f, line, app.fruits[index]) { mut f, item =>
                f.text_in(item.rect, item.rect.x, item.rect.y, "- ${app.fruits[index].label}", item.style)
            }
        }
    }
}
if list.changed is .Some(change) { app.picked = change.value.clone() }
```

The body gets a handle, here `list`. It's a small value that can be copied, with the component's
`root` and `props`, and methods that read and change the component. The handle exists only in the
body, so call its methods there. The names of parts are also the ends of focus ids: `fruits/content`.

A body can't change app state that the same call's options borrow. Change it afterwards, from the
events.

### Items

`Listbox`, `RadioGroup`, `CheckboxGroup`, `Select` and `Tabs` take a slice of `ListboxItem`.

<!-- fields: ListboxItem -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `value` | `str` |  | Tells the item apart: no other item of the same component has it. |
| `label` | `str` | `""` | What is drawn, and what typed letters match. The value when it is empty. |
<!-- end -->

An item can't be disabled here. `TreeItem` can be, and so can a list of your own: see
[`ListItem`](behaviors.md#collection).

## Button

An action.

<!-- blood
struct App { saves: i64 = 0 }
-->
```blood view
let rect = f.rect
if btui.button(mut f, rect, id: "save", label: "Save").pressed { app.saves += 1 }
```

### Button keys and mouse

Enter or Space presses it while it has the focus. So does a click.

### Button options

<!-- fields: ButtonProps -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `label` | `view str` | `""` | What's drawn on it, and what agents call it. |
| `disabled` | `bool` | `false` | Whether it takes keys and clicks. A disabled button draws with the `disabled` role and Tab skips it. |
<!-- end -->

### Button events

<!-- fields: ButtonEvents -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `pressed` | `bool` | `false` | Enter or Space while focused, a click, or a program or an agent pressed it. |
| `key` | `Option<Key>` | `.None` | The key that pressed it. None when the program or an agent did. |
<!-- end -->

### Button parts and methods

The one part is `content`. The handle is a `Button`.

<!-- functions: button, Button -->
- `button(mut f: Frame, rect: Rect, props: ButtonProps) -> ButtonEvents`<br>Draws a button in `rect` with its label.
- `Button.root(mut f: Frame, props: ButtonProps, body: (mut Frame, Button) -> ()) -> ButtonEvents`<br>Starts a button whose parts `body` draws.
- `Button.press(button: Button, mut f: Frame) -> bool`<br>Presses it, as Enter does. False when it's disabled.
- `Button.content(button: Button, mut f: Frame, rect: Rect)`<br>The part that takes keys and clicks, drawn as the label inside brackets.
- `Button.content_with(button: Button, mut f: Frame, rect: Rect, body: (mut Frame, Part) -> ())`<br>The part that takes keys and clicks, drawn by `body`.
<!-- end -->

## Switch

One setting that is on or off.

<!-- blood
struct App { dark: bool = false }
-->
```blood view
let rect = f.rect
let dark = btui.switch(mut f, rect, id: "dark", label: "Dark mode", checked: .Some(app.dark))
if dark.changed is .Some(change) { app.dark = change.value }
```

### Switch keys and mouse

Enter or Space changes it while it has the focus. So does a click.

### Switch options

<!-- fields: SwitchProps -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `label` | `view str` | `""` | Drawn beside the mark, and what agents call it. |
| `checked` | `Option<bool>` | `.None` | Whether it's on, controlled. |
| `default_checked` | `bool` | `false` | Whether it starts on. |
| `disabled` | `bool` | `false` | Whether it leaves keys and clicks alone. A disabled switch draws with the `disabled` role and Tab skips it. |
<!-- end -->

### Switch events

<!-- fields: SwitchEvents -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `changed` | `Option<Change<bool>>` | `.None` | It was turned on or off. Reasons: `item-press` or `imperative`. |
<!-- end -->

### Switch parts and methods

The one part is `content`. The handle is a `Switch`.

<!-- functions: switch, Switch -->
- `switch(mut f: Frame, rect: Rect, props: SwitchProps) -> SwitchEvents`<br>Draws a switch in `rect` with its label.
- `Switch.root(mut f: Frame, props: SwitchProps, body: (mut Frame, Switch) -> ()) -> SwitchEvents`<br>Starts a switch whose parts `body` draws.
- `Switch.is_on(switch: Switch, mut f: Frame) -> bool`<br>Whether it's on now.
- `Switch.set_checked(switch: Switch, mut f: Frame, checked: bool) -> bool`<br>Turns it on or off. False when it's disabled or the change was canceled.
- `Switch.toggle(switch: Switch, mut f: Frame) -> bool`<br>Turns it on when it's off, and off when it's on.
- `Switch.content(switch: Switch, mut f: Frame, rect: Rect)`<br>The part that takes keys and clicks, drawn as the mark and the label.
- `Switch.content_with(switch: Switch, mut f: Frame, rect: Rect, body: (mut Frame, Part) -> ())`<br>The part that takes keys and clicks, drawn by `body`.
<!-- end -->

## Slider

A number in a range.

<!-- blood
struct App { volume: f64 = 5.0 }
-->
```blood view
let rect = f.rect
let volume = btui.slider(mut f, rect, id: "volume", label: "Volume", max: 10.0, value: .Some(app.volume))
if volume.changed is .Some(change) { app.volume = change.value }
```

### Slider keys and mouse

| Key | What it does |
| --- | --- |
| Left, Down | One step down |
| Right, Up | One step up |
| Page Up | Ten steps down |
| Page Down | Ten steps up |
| Home, End | To `min`, to `max` |

A click on the track sets the value, and a drag from there keeps setting it.

### Slider options

<!-- fields: SliderProps -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `label` | `view str` | `""` | Drawn before the track, and what agents call it. |
| `value` | `Option<f64>` | `.None` | The value, controlled. |
| `default_value` | `Option<f64>` | `.None` | Where it starts. At `min` unless set. |
| `min` | `f64` | `0.0` | The low end. |
| `max` | `f64` | `100.0` | The high end. |
| `step` | `f64` | `1.0` | How far a key moves it. |
| `format` | `Option<fn(f64) -> str>` | `.None` | The value as text, beside the track: a unit or a name for it. The number itself unless set. |
| `show_value` | `bool` | `true` | Whether the value is drawn beside the track. |
| `disabled` | `bool` | `false` | Whether it leaves keys and clicks alone. A disabled slider draws with the `disabled` role and Tab skips it. |
<!-- end -->

### Slider events

<!-- fields: SliderEvents -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `changed` | `Option<Change<f64>>` | `.None` | It moved. Reasons: `list-navigation`, `item-press` or `imperative`. |
<!-- end -->

### Slider parts and methods

The parts are `content` and, inside it, `track`. The handle is a `Slider`.

<!-- functions: slider, Slider -->
- `slider(mut f: Frame, rect: Rect, props: SliderProps) -> SliderEvents`<br>Draws a slider in `rect`: its label, its track and its value.
- `Slider.root(mut f: Frame, props: SliderProps, body: (mut Frame, Slider) -> ()) -> SliderEvents`<br>Starts a slider whose parts `body` draws.
- `Slider.value(slider: Slider, mut f: Frame) -> f64`<br>The value now.
- `Slider.set_value(slider: Slider, mut f: Frame, value: f64) -> bool`<br>Sets the value, moved to the nearest step and kept in the range. False when it's disabled, not a finite number, or the change was canceled.
- `Slider.step_by(slider: Slider, mut f: Frame, amount: f64) -> bool`<br>Moves by `amount` steps.
- `Slider.navigate(slider: Slider, mut f: Frame, key: Key) -> bool`<br>What a key does to the slider, as `content` does with it. True when it did something.
- `Slider.content(slider: Slider, mut f: Frame, rect: Rect)`<br>The part that takes keys and clicks, drawn as the label, the track and the value.
- `Slider.content_with(slider: Slider, mut f: Frame, rect: Rect, body: (mut Frame, Part) -> ())`<br>The part that takes keys and clicks, drawn by `body`. A body that draws no `track` leaves the whole part as the track.
- `Slider.track(slider: Slider, mut f: Frame, rect: Rect)`<br>The track: a click on it sets the value.
- `Slider.track_with(slider: Slider, mut f: Frame, rect: Rect, body: (mut Frame, Part) -> ())`<br>The track, drawn by `body`. The part's style is the knob's: the highlight is on it with the focus.
<!-- end -->

## RadioGroup

One choice among several, all in view.

<!-- blood
struct App { sizes: Vec<btui.ListboxItem>, size: str = "" }
-->
```blood view
let rect = f.rect
let size = btui.radio_group(mut f, rect, id: "size", items: app.sizes, value: .Some(app.size))
if size.changed is .Some(change) { app.size = change.value.clone() }
```

### RadioGroup keys and mouse

| Key | What it does |
| --- | --- |
| Up, Down, Left, Right, Ctrl+P, Ctrl+N | Chooses the item before or after |
| Page Up, Page Down | Moves ten items and chooses |
| Home, End | Chooses the first or last item |
| Letters | Chooses an item that starts with them |
| Space, Enter | Chooses the highlighted item |

A click chooses an item.

### RadioGroup options

<!-- fields: RadioGroupProps -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `items` | `[ListboxItem]` | `[]` | The choices, drawn by `content`. |
| `value` | `Option<view str>` | `.None` | The chosen item's value, controlled. |
| `default_value` | `view str` | `""` | The value chosen first. |
| `highlighted` | `Option<view str>` | `.None` | The item the keys are on, controlled. |
| `default_highlighted` | `Option<view str>` | `.None` | Where the keys start: on `default_value` unless set. |
| `loops` | `bool` | `true` | Whether moving past either end goes around. |
| `typeahead` | `bool` | `true` | Whether typed letters move to an item that starts with them. False leaves them to the app. |
| `space_selects` | `bool` | `true` | Whether Space chooses the highlighted item. False leaves it to the app. |
| `disabled` | `bool` | `false` | Whether it leaves keys and clicks alone. A disabled group draws with the `disabled` role and Tab skips it. |
<!-- end -->

### RadioGroup events

<!-- fields: RadioGroupEvents -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `highlighted` | `Option<Change<str>>` | `.None` | The keys moved to an item. Reasons: `list-navigation`, `item-press` or `imperative`. |
| `changed` | `Option<Change<str>>` | `.None` | An item was chosen. Reasons: `list-navigation`, `item-press` or `imperative`. |
<!-- end -->

### RadioGroup parts and methods

The parts are `content` and `item`. The handle is a `RadioGroup`.

<!-- functions: radio_group, RadioGroup -->
- `radio_group(mut f: Frame, rect: Rect, props: RadioGroupProps) -> RadioGroupEvents`<br>Draws a radio group in `rect`, an item a row.
- `RadioGroup.root(mut f: Frame, props: RadioGroupProps, body: (mut Frame, RadioGroup) -> ()) -> RadioGroupEvents`<br>Starts a radio group whose parts `body` draws.
- `RadioGroup.value(group: RadioGroup, mut f: Frame) -> str`<br>The chosen item's value, or "".
- `RadioGroup.current(group: RadioGroup, mut f: Frame) -> str`<br>The item the keys are on: the highlighted one, the chosen one, or the first. "" without items.
- `RadioGroup.select(group: RadioGroup, mut f: Frame, value: view str) -> bool`<br>Chooses an item. False when it's disabled, already chosen, or the change was canceled.
- `RadioGroup.highlight(group: RadioGroup, mut f: Frame, value: view str) -> bool`<br>Moves the highlight to an item. False when no item has the value or the group is disabled.
- `RadioGroup.navigate(group: RadioGroup, mut f: Frame, key: Key) -> bool`<br>What a key does in the group, as `content` does with it. True when it did something.
- `RadioGroup.content(group: RadioGroup, mut f: Frame, rect: Rect)`<br>The part that takes keys and clicks, drawn as the items, one a row.
- `RadioGroup.content_with(group: RadioGroup, mut f: Frame, rect: Rect, body: (mut Frame, Part) -> ())`<br>The part that takes keys and clicks, drawn by `body`.
- `RadioGroup.item(group: RadioGroup, mut f: Frame, rect: Rect, item: ListboxItem)`<br>One item: a click on it chooses it.
- `RadioGroup.item_with(group: RadioGroup, mut f: Frame, rect: Rect, item: ListboxItem, body: (mut Frame, Part) -> ())`<br>One item, drawn by `body`.
<!-- end -->

## CheckboxGroup

A list to check any number of items in.

<!-- blood
struct App { steps: Vec<btui.ListboxItem>, chosen: Vec<str> = [] }
-->
```blood view
let rect = f.rect
let steps = btui.checkbox_group(mut f, rect, id: "steps", items: app.steps, submits: true)
if steps.submitted is .Some(sent) { app.chosen = sent.values.clone() }
```

### CheckboxGroup keys and mouse

| Key | What it does |
| --- | --- |
| Up, Down, Ctrl+P, Ctrl+N | Moves the highlight |
| Shift with a key that moves | Checks the items on the way |
| Page Up, Page Down | Moves ten items |
| Home, End | To the first or last item |
| Letters | To an item that starts with them |
| Space | Checks or unchecks the highlighted item |
| Ctrl+A | Checks every item, or unchecks them all |
| Enter | Submits with `submits`, and works as Space without it |

A click checks or unchecks an item, and Shift with a click checks a range.

### CheckboxGroup options

<!-- fields: CheckboxGroupProps -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `items` | `[ListboxItem]` | `[]` | The items to check, drawn by `content`. |
| `value` | `Option<view Vec<str>>` | `.None` | The checked items' values, in the items' order, controlled. |
| `default_value` | `[str]` | `[]` | The values checked first. |
| `highlighted` | `Option<view str>` | `.None` | The item the keys are on, controlled. |
| `default_highlighted` | `view str` | `""` | The item the keys start on. |
| `loops` | `bool` | `true` | Whether moving past either end goes around. |
| `submits` | `bool` | `false` | Whether Enter submits what's checked, as `submitted`. Without it, Enter checks too. |
| `typeahead` | `bool` | `true` | Whether typed letters move to an item that starts with them. False leaves them to the app. |
| `space_selects` | `bool` | `true` | Whether Space checks the highlighted item. False leaves it to the app. |
| `disabled` | `bool` | `false` | Whether it leaves keys and clicks alone. |
<!-- end -->

### CheckboxGroup events

<!-- fields: CheckboxGroupEvents -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `highlighted` | `Option<Change<str>>` | `.None` | The keys moved to an item. Reasons: `list-navigation`, `item-press` or `imperative`. |
| `changed` | `Option<Change<Vec<str>>>` | `.None` | Items were checked or unchecked. Reasons: `item-press`, `list-navigation` (Shift with an arrow), `select-all` or `imperative`. |
| `submitted` | `Option<CheckboxSubmit>` | `.None` | Enter, typed on its own, in a group with `submits`. |
<!-- end -->

`submitted` holds a `CheckboxSubmit`:

<!-- fields: CheckboxSubmit -->
| Field | Type | Meaning |
| --- | --- | --- |
| `values` | `Vec<str>` |  |
| `key` | `Option<Key>` | The key that submitted them. None when an agent or the program did. |
<!-- end -->

### CheckboxGroup parts and methods

The parts are `content` and `item`. The handle is a `CheckboxGroup`.

<!-- functions: checkbox_group, CheckboxGroup -->
- `checkbox_group(mut f: Frame, rect: Rect, props: CheckboxGroupProps) -> CheckboxGroupEvents`<br>Draws a checkbox group in `rect`, an item a row.
- `CheckboxGroup.root(mut f: Frame, props: CheckboxGroupProps, body: (mut Frame, CheckboxGroup) -> ()) -> CheckboxGroupEvents`<br>Starts a checkbox group whose parts `body` draws.
- `CheckboxGroup.value(group: CheckboxGroup, mut f: Frame) -> Vec<str>`<br>The checked items' values.
- `CheckboxGroup.checked(group: CheckboxGroup, mut f: Frame, value: view str) -> bool`<br>Whether an item is checked.
- `CheckboxGroup.current(group: CheckboxGroup, mut f: Frame) -> str`<br>The item the keys are on, or "" without items.
- `CheckboxGroup.toggle(group: CheckboxGroup, mut f: Frame, value: view str) -> bool`<br>Checks or unchecks an item. False when it's disabled or the change was canceled.
- `CheckboxGroup.highlight(group: CheckboxGroup, mut f: Frame, value: view str) -> bool`<br>Moves the highlight to an item. False when no item has the value or the group is disabled.
- `CheckboxGroup.submit(group: CheckboxGroup, mut f: Frame) -> bool`<br>Submits what's checked, as Enter does. False without `submits`.
- `CheckboxGroup.navigate(group: CheckboxGroup, mut f: Frame, key: Key) -> bool`<br>What a key does in the group, as `content` does with it. True when it did something.
- `CheckboxGroup.content(group: CheckboxGroup, mut f: Frame, rect: Rect)`<br>The part that takes keys and clicks, drawn as the items, one a row.
- `CheckboxGroup.content_with(group: CheckboxGroup, mut f: Frame, rect: Rect, body: (mut Frame, Part) -> ())`<br>The part that takes keys and clicks, drawn by `body`.
- `CheckboxGroup.item(group: CheckboxGroup, mut f: Frame, rect: Rect, item: ListboxItem)`<br>One item: a click on it checks or unchecks it.
- `CheckboxGroup.item_with(group: CheckboxGroup, mut f: Frame, rect: Rect, item: ListboxItem, body: (mut Frame, Part) -> ())`<br>One item, drawn by `body`.
<!-- end -->

## Listbox

A list to pick one item from, or several with `selection_mode: .Multiple`.

<!-- blood
struct App { fruits: Vec<btui.ListboxItem>, fruit: str = "" }
-->
```blood view
let rect = f.rect
let fruit = btui.listbox(mut f, rect, id: "fruits", items: app.fruits)
if fruit.changed is .Some(change) { app.fruit = change.value.clone() }
```

### Listbox keys and mouse

| Key | What it does |
| --- | --- |
| Up, Down, Ctrl+P, Ctrl+N | Moves the highlight |
| Page Up, Page Down | Moves ten items |
| Home, End | To the first or last item |
| Letters | To an item that starts with them |
| Enter, Space | Picks the highlighted item |

In multiple mode, Enter, Space and Ctrl+Space add or drop the highlighted item, Shift with a key that
moves extends the selection, and Ctrl+A selects every item or none. A click picks one item, Ctrl with
a click adds or drops it, and Shift with a click extends the selection.

The wheel scrolls the view and leaves the highlight, unless `wheel_as_arrows` is on.

### Listbox options

<!-- fields: ListboxProps -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `items` | `[ListboxItem]` | `[]` | The items to pick from, drawn by `content`. |
| `value` | `Option<view str>` | `.None` | The chosen item's value, controlled. |
| `default_value` | `view str` | `""` | The value chosen first. |
| `highlighted` | `Option<view str>` | `.None` | The item the keys are on, controlled. |
| `default_highlighted` | `view str` | `""` | The item the keys start on. |
| `loops` | `bool` | `true` | Whether moving past either end goes around. |
| `activation` | `Activation` | `.Manual` | Whether the selection follows the highlight, or waits for Enter or Space. |
| `selection_mode` | `SelectionMode` | `.Single` | Whether it picks one item or many. |
| `selected_values` | `Option<view Vec<str>>` | `.None` | The chosen items' values, in the items' order, controlled. In single mode the last one counts. |
| `default_selected_values` | `[str]` | `[]` | The values chosen first in multiple mode. |
| `typeahead` | `bool` | `true` | Whether typed letters move to an item that starts with them. False leaves them to the app. |
| `space_selects` | `bool` | `true` | Whether Space picks the highlighted item. False leaves it to the app. |
| `wheel_as_arrows` | `bool` | `false` | Turns the wheel into Up and Down for this list, moving the highlight. |
| `anchor` | `ScrollAnchor` | `.Top` | What the view keeps in place as its items change: the first row, or its distance from the last row. |
| `disabled` | `bool` | `false` | Whether it leaves keys and clicks alone. |
<!-- end -->

`Activation`, `SelectionMode` and `ScrollAnchor` are on [List](behaviors.md#list),
[Selection](behaviors.md#selection) and [Scroll](behaviors.md#scroll).

### Listbox events

<!-- fields: ListboxEvents -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `highlighted` | `Option<Change<str>>` | `.None` | The keys moved to an item. Reasons: `list-navigation`, `item-press` or `imperative`. |
| `changed` | `Option<Change<str>>` | `.None` | An item was picked in single mode. Reasons: `item-press`, `list-navigation` (with automatic activation) or `imperative`. |
| `selected_values_changed` | `Option<Change<Vec<str>>>` | `.None` | Items were picked or dropped in multiple mode, or in single mode with `selected_values`. Reasons: `item-press`, `list-navigation`, `select-all` or `imperative`. |
<!-- end -->

### Listbox parts and methods

The parts are `content` and `item`. The handle is a `Listbox`.

<!-- functions: listbox, Listbox -->
- `listbox(mut f: Frame, rect: Rect, props: ListboxProps) -> ListboxEvents`<br>Draws a list in `rect`, an item a row.
- `Listbox.root(mut f: Frame, props: ListboxProps, body: (mut Frame, Listbox) -> ()) -> ListboxEvents`<br>Starts a listbox whose parts `body` draws.
- `Listbox.current(list: Listbox, mut f: Frame) -> str`<br>The item the keys are on, or "" without items.
- `Listbox.selected_values(list: Listbox, mut f: Frame) -> Vec<str>`<br>The selected values: at most one in single mode.
- `Listbox.is_selected(list: Listbox, mut f: Frame, value: view str) -> bool`<br>Whether an item is selected.
- `Listbox.settle(list: Listbox, mut f: Frame, height: i64) -> i64`<br>Settles the view for `height` rows and gives the first row in view, for a body that draws items of its own.
- `Listbox.highlight(list: Listbox, mut f: Frame, value: view str) -> bool`<br>Moves the highlight to an item, and scrolls it into view. False when no item has the value, or the change was canceled.
- `Listbox.select(list: Listbox, mut f: Frame, value: view str) -> bool`<br>Picks an item, dropping the rest of the selection.
- `Listbox.toggle(list: Listbox, mut f: Frame, value: view str) -> bool`<br>Toggles an item in multiple mode; in single mode it picks or clears it.
- `Listbox.navigate(list: Listbox, mut f: Frame, key: Key) -> bool`<br>What a key does in the list, as `content` does with it. True when it did something.
- `Listbox.content(list: Listbox, mut f: Frame, rect: Rect)`<br>The part that takes keys, clicks and the wheel, drawn as the items, one a row.
- `Listbox.content_with(list: Listbox, mut f: Frame, rect: Rect, body: (mut Frame, Part) -> ())`<br>The part that takes keys, clicks and the wheel, drawn by `body`.
- `Listbox.item(list: Listbox, mut f: Frame, rect: Rect, item: ListboxItem)`<br>One item: a click on it picks it.
- `Listbox.item_with(list: Listbox, mut f: Frame, rect: Rect, item: ListboxItem, body: (mut Frame, Part) -> ())`<br>One item, drawn by `body`.
<!-- end -->

## Select

One item from a list that opens under a field.

<!-- blood
struct App { colors: Vec<btui.ListboxItem>, color: str = "" }
-->
```blood view
let rect = f.rect
let color = btui.select(mut f, rect, id: "color", label: "Color", items: app.colors, placeholder: "none")
if color.changed is .Some(change) { app.color = change.value.clone() }
```

### Select keys and mouse

| Key | What it does |
| --- | --- |
| Enter, Space, Down | Opens the list while it's closed |
| Up, Down, Ctrl+P, Ctrl+N, Page Up, Page Down, Home, End | Moves the highlight in the open list |
| Letters | To an item that starts with them, in the open list |
| Enter, Space | Chooses the highlighted item and closes the list |
| Escape | Closes the list |

A click on the field opens and closes the list, and a click on an item chooses it.

The field takes the first row of `rect` and the list the rows under it. The list isn't a layer: it
has only the room `rect` gives it, and what the view draws there later covers it. A press outside it
doesn't close it.

### Select options

<!-- fields: SelectProps -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `items` | `[ListboxItem]` | `[]` | The choices, drawn by `content`. An item with no value and no label is no choice: its row stays blank. |
| `value` | `Option<view str>` | `.None` | The chosen item's value, controlled. |
| `default_value` | `view str` | `""` | The value chosen first. |
| `open` | `Option<bool>` | `.None` | Whether the list is open, controlled. |
| `default_open` | `bool` | `false` | Whether the list starts open. |
| `highlighted` | `Option<view str>` | `.None` | The item the keys are on while the list is open, controlled. |
| `default_highlighted` | `view str` | `""` | The item the keys start on. |
| `placeholder` | `view str` | `""` | Drawn dimmed when nothing is chosen. |
| `loops` | `bool` | `true` | Whether moving past either end goes around. |
| `typeahead` | `bool` | `true` | Whether typed letters move to an item that starts with them. False leaves them to the app. |
| `space_selects` | `bool` | `true` | Whether Space opens the list and chooses the highlighted item. False leaves it to the app. |
| `disabled` | `bool` | `false` | Whether it leaves keys and clicks alone. Tab skips a disabled select. |
<!-- end -->

### Select events

<!-- fields: SelectEvents -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `highlighted` | `Option<Change<str>>` | `.None` | The keys moved to an item. Reasons: `list-navigation`, `item-press` or `imperative`. |
| `changed` | `Option<Change<str>>` | `.None` | An item was chosen. Reasons: `item-press` or `imperative`. |
| `open_changed` | `Option<Change<bool>>` | `.None` | The list opened or closed. Reasons: `item-press`, `escape-key` or `imperative`. |
<!-- end -->

### Select parts and methods

The parts are `content` and `item`. The handle is a `Select`.

<!-- functions: select, Select -->
- `select(mut f: Frame, rect: Rect, props: SelectProps) -> SelectEvents`<br>Draws a select in `rect`: the field on its first row, and the open list below it.
- `Select.root(mut f: Frame, props: SelectProps, body: (mut Frame, Select) -> ()) -> SelectEvents`<br>Starts a select whose parts `body` draws.
- `Select.value(select: Select, mut f: Frame) -> str`<br>The chosen value, or "" when no item has it.
- `Select.current(select: Select, mut f: Frame) -> str`<br>The item the keys are on, or "" without items.
- `Select.is_open(select: Select, mut f: Frame) -> bool`<br>Whether the list is open.
- `Select.open(select: Select, mut f: Frame) -> bool`<br>Opens the list. False when it's disabled, or the change was canceled.
- `Select.close(select: Select, mut f: Frame) -> bool`<br>Closes the list. False when the change was canceled.
- `Select.select(select: Select, mut f: Frame, value: view str) -> bool`<br>Chooses an item and closes the list. False when it's disabled.
- `Select.highlight(select: Select, mut f: Frame, value: view str) -> bool`<br>Moves the highlight to an item. False when the change was canceled.
- `Select.navigate(select: Select, mut f: Frame, key: Key) -> bool`<br>What a key does to the select, as `content` does with it. True when it did something.
- `Select.content(select: Select, mut f: Frame, rect: Rect)`<br>The part that takes keys and clicks, drawn as the field with the open list below it.
- `Select.content_with(select: Select, mut f: Frame, rect: Rect, body: (mut Frame, Part) -> ())`<br>The part that takes keys and clicks, drawn by `body`. A click on its first row opens and closes the list.
- `Select.item(select: Select, mut f: Frame, rect: Rect, item: ListboxItem)`<br>One item: a click on it chooses it and closes the list.
- `Select.item_with(select: Select, mut f: Frame, rect: Rect, item: ListboxItem, body: (mut Frame, Part) -> ())`<br>One item, drawn by `body`.
<!-- end -->

## Table

Rows of data under a header.

<!-- blood
struct App { runs: Vec<btui.TableRow>, run: str = "" }
-->
```blood view
let rect = f.rect
let columns = [
    btui.TableColumn { label: "Branch" },
    btui.TableColumn { label: "Seconds", width: .Some(8), align: .Right },
]
let runs = btui.table(mut f, rect, id: "runs", columns: columns, rows: app.runs)
if runs.changed is .Some(change) { app.run = change.value.clone() }
```

### Table keys and mouse

| Key | What it does |
| --- | --- |
| Up, Down, Ctrl+P, Ctrl+N | Moves the highlight |
| Page Up, Page Down | Moves ten rows |
| Home, End | To the first or last row |
| Letters | To a row that starts with them |
| Enter, Space | Picks the highlighted row |

Letters match the first column. In multiple mode, Enter and Space add or drop the row, Shift with an
arrow, a page key, Home or End extends the selection, and clicks work as in a `Listbox`. There's no
Ctrl+A.

The wheel scrolls the rows and leaves the highlight, unless `wheel_as_arrows` is on.

### Table options

<!-- fields: TableProps -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `columns` | `[TableColumn]` | `[]` | The columns, left to right. |
| `rows` | `[TableRow]` | `[]` | The rows, drawn by `content`. |
| `value` | `Option<view str>` | `.None` | The chosen row's value, controlled. |
| `default_value` | `view str` | `""` | The value chosen first. |
| `highlighted` | `Option<view str>` | `.None` | The row the keys are on, controlled. |
| `default_highlighted` | `view str` | `""` | The row the keys start on. |
| `loops` | `bool` | `true` | Whether moving past either end goes around. |
| `selection_mode` | `SelectionMode` | `.Single` | Whether it picks one row or many. |
| `selected_values` | `Option<view Vec<str>>` | `.None` | The chosen rows' values, in the rows' order, controlled. In single mode the last one counts. |
| `default_selected_values` | `[str]` | `[]` | The values chosen first in multiple mode. |
| `typeahead` | `bool` | `true` | Whether typed letters move to a row that starts with them. False leaves them to the app. |
| `space_selects` | `bool` | `true` | Whether Space picks the highlighted row. False leaves it to the app. |
| `wheel_as_arrows` | `bool` | `false` | Turns the wheel into Up and Down for this table, moving the highlight. |
| `anchor` | `ScrollAnchor` | `.Top` | What the view keeps in place as its rows change: the first row, or its distance from the last row. |
| `disabled` | `bool` | `false` | Whether it leaves keys and clicks alone. |
<!-- end -->

`TableColumn`:

<!-- fields: TableColumn -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `label` | `str` |  | Its text in the header. |
| `width` | `Option<i64>` | `.None` | Cells wide; the columns without one share what's left. |
| `align` | `ColumnAlign` | `.Left` | Where the text of its cells goes. |
<!-- end -->

`TableRow`:

<!-- fields: TableRow -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `value` | `str` |  | Tells the row apart: no other row of the table has it. |
| `cells` | `Vec<str>` | `[]` | The row's text, a cell for each column. |
<!-- end -->

`ColumnAlign`:

<!-- cases: ColumnAlign -->
`.Left`, `.Right`
<!-- end -->

A table doesn't sort, resize columns, or scroll sideways.

### Table events

<!-- fields: TableEvents -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `highlighted` | `Option<Change<str>>` | `.None` | The keys moved to a row. Reasons: `list-navigation`, `item-press` or `imperative`. |
| `changed` | `Option<Change<str>>` | `.None` | A row was picked in single mode. Reasons: `item-press` or `imperative`. |
| `selected_values_changed` | `Option<Change<Vec<str>>>` | `.None` | Rows were picked or dropped in multiple mode, or in single mode with `selected_values`. Reasons: `item-press`, `list-navigation` or `imperative`. |
<!-- end -->

### Table parts and methods

The parts are `content`, and `header` and `item` inside it. The handle is a `Table`.

<!-- functions: table, Table -->
- `table(mut f: Frame, rect: Rect, props: TableProps) -> TableEvents`<br>Draws a table in `rect`, its header on the first row.
- `Table.root(mut f: Frame, props: TableProps, body: (mut Frame, Table) -> ()) -> TableEvents`<br>Starts a table whose parts `body` draws.
- `Table.current(table: Table, mut f: Frame) -> str`<br>The row the keys are on, or "" without rows.
- `Table.selected_values(table: Table, mut f: Frame) -> Vec<str>`<br>The selected values: at most one in single mode.
- `Table.is_selected(table: Table, mut f: Frame, value: view str) -> bool`<br>Whether a row is selected.
- `Table.settle(table: Table, mut f: Frame, height: i64) -> i64`<br>Settles the view for `height` rows and gives the first row in view, for a body that draws rows of its own.
- `Table.highlight(table: Table, mut f: Frame, value: view str) -> bool`<br>Moves the highlight to a row, and scrolls it into view. False when no row has the value, or the change was canceled.
- `Table.select(table: Table, mut f: Frame, value: view str) -> bool`<br>Picks a row, dropping the rest of the selection.
- `Table.toggle(table: Table, mut f: Frame, value: view str) -> bool`<br>Toggles a row in multiple mode; in single mode it picks or clears it.
- `Table.navigate(table: Table, mut f: Frame, key: Key) -> bool`<br>What a key does in the table, as `content` does with it. True when it did something.
- `Table.content(table: Table, mut f: Frame, rect: Rect)`<br>The part that takes keys, clicks and the wheel, drawn as the header with the rows under it.
- `Table.content_with(table: Table, mut f: Frame, rect: Rect, body: (mut Frame, Part) -> ())`<br>The part that takes keys, clicks and the wheel, drawn by `body`, with the header on its first row.
- `Table.header(table: Table, mut f: Frame, rect: Rect)`<br>The columns' labels, on the first row of `rect`.
- `Table.item(table: Table, mut f: Frame, rect: Rect, row: TableRow)`<br>One row: a click on it picks it.
- `Table.item_with(table: Table, mut f: Frame, rect: Rect, row: TableRow, body: (mut Frame, Part) -> ())`<br>One row, drawn by `body`.
<!-- end -->

## Tree

A tree to pick one node from.

<!-- blood
struct App { files: Vec<btui.TreeItem>, file: str = "" }
-->
```blood view
let rect = f.rect
let files = btui.tree(mut f, rect, id: "files", items: app.files, default_expanded: ["src"])
if files.changed is .Some(change) { app.file = change.value.clone() }
```

### Tree keys and mouse

| Key | What it does |
| --- | --- |
| Up, Down, Ctrl+P, Ctrl+N | Moves the highlight over the visible rows |
| Right | Expands a node, or moves to its first child |
| Left | Collapses a node, or moves to its parent |
| Page Up, Page Down | Moves ten rows |
| Home, End | To the first or last visible row |
| Letters | To a visible node that starts with them |
| Enter, Space | Selects the highlighted node |

A click on a node's marker folds or unfolds it, and elsewhere on the row selects it. The wheel
scrolls the view and leaves the highlight, unless `wheel_as_arrows` is on.

### Tree options

<!-- fields: TreeProps -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `items` | `[TreeItem]` | `[]` | The root nodes. Children are drawn under a node while it's expanded. |
| `expanded` | `Option<view Vec<str>>` | `.None` | The expanded nodes' values, controlled. |
| `default_expanded` | `[str]` | `[]` | The nodes expanded first. |
| `value` | `Option<view str>` | `.None` | The selected node's value, controlled. |
| `default_value` | `view str` | `""` | The node selected first. |
| `highlighted` | `Option<view str>` | `.None` | The node the keys are on, controlled. |
| `default_highlighted` | `view str` | `""` | The node the keys start on. |
| `loops` | `bool` | `true` | Whether moving past either end goes around. |
| `typeahead` | `bool` | `true` | Whether typed letters move to a node that starts with them. False leaves them to the app. |
| `space_selects` | `bool` | `true` | Whether Space selects the highlighted node. False leaves it to the app. |
| `wheel_as_arrows` | `bool` | `false` | Turns the wheel into the arrow keys for this tree, moving the highlight. |
| `anchor` | `ScrollAnchor` | `.Top` | What the view keeps in place as its rows change: the first row, or its distance from the last row. |
| `disabled` | `bool` | `false` | Whether it leaves keys and clicks alone. |
<!-- end -->

`TreeItem` and `TreeRow` are on [TreeCollection](behaviors.md#treecollection), with
`tree_from_paths`, which makes the items from a list of file paths.

### Tree events

<!-- fields: TreeEvents -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `expanded_changed` | `Option<Change<Vec<str>>>` | `.None` | Nodes were expanded or collapsed. Reasons: `list-navigation`, `item-press` or `imperative`. |
| `highlighted` | `Option<Change<str>>` | `.None` | The keys moved to a node. Reasons: `list-navigation`, `item-press` or `imperative`. |
| `changed` | `Option<Change<str>>` | `.None` | A node was selected. Reasons: `item-press` or `imperative`. |
<!-- end -->

### Tree parts and methods

The parts are `content` and `item`. The handle is a `Tree`.

<!-- functions: tree, Tree -->
- `tree(mut f: Frame, rect: Rect, props: TreeProps) -> TreeEvents`<br>Draws a tree in `rect`, a visible node a row.
- `Tree.root(mut f: Frame, props: TreeProps, body: (mut Frame, Tree) -> ()) -> TreeEvents`<br>Starts a tree whose parts `body` draws.
- `Tree.rows(tree: Tree, mut f: Frame) -> Vec<TreeRow>`<br>The visible rows, in drawing order, for a body that draws rows of its own.
- `Tree.current(tree: Tree, mut f: Frame) -> str`<br>The node the keys are on: the highlighted one, the branch it's folded in, or the first row.
- `Tree.value(tree: Tree, mut f: Frame) -> str`<br>The selected node's value, or "".
- `Tree.is_expanded(tree: Tree, mut f: Frame, value: view str) -> bool`<br>Whether a node is expanded.
- `Tree.settle(tree: Tree, mut f: Frame, height: i64) -> i64`<br>Settles the view for `height` rows and gives the first row in view, for a body that draws rows of its own.
- `Tree.select(tree: Tree, mut f: Frame, value: view str) -> bool`<br>Selects a node, visible or not. False when the change was canceled.
- `Tree.highlight(tree: Tree, mut f: Frame, value: view str) -> bool`<br>Moves the highlight to a node, and scrolls it into view. False when the change was canceled.
- `Tree.expand(tree: Tree, mut f: Frame, value: view str) -> bool`<br>Expands a node. False when it was already expanded, or the change was canceled.
- `Tree.collapse(tree: Tree, mut f: Frame, value: view str) -> bool`<br>Collapses a node. False when it was already collapsed, or the change was canceled.
- `Tree.toggle(tree: Tree, mut f: Frame, value: view str) -> bool`<br>Expands a collapsed node, and collapses an expanded one.
- `Tree.navigate(tree: Tree, mut f: Frame, key: Key) -> bool`<br>What a key does in the tree, as `content` does with it. True when it did something.
- `Tree.content(tree: Tree, mut f: Frame, rect: Rect)`<br>The part that takes keys, clicks and the wheel, drawn as the visible rows.
- `Tree.content_with(tree: Tree, mut f: Frame, rect: Rect, body: (mut Frame, Part) -> ())`<br>The part that takes keys, clicks and the wheel, drawn by `body`.
- `Tree.item(tree: Tree, mut f: Frame, rect: Rect, row: TreeRow)`<br>One visible row: a click on its marker folds or unfolds it, and elsewhere selects it.
- `Tree.item_with(tree: Tree, mut f: Frame, rect: Rect, row: TreeRow, body: (mut Frame, Part) -> ())`<br>One visible row, drawn by `body`.
<!-- end -->

## Tabs

A row of tabs, one open at a time.

<!-- blood
struct App { pages: Vec<btui.ListboxItem>, page: str = "" }
-->
```blood view
let (bar, body) = btui.rows2(f.rect, 1, -1)
let pages = btui.tabs(mut f, bar, id: "pages", items: app.pages, value: .Some(app.page))
if pages.changed is .Some(change) { app.page = change.value.clone() }
f.text_in(body, body.x, body.y, "The ${app.page} page")
```

### Tabs keys and mouse

| Key | What it does |
| --- | --- |
| Left, Right | Opens the tab before or after |
| Home, End | Opens the first or last tab |

A click opens a tab. Page Up, Page Down, and any key with Ctrl or Alt are left to the app. Tabs that
don't fit the rect aren't drawn.

The component draws the row of tabs only. The view draws the open page.

### Tabs options

<!-- fields: TabsProps -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `items` | `[ListboxItem]` | `[]` | The tabs, drawn by `list` in a row. |
| `value` | `Option<view str>` | `.None` | The open tab's value, controlled. The first tab's when it's empty. |
| `default_value` | `view str` | `""` | The tab open first. The first one when it's empty. |
| `loops` | `bool` | `true` | Whether Left and Right wrap from the last tab to the first. |
<!-- end -->

### Tabs events

<!-- fields: TabsEvents -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `changed` | `Option<Change<str>>` | `.None` | Another tab was opened. Reasons: `list-navigation`, `item-press` (a click) or `imperative`. |
<!-- end -->

### Tabs parts and methods

The parts are `list` and `item`. The handle is a `Tabs`.

<!-- functions: tabs, Tabs -->
- `tabs(mut f: Frame, rect: Rect, props: TabsProps) -> TabsEvents`<br>Draws a row of tabs in `rect`.
- `Tabs.root(mut f: Frame, props: TabsProps, body: (mut Frame, Tabs) -> ()) -> TabsEvents`<br>Starts tabs whose parts `body` draws.
- `Tabs.value(tabs: Tabs, mut f: Frame) -> str`<br>The open tab's value: the first tab's when none is open, and "" without tabs.
- `Tabs.open(tabs: Tabs, mut f: Frame, value: view str) -> bool`<br>Opens a tab. False when it's open already or the change was canceled.
- `Tabs.navigate(tabs: Tabs, mut f: Frame, key: Key) -> bool`<br>What a key does to the tabs, as `list` does with it. True when it took the key. The page keys, and any key with Ctrl or Alt, are the app's.
- `Tabs.list(tabs: Tabs, mut f: Frame, rect: Rect)`<br>The part that takes keys and clicks, drawn as the tabs that fit, in a row.
- `Tabs.list_with(tabs: Tabs, mut f: Frame, rect: Rect, body: (mut Frame, Part) -> ())`<br>The part that takes keys and clicks, drawn by `body`.
- `Tabs.item(tabs: Tabs, mut f: Frame, rect: Rect, item: ListboxItem)`<br>One tab: a click opens it.
- `Tabs.item_with(tabs: Tabs, mut f: Frame, rect: Rect, item: ListboxItem, body: (mut Frame, Part) -> ())`<br>One tab, drawn by `body`.
<!-- end -->

## Input

One line of text to type into.

<!-- blood
struct App { name: str = "" }
-->
```blood view
let rect = f.rect
let name = btui.input(mut f, rect, id: "name", placeholder: "Name", submits: true)
if name.submitted is .Some(sent) { app.name = sent.value.clone() }
```

### Input keys and mouse

| Key | What it does |
| --- | --- |
| Left, Right | One character |
| Ctrl or Alt with Left, Right; Alt+B, Alt+F | One word |
| Home, End, Ctrl+A, Ctrl+E | To the start or end of the line |
| Backspace, Delete, Ctrl+D | Removes one character |
| Ctrl+W, Alt+Backspace, Ctrl+Backspace | Removes the word before |
| Alt+D | Removes the word after |
| Ctrl+U, Ctrl+K | Removes to the start or end of the line |
| Enter | Submits, with `submits` |
| Tab, Right at the end | Takes the `suggestion` |
| Up, Down | Walks through `history` |

A click puts the cursor on a character. A paste goes in whole, with its line breaks and tabs as
spaces. The text scrolls sideways to keep the cursor in view.

With `selectable`, a drag or Shift with a key that moves selects text, Escape ends the selection, and
Ctrl+Insert or the terminal's copy key copies it.

Enter submits only when it came as a keystroke of its own, so a paste a terminal doesn't mark can't
submit.

### Input options

<!-- fields: InputProps -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `value` | `Option<view str>` | `.None` | The text, controlled. |
| `default_value` | `view str` | `""` | The text it starts with. |
| `placeholder` | `view str` | `""` | Drawn dimmed while the input is empty. |
| `submits` | `bool` | `false` | Whether Enter submits the text, as `submitted`. Without it, Enter is left to the app. |
| `disabled` | `bool` | `false` | Whether it takes no keys and Tab skips it. Its text is drawn dimmed. |
| `read_only` | `bool` | `false` | Prevents edits. Tab skips it unless `selectable` is true. |
| `selectable` | `bool` | `false` | Lets the user select and copy text in this field. |
| `error` | `view str` | `""` | Why it's invalid, drawn by `message`. The text is drawn in the theme's `destructive` style. |
| `description` | `view str` | `""` | Drawn by `message` under the field while it has no error. |
| `required` | `bool` | `false` | Whether an empty value is invalid in a form. |
| `max_length` | `Option<i64>` | `.None` | The longest text it takes, in UTF-16 code units: a Chinese character is 1, most emoji are 2. Later characters are dropped whole. |
| `marks` | `[TextMark]` | `[]` | Ranges of the text drawn in a style of their own: a command, a mention. A selection still draws over them. |
| `suggestion` | `view str` | `""` | Ghost text drawn after the caret while it's at the end of the text: what a completion would add. Line breaks and tabs become spaces, as a paste's do. Tab or Right takes it, as a `suggestion-accept` change. |
| `history` | `[str]` | `[]` | Earlier entries, oldest first: Up walks back through them and Down walks forward, coming past the newest back to what was being typed. |
<!-- end -->

### Input events

<!-- fields: InputEvents -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `changed` | `Option<Change<str>>` | `.None` | The text changed. Reasons: `input-change`, `clear-press`, `suggestion-accept`, `history-recall` or `imperative`. |
| `submitted` | `Option<Submission>` | `.None` | Enter, or a program or an agent, submitted the text of a field with `submits`. |
| `key` | `Option<Key>` | `.None` | A key the field didn't take itself. Call `f.take_event()` when the app handled it. |
<!-- end -->

`Input` and `Textarea` share `InputEvents`. `submitted` holds a `Submission`:

<!-- fields: Submission -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `value` | `str` |  |  |
| `key` | `Option<Key>` | `.None` | The Enter that submitted it. None when an agent or the program did. |
<!-- end -->

`key` is how an app adds a key to a field, since the field has the focus:

```blood test
let app = btui.test_app("", { mut heard, mut f =>
    let rect = f.rect
    let input = btui.input(mut f, rect, id: "name")
    if input.key is .Some(key) && key.name is .Escape {
        heard = "escape"
        f.take_event()
    }
}, rows: 1)
app.press("escape")
assert app.state() == "escape"
```

### Input parts and methods

The parts are `field` and `message`. The handle is an `Input`.

<!-- functions: input, Input -->
- `input(mut f: Frame, rect: Rect, props: InputProps) -> InputEvents`<br>Draws an input in `rect`.
- `Input.root(mut f: Frame, props: InputProps, body: (mut Frame, Input) -> ()) -> InputEvents`<br>Starts an input whose parts `body` draws.
- `Input.field(input: Input, mut f: Frame, rect: Rect)`<br>The part that's typed into.
- `Input.field_with(input: Input, mut f: Frame, rect: Rect, body: (mut Frame, Part) -> ())`<br>The part that's typed into, drawn by `body`.
- `Input.message(input: Input, mut f: Frame, rect: Rect)`<br>Its error, or its description.
- `Input.value(input: Input, mut f: Frame) -> str`<br>The text in it now.
- `Input.set_value(input: Input, mut f: Frame, value: view str)`<br>Replaces the text and puts the cursor at its end.
- `Input.clear(input: Input, mut f: Frame) -> bool`<br>Empties the text. False when it was already empty or the change was canceled.
- `Input.submit(input: Input, mut f: Frame) -> bool`<br>Submits the text, as Enter does. False without `submits`.
- `Input.has_selection(input: Input, mut f: Frame) -> bool`<br>Whether there's text to copy, without reading it.
- `Input.selected_text(input: Input, mut f: Frame) -> str`<br>The selected text, or "" when there's no selection.
<!-- end -->

### Marks

`marks` draws ranges of the text in styles of their own. Offsets count bytes.

<!-- blood
struct App { command: str = "/help me" }
-->
```blood view
let rect = f.rect
let marks = [btui.TextMark { start: 0, end: 5, style: f.theme.primary }]
let input = btui.input(mut f, rect, id: "command", value: .Some(app.command), marks: marks)
if input.changed is .Some(change) { app.command = change.value.clone() }
```

<!-- fields: TextMark -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `start` | `u64` |  |  |
| `end` | `u64` |  | Where it ends, not including the character at that offset. |
| `style` | `Style` | `.{}` | Drawn over the field's style. |
<!-- end -->

## Textarea

Several lines of text to type into.

<!-- blood
struct App { note: str = "" }
-->
```blood view
let rect = f.rect
let note = btui.textarea(mut f, rect, id: "note", value: .Some(app.note))
if note.changed is .Some(change) { app.note = change.value.clone() }
```

### Textarea keys and mouse

The keys of an [Input](#input-keys-and-mouse) work inside a line. These are added:

| Key | What it does |
| --- | --- |
| Up, Down | One row, as the text is wrapped |
| Enter | Starts a line, unless it submits |
| Shift+Enter, Alt+Enter, Ctrl+J | Starts a line |

With `submits`, `submit_shortcut` says what submits:

<!-- cases: SubmitShortcut -->
| Case | Meaning |
| --- | --- |
| `.Enter` | Enter, with Shift+Enter for a new line. |
| `.ModEnter` | Ctrl+Enter, with Enter for a new line. |
<!-- end -->

Most terminals can't tell Ctrl+Enter from Enter. `.ModEnter` needs one that can, such as one with the
kitty keyboard protocol.

### Textarea options

<!-- fields: TextareaProps -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `value` | `Option<view str>` | `.None` | The text, controlled. |
| `default_value` | `view str` | `""` | The text it starts with. |
| `placeholder` | `view str` | `""` | Drawn dimmed while the textarea is empty. |
| `submits` | `bool` | `false` | Whether `submit_shortcut` submits the text, as `submitted`. Without it, Enter starts a line. |
| `submit_shortcut` | `SubmitShortcut` | `.Enter` | Which key submits, and so which starts a line. |
| `disabled` | `bool` | `false` | Whether it takes no keys and Tab skips it. Its text is drawn dimmed. |
| `read_only` | `bool` | `false` | Prevents edits. Tab skips it unless `selectable` is true. |
| `selectable` | `bool` | `false` | Lets the user select and copy text in this field. |
| `error` | `view str` | `""` | Why it's invalid, drawn by `message`. The text is drawn in the theme's `destructive` style. |
| `description` | `view str` | `""` | Drawn by `message` under the field while it has no error. |
| `required` | `bool` | `false` | Whether an empty value is invalid in a form. |
| `max_length` | `Option<i64>` | `.None` | The longest text it takes, in UTF-16 code units: a Chinese character is 1, most emoji are 2. Later characters are dropped whole. |
| `marks` | `[TextMark]` | `[]` | Ranges of the text drawn in a style of their own. A selection still draws over them. |
| `suggestion` | `view str` | `""` | Ghost text drawn after the caret while it's at the end of the text. It wraps at the edge, and only its first line draws. Tab or Right takes it, as a `suggestion-accept` change. |
| `history` | `[str]` | `[]` | Earlier entries, oldest first: Up on the first row walks back through them and Down on the last walks forward, coming past the newest back to what was being typed. |
<!-- end -->

### Textarea events

It returns the `InputEvents` of an [Input](#input-events).

### Textarea parts and methods

The parts are `field` and `message`. The handle is a `Textarea`. `rows` gives the height the text
needs, for a field that grows:

```blood test
let app = btui.test_app("", { mut text, mut f =>
    let whole = f.rect
    let events = btui.Textarea.root(mut f, id: "note", value: .Some(text.clone())) { mut f, area =>
        let rows = std.num.clamp(area.rows(mut f, whole.columns), 1, 4)
        area.field(mut f, btui.Rect { rows, ..whole })
        f.text(0, rows, "$rows rows")
    }
    if events.changed is .Some(change) { text = change.value.clone() }
}, columns: 10, rows: 5)
app.input("one\r")
app.type_text("two")
assert app.screen()[..3].to_vec() == ["one", "two", "2 rows"]
```

<!-- functions: textarea, Textarea -->
- `textarea(mut f: Frame, rect: Rect, props: TextareaProps) -> InputEvents`<br>Draws a textarea in `rect`.
- `Textarea.root(mut f: Frame, props: TextareaProps, body: (mut Frame, Textarea) -> ()) -> InputEvents`<br>Starts a textarea whose parts `body` draws.
- `Textarea.field(area: Textarea, mut f: Frame, rect: Rect)`<br>The part that's typed into.
- `Textarea.field_with(area: Textarea, mut f: Frame, rect: Rect, body: (mut Frame, Part) -> ())`<br>The part that's typed into, drawn by `body`.
- `Textarea.message(area: Textarea, mut f: Frame, rect: Rect)`<br>Its error, or its description.
- `Textarea.rows(area: Textarea, mut f: Frame, columns: i64) -> i64`<br>How many rows the text takes `columns` wide.
- `Textarea.value(area: Textarea, mut f: Frame) -> str`<br>The text in it now.
- `Textarea.set_value(area: Textarea, mut f: Frame, value: view str)`<br>Replaces the text and puts the cursor at its end.
- `Textarea.clear(area: Textarea, mut f: Frame) -> bool`<br>Empties the text. False when it was already empty or the change was canceled.
- `Textarea.submit(area: Textarea, mut f: Frame) -> bool`<br>Submits the text, as its shortcut does. False without `submits`.
- `Textarea.has_selection(area: Textarea, mut f: Frame) -> bool`<br>Whether there's text to copy, without reading it.
- `Textarea.selected_text(area: Textarea, mut f: Frame) -> str`<br>The selected text, or "" when there's no selection.
<!-- end -->

## Form

Labeled fields that submit together, with an error under each invalid one.

<!-- blood
struct App { saved: Vec<btui.FormValue> = [] }
-->
```blood view
let rect = f.rect
let fields = [
    btui.FormField { name: "name", label: .Some("Name"), required: true },
    btui.FormField { name: "bio", label: .Some("Bio"), kind: .Textarea },
]
let form = btui.Form.root(mut f, id: "profile", fields: fields) { mut f, form => form.content(mut f, rect) }
if form.submitted is .Some(sent) { app.saved = sent.values.clone() }
```

### Form keys and mouse

Enter in a field submits the form, and Ctrl+Enter does in a textarea. A submit checks every field. If
one is invalid the form shows each error and gives the first invalid field the focus. If all are
valid it returns `submitted`. Escape cancels a form with `cancels`.

### Form options

<!-- fields: FormProps -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `fields` | `[FormField]` | `[]` | The fields, in Tab and value order. |
| `values` | `[FormValue]` | `[]` | The values by field name, controlled. A field it leaves out keeps its own. |
| `default_values` | `[FormValue]` | `[]` | The values fields start with, over their own `default_value`. |
| `submits` | `bool` | `true` | Whether a valid form submits, as `submitted`. False only checks the fields. |
| `cancels` | `bool` | `false` | Whether Escape cancels the form, as `canceled`. Without it, Escape is left to the app. |
| `disabled` | `bool` | `false` | Whether every field is disabled: Tab skips them, they take no edits, and the form won't submit. |

It doesn't take the shared `auto_focus`, `tab_index`.
<!-- end -->

`FormField`:

<!-- fields: FormField -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `name` | `view str` |  | The name its value has in the form's values. |
| `label` | `Option<view str>` | `.None` | Drawn above the field. |
| `kind` | `FormFieldKind` | `.Text` | One line, or several. |
| `default_value` | `view str` | `""` | Its text before anyone edits it. |
| `placeholder` | `view str` | `""` | Drawn dimmed while the field is empty. |
| `description` | `view str` | `""` | Drawn under the field while it has no error. |
| `required` | `bool` | `false` | Whether an empty value is invalid. |
| `read_only` | `bool` | `false` | Prevents edits. Tab skips it unless `selectable` is true. |
| `selectable` | `bool` | `false` | Lets the user select and copy text in this field. |
| `disabled` | `bool` | `false` | Whether it takes no keys and Tab skips it. Its text is drawn dimmed. |
| `max_length` | `Option<i64>` | `.None` | The longest text it takes, in UTF-16 code units: a Chinese character is 1, most emoji are 2. Later characters are dropped whole. |
| `rows` | `i64` | `3` | How many rows a textarea takes. |
| `agent` | `Privacy` | `.Open` | What agents see of this field. The stricter of this and the form's own setting wins. |
| `validate` | `Option<fn(view str, [FormValue]) -> Option<str>>` | `.None` | Checks the value, given with every other one: an error message, or none. Called at submit, and on a change after an error. |
<!-- end -->

`FormFieldKind`:

<!-- cases: FormFieldKind -->
| Case | Meaning |
| --- | --- |
| `.Text` | One line of text. Enter submits the form from it. |
| `.Textarea` | Several lines. Ctrl+Enter submits the form from it. |
<!-- end -->

`validate` is a stored function, so it can't capture. It's given the field's value and all the others:

```blood
fn same_password(value: view str, all: [btui.FormValue]) -> Option<str> {
    for field in all {
        if field.name == "password" && field.value != value { return .Some("The passwords differ") }
    }
    .None
}

fn fields() -> Vec<btui.FormField> {
    [
        btui.FormField { name: "password", label: .Some("Password"), agent: .Secret },
        btui.FormField { name: "again", label: .Some("Again"), agent: .Secret, validate: .Some(same_password) },
    ]
}
```

A form doesn't hide what's typed, so a password shows on the screen. `agent: .Secret` hides it from
agents only.

### Form events

<!-- fields: FormEvents -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `changed` | `Option<Change<Vec<FormValue>>>` | `.None` | A field's value changed: every value, in field order. Reasons: the field's own, such as `input-change`, or `imperative`. |
| `submitted` | `Option<FormSubmit>` | `.None` | Every field was valid when the form was submitted. |
| `canceled` | `Option<FormCancel>` | `.None` | Escape, a program or an agent canceled a form with `cancels`. |
<!-- end -->

A `FormValue` is a field's name and its value:

<!-- fields: FormValue -->
| Field | Type |
| --- | --- |
| `name` | `str` |
| `value` | `str` |
<!-- end -->

`FormSubmit`:

<!-- fields: FormSubmit -->
| Field | Type | Meaning |
| --- | --- | --- |
| `values` | `Vec<FormValue>` |  |
| `key` | `Option<Key>` | The key that submitted it. None when an agent or the program did. |
<!-- end -->

`FormCancel`:

<!-- fields: FormCancel -->
| Field | Type | Meaning |
| --- | --- | --- |
| `key` | `Option<Key>` | The Escape that canceled it. None when an agent or the program did. |
<!-- end -->

### Form parts and methods

There's no function in lower case: use `Form.root` with `content`. `content` is the one part, and
the handle is a `Form`. Each field is an `Input` or a `Textarea` with the id of the form, a colon and
its name, so the first field above has the focus id `profile:name/field`.

<!-- functions: Form -->
- `Form.root(mut f: Frame, props: FormProps, body: (mut Frame, Form) -> ()) -> FormEvents`<br>Starts a form whose parts `body` draws.
- `Form.values(form: Form, mut f: Frame) -> Vec<FormValue>`<br>Every value, in field order.
- `Form.value(form: Form, mut f: Frame, name: view str) -> str`<br>The value of a field.
- `Form.error(form: Form, mut f: Frame, name: view str) -> Option<str>`<br>A field's error, or none.
- `Form.errors(form: Form, mut f: Frame) -> Vec<FormValue>`<br>Every error by its field's name, in field order.
- `Form.has_editable(form: Form) -> bool`<br>Whether the form has a field that accepts edits.
- `Form.set_value(form: Form, mut f: Frame, name: view str, value: view str) -> bool`<br>Sets a field's value, cut to its `max_length`. False when there's no such field, it can't be edited, or the change was canceled.
- `Form.change(form: Form, mut f: Frame, name: view str, change: Change<str>) -> bool`<br>Takes the change a field reported, and clears its error once the value is valid again. A change the form can't take is canceled, and so is one that the app cancels on the form.
- `Form.submit(form: Form, mut f: Frame) -> bool`<br>Submits the form, as Enter in a field does. True when it handled it, valid or not. False when it's disabled, or it's valid and has no `submits`.
- `Form.submit_by(form: Form, mut f: Frame, move key: Option<Key>) -> bool`<br>Submits the form for a key a field heard.
- `Form.cancel(form: Form, mut f: Frame) -> bool`<br>Cancels the form, as Escape does. False without `cancels`.
- `Form.cancel_by(form: Form, mut f: Frame, move key: Option<Key>) -> bool`<br>Cancels the form for a key a field heard.
- `Form.hear_key(form: Form, mut f: Frame, key: Key) -> bool`<br>What Escape and Enter do in the form, for a key a field left alone. True when it took the key.
- `Form.content(form: Form, mut f: Frame, rect: Rect)`<br>The fields, each with its label above it and its message under it.
- `Form.content_with(form: Form, mut f: Frame, rect: Rect, draw: (mut Frame, FormSlot) -> ())`<br>The labels, with each field drawn by `draw`: it draws the field and its message where the slot says, and gives what the field heard to `change`, `submit_by` and `hear_key`. The form itself takes the focus when none of its fields can.
<!-- end -->

### Form slots

`content_with` gives its body a `FormSlot` for each field, to draw it as something else.

<!-- fields: FormSlot -->
| Field | Type | Meaning |
| --- | --- | --- |
| `field` | `FormField` | The field itself. |
| `id` | `view str` | The id to draw it under: the form focuses `id/field` when its value is invalid. |
| `label` | `view str` | What agents call it: its label, or its name. |
| `rect` | `Rect` | Where the field goes. |
| `message` | `Rect` | Where its error or its description goes. It has no rows when there is neither, or no room. |
| `value` | `view str` | Its text now. |
| `error` | `view str` | Why the value is invalid, or "". |
| `disabled` | `bool` |  |
| `focusable` | `bool` |  |
| `agent` | `Privacy` |  |
<!-- end -->

## ScrollArea

Content taller than its view.

<!-- blood
struct App { log: Vec<str> }
-->
```blood view
let rect = f.rect
let _ = btui.scroll_area(mut f, rect, id: "log", lines: app.log, stick_to_end: true)
```

### ScrollArea keys and mouse

| Key | What it does |
| --- | --- |
| Up, Down, Ctrl+P, Ctrl+N | One row |
| Page Up, Page Down | One row less than the view's height |
| Space | As Page Down |
| Home, End | To the start or the end |

The wheel scrolls `wheel_rows` rows. At an end it goes on to what's around the area. The bar on the
right shows where the view is. It can't be dragged.

With `selectable`, a drag selects text, Shift with a key that moves extends it, and Ctrl+Insert or the
terminal's copy key copies it. Only text drawn from `lines` can be selected.

Lines are cut at the edge. Wrap them first with [`wrap`](text.md#wrap-and-cut).

### ScrollArea options

<!-- fields: ScrollAreaProps -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `lines` | `[str]` | `[]` | The lines, drawn by `viewport`. |
| `selectable` | `bool` | `false` | Lets the user select and copy text drawn from `lines`. |
| `total` | `Option<i64>` | `.None` | How many rows the content has, when a body draws it: the number of lines unless it's set. |
| `scrollbar` | `bool` | `true` | Whether a bar on the right shows where the view is. |
| `offset` | `Option<i64>` | `.None` | The first row in view, controlled. |
| `default_offset` | `i64` | `0` | The row it starts at. |
| `anchor` | `ScrollAnchor` | `.Top` | What the view keeps in place as its content changes: the first row, or with `.End` the distance from the last row, so a log stays where it was read while rows arrive above it. |
| `stick_to_end` | `bool` | `false` | Keeps the end in view as more arrives, while it's scrolled to the end: a log's or a chat's. Scrolling up stops it until the view is back at the end. |
| `wheel_rows` | `Option<i64>` | `.None` | Rows a wheel report scrolls it. The app's `wheel_rows` unless it's set. |
| `wheel_as_arrows` | `bool` | `false` | Turns the wheel into the arrow keys for this view, one row a report. |
| `disabled` | `bool` | `false` | Whether it leaves keys, clicks and the wheel alone. |
<!-- end -->

### ScrollArea events

<!-- fields: ScrollAreaEvents -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `offset_changed` | `Option<Change<i64>>` | `.None` | Reasons: `keyboard`, `wheel`, `imperative` or `follow`. |
<!-- end -->

### ScrollArea parts and methods

The one part is `viewport`. The handle is a `ScrollArea`. A body draws content that isn't plain lines:
set `total` to its height, and draw from `offset`.

<!-- blood
struct App { names: Vec<str> }
-->
```blood view
let rect = f.rect
let total = app.names.len().to_i64()
let _ = btui.ScrollArea.root(mut f, id: "names", total: .Some(total)) { mut f, area =>
    area.viewport_with(mut f, rect) { mut f, part =>
        let first = area.offset(mut f)
        for row in 0..std.num.min(part.rect.rows, total - first) {
            let name: view str = app.names[(first + row).to_u64()]
            f.text_in(part.rect, part.rect.x, part.rect.y + row, name, bold: row == 0)
        }
    }
}
```

<!-- functions: scroll_area, ScrollArea -->
- `scroll_area(mut f: Frame, rect: Rect, props: ScrollAreaProps) -> ScrollAreaEvents`<br>Draws lines in `rect`, scrolled.
- `ScrollArea.root(mut f: Frame, props: ScrollAreaProps, body: (mut Frame, ScrollArea) -> ()) -> ScrollAreaEvents`<br>Starts a scroll area whose parts `body` draws.
- `ScrollArea.total(area: ScrollArea) -> i64`<br>How many rows the content has.
- `ScrollArea.offset(area: ScrollArea, mut f: Frame) -> i64`<br>The first row in view.
- `ScrollArea.scroll_to(area: ScrollArea, mut f: Frame, offset: i64) -> bool`<br>Scrolls so `offset` is the first row in view. False when the view didn't move.
- `ScrollArea.scroll_to_end(area: ScrollArea, mut f: Frame) -> bool`<br>Scrolls to the end: the newest line of a log.
- `ScrollArea.scroll_to_start(area: ScrollArea, mut f: Frame) -> bool`<br>Scrolls to the first row.
- `ScrollArea.is_at_start(area: ScrollArea, mut f: Frame) -> bool`<br>Whether the first row is in view.
- `ScrollArea.is_at_end(area: ScrollArea, mut f: Frame) -> bool`<br>Whether the last row is in view.
- `ScrollArea.has_selection(area: ScrollArea, mut f: Frame) -> bool`<br>Whether there's text to copy, without reading it.
- `ScrollArea.selected_text(area: ScrollArea, mut f: Frame) -> str`<br>The selected text, with a newline between lines, or "" when there's no selection.
- `ScrollArea.scroll(area: ScrollArea, mut f: Frame, key: Key) -> bool`<br>What a key does to the view, as `viewport` does with it. True when it took the key.
- `ScrollArea.viewport(area: ScrollArea, mut f: Frame, rect: Rect)`<br>The part that scrolls, drawn as the lines.
- `ScrollArea.viewport_with(area: ScrollArea, mut f: Frame, rect: Rect, body: (mut Frame, Part) -> ())`<br>The part that scrolls, drawn by `body` in the part's rect, which leaves the bar's column out. `offset` is the first row to draw.
<!-- end -->

## Dialog

A box over everything else.

<!-- blood
struct App { asking: bool = true }
-->
```blood view
let box = btui.center(f.rect, 30, 5)
let dialog = btui.Dialog.root(mut f, id: "quit", open: .Some(app.asking), title: "Quit?") { mut f, dialog =>
    dialog.content(mut f, box) { mut f, part =>
        let row = btui.Rect { rows: 1, ..part.rect }
        if btui.button(mut f, row, id: "yes", label: "Yes").pressed { f.stop() }
    }
}
if dialog.open_changed is .Some(change) { app.asking = change.value }
```

### Dialog keys and mouse

While it's open, Tab and Shift+Tab move between its own parts, and no key or click reaches anything
behind it, the app's own keys included. Escape closes it. A click outside does nothing. When it
closes, the focus goes back to where it was.

### Dialog options

<!-- fields: DialogProps -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `open` | `Option<bool>` | `.None` | Whether it's open, controlled. |
| `default_open` | `bool` | `false` | Whether it starts open. |
| `title` | `view str` | `""` | Drawn in its border. |
| `keys` | `bool` | `false` | Whether its content hears each key while it's open, before its parts and before Tab moves the focus: ask with `f.first_key(part)` in the body, and call `f.take_event()` for a key it handled. Escape closes the dialog unless the body took it. |
| `dismissible` | `bool` | `true` | Whether Escape closes it. |
| `disabled` | `bool` | `false` | Whether the parts in it take no keys or clicks. Escape still closes it. |

It doesn't take the shared `auto_focus`, `tab_index`, `focusable`.
<!-- end -->

### Dialog events

<!-- fields: DialogEvents -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `open_changed` | `Option<Change<bool>>` | `.None` | It opened or closed. Reasons: `escape-key` or `imperative`. |
<!-- end -->

### Dialog parts and methods

There's no function in lower case. `content` is the one part, and its body draws what's inside the
border. It isn't run while the dialog is closed. The handle is a `Dialog`.

Draw the dialog last, so it covers the rest. For a menu or a popover, see
[Popup](behaviors.md#popup).

<!-- functions: Dialog -->
- `Dialog.root(mut f: Frame, props: DialogProps, body: (mut Frame, Dialog) -> ()) -> DialogEvents`<br>Starts a dialog. `body` draws its `content` with a rect and a body of its own.
- `Dialog.is_open(dialog: Dialog, mut f: Frame) -> bool`<br>Whether it's open now.
- `Dialog.set_open(dialog: Dialog, mut f: Frame, open: bool) -> bool`<br>Opens or closes it. False when its owner canceled the change.
- `Dialog.content(dialog: Dialog, mut f: Frame, rect: Rect, body: (mut Frame, Part) -> ())`<br>The box and what's in it, while the dialog is open. `body` gets the part, whose `rect` is the one left inside the border.
<!-- end -->
