# Primitives

What a component is made of: a root, parts that hear events, and values that report changes. The
built-in components use nothing else.

## Write a component

A rating of one to five stars, moved with the arrows or a click:

```blood
struct RatingState { value: btui.Value<i64> }

/// Draws a rating, and returns its change in this run of the view.
fn rating(mut f: btui.Frame, rect: btui.Rect, value: Option<i64>, props: btui.RootProps) -> Option<btui.Change<i64>> {
    let root = f.open_root("rating", props)
    let state = f.take_state(root) { => RatingState { value: btui.Value.new<i64>(0) } }
    let now = value ?? state.value.stored
    let part = f.open_part(root, rect, name: "content", focusable: !root.disabled, keys: true, mouse: true)
    let next = now
    let reason = "list-navigation"
    match part.hears {
        .Keys => {
            let key = f.event_key()
            if key.name is .Left { next = now - 1 }
            if key.name is .Right { next = now + 1 }
        }
        .Mouse => if f.event_mouse() is .Some(mouse) && mouse.action is .Press && mouse.button is .Left {
            next = mouse.x - rect.x + 1
            reason = "item-press"
        }
        _ => {}
    }
    next = std.num.clamp(next, 0, 5)
    if next != now {
        f.take_event()
        let _ = f.set_value(root, mut state.value, next, name: "value", reason: reason, controlled: value is .Some(_))
    }
    let shown = value ?? state.value.stored
    let theme = f.theme_of(root)
    let style = if part.focused { theme.highlight } else { theme.primary }
    for star in 0i64..5 { f.text_in(rect, rect.x + star, rect.y, if star < shown { "*" } else { "." }, style) }
    let change = state.value.take_change()
    f.put_state(root, state)
    part.close(mut f)
    change
}
```

```blood test more
let app = btui.test_app(0i64, { mut stars, mut f =>
    let rect = f.rect
    if rating(mut f, rect, .None, .{}) is .Some(change) { stars = change.value }
}, columns: 5, rows: 1, mouse: .Clicks)
app.press("right")
app.press("right")
assert app.screen() == ["**..."]
app.click(3, 0)
assert app.state() == 4
```

In order:

1. `open_root` starts the component and gives it its id.
2. `take_state` takes out what it keeps between frames.
3. `open_part` starts a part in a rect and says what it takes. `part.hears` is the event to handle in
   this run of the view.
4. The part handles the event, calls `take_event`, and draws.
5. `take_change` gets the change to return, `put_state` puts the state back, and `close` ends the part.

The view runs once for each part that hears an event, and again to draw. Events come from the inside
out: the focused part first, then the parts around it, then the app. The first to call `take_event`
ends that.

## Root

