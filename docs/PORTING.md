# Porting guide

Read `docs/DECISIONS.md` first. This page is for whoever ports a part of upstream.

## Where things go

| Upstream | Here |
|---|---|
| `packages/tui/src/<dir>/<name>.ts` | `btui/<dir>/<name>.blood`, `namespace btui` |
| `src/prompt`, `src/agent` | `btui/prompt` (`namespace btui.prompt`), `btui/agent` (`namespace btui.agent`) |
| `src/cli` | `launcher/` |
| `packages/tui/test/<name>.test.ts` | `btui/tests/<name>_tests.blood`, dashes as underscores |
| `examples/<name>.ts` | `examples/<name>.blood`, `namespace examples.<name>` |

## Tests

- Port every upstream case. Keep its title exactly: `tools/parity.py` matches titles to decide what
  is done. In a Blood title, write `$$` for `$`.
- One Blood test may cover one upstream case only. Extra tests of our own are welcome.
- A case that can't apply (it checks Node, npm, scriptc or a JavaScript type) gets a line in
  `parity/notes.tsv`: `<test file>\t<title>\tna\t<reason>`. Never skip one silently.
- A test must fail if the behavior breaks. Don't weaken an assertion to make it pass. If upstream's
  behavior looks wrong, port it anyway and say so in your report.
- Where upstream's result can be computed, run upstream with Node (`node file.ts` works on its
  sources) and compare, instead of reasoning about what it would do.

## Code

- Every ported file starts with `// Ported from vercel-labs/tui <path> (Apache-2.0). Rewritten in Blood.`
- `pub` on what an app uses, with a `///` doc. `priv` on the rest. Nothing bare.
- Coordinates, sizes and counts of cells are `i64`. Byte offsets into text are `u64`. Style ids are `u32`.
- Hot paths allocate nothing once running: text, cells, diffing, key reading, drawing a component
  whose data hasn't changed. Prove it with a test that warms up, then compares
  `std.perf.heap_allocs()` before and after.
- Every loop over text consumes input. Hostile input (broken UTF-8, huge counts, deep nesting) gets
  a test. Clamp before narrowing: integer overflow traps in Blood.
- Constants have names. No duplicated tables. Comments say why, not what.
- No em dashes in prose or comments.

## Components

`btui/components/button.blood` and `dialog.blood` are the pattern. Read them, then
`btui/primitive/primitive.blood`, before porting a component.

- `XProps` (a `@derive(Copy)` struct with the fields of `RootProps` and its own), `XEvents` (what
  the component returns), `X { root, props }` (a `Copy` handle), `XState` (private, `Clone`).
- `btui.x(mut f, rect, props...) -> XEvents` is upstream's shorthand. `X.root(mut f, props) { mut f, x => }`
  is `X.Root`, `x.content(mut f, rect)` is `x.Content(rect)`, and `x.content_with(mut f, rect) { mut f, part => }`
  is the form with a body.
- Event names: `onValueChange` is `changed`, `onOpenChange` is `open_changed`, `onHighlight` is
  `highlighted`, `onSubmit` is `submitted`, `onValueCommit` is `committed`, `onPress` is `pressed`.
  Each is an `Option<Change<T>>` or an `Option` of what upstream passes. Other names follow the
  same way.
- A controlled prop is an `Option`: `open: .Some(app.open)`. Pass `controlled:` in `Cause`.
- State: `take_state(root) { => first }`, work on it, `put_state(root, move state)`. Put it back
  before running a body or calling a function that takes it again. A component's `root` runs its
  body before it takes the changes out of the state and returns them.
- A part hears only what `open_part` was told it takes (`keys`, `press`, `mouse`, `wheel`, a
  `layer`). Match `part.hears`, read `f.event_key()` or `f.event_mouse()`, and call
  `f.take_event()` when it was handled. Not calling it is upstream's `return false`.
