# Behaviors

The logic the components are made of, for a component of your own.

- Lists: [Collection](#collection), [Navigation](#navigation), [GridNavigation](#gridnavigation),
  [Typeahead](#typeahead), [Selection](#selection), [List](#list),
  [TreeCollection](#treecollection)
- Views and values: [Scroll](#scroll), [Range](#range)
- Text: [Text editing](#text-editing), [InputHistory](#inputhistory)
- The pointer: [Press](#press), [Drag](#drag), [Resize](#resize)
- Layers: [Dismiss](#dismiss), [Popup](#popup), [Position](#position), [FocusTrap](#focustrap)

A behavior handles keys, the mouse and state. It draws nothing. There are three kinds:

- Functions, such as `edit_text`, that take a value and return one.
- Structs made from the props in each run of the view, such as `Navigation`, `Dismiss` and `Press`.
- Structs with state, such as `List`, `Scroll`, `Popup` and `Drag`. Keep them in the component's state
  with [`take_state`](primitives.md#state), and give them their options with each call.

The ones that take a `Frame` and a `Root` report changes through a
[`Value`](primitives.md#values-and-changes), so an app can control and cancel them. If a built-in
component is close to what you need, start with its parts instead: see
[Parts](components.md#parts).

### Making one

Those that keep state come from `new`, and an app keeps them in its own state:

```blood
struct App {
    letters: btui.Typeahead
    picked: btui.Selection
    volume: btui.Range
    pane: btui.Resize
    divider: btui.Drag
    rows: btui.Collection
    nodes: btui.TreeCollection
    visible: btui.TreeRows
}

fn new_app() -> App {
    App {
        letters: btui.Typeahead.new()
        picked: btui.Selection.new()
        volume: btui.Range.new()
        pane: btui.Resize.new()
        divider: btui.Drag.new()
        rows: btui.Collection.new()
        nodes: btui.TreeCollection.new()
        visible: btui.TreeRows.new()
    }
}

test "a collection finds its items" {
    let app = new_app()
    app.rows.read_items([btui.ListboxItem { value: "a", label: "Ada" }, btui.ListboxItem { value: "b", label: "Bob" }])
    assert app.rows.count() == 2 && app.rows.label_of("b") == "Bob"
}
```

## Collection

A `Collection` turns items, groups and separators into rows to draw. It indexes them, so a lookup by
value doesn't walk the list. The rows can go to a
[`List`](#list), whose keys skip headings and separators.

<!-- functions: Collection -->
- `Collection.new() -> Collection`<br>No rows. Fill it with `read` or `read_items`.
- `Collection.read<T: ListItem>(mut c: Collection, entries: Vec<CollectionEntry<T>>, generation: Option<u64> = .None)`<br>Reads items, groups and separators. With a `generation`, a counter that changes when the entries do, a second read at the same one is skipped: a frame's is enough to read once a frame.
- `Collection.read_items<T: ListItem>(mut c: Collection, items: [T], generation: Option<u64> = .None)`<br>Reads plain items, with no groups or separators.
- `Collection.rows(c: Collection) -> [CollectionRow]`<br>Every drawable row, including group headings and separators, in draw order.
- `Collection.count(c: Collection) -> u64`<br>How many items there are, without group headings or separators.
- `Collection.values(c: Collection) -> view Vec<str>`<br>The item values, in order.
- `Collection.item_at(c: Collection, index: u64) -> Option<view CollectionRow>`<br>The row of the item at an item index.
- `Collection.index_of(c: Collection, value: view str) -> i64`<br>An item's index among items, or -1.
- `Collection.has(c: Collection, value: view str) -> bool`<br>Whether an item has this value.
- `Collection.label_of(c: Collection, value: view str) -> view str from { c, value }`<br>An item's label; the value when it has none, or when it is not in the collection.
- `Collection.label_at(c: Collection, index: u64) -> view str`<br>The label of the item at an item index; empty when there is none.
- `Collection.is_disabled(c: Collection, value: view str) -> bool`<br>Whether an item is disabled; false when it is not in the collection.
- `Collection.is_disabled_at(c: Collection, index: u64) -> bool`<br>Whether the item at an item index is disabled.
- `Collection.first_enabled(c: Collection) -> view str`<br>The first item that is not disabled, or empty when every item is disabled.
- `Collection.row_index_of(c: Collection, value: view str) -> i64`<br>The visual row of an item in `rows`, for scrolling it into view, or -1.
<!-- end -->

`CollectionEntry`:

<!-- cases: CollectionEntry -->
| Case | Meaning |
| --- | --- |
| `.Item(T)` |  |
| `.Group{ label: str, items: Vec<T> }` | A run of items under a heading. |
| `.Separator` | A line between items or groups. |
<!-- end -->

`CollectionItem`:

<!-- fields: CollectionItem -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `value` | `str` |  |  |
| `label` | `str` | `""` | What's drawn, and what typeahead matches; the value when empty. |
| `disabled` | `bool` | `false` |  |
| `keywords` | `Vec<str>` | `[]` | Extra words a search may match, beyond the label. |
<!-- end -->

`CollectionRow`:

<!-- fields: CollectionRow -->
| Field | Type | Meaning |
| --- | --- | --- |
| `kind` | `CollectionRowKind` |  |
| `value` | `str` | The item's value; empty for a group heading or a separator. |
| `label` | `str` | The item's or group's label; empty for a separator. |
| `disabled` | `bool` | Whether the item is disabled; false for a group heading or a separator. |
| `item_index` | `i64` | The item's index among items, or -1 for a group heading or a separator. |
<!-- end -->

`CollectionRowKind`:

<!-- cases: CollectionRowKind -->
`.Item`, `.Group`, `.Separator`
<!-- end -->

### ListItem

The list behaviors take a slice of any type with the trait `ListItem`. `str`, `ListboxItem`,
`TableRow`, `TreeItem`, `TreeRow`, `CollectionItem` and `CollectionRow` have it. For a type of your own:

```blood
struct File { path: str, name: str }

impl btui.ListItem for File {
    fn value(item: File) -> view str { item.path }
    fn label(item: File) -> view str { item.name }
}
```

`value` is what the app stores and must be unique. `label` is what typeahead matches. `disabled` is
false unless the type says otherwise. A disabled item is skipped.

## Navigation

```blood test
let names = ["one", "two", "three"]
let down = btui.Key { name: .Down }
assert btui.Navigation {}.move_in(names, 0, down) == .Some(1)
assert btui.Navigation { loops: true }.move_in(names, 2, down) == .Some(0)
assert btui.Navigation { orientation: .Horizontal }.move_in(names, 0, down) == .None
```

It answers where a key moves the highlight in a list. Ctrl+P and Ctrl+N work as Up and Down in a
vertical list.

<!-- fields: Navigation -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `loops` | `bool` | `false` | Whether moving past the last item goes to the first, and back. |
| `page` | `i64` | `10` | How many items a page key moves by. |
| `orientation` | `Orientation` | `.Vertical` |  |
<!-- end -->

`Orientation`:

<!-- cases: Orientation -->
`.Vertical`, `.Horizontal`, `.Both`
<!-- end -->

<!-- functions: Navigation, hinted_index -->
- `Navigation.move_index(n: Navigation, count: i64, at: i64, key: Key, is_disabled: i64 -> bool) -> Option<i64>`<br>Where a key moves the highlight from index `at` of `count` items, -1 for none. None when it doesn't move it or when every item is disabled.
- `Navigation.move_in<T: ListItem>(n: Navigation, rows: [T], at: i64, key: Key) -> Option<i64>`<br>Where a key moves the highlight of `rows` from index `at`, -1 for none, past disabled items.
- `hinted_index<T: ListItem>(rows: [T], value: view str, hint: i64) -> i64`<br>The index of the item with this value, or -1. It checks `hint` first, so a steady highlight reads one item instead of the whole list.
<!-- end -->

## GridNavigation

```blood test
let grid = btui.GridNavigation { rows: 3, columns: 4, wrap_row: true }
let at = btui.GridCell { row: 0, column: 3 }
let next = grid.move_from(at, btui.Key { name: .Right }) { row, column => false }
assert next == .Some(btui.GridCell { row: 1, column: 0 })
```

The arrows move one cell, Home and End to the ends of the row, and Ctrl+Home and Ctrl+End to the first
and last cell. The closure says which cells to skip.

<!-- fields: GridNavigation -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `rows` | `i64` |  |  |
| `columns` | `i64` |  |  |
| `loop_rows` | `bool` | `false` | Whether moving past the first or last row wraps. |
| `loop_columns` | `bool` | `false` | Whether moving past the first or last column wraps within its row. |
| `wrap_row` | `bool` | `false` | Whether Left at a row's start and Right at its end move to the row before or after. |
| `page` | `i64` | `10` | Rows the page keys move. |
<!-- end -->

`GridCell`:

<!-- fields: GridCell -->
| Field | Type |
| --- | --- |
| `row` | `i64` |
| `column` | `i64` |
<!-- end -->

<!-- functions: GridNavigation -->
- `GridNavigation.move_from(g: GridNavigation, at: GridCell, key: Key, is_disabled: (i64, i64) -> bool) -> Option<GridCell>`<br>The next cell a key moves to from `at`, past the disabled cells in the direction of travel. None when the key doesn't move it.
<!-- end -->

## Typeahead

It finds an item from the letters typed. A `List` already has one.

<!-- fields: Typeahead -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `timeout` | `f64` | `500.0` | Milliseconds after which a letter starts a new query. |
<!-- end -->

<!-- functions: Typeahead -->
- `Typeahead.new(timeout: f64 = 500.0) -> Typeahead`<br>Nothing typed yet. `timeout` is how many milliseconds apart two letters still make one word.
- `Typeahead.find<T: ListItem>(mut t: Typeahead, rows: [T], at: i64, key: Key, now: f64) -> Option<u64>`<br>The item whose label starts with the typed query, searching from index `at`, -1 for none. None when nothing does, or when the key types nothing. `now` is the time in milliseconds.
- `Typeahead.is_typing(t: Typeahead, now: f64) -> bool`<br>Whether a query of more than one letter is still within the timeout.
- `Typeahead.reset(mut t: Typeahead)`<br>Forgets the query, so the next key starts it.
<!-- end -->

## Selection

The rules for picking one or many items. A `List` already has one.

Each operation returns a `SelectionStep` or nothing. Store its values, then give it to `accept`. A
step that isn't accepted leaves the selection as it was.

`SelectionStep`:

<!-- fields: SelectionStep -->
| Field | Type | Meaning |
| --- | --- | --- |
| `values` | `Vec<str>` | The selection it asks for. |
| `reason` | `str` | Why: `item-press`, `list-navigation`, `select-all` or `imperative`. |
<!-- end -->

`SelectionNow`:

<!-- fields: SelectionNow -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `mode` | `SelectionMode` | `.Multiple` |  |
| `selected` | `view Vec<str>` |  | The selected values. |
| `current` | `view str` | `""` | The value the keys are on, where a range starts when none was chosen before. |
<!-- end -->

`SelectionMode`:

<!-- cases: SelectionMode -->
`.Single`, `.Multiple`
<!-- end -->

<!-- functions: Selection, SelectionMode -->
- `Selection.new() -> Selection`<br>No range started. The selected values stay with their owner.
- `Selection.accept(mut s: Selection, move step: SelectionStep)`<br>Keeps a step its owner took, so the next range starts from it.
- `Selection.select_only<T: ListItem>(s: Selection, rows: [T], value: view str, gesture: Gesture) -> Option<SelectionStep>`<br>Chooses one value and drops the rest. None when it can't be chosen.
- `Selection.clear(s: Selection, gesture: Gesture) -> Option<SelectionStep>`<br>Drops every selected value.
- `Selection.toggle<T: ListItem>(mut s: Selection, rows: [T], now: SelectionNow, value: view str, gesture: Gesture) -> Option<SelectionStep>`<br>Checks a value that is not selected, and unchecks one that is.
- `Selection.extend_to<T: ListItem>(mut s: Selection, rows: [T], now: SelectionNow, value: view str, gesture: Gesture) -> Option<SelectionStep>`<br>Selects the values from the anchor to `value`, with what was selected before the range.
- `Selection.pick<T: ListItem>(mut s: Selection, rows: [T], now: SelectionNow, value: view str, gesture: Gesture) -> Option<SelectionStep>`<br>What a click does: Shift extends, Ctrl toggles, and a plain one chooses one value.
- `Selection.select_all<T: ListItem>(s: Selection, rows: [T], now: SelectionNow, gesture: Gesture) -> Option<SelectionStep>`<br>Selects every value that can be. None in single mode.
- `Selection.toggle_all<T: ListItem>(s: Selection, rows: [T], now: SelectionNow, gesture: Gesture) -> Option<SelectionStep>`<br>Selects every value that can be, or clears the selection when they all are.
- `SelectionMode.text(mode: SelectionMode) -> view str from {}`<br>The mode as an agent reads it: `single` or `multiple`.
<!-- end -->

### Gesture

A `Gesture` says how the user picked an item. An empty one means the program did.

<!-- fields: Gesture -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `by_key` | `bool` | `false` | Whether the key being delivered caused it, mouse reports included. |
| `pointer` | `bool` | `false` | Whether that key is a mouse report. |
| `shift` | `bool` | `false` |  |
| `ctrl` | `bool` | `false` |  |
<!-- end -->

<!-- functions: gesture_of -->
- `gesture_of(key: Key) -> Gesture`<br>The gesture a key or a mouse report makes.
<!-- end -->

## List

A list with a look of its own:

```blood
struct MenuState { list: btui.List }

/// Draws a menu, and returns the value picked in this run of the view.
fn menu(mut f: btui.Frame, rect: btui.Rect, rows: [str], props: btui.RootProps) -> Option<str> {
    let root = f.open_root("menu", props)
    let options = btui.ListOptions { loops: true, disabled: root.disabled }
    let part = f.open_part(root, rect, name: "content", focusable: true, keys: true)
    let state = f.take_state(root) { => MenuState { list: btui.List.new() } }
    if part.hears is .Keys {
        let key = f.event_key()
        if state.list.keys(mut f, root, rows, key, options) { f.take_event() }
    }
    let at = state.list.current(rows, options)
    let first = state.list.settle(rows, rect.rows, options)
    for row in 0..std.num.min(rect.rows, rows.len().to_i64() - first) {
        let mark = if first + row == at { "* " } else { "  " }
        f.text_in(rect, rect.x, rect.y + row, "$mark${rows[(first + row).to_u64()]}", part.style)
    }
    let picked = state.list.value.take_change()
    f.put_state(root, state)
    part.close(mut f)
    if picked is .Some(change) { return .Some(change.value.clone()) }
    .None
}
```

```blood test more
let app = btui.test_app("", { mut picked, mut f =>
    let rect = f.rect
    if menu(mut f, rect, ["open", "save", "quit"], .{}) is .Some(value) { picked = value }
}, columns: 8, rows: 2)
app.press("down")
app.press("down")
app.press("enter")
assert app.screen() == ["  save", "* quit"]
assert app.state() == "quit"
```

A `List` joins navigation, typeahead, scrolling and selection. The calls in a component come in this
order: `keys` and `wheel` when the part hears them, `settle` once for the first row to draw, then
`take_change` on `highlighted`, `value` and `selected_values` for the events to return.

<!-- fields: List -->
| Field | Type | Meaning |
| --- | --- | --- |
| `highlighted` | `Value<str>` | The value the keys are on. |
| `value` | `Value<str>` | The selected value in single mode. |
| `selected_values` | `Value<Vec<str>>` | The selected values in multiple mode. |
<!-- end -->

`ListOptions`:

<!-- fields: ListOptions -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `highlighted` | `Option<view str>` | `.None` | The value the keys are on, controlled. |
| `stands_in` | `Option<view str>` | `.None` | The row the keys are on instead, while the highlighted one isn't among the rows: the branch it's folded in. |
| `value` | `Option<view str>` | `.None` | The selected value in single mode, controlled. |
| `selected_values` | `Option<view Vec<str>>` | `.None` | The selected values, controlled. In single mode the last one counts. |
| `selects` | `bool` | `true` | Whether it selects at all. Without it Enter, Space and clicks pick nothing. |
| `selected_name` | `view str` | `"selectedValues"` | What agents call the selected values when they change in multiple mode. |
| `skips_same` | `bool` | `false` | Whether picking the value that is chosen already in single mode changes nothing. |
| `selection_mode` | `SelectionMode` | `.Single` | Whether it picks one row or many. |
| `activation` | `Activation` | `.Manual` | Whether the selection follows the highlight. |
| `orientation` | `Orientation` | `.Vertical` | Which arrows move it. |
| `loops` | `bool` | `false` | Whether moving past an end goes around. |
| `resting` | `Resting` | `.Chosen` | Where the keys are when nothing enabled is highlighted. |
| `typeahead` | `bool` | `true` | Whether typed letters find rows. |
| `space_selects` | `bool` | `true` | Whether Space picks the highlighted row. |
| `select_all` | `bool` | `true` | Whether Ctrl+A selects every enabled row in multiple mode. |
| `pick_reveals` | `bool` | `false` | Whether Enter and Space scroll back to the row they pick when the wheel moved it out of view. |
| `typing_extends` | `bool` | `true` | Whether a letter typed with Shift extends the range to the row it finds. |
| `multiple_click` | `MultipleClick` | `.Replace` | What a plain click does when many can be picked. |
| `anchor` | `ScrollAnchor` | `.Top` | What the view keeps in place as rows change. |
| `wheel_as_arrows` | `bool` | `false` | Whether the wheel moves the highlight instead of the view. |
| `disabled` | `bool` | `false` | Whether it takes no keys, clicks or wheel. |
<!-- end -->

`Activation`:

<!-- cases: Activation -->
| Case | Meaning |
| --- | --- |
| `.Automatic` | Picks as the keys move. |
| `.Manual` | Waits for Enter or Space. |
<!-- end -->

`Resting`:

<!-- cases: Resting -->
| Case | Meaning |
| --- | --- |
| `.Kept` | The first row, but only while nothing was ever highlighted: a highlight whose row is gone or disabled stays where it is. A listbox's. |
| `.First` | The first enabled row. |
| `.Chosen` | The first selected row that's enabled, then the first enabled row. |
<!-- end -->

`MultipleClick`:

<!-- cases: MultipleClick -->
`.Replace`, `.Toggle`
<!-- end -->

<!-- functions: List, ListOptions, is_enter -->
- `List.new(highlighted: view str = "", value: view str = "", move selected_values: Vec<str> = []) -> List`<br>A list with these values highlighted and selected first.
- `List.current<T: ListItem>(mut l: List, rows: [T], options: ListOptions) -> i64`<br>The index of the row the keys are on, or -1: the highlighted one, or the one `resting` names.
- `List.current_value<T: ListItem>(mut l: List, rows: [T], options: ListOptions) -> view str from { l, rows, options }`<br>The value the keys are on, or "" when there is none.
- `List.selected(l: List, options: ListOptions) -> Vec<str>`<br>The selected values: at most one in single mode.
- `List.is_selected(l: List, value: view str, options: ListOptions) -> bool`<br>Whether a value is selected.
- `List.highlight<T: ListItem>(mut l: List, mut f: Frame, root: Root, rows: [T], value: view str, options: ListOptions) -> bool`<br>Moves the highlight to an enabled row, and scrolls it into view. False when it can't, or its owner canceled it.
- `List.select<T: ListItem>(mut l: List, mut f: Frame, root: Root, rows: [T], value: view str, options: ListOptions, gesture: Gesture = .{}) -> bool`<br>Picks a row and drops the rest of the selection.
- `List.toggle<T: ListItem>(mut l: List, mut f: Frame, root: Root, rows: [T], value: view str, options: ListOptions, gesture: Gesture = .{}) -> bool`<br>Toggles a row in multiple mode; in single mode it picks or clears it.
- `List.pick<T: ListItem>(mut l: List, mut f: Frame, root: Root, rows: [T], value: view str, options: ListOptions, gesture: Gesture = .{}) -> bool`<br>Picks a row as a click does: Shift extends the range to it, Ctrl toggles it, and a plain click chooses it alone.
- `List.moves<T: ListItem>(mut l: List, mut f: Frame, root: Root, rows: [T], key: Key, options: ListOptions) -> bool`<br>Moves the highlight with a key: the arrows, Home and End, the page keys, typed letters, and Ctrl+A. True when it took the key.
- `List.pick_current<T: ListItem>(mut l: List, mut f: Frame, root: Root, rows: [T], key: Key, options: ListOptions) -> bool`<br>Picks the row the keys are on, as Enter does: toggles it when many can be picked. False when there is none.
- `List.keys<T: ListItem>(mut l: List, mut f: Frame, root: Root, rows: [T], key: Key, options: ListOptions) -> bool`<br>What a key does in the list: moves the highlight, or picks the row it's on. True when it took the key. A component with something of its own to do on Enter or on a pick calls `moves`, then checks `is_enter` and `picks` itself.
- `List.settle<T: ListItem>(mut l: List, rows: [T], height: i64, options: ListOptions) -> i64`<br>Settles the view for `height` rows and returns the first row in view. It keeps the row the anchor names as the rows change, and follows the highlight when it moves rather than when the wheel moved the view away from it.
- `List.wheel<T: ListItem>(mut l: List, mut f: Frame, root: Root, rows: [T], key: Key, height: i64, step: i64, options: ListOptions) -> bool`<br>What a wheel report does in a view `height` rows tall: moves it `step` rows, or the highlight by one with `wheel_as_arrows`. False at an end, so the wheel can go on to an outer view.
- `ListOptions.picks(options: ListOptions, key: Key) -> bool`<br>Whether a key picks the row the keys are on: Enter, or Space unless the options leave it to the app. Ctrl+Space does too when many can be picked.
- `is_enter(key: Key) -> bool`<br>Whether a key is Enter on its own: what submits a form, and picks a row.
<!-- end -->

## TreeCollection

The nodes of a tree with their parents, children and branches.

It reads a tree and the values of the expanded nodes. The questions about nodes work inside folded
branches too.

<!-- functions: TreeCollection -->
- `TreeCollection.new() -> TreeCollection`<br>No nodes. Fill it with `read`.
- `TreeCollection.read<T: ListItem + Nested>(mut c: TreeCollection, items: [T], expanded: Vec<str>, generation: Option<u64> = .None)`<br>Reads the tree with these nodes expanded. With a `generation`, a counter that changes when the items or the expansion do, a second read at the same one is skipped: a frame's is enough to read once a frame.
- `TreeCollection.rows(c: TreeCollection) -> [TreeRow]`<br>The visible rows in draw order.
- `TreeCollection.values(c: TreeCollection) -> Vec<str>`<br>The visible values in draw order.
- `TreeCollection.row(c: TreeCollection, value: view str) -> Option<view TreeRow>`<br>A visible row, or none.
- `TreeCollection.index_of(c: TreeCollection, value: view str) -> i64`<br>A visible value's row, or -1.
- `TreeCollection.node(c: TreeCollection, value: view str) -> Option<view TreeNode>`<br>A node anywhere in the tree, visible or not.
- `TreeCollection.parent_of(c: TreeCollection, value: view str) -> view str from { c }`<br>A node's parent, or "".
- `TreeCollection.children_of(c: TreeCollection, value: view str) -> Vec<str>`<br>The values of a node's children, visible or not.
- `TreeCollection.ancestors_of(c: TreeCollection, value: view str) -> Vec<str>`<br>A node's ancestors, root first.
- `TreeCollection.descendants_of(c: TreeCollection, value: view str) -> Vec<str>`<br>Every value under a node, depth first.
- `TreeCollection.is_disabled(c: TreeCollection, value: view str) -> bool`<br>Whether a node is disabled.
- `TreeCollection.visible_above(c: TreeCollection, value: view str) -> view str from { c }`<br>The nearest visible ancestor of a value inside a folded branch, or "".
- `TreeCollection.branch_values(c: TreeCollection, parent: Option<view str> = .None) -> Vec<str>`<br>Every branch, depth first; or, with a `parent`, the branches among its children. "" is the parent of the roots.
- `TreeCollection.subtree_branches(c: TreeCollection, value: view str) -> Vec<str>`<br>Every branch at or under a node, depth first.
<!-- end -->

### Tree items

```blood test
let items = btui.tree_from_paths(["src/app/main.blood", "src/lib.blood", "README.md"])
let rows = btui.flatten_tree(items, ["src"])
let names: Vec<str> = []
for row in rows { names.push("${row.depth} ${row.label}") }
assert names == ["0 src/", "1 app/", "1 lib.blood", "0 README.md"]
```

`tree_from_paths` makes `TreeItem`s. For nodes of your own, give the type `ListItem` and `Nested`,
whose one method is `children`.

`TreeItem`:

<!-- fields: TreeItem -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `value` | `str` |  | What the owner stores for the node. It's unique in the tree. |
| `label` | `str` | `""` | What's drawn, and what typeahead matches; the value when empty. |
| `children` | `Vec<TreeItem>` | `[]` | The nodes under this one, drawn when it's expanded. |
| `disabled` | `bool` | `false` | Whether the keys skip it. |
<!-- end -->

`TreeRow`:

<!-- fields: TreeRow -->
| Field | Type | Meaning |
| --- | --- | --- |
| `value` | `str` |  |
| `label` | `str` |  |
| `depth` | `i64` | How many parents it has: 0 for a root node. |
| `parent` | `str` | Its parent's value, or "" for a root node. |
| `has_children` | `bool` |  |
| `expanded` | `bool` | Whether its children are drawn. |
| `disabled` | `bool` |  |
<!-- end -->

`TreeNode`:

<!-- fields: TreeNode -->
| Field | Type |
| --- | --- |
| `value` | `str` |
| `label` | `str` |
| `disabled` | `bool` |
<!-- end -->

<!-- functions: tree_from_paths -->
- `tree_from_paths(paths: Vec<str>) -> Vec<TreeItem>`<br>Builds nested items from slash-separated paths, folders first at every level. A path that ends in a slash is a folder, whether or not anything is in it.
<!-- end -->

### TreeRows

`TreeRows` reads the visible rows only, which costs less. It's what a [`Tree`](components.md#tree)
uses. `flatten_tree` returns the same rows in a new `Vec`.

<!-- functions: TreeRows, flatten_tree -->
- `TreeRows.new() -> TreeRows`<br>No rows. Fill it with `read`.
- `TreeRows.read<T: ListItem + Nested>(mut t: TreeRows, items: [T], expanded: Vec<str>)`<br>Reads the tree with these nodes expanded.
- `TreeRows.rows(t: TreeRows) -> [TreeRow]`<br>The visible rows, as last read.
- `flatten_tree<T: ListItem + Nested>(items: [T], expanded: Vec<str>) -> Vec<TreeRow>`<br>The visible rows of a tree with these nodes expanded.
<!-- end -->

## Scroll

```blood test
assert btui.scroll_into_view(0, 12, 5, 100) == 8
assert btui.scroll_by_key(8, btui.Key { name: .Down }, 5, 100) == .Some(9)
assert btui.anchored_offset(10, 100, 105, 5, .End) == 15
```

The functions do the arithmetic of a view on rows. `Scroll` keeps an offset with them:

```blood
struct PagerState { scroll: btui.Scroll }

fn pager(mut f: btui.Frame, rect: btui.Rect, lines: [str]) {
    let root = f.open_root("pager", .{})
    let options = btui.ScrollOptions { total: lines.len().to_i64(), stick_to_end: true }
    let part = f.open_part(root, rect, name: "content", focusable: true, keys: true, wheel: true)
    let state = f.take_state(root) { => PagerState { scroll: btui.Scroll.new() } }
    let first = state.scroll.settle(mut f, root, rect.rows, options)
    if part.hears is .Keys | .Wheel {
        let key = f.event_key()
        let step = f.wheel_rows
        let took = if part.hears is .Keys {
            state.scroll.keys(mut f, root, key, options)
        } else {
            state.scroll.wheel(mut f, root, key, step, options)
        }
        if took { f.take_event() }
        first = state.scroll.current(mut f, root, options)
    }
    f.put_state(root, state)
    for row in 0..std.num.min(rect.rows, lines.len().to_i64() - first) {
        f.text_in(rect, rect.x, rect.y + row, lines[(first + row).to_u64()])
    }
    part.close(mut f)
}
```

```blood test more
let app = btui.test_app(0i64, { mut state, mut f =>
    let rect = f.rect
    pager(mut f, rect, ["one", "two", "three", "four"])
}, columns: 8, rows: 2)
assert app.screen() == ["three", "four"]
app.press("up")
assert app.screen() == ["two", "three"]
```

<!-- fields: Scroll -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `offset` | `Value<i64>` |  | The first row in view, and the change that waits for its owner. |
| `rows` | `i64` | `0` | How many rows were in view when it was last drawn. |
<!-- end -->

`ScrollOptions`:

<!-- fields: ScrollOptions -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `total` | `i64` | `0` | How many rows the content has. |
| `offset` | `Option<i64>` | `.None` | The first row in view, controlled. |
| `anchor` | `ScrollAnchor` | `.Top` | What the view keeps in place as its content changes. |
| `stick_to_end` | `bool` | `false` | Whether new content stays in view while the view is at the end. |
| `wheel_rows` | `Option<i64>` | `.None` | Rows a wheel report scrolls it, over the step `wheel` is given. |
| `wheel_as_arrows` | `bool` | `false` | Turns the wheel into one-row moves. |
| `reports_stored` | `bool` | `true` | Whether scrolling to the row already drawn is still reported when the stored offset is another: `stick_to_end` draws the end without storing it. |
<!-- end -->

`ScrollAnchor`:

<!-- cases: ScrollAnchor -->
`.Top`, `.End`
<!-- end -->

<!-- functions: Scroll -->
- `Scroll.new(offset: i64 = 0) -> Scroll`<br>A view that starts at row `offset`.
- `Scroll.settle(mut s: Scroll, mut f: Frame, root: Root, rows: i64, options: ScrollOptions) -> i64`<br>Re-derives the first row after the content, the view's height, or a controlled offset changes, for a view `rows` tall, and returns it. Call it once in a draw.
- `Scroll.current(mut s: Scroll, mut f: Frame, root: Root, options: ScrollOptions) -> i64`<br>The first row in view, settled at the last known height.
- `Scroll.scroll_to(mut s: Scroll, mut f: Frame, root: Root, offset: i64, options: ScrollOptions) -> bool`<br>Scrolls so `offset` is the first row in view, clamped to the content. False when the view didn't move: its owner canceled the change, or hasn't passed a controlled offset back yet.
- `Scroll.scroll_to_start(mut s: Scroll, mut f: Frame, root: Root, options: ScrollOptions) -> bool`<br>Scrolls to the first row.
- `Scroll.scroll_to_end(mut s: Scroll, mut f: Frame, root: Root, options: ScrollOptions) -> bool`<br>Scrolls to the last page: the newest row of a log.
- `Scroll.reveal(mut s: Scroll, index: i64)`<br>Reveals an item on the next settle, even when it didn't move the highlight.
- `Scroll.scroll_to_index(mut s: Scroll, mut f: Frame, root: Root, index: i64, options: ScrollOptions) -> i64`<br>Scrolls so an item is visible now, and returns the first row in view.
- `Scroll.is_at_start(mut s: Scroll, mut f: Frame, root: Root, options: ScrollOptions) -> bool`<br>Whether the first row is in view.
- `Scroll.is_at_end(mut s: Scroll, mut f: Frame, root: Root, options: ScrollOptions) -> bool`<br>Whether the last row is in view.
- `Scroll.keys(mut s: Scroll, mut f: Frame, root: Root, key: Key, options: ScrollOptions) -> bool`<br>What a key does to the view: arrows by a row, page keys by a page, End to the end. True when it took the key, which it does for a controlled offset its owner still has to pass back.
- `Scroll.wheel(mut s: Scroll, mut f: Frame, root: Root, key: Key, step: i64, options: ScrollOptions) -> bool`<br>What a wheel report does: `step` rows, or one with `wheel_as_arrows`. False at an end, so the wheel can go on to an outer view.
<!-- end -->

### Scroll functions

<!-- functions: anchored_offset, scroll_into_view, scroll_by_key, wheel_offset, scroll_thumb -->
- `anchored_offset(offset: i64, previous_total: i64, total: i64, rows: i64, anchor: ScrollAnchor) -> i64`<br>Where a view's first row moves after its content changes. `.Top` keeps it; `.End` keeps its distance from the last possible row, so rows added above the view don't move it. A change to the viewport's height keeps the first row, clamped to the content.
- `scroll_into_view(offset: i64, index: i64, rows: i64, total: i64) -> i64`<br>The offset that shows row `index` in a view `rows` tall, moving `offset` as little as it can.
- `scroll_by_key(offset: i64, key: Key, rows: i64, total: i64) -> Option<i64>`<br>Where a key scrolls a view: arrows by a row, the page keys and Space by a page, Home and End to the ends. None when the key doesn't scroll it.
- `wheel_offset(offset: i64, ticks: i64, rows: i64, total: i64, step: i64 = 3) -> i64`<br>Where `ticks` wheel reports scroll a view: `step` rows each, kept between the start and the last page of content.
- `scroll_thumb(offset: i64, rows: i64, total: i64) -> Option<ScrollThumb>`<br>The scrollbar's thumb in a view `rows` tall, or none when the content fits: as tall as the share of the content in view.
<!-- end -->

`ScrollThumb`:

<!-- fields: ScrollThumb -->
| Field | Type |
| --- | --- |
| `top` | `i64` |
| `height` | `i64` |
<!-- end -->

## Range

```blood test
let options = btui.RangeOptions { max: 10.0, step: 0.5 }
let values: Vec<f64> = [2.0, 8.0]
assert options.nearest_thumb(values, 7.0) == 1
assert options.fraction_of(2.5) == 0.25
assert btui.range_key(2.0, btui.Key { name: .Right }, 0.0, 10.0, 0.5) == .Some(2.5)
```

`RangeOptions` has the rules of a range. A `Range` uses them to move one or more thumbs on a step grid. A thumb can't pass its neighbors. The owner keeps
the values and stores those in each `RangeChange`. `commit` gives the values once when a drag or a key
press ends.

Page Up raises the value and Page Down lowers it. `range_key` and the [`Slider`](components.md#slider)
have those two the other way around.

<!-- fields: RangeOptions -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `min` | `f64` | `0.0` | The lowest value. |
| `max` | `f64` | `100.0` | The highest value. |
| `step` | `f64` | `1.0` | How far one step moves. |
| `large_step` | `Option<f64>` | `.None` | How far Shift with an arrow and the page keys move. Ten steps unless set. |
| `small_step` | `Option<f64>` | `.None` | How far Alt with an arrow moves. One step unless set. |
| `min_steps_between` | `f64` | `0.0` | How many steps neighboring thumbs stay apart. |
| `orientation` | `RangeOrientation` | `.Horizontal` | Which way the track runs, for the cells of the pointer. |
| `disabled` | `bool` | `false` | Whether it leaves keys and pointer values alone. |
<!-- end -->

`RangeOrientation`:

<!-- cases: RangeOrientation -->
`.Horizontal`, `.Vertical`
<!-- end -->

<!-- functions: Range, RangeOptions -->
- `Range.new() -> Range`<br>No change waiting for a commit.
- `Range.set_thumb(mut range: Range, given: [f64], thumb: u64, value: f64, options: RangeOptions) -> Option<RangeChange>`<br>Moves one thumb, clamped between its neighbors. None when it stays where it is.
- `Range.keys(mut range: Range, key: Key, given: [f64], options: RangeOptions, thumb: u64 = 0) -> RangeMove`<br>Moves a thumb as the arrows, Shift and Alt with them, the page keys, Home and End do.
- `Range.refuse(mut range: Range)`<br>Forgets the change the last call gave, when its owner refused it.
- `Range.commit(mut range: Range, given: [f64], options: RangeOptions, reason: view str, move key: Option<Key> = .None, thumb: Option<u64> = .None) -> Option<RangeCommit>`<br>Ends an interaction: the values it settled on, once, when they changed since it began. `key` is the one that ended it, or none when the program did.
- `RangeOptions.low(options: RangeOptions) -> f64`<br>The lowest value: `min`, or 0 when it isn't finite.
- `RangeOptions.high(options: RangeOptions) -> f64`<br>The highest value: `max`, or `low` when it isn't finite or isn't above it.
- `RangeOptions.fraction_of(options: RangeOptions, value: f64) -> f64`<br>Where a value sits between the bounds, 0 to 1.
- `RangeOptions.cell_of(options: RangeOptions, value: f64, length: i64) -> i64`<br>The cell a value sits on along a track of `length` cells.
- `RangeOptions.value_at(options: RangeOptions, x: i64, y: i64, track: Rect) -> f64`<br>The snapped value at a cell on a track.
- `RangeOptions.sorted(options: RangeOptions, given: [f64]) -> Vec<f64>`<br>The values made finite, clamped to the bounds and sorted ascending.
- `RangeOptions.nearest_thumb(options: RangeOptions, given: [f64], value: f64) -> u64`<br>The thumb closest to a value. Thumbs stacked on one value split by the way the value lies: a value past the stack takes its highest thumb, one before it the lowest, so a drag that starts on a stack still moves.
<!-- end -->

`RangeMove`:

<!-- fields: RangeMove -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `took` | `bool` | `false` | Whether the key was the range's, even when nothing moved. |
| `changed` | `Option<RangeChange>` | `.None` |  |
<!-- end -->

`RangeChange`:

<!-- fields: RangeChange -->
| Field | Type |
| --- | --- |
| `values` | `Vec<f64>` |
| `thumb` | `u64` |
<!-- end -->

`RangeCommit`:

<!-- fields: RangeCommit -->
| Field | Type |
| --- | --- |
| `values` | `Vec<f64>` |
| `thumb` | `u64` |
| `reason` | `str` |
| `source` | `ChangeSource` |
| `key` | `Option<Key>` |
<!-- end -->

### Range functions

The same for a single number, without state.

<!-- functions: snap_to_step, step_value, range_key, fraction_of_value, cell_of_value, value_at_cell, number_text -->
- `snap_to_step(value: f64, min: f64, max: f64, step: f64) -> f64`<br>`value` snapped to the step grid that starts at `min`, with the ends reachable and the decimal precision of `step` kept. A bound or a step that is not finite falls back, so the result is always a finite number.
- `step_value(value: f64, delta: f64, min: f64, max: f64, step: f64) -> f64`<br>`value` moved by `delta` on the step grid, clamped to the bounds.
- `range_key(value: f64, key: Key, min: f64, max: f64, step: f64) -> Option<f64>`<br>Where a key moves a value in a range: the arrows by a step, the page keys by ten, Home and End to the ends. None when the key moves nothing; Ctrl and Alt are never the range's.
- `fraction_of_value(value: f64, min: f64, max: f64) -> f64`<br>The fraction of a value between the bounds, 0 to 1.
- `cell_of_value(value: f64, min: f64, max: f64, length: i64, vertical: bool = false) -> i64`<br>The cell a value sits on along a track of `length` cells, snapped to the cell grid.
- `value_at_cell(x: i64, y: i64, track: Rect, min: f64, max: f64, step: f64, vertical: bool = false) -> f64`<br>The snapped value at a cell on a track.
- `number_text(value: f64) -> str`<br>A number as upstream writes one: `3`, `0.5`, `1e+21`.
<!-- end -->

## Text editing

```blood test
let state = btui.TextEditingState { value: "one two", cursor: 7 }
let edit = btui.edit_text(state, btui.Key { name: .Char, text: "w", ctrl: true })
if edit is .Some(after) {
    assert after.value == "one "
    assert after.cursor == 4
}
```

`edit_text` and `edit_multiline` say what a key makes of a text, and return nothing for a key that
isn't an edit. The keys are those of an [Input](components.md#input-keys-and-mouse). Offsets are in
bytes. The functions keep no undo history.

`TextEditingState`:

<!-- fields: TextEditingState -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `value` | `view str` |  | The whole text. |
| `cursor` | `u64` |  | Where the cursor is. |
| `anchor` | `Option<u64>` | `.None` | The other end of the selection. Leave it out to leave selection off. |
| `goal` | `i64` | `NO_GOAL` | The column Up and Down keep to in text of several lines, or `NO_GOAL`. |
<!-- end -->

`TextEdit`:

<!-- fields: TextEdit -->
| Field | Type | Default |
| --- | --- | --- |
| `value` | `str` |  |
| `cursor` | `u64` |  |
| `goal` | `i64` | `NO_GOAL` |
| `reason` | `TextEditReason` |  |
<!-- end -->

`TextEditReason`:

<!-- cases: TextEditReason -->
`.InputChange`, `.Cursor`
<!-- end -->

<!-- consts: NO_GOAL -->
| Constant | Type | Value | Meaning |
| --- | --- | --- | --- |
| `NO_GOAL` | `i64` | `-1` | The column Up and Down keep to when they have none yet: the next move takes it from the cursor. |
<!-- end -->

<!-- functions: edit_text, edit_multiline, at_text_edge, TextEditReason -->
- `edit_text(state: TextEditingState, key: Key) -> Option<TextEdit>`<br>Edits a line of text the way a shell does: arrows and Home/End, Alt or Ctrl with the arrows by word, Ctrl+A, Ctrl+E, Ctrl+U, Ctrl+K, Ctrl+W, Alt+Backspace, Alt+D and Ctrl+D. A paste lands whole, with its line breaks as spaces. None when the key isn't an edit.
- `edit_multiline(state: TextEditingState, columns: i64, key: Key, ambiguous: i64 = 1) -> Option<TextEdit>`<br>Edits wrapped text of several lines: Up and Down keep a goal column across the rows it's drawn in, the arrows and Backspace and Delete cross line breaks, Enter starts a line, a paste keeps its breaks, and every shortcut of a single line works inside a line. None when the key isn't an edit, as Up is on the first row.
- `at_text_edge(value: view str, cursor: u64, columns: i64, edge: TextEdge, ambiguous: i64 = 1) -> bool`<br>Whether the cursor is on the first or last row the text is drawn in, so history may take the key.
- `TextEditReason.text(reason: TextEditReason) -> view str from {}`<br>The reason as a change spells it: `input-change` or `cursor`.
<!-- end -->

### Rows of wrapped text

```blood test
let text = "a long line"
let rows: Vec<btui.TextRow> = []
btui.wrap_text_rows(text, 7, mut rows)
assert rows.len() == 2
assert text[rows[1].start..rows[1].end] == "line"
assert btui.text_row_of(rows, 8) == 1
```

`TextRow`:

<!-- fields: TextRow -->
| Field | Type |
| --- | --- |
| `start` | `u64` |
| `end` | `u64` |
<!-- end -->

`TextEdge`:

<!-- cases: TextEdge -->
`.Up`, `.Down`
<!-- end -->

<!-- functions: wrap_text_rows, text_row_of, text_index_at -->
- `wrap_text_rows(value: view str, columns: i64, mut out: Vec<TextRow>, ambiguous: i64 = 1)`<br>Fills `out` with the rows `value` takes `columns` wide: one for each line, and lines longer than that wrapped after their last space that fits or beside a Chinese or Japanese character, or anywhere in a word longer than a row. A space where a row ends stays on it, past the edge, so every offset of the text is on a row.
- `text_row_of(rows: [TextRow], cursor: u64) -> u64`<br>The row the cursor is on: at a wrap, the start of the next.
- `text_index_at(value: view str, row: TextRow, column: i64, ambiguous: i64 = 1) -> u64`<br>The offset in `row` nearest to `column`, without passing it.
<!-- end -->

## InputHistory

```blood test
let history = btui.InputHistory.new()
let field = "dra"
let next = ""
let took = history.keys(btui.Key { name: .Up, alone: true }, ["first", "second"], field, { edge => true }) { text =>
    next = text.to_owned()
    true
}
assert took
assert next == "second"
```

Only a key that came alone in its read counts, so a burst of input can't bring up an old entry. An
[`Input`](components.md#input) has this built in, as `history`.

<!-- functions: InputHistory -->
- `InputHistory.new() -> InputHistory`<br>A history at its newest end, with no draft.
- `InputHistory.reset(mut history: InputHistory)`<br>Forgets the position and the draft, as a submit does.
- `InputHistory.keys(mut history: InputHistory, key: Key, entries: [str], current: view str, at_edge: TextEdge -> bool, write: (view str) -> bool) -> bool`<br>Handles a plain Up or Down. `entries` are oldest first and `current` is the text in the field. `at_edge` says whether the key is free to leave the field: always at a single line, and at the first or last row of several. `write` puts text in the field, and is false when the field refused it. True when the key was taken.
<!-- end -->

## Press

```blood
fn link(mut f: btui.Frame, rect: btui.Rect, text: view str) -> bool {
    let root = f.open_root("link", .{})
    let part = f.open_part(root, rect, name: "content", focusable: true, keys: true, mouse: true)
    let press = btui.Press { space: false }
    let pressed = press.heard(f, part)
    if pressed { press.settle(mut f, part, true) }
    f.text_in(rect, rect.x, rect.y, text, part.style)
    part.close(mut f)
    pressed
}
```

It's the activation of a button: Enter, Space or a left click.

<!-- fields: Press -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `disabled` | `bool` | `false` | Whether it ignores every press. |
| `space` | `bool` | `true` | Whether Space presses it along with Enter. A control can leave it to its app. |
<!-- end -->

<!-- functions: Press -->
- `Press.keys(press: Press, key: Key) -> bool`<br>Whether a key presses the control: Enter or Space, on its own.
- `Press.mouse(press: Press, key: Key) -> bool`<br>Whether a mouse report presses the control: a left click.
- `Press.heard(press: Press, f: Frame, part: Part) -> bool`<br>Whether a part hears a press of the control in this run of the view, as `keys` and `mouse` say.
- `Press.settle(press: Press, mut f: Frame, part: Part, took: bool)`<br>Takes the event once the control was asked to press. A key bubbles when the control did not take the press; a click on it is spent either way.
<!-- end -->

## Drag

```blood
struct Knob { x: i64 = 0, drag: btui.Drag }

fn knob() -> Knob { Knob { drag: btui.Drag.default() } }

fn view(mut app: Knob, mut f: btui.Frame) {
    let rect = f.rect
    let root = f.open_root("knob", .{})
    let part = f.open_part(root, rect, name: "content", mouse: true)
    let drag = app.drag.hear(mut f, part, threshold: 1)
    if drag.moved is .Some(at) { app.x = at.x }
    f.text(app.x, 0, "o")
    part.close(mut f)
}
```

The mouse must be on: `mouse: .Clicks` or more in the [options](app.md#options). A `Drag` holds the
pointer, so it goes on outside the part. Losing the terminal's focus cancels it.

<!-- functions: Drag -->
- `Drag.new() -> Drag`<br>No drag going on.
- `Drag.hear(mut drag: Drag, mut f: Frame, part: Part, options: DragOptions = .{}) -> DragEvents`<br>Handles a press on the part and the reports that follow it. The part needs `mouse`.
- `Drag.begin(mut drag: Drag, mut f: Frame, part: Part, x: i64, y: i64, options: DragOptions = .{}) -> DragEvents`<br>Starts a drag at a cell, as a press there does. While another capture holds the pointer, that one is canceled first, and the drag starts when `hear` hears `Hear.CaptureStart`.
- `Drag.is_dragging(drag: Drag) -> bool`<br>Whether a drag is active.
- `Drag.cancel(mut drag: Drag, mut f: Frame) -> Option<DragEnd>`<br>Ends an active drag as canceled and lets go of the pointer. It also refuses one that just started.
<!-- end -->

`DragOptions`:

<!-- fields: DragOptions -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `threshold` | `i64` | `0` | Cells the pointer must move before the drag starts. |
| `cancel_on_escape` | `bool` | `false` | Whether Escape cancels the drag. |
| `button` | `MouseButton` | `.Left` | Which button starts it. |
| `token` | `i64` | `0` | Tells drags of one part apart: each needs its own. |
<!-- end -->

`DragEvents`:

<!-- fields: DragEvents -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `started` | `Option<DragSample>` | `.None` | It started. Refuse it with `cancel`, and leave `moved` alone then. |
| `moved` | `Option<DragSample>` | `.None` | The pointer moved after it started. |
| `ended` | `Option<DragEnd>` | `.None` | The button was released, or the drag was canceled. |
<!-- end -->

`DragSample`:

<!-- fields: DragSample -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `x` | `i64` | `0` | Where the pointer is now. |
| `y` | `i64` | `0` |  |
| `start_x` | `i64` | `0` | Where the press started. |
| `start_y` | `i64` | `0` |  |
| `dx` | `i64` | `0` | How far it is from the press. |
| `dy` | `i64` | `0` |  |
| `step_x` | `i64` | `0` | The change since the sample before. |
| `step_y` | `i64` | `0` |  |
<!-- end -->

`DragEnd`:

<!-- fields: DragEnd -->
| Field | Type | Meaning |
| --- | --- | --- |
| `sample` | `DragSample` |  |
| `canceled` | `bool` | Whether it was canceled rather than released. |
<!-- end -->

## Resize

It moves the edge of a box or the divider between two panes.

The arrows move the edge by `step`, and with Shift by `large_step`. Home and End go to the smallest and
largest size. `changed` comes with each move, and `committed` once when the button is released or a key
has moved the edge. `changed` has the reason `drag` or `list-navigation`, and `cancel` when a canceled drag puts the rect back. `committed`
has `pointer-release` or `keyboard-step`.

<!-- functions: Resize -->
- `Resize.new() -> Resize`<br>Nothing being resized.
- `Resize.refuse(mut resize: Resize)`<br>Puts the rect back as it was before the last change, when its owner refuses it. A key's commit is refused with it.
- `Resize.hear(mut resize: Resize, mut f: Frame, part: Part, options: ResizeOptions) -> ResizeEvents`<br>Handles what the part hears: a press on it, the drag that follows, and the keys. The part needs `mouse`, and `keys` for the arrows.
- `Resize.keys(mut resize: Resize, move key: Key, options: ResizeOptions) -> Option<ResizeEvents>`<br>Arrows, Shift with them, Home and End. None when the key isn't the edge's: Ctrl and Alt with them are the app's.
- `Resize.is_resizing(resize: Resize) -> bool`<br>Whether a drag is active.
- `Resize.draft_rect(resize: Resize) -> Option<Rect>`<br>The rect while dragging, or none when idle.
<!-- end -->

`ResizeOptions`:

<!-- fields: ResizeOptions -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `rect` | `Rect` |  | The rect it resizes now. |
| `edge` | `ResizeEdge` |  | The edge or divider the pointer and keys move. |
| `bounds` | `Option<Rect>` | `.None` | What it stays inside. The whole frame unless set. |
| `min` | `CellSize` | `CellSize { columns: 1, rows: 1 }` | The smallest size. |
| `max` | `Option<CellSize>` | `.None` | The largest size. The bounds unless set. |
| `step` | `i64` | `1` | Cells a key moves. |
| `large_step` | `Option<i64>` | `.None` | Cells Shift with a key moves. Five steps unless set. |
| `cancel_on_escape` | `bool` | `false` | Whether Escape cancels a drag and restores the rect. |
| `token` | `i64` | `0` | Tells it apart from other drags of the same part. |
<!-- end -->

`ResizeEvents`:

<!-- fields: ResizeEvents -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `changed` | `Option<Commit<Rect>>` | `.None` | The rect to use now. Its owner can refuse it with `Resize.refuse`. |
| `committed` | `Option<Commit<Rect>>` | `.None` | A drag or key step settled on this rect. |
<!-- end -->

`ResizeEdge`:

<!-- cases: ResizeEdge -->
| Case | Meaning |
| --- | --- |
| `.North` |  |
| `.South` |  |
| `.East` |  |
| `.West` |  |
| `.NorthEast` |  |
| `.NorthWest` |  |
| `.SouthEast` |  |
| `.SouthWest` |  |
| `.DividerX` | Between two columns: the rect is the left one. |
| `.DividerY` | Between two rows: the rect is the top one. |
<!-- end -->

`CellSize`:

<!-- fields: CellSize -->
| Field | Type |
| --- | --- |
| `columns` | `i64` |
| `rows` | `i64` |
<!-- end -->

## Dismiss

```blood
/// True when the layer should close.
fn sheet(mut f: btui.Frame, rect: btui.Rect, open: bool) -> bool {
    let root = f.open_root("sheet", .{})
    let dismiss = btui.Dismiss { open, close_on_outside_press: .Some(true) }
    if !open { return false }
    let part = f.open_part(root, rect, name: "content", layer: dismiss.layer())
    let closes = dismiss.heard(f, part) is .Close(_)
    if closes { f.take_event() }
    f.text_in(rect, rect.x, rect.y, "Escape closes this")
    part.close(mut f)
    closes
}
```

It decides whether an event closes a layer. A [`Popup`](#popup) also keeps the open state and finds a
place for the layer.

<!-- fields: Dismiss -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `open` | `bool` |  | Whether the layer is open now. A closed layer registers nothing. |
| `dismissible` | `bool` | `true` | Whether Escape closes it. |
| `close_on_outside_press` | `Option<bool>` | `.None` | Whether a press outside it closes it. `.Some(false)` reports the press as refused; left out, the press is none of its business. |
| `keys_first` | `bool` | `false` | Whether it hears each key before its parts and before Escape, as `Hear.KeysFirst`. |
<!-- end -->

<!-- functions: Dismiss, DismissReason -->
- `Dismiss.escape(d: Dismiss, key: Key) -> Dismissal`<br>What a key asks of the layer.
- `Dismiss.outside(d: Dismiss) -> Dismissal`<br>What a press outside the layer asks of it.
- `Dismiss.layer(d: Dismiss, options: LayerOptions = LayerOptions {}) -> Option<LayerOptions>`<br>The `layer` for the part that draws it: `options` for the focus and for what it blocks, with the events it closes on. None while it's closed.
- `Dismiss.heard(d: Dismiss, f: Frame, part: Part) -> Dismissal`<br>What the event a part hears in this run of the view asks of its layer.
- `DismissReason.text(reason: DismissReason) -> view str from {}`<br>The reason as a change spells it: `escape-key` or `outside-press`.
<!-- end -->

`Dismissal`:

<!-- cases: Dismissal -->
| Case | Meaning |
| --- | --- |
| `.Ignored` | It has nothing to do with closing the layer. |
| `.Refused(DismissReason)` | It would have closed the layer, which was told to stay open. The event isn't taken. |
| `.Close(DismissReason)` | It closes the layer. The caller closes it and takes the event. |
<!-- end -->

`DismissReason`:

<!-- cases: DismissReason -->
`.EscapeKey`, `.OutsidePress`
<!-- end -->

## Popup

A button that opens a menu under it:

```blood
struct MenuState { popup: btui.Popup }

/// Draws a button at `anchor`, and what `body` draws in a popup under it.
fn menu_button(mut f: btui.Frame, anchor: btui.Rect, body: (mut btui.Frame, btui.Rect) -> ()) {
    let screen = f.rect
    let root = f.open_root("menu", .{})
    let options = btui.PopupOptions { close_on_outside_press: true }
    let state = f.take_state(root) { => MenuState { popup: btui.Popup.new() } }
    if btui.button(mut f, anchor, id: "trigger", label: "Menu").pressed {
        let _ = state.popup.toggle(mut f, root, options, "trigger-press", true)
    }
    let layer = state.popup.layer(options, .Some(anchor))
    if layer is .Some(_) {
        let place = options.place(anchor, 12, 3, screen)
        let part = f.open_part(root, place.rect, name: "content", layer: layer)
        let _ = state.popup.hear(mut f, part, options)
        f.put_state(root, state)
        body(mut f, place.rect)
        part.close(mut f)
    } else {
        f.put_state(root, state)
    }
}
```

```blood test more
let app = btui.test_app(0i64, { mut opened, mut f =>
    menu_button(mut f, btui.Rect { columns: 8, rows: 1 }) { mut f, rect =>
        f.text_in(rect, rect.x, rect.y, "inside")
    }
}, columns: 20, rows: 5)
app.press("enter")
assert app.screen()[1] == "inside"
app.press("escape")
assert app.screen()[1] == ""
```

Draw the popup after what it covers. While it's modal, keys and clicks reach only what's in it.

<!-- fields: Popup -->
| Field | Type | Meaning |
| --- | --- | --- |
| `open` | `Value<bool>` | Whether it's open, and the change that waits for its owner. |
<!-- end -->

`PopupOptions`:

<!-- fields: PopupOptions -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `open` | `Option<bool>` | `.None` | Whether it's open, controlled. |
| `modal` | `bool` | `true` | Whether it blocks keys, clicks, and the focus behind it. |
| `dismissible` | `bool` | `true` | Whether Escape closes it. |
| `close_on_outside_press` | `bool` | `false` | Whether a press outside it closes it. |
| `keys_first` | `bool` | `false` | Whether it hears each key before its parts and before Escape, such as for a search field. |
| `initial_focus` | `view str` | `""` | The part or component to focus when it opens. |
| `final_focus` | `view str` | `""` | The part or component to focus when it closes. |
| `restore_focus` | `bool` | `true` | Whether the part focused before gets the focus back. |
| `placement` | `PositionOptions` | `.{}` | Where it prefers to sit beside its anchor. |
<!-- end -->

<!-- functions: Popup, PopupOptions -->
- `Popup.new(open: bool = false) -> Popup`<br>A popup that starts open or closed.
- `Popup.is_open(p: Popup, options: PopupOptions) -> bool`<br>Whether it's open now: what `options` say, or what it keeps itself.
- `Popup.open_up(mut p: Popup, mut f: Frame, root: Root, options: PopupOptions, reason: view str = "imperative", by_key: bool = false) -> bool`<br>Opens it. `by_key` says the key being delivered caused it. False when its owner canceled the change.
- `Popup.close(mut p: Popup, mut f: Frame, root: Root, options: PopupOptions, reason: view str = "imperative", by_key: bool = false) -> bool`<br>Closes it, as `open_up` opens it.
- `Popup.toggle(mut p: Popup, mut f: Frame, root: Root, options: PopupOptions, reason: view str = "imperative", by_key: bool = false) -> bool`<br>Opens it when it's closed, and closes it when it's open.
- `Popup.layer(p: Popup, options: PopupOptions, also: Option<Rect> = .None) -> Option<LayerOptions>`<br>The `layer` for the part that draws it, or none while it's closed. `also` is more cells that count as on it: its trigger's.
- `Popup.hear(mut p: Popup, mut f: Frame, part: Part, options: PopupOptions) -> Dismissal`<br>Closes it on the Escape or outside press its part hears in this run of the view, and says what the event asked for: `.Refused` when the options keep it open.
- `PopupOptions.place(options: PopupOptions, anchor: Rect, columns: i64, rows: i64, bounds: Rect) -> PositionedRect`<br>The rect for a popup of `columns` by `rows` beside `anchor` inside `bounds`.
<!-- end -->

## Position

```blood test
let screen = btui.Rect { columns: 40, rows: 10 }
let button = btui.Rect { x: 30, y: 9, columns: 8, rows: 1 }
let menu = btui.position_rect(button, 14, 4, screen)
assert menu.side is .Top
assert menu.rect == btui.Rect { x: 26, y: 5, columns: 14, rows: 4 }
```

<!-- functions: position_rect -->
- `position_rect(anchor: Rect, columns: i64, rows: i64, bounds: Rect, options: PositionOptions = PositionOptions {}) -> PositionedRect`<br>Places a rect of `columns` by `rows` beside an anchor in a cell grid, as a popup, tooltip or menu: on the side asked for when it fits, flipped when it does not, slid along the anchor to stay inside `bounds`, and shrunk when it is larger than the room there. A point is an anchor with no columns and no rows.
<!-- end -->

`PositionOptions`:

<!-- fields: PositionOptions -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `side` | `Side` | `.Bottom` | The side to try first. |
| `align` | `Align` | `.Start` | Where along the anchor's edge it lines up. |
| `side_offset` | `i64` | `0` | Cells between the anchor and the rect. |
| `align_offset` | `i64` | `0` | Cells along the anchor's edge. |
| `padding` | `i64` | `0` | Cells to keep clear of the bounds' edges. |
| `flip` | `bool` | `true` | Turn to the other side when this one does not fit. |
| `shift` | `bool` | `true` | Slide along the anchor's edge to stay inside the bounds. |
| `shrink` | `bool` | `true` | Shrink to fit inside the bounds when it is larger than the room there. |
<!-- end -->

`PositionedRect`:

<!-- fields: PositionedRect -->
| Field | Type | Meaning |
| --- | --- | --- |
| `rect` | `Rect` |  |
| `side` | `Side` | The side it ended on, after any flip. |
| `align` | `Align` | The alignment it was asked for. |
| `clipped` | `bool` | Whether the rect was shrunk to fit inside the bounds. |
<!-- end -->

`Side`:

<!-- cases: Side -->
`.Bottom`, `.Top`, `.Left`, `.Right`
<!-- end -->

`Align` is on [Layout](app.md#layout).

## FocusTrap

```blood
fn trap(asking: bool) -> btui.LayerOptions {
    btui.FocusTrap { initial_focus: "yes", modal: asking }.layer()
}
```

The settings of a layer that keeps the focus inside it. Give the result to a part as its `layer`. For
Escape and outside presses use a [`Dismiss`](#dismiss), whose `layer` takes these as `options`.

<!-- fields: FocusTrap -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `initial_focus` | `view str` | `""` | The part or component to focus when the trap opens. The first part unless set. |
| `final_focus` | `view str` | `""` | The part or component to focus when it closes. The part that had it before unless set. |
| `restore_focus` | `bool` | `true` | Whether the focus goes back to where it was when the trap closes. |
| `modal` | `bool` | `true` | Whether the trap blocks keys, clicks, and the focus behind it. |
<!-- end -->

<!-- functions: FocusTrap -->
- `FocusTrap.layer(trap: FocusTrap) -> LayerOptions`<br>The settings as a part's `layer` takes them.
<!-- end -->
