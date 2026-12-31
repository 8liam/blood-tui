# Utilities

Motion, games, search, key bindings and Markdown.

## Motion

```blood
struct App { open: bool, width: btui.Spring }

fn view(mut app: App, mut f: btui.Frame) {
    app.width.to(if app.open { 30.0 } else { 0.0 })
    let columns = app.width.update(mut f).to_i64()
    let panel = btui.Rect { columns, ..f.rect }
    let _ = btui.draw_box(mut f.cells, panel)
}
```

Set the target with `to` and read the number with `update`. While the number moves, `update` asks for
the next frame. At rest it asks for none, so the app needs no `fps`.

### Spring

A spring takes as long as it needs, and keeps its speed when the target changes.

<!-- functions: Spring -->
- `Spring.new(value: f64 = 0.0, options: SpringOptions = .{}) -> Spring`<br>A spring at rest at `value`.
- `Spring.to(mut spring: Spring, target: f64)`<br>Sends it toward `target`, from where it is, at the speed it has.
- `Spring.set(mut spring: Spring, value: f64)`<br>Puts it at `value` at once, at rest.
- `Spring.update(mut spring: Spring, mut f: Frame) -> f64`<br>Moves it to the frame's time, and returns where it is.
<!-- end -->

<!-- fields: Spring -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `value` | `f64` |  | Where it is, as of the last `update`. |
| `target` | `f64` |  | Where it's going. |
| `velocity` | `f64` | `0.0` | How fast it moves, in units a second. |
| `moving` | `bool` | `false` | Whether it's on its way, rather than at rest at its target. |
<!-- end -->

`SpringOptions`:

<!-- fields: SpringOptions -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `stiffness` | `f64` | `170.0` | How hard it pulls toward its target: higher is faster. |
| `damping` | `f64` | `26.0` | How much it resists moving: lower overshoots and bounces. |
| `mass` | `f64` | `1.0` | How heavy it is: higher is slower to start and stop. |
| `precision` | `f64` | `0.01` | How close to its target, and how slow, it is when it stops. |
<!-- end -->

### Transition

A transition takes a set time. `update` takes the curve.

<!-- functions: Transition -->
- `Transition.new(value: f64 = 0.0, options: TransitionOptions = .{}) -> Transition`<br>A transition at rest at `value`.
- `Transition.to(mut transition: Transition, target: f64)`<br>Sends it toward `target`, from where it is now.
- `Transition.set(mut transition: Transition, value: f64)`<br>Puts it at `value` at once.
- `Transition.update(mut transition: Transition, mut f: Frame, easing: Option<fn(f64) -> f64> = .None) -> f64`<br>Moves it to the frame's time along a curve, `ease_out` by default, and returns where it is. Upstream keeps the curve with the duration. Here `update` is told it, since a value that holds a function can't be kept in an app's state.
<!-- end -->

<!-- fields: Transition -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `value` | `f64` |  | Where it is, as of the last `update`. |
| `target` | `f64` |  | Where it's going. |
| `moving` | `bool` | `false` | Whether it's on its way. |
<!-- end -->

`TransitionOptions`:

<!-- fields: TransitionOptions -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `duration` | `f64` | `250.0` | How long it takes, in milliseconds. |
<!-- end -->

### Easings

```blood test
assert btui.ease_linear(0.5) == 0.5
assert btui.ease_out(0.0) == 0.0
assert btui.ease_out(1.0) == 1.0
```

Any function from a number to a number works in their place.

<!-- functions: ease_linear, ease_in, ease_out, ease_in_out -->
- `ease_linear(progress: f64) -> f64`<br>The same speed all the way. An easing says how far along a transition is, 0 to 1, from how much of its time has passed, 0 to 1. Upstream's `linear`, a keyword in Blood.
- `ease_in(progress: f64) -> f64`<br>Starts slowly and speeds up.
- `ease_out(progress: f64) -> f64`<br>Starts quickly and slows down: what most things that move in an interface use.
- `ease_in_out(progress: f64) -> f64`<br>Speeds up, then slows down.
<!-- end -->