- `f.first_key(part)` is a key prop that comes before the part's own handling (`keys_first`).
- The view runs several times for one frame, so drawing code has no side effects outside `f`, the
  state box, and what an event changes.
- A body closure can't change app state that the same call's props borrow (`live_view`). Pass
  clones, or change it from the returned events. Test views must do this too.
- `f.text(x, y, text, style)` returns nothing. `f.write_in(clip, x, y, text, style)` returns the
  column after the text. Glyphs come from `f.glyphs_of(root)`, never from literals.
- `Theme.found` is upstream's `match` role, a keyword in Blood.
- A view that steps a simulation, or draws a lot, hears its keys first and returns when
  `!f.is_drawing()`. `f.delta` is 0 in a run that only hears an event.
- The app's own keys are `if f.unhandled_key() is .Some(key) { .. f.take_event() }`, at the end of the
  view. The window's focus is `f.window_focus()`.
- In tests, `test_app(state, view, columns:, rows:)` is `createTestApp`. Close it at the end.
- What a component tells agents goes in `f.describes`/`f.describe`, `f.call_for`/`f.answer_call`.
  Port it with the component, since `agent.test.ts` checks it.

## Examples

`examples/unicode.blood` and `examples/tests/unicode_tests.blood` are the pattern.

- One file per example, `namespace examples.<name>`, with a private `App` struct for the state that
  upstream keeps in module variables, `new_app()`, `view` and `main`. Upstream's `keys` option is
  `f.unhandled_key()` at the end of `view`, `process.exit(0)` is `f.exit(0)`, and a timer is
  `f.redraw_after(ms)` with a time kept in `App`.
- The proof is `parity/screens/<name>.txt`. Write its header and its `>` lines, then run
  `node tools/screens/record.mjs <name>`: it runs upstream's example with a clock of its own and
  writes every cell, color and attribute under each step. `tools/screens/format.mjs` describes the
  file. The port's test replays the same steps and must draw the same cells.
- Choose steps that reach what the example does: each key and mouse action, a resize, and time
  passing for one that animates. Two to eight screens are enough. Never write a screen by hand.
- An example that can't be driven that way (it reads files, prompts one after another, or uses the
  terminal without `runApp`) is compared under a pseudo-terminal instead, with a line in
  `parity/example_notes.tsv` that names the check.
- Where upstream shows something of JavaScript's, like a string's `.length`, show the same value.
- Then build it, run it in a real pseudo-terminal, and check that it draws, answers a key, and
  restores the terminal when it quits.

## Compiler findings on 0.0.28

- A function that takes `mut f: Frame` can't return a struct that holds views from another
  argument: the caller is refused with `LenderKilled`, even with `from { props }`. Build the view
  holder in the caller, or pass it to a body closure.
- Take a `Style` as `move style: Style = .{}`. That allows labels (`bold: true`), leaving it out,
  and `f.theme.muted` next to `mut f`.
- `match mut x` doesn't exist. Use `match move x` and put the value back.
- There are no const generics and no array patterns. A tuple can be taken apart: `let (a, b) = pair()`.
- `?` and `??` handle `std.Vec.replace`, which fails `NotFound`.
- There is no `Drop` trait, and a capturing closure can only be passed straight into a call.
- A generic function is stored in a field as `{ x => f<T>(x) }`.
- `region`, `match`, `copy` and `clone` can't be names. A struct literal can't stand in an `if`
  header: bind it first.
- `.None` with no expected type needs one: `let x: Option<T> = .None`. `Option<T>` doesn't become
  `Option<view T>`.
- A default of `.{}` is refused for an options struct in a generic function.
- Labels can't skip a plain parameter that has a default. Use an options struct as the last one.

## Commands

```sh
export BLOOD_TOOLCHAIN=0.0.28
blood test btui/tests/text_tests.blood   # the tests you changed, while working
blood check && blood lint && blood test  # once, at the end
```