`open_root` takes [`RootProps`](components.md#shared-options): the id, the focus settings, `look` and
the rest.

<!-- fields: Root -->
| Field | Type | Meaning |
| --- | --- | --- |
| `fresh` | `bool` | Whether it wasn't drawn in the last frame, so its state starts over. |
| `style` | `Style` | The style its parts draw with over their own, with the surface under it when it's raised. |
| `raised` | `bool` | Whether it's drawn on the theme's `surface`: a raised component, in an app that has one, with no background of its own. |
| `focus_within` | `bool` | Whether one of its parts has the focus. |
| `disabled` | `bool` |  |
| `focusable` | `bool` |  |
| `privacy` | `Privacy` |  |
<!-- end -->

<!-- functions: Frame.open_root, Frame.id_of, Frame.theme_of, Frame.glyphs_of, Frame.spacing_of, Frame.resting -->
- `Frame.open_root(mut f: Frame, name: view str, props: RootProps, raised: bool = false) -> Root`<br>Starts drawing a component, `name` being the id it takes when `props` give none. `raised` draws it on the theme's surface when there is one: a field or a button. A component left out of one frame starts over the next time it's drawn.
- `Frame.id_of(f: Frame, root: Root) -> view str`<br>A component's id: its own, or the one it was given for having none.
- `Frame.theme_of(f: Frame, root: Root) -> Theme`<br>The theme a component draws with: the app's, with the instance's over it.
- `Frame.glyphs_of(f: Frame, root: Root) -> view Glyphs`<br>The glyphs a component draws with.
- `Frame.spacing_of(f: Frame, root: Root) -> Spacing`<br>The spacing a component draws with.
- `Frame.resting(mut f: Frame, root: Root, instance: Style, style: Style) -> Style`<br>A row's style while its list doesn't have the focus: on the surface when it's the row the keys will come back to, in a theme with a surface and an instance with no background. The row's own style stays over the surface's.
<!-- end -->

## Part

A part is a rect that can take the focus and hear events. Its focus id is the component's id, a slash
and its name: `rating/content`.

<!-- functions: Frame.open_part, Part, Frame.part_focused -->
- `Frame.open_part(mut f: Frame, root: Root, asked: Rect, options: PartOptions) -> Part`<br>Starts drawing a part of a component in `rect`.
- `Part.close(part: Part, mut f: Frame)`<br>Ends a part: what's drawn next is beside it, not in it.
- `Frame.part_focused(f: Frame, root: Root, name: view str) -> bool`<br>Whether a part of the component has the focus, before it's opened: what its style can need.
<!-- end -->

`PartOptions`:

<!-- fields: PartOptions -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `name` | `view str` |  | What it's called in its component: the id it takes the focus by is `id/name`. |
| `focusable` | `bool` | `false` | Takes keys while focused; Tab moves the focus between such parts. |
| `keys` | `bool` | `false` | Hears `Hear.Keys`: while it's focused, or for a part inside it that left a key alone. |
| `style` | `Style` | `.{}` | What it draws with, under the root's `style`. |
| `disabled` | `bool` | `false` | Skips it in Tab order and in `focus`, and leaves it without clicks. |
| `accepts_tab` | `bool` | `false` | Takes Tab itself while focused: Tab reaches its keys before the focus moves. |
| `press` | `bool` | `false` | Hears `Hear.Press`: a click on an item. |
| `mouse` | `bool` | `false` | Hears `Hear.Mouse`: any mouse report over it, after a click has given it the focus. |
| `wheel` | `bool` | `false` | Hears `Hear.Wheel`: a wheel report over it. Left alone, it goes to the part drawn under it, then the ones around it. |
| `layer` | `Option<LayerOptions>` | `.None` | While it's drawn, a layer over what's behind it. |
| `fill` | `bool` | `false` | Whether a raised component fills this part's rect with the surface before it draws. |
<!-- end -->

`Part`:

<!-- fields: Part -->
| Field | Type | Meaning |
| --- | --- | --- |
| `root` | `Root` |  |
| `rect` | `Rect` |  |
| `style` | `Style` | The style its part gives it now, with the root's `style` over it. |
| `focused` | `bool` | Whether it has the focus. |
| `hears` | `Hear` | What it's asked to handle in this run of the view. Call `f.take_event()` when it did. |
<!-- end -->

Two parts can share a name when they don't take the focus, as the items of a list do.

## Hear

A part hears only what its options ask for.

<!-- cases: Hear -->
| Case | Meaning |
| --- | --- |
| `.Nothing` | The part is only drawn. |
| `.Keys` | A key: the part has the focus, or nothing it holds took the key. |
| `.KeysFirst` | A key before the focused part gets it, for the layer on top. |
| `.Escape` | Escape, for the layer on top, after its own keys left it alone. |
| `.OutsidePress` | A press outside the layer on top. |
| `.Press` | A click on an item, or Enter where the component says so. |
| `.Mouse` | A mouse report over the part. |
| `.Wheel` | A wheel report over the part. |
| `.Capture` | A drag, move or release while the part captures the pointer. |
| `.CaptureEnd` | The capture ended without a release. |
| `.App` | A key nothing took, for the view itself: `f.unhandled_key`. |
| `.CaptureStart` | A capture asked for while another held the pointer is in force now, once that one heard its end. The key is still the press that asked. |
<!-- end -->

<!-- functions: Frame.event_key, Frame.first_key, Frame.event_mouse, Frame.take_event -->
- `Frame.event_key(f: Frame) -> Key`<br>The key being delivered to the part that hears it.
- `Frame.first_key(f: Frame, part: Part) -> Option<Key>`<br>The key a part with `keys_first` hears before the parts inside it.
- `Frame.event_mouse(f: Frame) -> Option<Mouse>`<br>The mouse report being delivered, when the key is one.
- `Frame.take_event(mut f: Frame)`<br>Says the part handled what it heard: nothing else gets it.
<!-- end -->

A key nobody takes goes on to the parts around, then to the app as `f.unhandled_key`. See [Keys and the mouse](app.md#keys-and-the-mouse).

## State

```blood
struct Counter { count: i64 }

fn count_draws(mut f: btui.Frame, root: btui.Root) -> i64 {
    let state = f.take_state(root) { => Counter { count: 0 } }
    state.count += 1
    let count = state.count
    f.put_state(root, state)
    count
}
```

A component keeps one state, of any type. It lives as long as the component is drawn in every frame.
Take it out, change it, put it back. Put it back before running a body that can draw the same
component, because it can be out only once.

<!-- functions: Frame.take_state, Frame.put_state, Frame.keep_undo -->
- `Frame.take_state<T: std.Storable + std.Clone>(mut f: Frame, root: Root, first: () -> T) -> T`<br>Takes a component's state to work on, making it with `first` when the component starts over. Give it back with `put_state` before drawing anything that can reach the same component, such as a body: it can only be out once.
- `Frame.put_state<T: std.Storable>(mut f: Frame, root: Root, move state: T)`<br>Gives back the state `take_state` took.
- `Frame.keep_undo<T: std.Storable + std.Clone>(mut f: Frame, root: Root, state: T)`<br>Keeps a component's state as it is now, for an app that cancels what the event does. A component that the event isn't for, such as a form around the field that has the focus, calls it before it changes: `take_state` does it for the one the event is for.
<!-- end -->

## Values and changes

A `Value` is state the app may control. Give `get` the prop: it returns the prop's value when there is
one and the stored value when there isn't. `set_value` changes it, and the change waits in the `Value`
until the component returns it.

<!-- fields: Value -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `stored` | `T` |  | The value it keeps itself. |
| `change` | `Option<Change<T>>` | `.None` | The last change, until its owner takes it. |
<!-- end -->

<!-- functions: Value, Frame.set_value -->
- `Value.new<T>(move initial: T) -> Value<T>`<br>A value that starts as `initial`.
- `Value.get<T>(v: Value<T>, given: Option<view T>) -> view T`<br>The value in force: the prop's, or the one kept.
- `Value.take_change<T: std.Storable>(mut v: Value<T>) -> Option<Change<T>>`<br>Takes the change the last event made, for the component to return.
- `Frame.set_value<T: std.Clone + Eq + AgentReadable>(mut f: Frame, root: Root, mut v: Value<T>, move next: T, cause: Cause) -> bool`<br>Changes a component's value and tells its owner. The value is stored unless a prop controls it. False when the owner canceled this change.
<!-- end -->

The options of `set_value` are a `Cause`:

<!-- fields: Cause -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `name` | `view str` |  | Which of the component's values: `value`, `open`, `highlighted`... |
| `reason` | `view str` |  | Why, as `Change.reason` gives it. |
| `by_key` | `bool` | `true` | Whether the key being delivered caused it. |
| `controlled` | `bool` | `false` | Whether a prop gives the value: the component then keeps what it had. |
<!-- end -->

`Change` and `ChangeSource` are on [Changes](components.md#changes).

A type a `Value` holds needs `Eq` and `AgentReadable`, and must be one Blood can copy with `clone`. `str`, `bool`, `i64`, `f64` and
`Vec<str>` have them all. For a type of your own:

```blood
@derive(Eq)
struct Span { start: i64, end: i64 }

impl btui.AgentReadable for Span {
    fn agent_value(value: Span) -> btui.AgentValue { .Text("${value.start}-${value.end}") }
}
```

### Commit

A slider changes at each step of a drag. A `Commit` is for the one value it ends on. It can't be
canceled.

<!-- functions: Frame.commit -->
- `Frame.commit<T>(f: Frame, move value: T, reason: view str, by_key: bool = true) -> Commit<T>`<br>A value that settled, for a component to return.
<!-- end -->

<!-- fields: Commit -->
| Field | Type | Meaning |
| --- | --- | --- |
| `value` | `T` |  |
| `reason` | `str` | `pointer-release`, `keyboard-step`... |
| `source` | `ChangeSource` |  |
| `key` | `Option<Key>` |  |
<!-- end -->

## Layers

```blood
fn notice(mut f: btui.Frame, rect: btui.Rect, text: view str) -> bool {
    let root = f.open_root("notice", .{})
    let layer = btui.LayerOptions { escape: true, outside_press: true }
    let part = f.open_part(root, rect, name: "content", focusable: true, layer: .Some(layer))
    let closes = part.hears is .Escape | .OutsidePress
    if closes { f.take_event() }
    f.text_in(rect, rect.x, rect.y, text)
    part.close(mut f)
    closes
}
```

A part with a `layer` is over what was drawn before it. While it's modal, only the parts inside it
take keys, clicks and the focus. The layer lasts as long as the part is drawn. [`Dismiss`](behaviors.md#dismiss)
and [`Popup`](behaviors.md#popup) make these options for you.

<!-- fields: LayerOptions -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `modal` | `bool` | `true` | Whether it blocks keys, clicks, and the focus behind it. |
| `initial_focus` | `view str` | `""` | The part or component id to focus when it opens, over `auto_focus` and the first part. |
| `final_focus` | `view str` | `""` | The part or component id to focus when it closes, over the part that had it before. |
| `restore_focus` | `bool` | `true` | Whether the focus goes back to where it was when it closes. |
| `also` | `Option<Rect>` | `.None` | More cells that count as on it: an anchor's, for a menu and its trigger. |
| `keys_first` | `bool` | `false` | Whether it hears each key before the focused part, Tab included, as `Hear.KeysFirst`. |
| `escape` | `bool` | `false` | Whether it hears Escape once the focused part left it alone. |
| `outside_press` | `bool` | `false` | Whether it hears a press outside it. |
<!-- end -->

## Pointer capture

```blood
struct BarState { x: i64 }

fn bar(mut f: btui.Frame, rect: btui.Rect) {
    let root = f.open_root("bar", .{})
    let part = f.open_part(root, rect, name: "content", mouse: true)
    let state = f.take_state(root) { => BarState { x: 0 } }
    if f.event_mouse() is .Some(mouse) {
        if part.hears is .Mouse && mouse.action is .Press && mouse.button is .Left { f.capture_pointer(part) }
        if part.hears is .Mouse | .Capture {
            state.x = mouse.x
            f.take_event()
        }
    }
    f.text(state.x, rect.y, "|")
    f.put_state(root, state)
    part.close(mut f)
}
```

A capture gives a part every mouse report until the button is released, wherever the pointer goes.
[`Drag`](behaviors.md#drag) uses one, and handles how it ends.

<!-- functions: Frame.capture_pointer, Frame.release_pointer, Frame.has_capture, Frame.captured, Frame.capture_serial, Frame.holds_capture, Frame.release_capture -->
- `Frame.capture_pointer(mut f: Frame, part: Part, options: CaptureOptions = .{})`<br>Takes every drag, move and release report from this press until the button is released, wherever the pointer goes: a one-row track or one-column divider keeps dragging outside it. The part hears them as `Hear.Capture`; the capture ends after the release reaches it. Losing the terminal's focus ends it with `Hear.CaptureEnd`, and so does Escape with `cancel_on_escape`. Starting a capture ends the one in force first, and gives way to a capture that starts: the part then hears `Hear.CaptureStart` once it has the pointer, or nothing.
- `Frame.release_pointer(mut f: Frame)`<br>Stops the pointer capture without telling the part that has it.
- `Frame.has_capture(f: Frame) -> bool`<br>Whether a part has the pointer now.
- `Frame.captured(f: Frame) -> i64`<br>The `token` of the capture whose event is being delivered.
- `Frame.capture_serial(f: Frame) -> u64`<br>The number of the capture asked for last, to tell it from a later one with `holds_capture` and `release_capture`.
- `Frame.holds_capture(f: Frame, serial: u64) -> bool`<br>Whether the capture with this number has the pointer now.
- `Frame.release_capture(mut f: Frame, serial: u64)`<br>Stops one capture, in force or still waiting, and leaves any other alone.
<!-- end -->

<!-- fields: CaptureOptions -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `cancel_on_escape` | `bool` | `false` | Escape ends it first: a dialog behind it and the app never see the key. |
| `button` | `Option<MouseButton>` | `.None` | The button whose release ends it. Any release does unless set. |
| `token` | `i64` | `0` | The component's own number for what it drags, given back as `f.captured()`. |
<!-- end -->

## Agents

A component tells agents what it is and which actions it takes, and answers their calls:

```blood
struct LampState { on: btui.Value<bool> }

fn lamp(mut f: btui.Frame, rect: btui.Rect, props: btui.RootProps) {
    let root = f.open_root("lamp", props)
    let state = f.take_state(root) { => LampState { on: btui.Value.new(false) } }
    if f.describes(root) {
        f.describe(root, "lamp", props.label, state: [btui.state_flag("on", state.on.stored)], actions: ["toggle"])
    }
    if f.call_for(root) is .Some(call) && call.action == "toggle" {
        let next = !state.on.stored
        let _ = f.set_value(root, mut state.on, next, name: "on", reason: "imperative", by_key: false)
        f.answer_call("")
    }
    f.text_in(rect, rect.x, rect.y, if state.on.stored { "on" } else { "off" })
    f.put_state(root, state)
}
```

`describes` is false when no agent is attached, so the description costs nothing then.

<!-- functions: Frame.describes, Frame.describe, Frame.call_for, Frame.answer_call, state_flag, state_text, state_number -->
- `Frame.describes(f: Frame, root: Root) -> bool`<br>Whether agents want to know what's drawn, in this run of the view.
- `Frame.describe(mut f: Frame, root: Root, component: view str, label: view str, move description: AgentDescription)`<br>Tells an agent about a component: what it is, its label, and how it is now.
- `Frame.call_for(f: Frame, root: Root) -> Option<AgentCall>`<br>The action an agent calls on this component in this run of the view. Answer it with `answer_call`.
- `Frame.answer_call(mut f: Frame, answer: view str)`<br>Answers an agent's call: `""` when the action ran, or why it didn't.
- `state_flag(name: view str, value: bool) -> AgentState`<br>A flag in a component's `AgentDescription.state`.
- `state_text(name: view str, value: view str) -> AgentState`<br>Text in a component's `AgentDescription.state`.
- `state_number(name: view str, value: f64) -> AgentState`<br>A number in a component's `AgentDescription.state`.
<!-- end -->

`AgentDescription`:

<!-- fields: AgentDescription -->
| Field | Type | Default |
| --- | --- | --- |
| `state` | `Vec<AgentState>` | `[]` |
| `items` | `Vec<AgentItem>` | `[]` |
| `actions` | `Vec<str>` | `[]` |
<!-- end -->

`AgentState`:

<!-- fields: AgentState -->
| Field | Type |
| --- | --- |
| `name` | `str` |
| `value` | `AgentValue` |
<!-- end -->

`AgentItem`:

<!-- fields: AgentItem -->
| Field | Type | Meaning |
| --- | --- | --- |
| `value` | `str` | What an agent calls it by. |
| `label` | `str` | What the user sees. |
<!-- end -->

`AgentValue`:

<!-- cases: AgentValue -->
`.Text(str)`, `.Number(f64)`, `.Flag(bool)`, `.List(Vec<str>)`
<!-- end -->

`AgentCall`:

<!-- fields: AgentCall -->
| Field | Type | Meaning |
| --- | --- | --- |
| `action` | `str` | Which action: `press`, `setValue`... |
| `args` | `Vec<str>` | What the agent passed with it. |
<!-- end -->

`AgentEntry`:

<!-- fields: AgentEntry -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `component_id` | `str` |  |  |
| `component` | `str` |  |  |
| `label` | `str` |  |  |
| `secret` | `bool` |  | Whether its values are hidden from agents. |
| `description` | `AgentDescription` | `.{}` |  |
<!-- end -->

`AgentChange`:

<!-- fields: AgentChange -->
| Field | Type | Meaning |
| --- | --- | --- |
| `component_id` | `str` |  |
| `name` | `str` | Which of its values: `value`, `open`, `highlighted`... |
| `value` | `AgentValue` |  |
<!-- end -->

`AgentAction`:

<!-- fields: AgentAction -->
| Field | Type |
| --- | --- |
| `component_id` | `str` |
| `component` | `str` |
| `label` | `str` |
| `action` | `str` |
| `args` | `Vec<str>` |
<!-- end -->