## Games

```blood
struct Game { map: btui.Tilemap, hero: btui.Sprite, body: btui.Body, camera: btui.Camera, steps: btui.FixedStep }

fn new_game() -> Game {
    Game {
        map: btui.Tilemap.new(["######", "#....#", "######"], [("#", btui.Tile { solid: true })])
        hero: btui.Sprite.new(["@"])
        body: btui.Body { x: 1.0, y: 1.0, columns: 1.0, rows: 1.0 }
        camera: btui.Camera {}
        steps: btui.FixedStep.new()
    }
}

fn view(mut game: Game, mut f: btui.Frame) {
    let rect = f.rect
    let speed = if f.is_held("right") { 8.0 } else if f.is_held("left") { -8.0 } else { 0.0 }
    for _ in 0..game.steps.due(mut f) {
        let _ = btui.move_body(game.map, mut game.body, speed * game.steps.seconds(), 0.0)
    }
    game.camera.follow(game.body.x, game.body.y, rect.columns, rect.rows, game.map)
    btui.draw_tilemap(mut f, game.map, rect, game.camera)
    let x = rect.x.to_f64() + game.body.x - game.camera.x
    let y = rect.y.to_f64() + game.body.y - game.camera.y
    btui.draw_sprite(mut f, game.hero, x, y, .Some(rect))
}
```

