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

## Compiler findings on 0.0.28

- A function that takes `mut f: Frame` can't return a struct that holds views from another
  argument: the caller is refused with `LenderKilled`, even with `from { props }`. Build the view
  holder in the caller, or pass it to a body closure.
- Take a `Style` as `move style: Style = .{}`. That allows labels (`bold: true`), leaving it out,
  and `f.theme.muted` next to `mut f`.
- `match mut x` doesn't exist. Use `match move x` and put the value back.
- There are no const generics and no array patterns. A tuple can be taken apart: `let (a, b) = pair()`.
- `?` and `??` handle `std.Vec.replace`, which fails `NotFound`.

## Commands

```sh
export BLOOD_TOOLCHAIN=0.0.28
blood test btui/tests/text_tests.blood   # the tests you changed, while working
blood check && blood lint && blood test  # once, at the end
```