`is_held` needs the option [`key_events`](app.md#options).

### Fixed steps

<!-- functions: FixedStep, lerp -->
- `FixedStep.new(options: FixedStepOptions = .{}) -> FixedStep`<br>Ticks that start with the first frame that asks.
- `FixedStep.seconds(fixed: FixedStep) -> f64`<br>How long a tick is, in seconds.
- `FixedStep.due(mut fixed: FixedStep, mut f: Frame) -> u64`<br>How many ticks this frame owes, for the caller to run now.
- `FixedStep.update(mut fixed: FixedStep, mut f: Frame, tick: (f64) -> ()) -> f64`<br>Runs `tick` for each tick this frame owes, with its length in seconds, and returns `alpha`. A `tick` can't change the state that holds `fixed`: use `due` for that.
- `FixedStep.reset(mut fixed: FixedStep)`<br>Starts again from the next frame, after a pause: the time paused isn't caught up.
- `lerp(from: f64, to: f64, amount: f64) -> f64`<br>The number `amount` of the way from `from` to `to`: where to draw a thing between ticks.
<!-- end -->

<!-- fields: FixedStep -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `alpha` | `f64` | `0.0` | How far it is between the last tick and the next, 0 to 1, as of the last frame. |
| `ticks` | `u64` | `0` | The ticks it has run. |
<!-- end -->

`FixedStepOptions`:

<!-- fields: FixedStepOptions -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `rate` | `f64` | `60.0` | How many times a second a tick runs, 1000 at most. |
| `most` | `f64` | `250.0` | The most time one frame catches up, in milliseconds: after a stall, the game slows for a moment rather than running hundreds of ticks at once. 1000 ticks at most. |
<!-- end -->

### Tilemap

<!-- functions: Tilemap, draw_tilemap -->
- `Tilemap.new(rows: [str], tiles: [(str, Tile)] = []) -> Tilemap`<br>
- `Tilemap.get(map: Tilemap, x: f64, y: f64) -> view str`<br>The tile's character at a cell, or `""` outside the map.
- `Tilemap.set(mut map: Tilemap, x: f64, y: f64, key: str)`<br>Puts a tile at a cell: a gem picked up becomes floor. Outside the map it does nothing.
- `Tilemap.solid(map: Tilemap, x: f64, y: f64) -> bool`<br>Whether the cell is a solid tile, or outside the map.
- `Tilemap.find(map: Tilemap, key: str) -> Vec<Point>`<br>Where each tile of a character is, top to bottom: where the player and gems start.
- `draw_tilemap(mut f: Frame, map: Tilemap, rect: Rect, camera: Camera)`<br>Draws the part of a map that `camera` sees into `rect`. Draw the map first, then the sprites at `rect.x + x - camera.x`, `rect.y + y - camera.y`. A camera set between two cells finds no tiles, so it draws blanks: round it, as `follow` does.
<!-- end -->

<!-- fields: Tilemap -->
| Field | Type |
| --- | --- |
| `columns` | `i64` |
| `rows` | `i64` |
<!-- end -->

`Tile`:

<!-- fields: Tile -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `char` | `Option<str>` | `.None` | What it draws instead of the key. |
| `style` | `Style` | `.{}` | How it's drawn. |
| `solid` | `bool` | `false` | Whether `move_body` stops a body at it. |
<!-- end -->

### Camera

<!-- functions: Camera -->
- `Camera.follow(mut camera: Camera, x: f64, y: f64, columns: i64, rows: i64, map: Tilemap)`<br>Centers `x`, `y` in a view of `columns` by `rows`, kept inside `map` when it's bigger.
<!-- end -->

<!-- fields: Camera -->
| Field | Type | Default |
| --- | --- | --- |
| `x` | `f64` | `0.0` |
| `y` | `f64` | `0.0` |
<!-- end -->

### Sprite

<!-- functions: Sprite, draw_sprite -->
- `Sprite.new(art: [str], palette: [(str, Paint)] = []) -> Sprite`<br>
- `draw_sprite(mut f: Frame, sprite: Sprite, x: f64, y: f64, clip: Option<Rect> = .None)`<br>Draws a sprite with its top left at a cell, rounded, and only inside `clip`: the frame by default, or the part of the screen the game is in.
<!-- end -->

<!-- fields: Sprite -->
| Field | Type |
| --- | --- |
| `columns` | `i64` |
| `rows` | `i64` |
<!-- end -->

`Paint`:

<!-- fields: Paint -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `char` | `Option<str>` | `.None` | What it draws instead of the key: `("r", Paint { char: .Some("█"), style: .{ fg: red } })`. |
| `style` | `Style` | `.{}` | How it's drawn. |
<!-- end -->

### Collisions

```blood test
let map = btui.Tilemap.new(["....", "####"], [("#", btui.Tile { solid: true })])
let body = btui.Body { x: 1.0, y: 0.0, columns: 1.0, rows: 1.0 }
let hit = btui.move_body(map, mut body, 0.0, 0.5)
assert hit & btui.HIT_BOTTOM != 0
assert body.y == 0.0
```

<!-- functions: move_body, touches, overlaps -->
- `move_body(map: Tilemap, mut body: Body, dx: f64, dy: f64) -> u8`<br>Moves a body by `dx` across then `dy` down, and stops it against the map's solid tiles: it ends flush with what it hit. Returns the sides it hit, as the bits of `HIT_LEFT` and the others, 0 when it hit nothing. The map's edge stops it like a wall, so it never walks past it. A body or a move that isn't a number stays where it is, and a box with no cell under it passes through the map.
- `touches(map: Tilemap, box: Body, key: view str) -> bool`<br>Whether any cell under the box holds one of a tile's character: a player on a gem, or in lava.
- `overlaps(a: Body, b: Body) -> bool`<br>Whether two boxes overlap. Boxes that only touch don't.
<!-- end -->

<!-- fields: Body -->
| Field | Type | Default |
| --- | --- | --- |
| `x` | `f64` | `0.0` |
| `y` | `f64` | `0.0` |
| `columns` | `f64` | `0.0` |
| `rows` | `f64` | `0.0` |
<!-- end -->

<!-- consts: HIT_LEFT, HIT_RIGHT, HIT_TOP, HIT_BOTTOM -->
| Constant | Type | Value | Meaning |
| --- | --- | --- | --- |
| `HIT_LEFT` | `u8` | `1` | Which sides of a body `move_body` stopped it on: `hit & HIT_BOTTOM != 0` is standing on the ground. |
| `HIT_RIGHT` | `u8` | `2` | The body was stopped on its right side. |
| `HIT_TOP` | `u8` | `4` | The body was stopped on its top side. |
| `HIT_BOTTOM` | `u8` | `8` | The body was stopped on its bottom side: it stands on something. |
<!-- end -->

## Search

```blood
struct App { lines: Vec<str>, query: str = "", filter: btui.Filter }

fn view(mut app: App, mut f: btui.Frame) {
    let _ = app.filter.update(app.lines, app.query)
    let shown = std.num.min(app.filter.count(), f.rect.rows.to_u64())
    for row in 0..shown {
        let line: view str = app.lines[app.filter.at(row)]
        let _ = btui.draw_matches(mut f, 0, row.to_i64(), line, app.query)
    }
}
```

Make the filter with `btui.Filter.new()`. While `done` is false there are lines left to test, so ask
for another frame. A match is the query's text as it stands. There's no fuzzy matching, and only ASCII
letters ignore case.

<!-- functions: Filter, find_match, draw_matches -->
- `Filter.new() -> Filter`<br>A filter that has seen no lines, with an empty query.
- `Filter.count(filter: Filter) -> u64`<br>How many lines match, so far.
- `Filter.at(filter: Filter, index: u64) -> u64`<br>The index in the list of match number `index`, which must be less than `count`.
- `Filter.update(mut filter: Filter, lines: [str], query: view str, budget_ms: u64 = 4) -> bool`<br>Tests lines for up to `budget_ms` milliseconds, `query` against `lines`. Returns whether the matches changed.
- `find_match(value: view str, query: view str, from: u64 = 0) -> Option<u64>`<br>Where `query` is first found in `value` at or after byte `from`, or `.None`. A query without a capital letter ignores the case of ASCII letters; one with a capital matches it exactly. An empty query is found nowhere. Takes time in proportion to the text and allocates nothing.
- `draw_matches(mut f: Frame, x: i64, y: i64, value: view str, query: view str, options: MatchOptions = .{}) -> i64`<br>Draws one line of text as `Frame.write` does, with each match of `query` highlighted, and gives the column after it. Matches follow `find_match`. Allocates nothing.
<!-- end -->

<!-- fields: Filter -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `scanned` | `u64` | `0` | How many of the list's lines have been tested. |
| `done` | `bool` | `true` | Whether every line has been tested. |
<!-- end -->

`MatchOptions`:

<!-- fields: MatchOptions -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `style` | `Style` | `.{}` | What the text is drawn in. |
| `clip` | `Option<Rect>` | `.None` | What it's clipped to: the frame when left out. |
| `found` | `Option<Style>` | `.None` | What the matches are drawn in: the theme's `found` when left out. |
<!-- end -->

## Keymap

```blood
struct App { palette: bool = false, saves: i64 = 0 }

fn keymap() -> btui.Keymap<App> {
    btui.Keymap.new([
        btui.KeyBinding { keys: ["ctrl+k", "f1"], action: "palette", description: "commands" },
        btui.KeyBinding { keys: ["ctrl+s"], action: "save", description: "save", scope: .Some("editor") },
    ])
}
```

```blood test more
let key = btui.Key { name: .Char, text: "k", base: "k", ctrl: true }
assert keymap().handle(key, App {}, ["editor"]) == .Some("palette")
```

`handle` returns the action's name, and the app runs it. A binding is one key press: there are no
sequences such as `g g`.

A `when` is a function, and an app's state can't hold one. Make the keymap in the view, or outside the
state.

<!-- functions: Keymap, draw_help -->
- `Keymap.new<S>(move bindings: Vec<KeyBinding<S>>) -> Keymap<S>`<br>A keymap whose scopes are all enabled.
- `Keymap.set_scope_enabled<S>(mut keymap: Keymap<S>, scope: view str, enabled: bool)`<br>Turns a scope on or off. A disabled scope's bindings are skipped.
- `Keymap.is_scope_enabled<S>(keymap: Keymap<S>, scope: view str) -> bool`<br>Whether a scope is enabled.
- `Keymap.handle<S>(keymap: Keymap<S>, key: Key, state: S, scopes: [str] = []) -> Option<str>`<br>The action a key runs, or `.None`. Pass the active scopes innermost first: a binding in the first scope wins over one in a later scope, and global bindings come after every scope.
- `Keymap.help<S>(keymap: Keymap<S>, state: S, scopes: [str] = []) -> Vec<KeyHelp>`<br>The active bindings with descriptions, in declaration order.
- `draw_help(mut f: Frame, rect: Rect, entries: [KeyHelp], options: HelpOptions = .{}) -> i64`<br>Draws help entries on one line of a rect, with an ellipsis when the line is wider than the rect, and gives the column after them. A character wider than the room is never split.
<!-- end -->

<!-- fields: Keymap -->
| Field | Type | Meaning |
| --- | --- | --- |
| `bindings` | `Vec<KeyBinding<S>>` | The bindings, in declaration order. Changes to them take effect at the next key. |
<!-- end -->

`KeyBinding`:

<!-- fields: KeyBinding -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `keys` | `Vec<str>` |  | Shortcuts like `"ctrl+k"`, each of which runs the action. |
| `action` | `str` |  | What the key does. `handle` returns it. |
| `description` | `str` | `""` | What `help` and `draw_help` show. A binding without one is left out of `help`. |
| `when` | `Option<fn(S, KeyBinding<S>) -> bool>` | `.None` | Whether the binding applies now, from the app's state. False lets the key fall through to the next binding. |
| `scope` | `Option<str>` | `.None` | The scope it applies in, such as `"editor"` or a part's id. Left out for every scope. |
<!-- end -->

`KeyHelp`:

<!-- fields: KeyHelp -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `action` | `str` |  |  |
| `keys` | `Vec<str>` |  |  |
| `description` | `str` |  |  |
| `scope` | `Option<str>` | `.None` | The binding's scope, when it has one. |
<!-- end -->

`HelpOptions`:

<!-- fields: HelpOptions -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `separator` | `str` | `" · "` | What's drawn between two hints. |
| `style` | `Option<Style>` | `.None` | What the line is drawn in: the theme's `muted` when left out. |
| `empty` | `str` | `""` | What's drawn when there are no entries. |
<!-- end -->

## Markdown

```blood
struct App { source: str, markdown: btui.Markdown }

fn view(mut app: App, mut f: btui.Frame) {
    let rect = f.rect
    let lines = app.markdown.lines(mut f.styles, app.source, rect.columns)
    btui.draw_lines(mut f, rect, lines)
}
```

Make it with `btui.Markdown.new()` and keep it in the app's state. It doesn't highlight code or draw
images.

<!-- functions: Markdown, draw_lines -->
- `Markdown.new(theme: Theme = default_theme(), options: MarkdownOptions = .{}) -> Markdown`<br>A renderer that draws with `theme`'s styles: pass `f.theme` to match the app.
- `Markdown.lines(mut md: Markdown, mut styles: Styles, source: view str, columns: i64) -> [Vec<Span>] from { md }`<br>The rows `source` takes, `columns` wide. They're laid out once for each source and width, and asking for them again allocates nothing. Pass the same `styles` each time: the frame's.
- `draw_lines(mut f: Frame, rect: Rect, lines: [Vec<Span>], offset: i64 = 0)`<br>Draws rows of styled text in a rect, from row `offset` of them: what `Markdown.lines` lays out.
<!-- end -->

<!-- fields: MarkdownOptions -->
| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `tables` | `MarkdownBorder` | `.Box` | How tables are drawn. |
<!-- end -->

<!-- cases: MarkdownBorder -->
`.Box`, `.Open`
<!-- end -->

`Span`:

<!-- fields: Span -->
| Field | Type |
| --- | --- |
| `text` | `str` |
| `style` | `u32` |
<!-- end -->
