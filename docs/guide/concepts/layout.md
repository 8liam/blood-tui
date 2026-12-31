# Layout

Everything is drawn in a `btui.Rect`: `x` and `y` from the top left, counted from 0, and `columns` and `rows`. The screen is `f.rect`. There are no layout containers. You divide rects and hand them out.

```blood view
let (header, body, footer) = btui.rows3(f.rect, 1, -1, 1)
let (sidebar, content) = btui.columns2(body, 24, -1, 1)
f.text(header.x, header.y, "Files", f.theme.heading)
f.text(sidebar.x, sidebar.y, "Folders")
f.text(content.x, content.y, "Contents")
f.text(footer.x, footer.y, "q quits", f.theme.muted)
```

A positive size is that many cells. A negative size is a share of what's left: `-1, -1` are two halves, and `-3, -1` are three quarters and one. The last share takes the rounding. The number after the sizes is the gap between them.

| Function | What it gives |
|---|---|
| `rows2`, `rows3`, `rows4` | Parts of a rect, one above the other, as a tuple |
| `columns2`, `columns3`, `columns4` | The same, side by side |
| `split(rect, .Rows, [..], gap)` | Any number of parts, as a `Vec<Rect>` |
| `split_sizes(rect, .Columns, [..], gap)` | Parts with percentages and limits |
| `pad(rect, 1)` | The rect without one cell on each side |
| `inset(rect, 1, 2)` | The rect without one row above and below, and two columns left and right |
| `center(rect, 40, 7)` | A rect of 40 by 7 in the middle |
| `align(rect, ..)` | A rect of a given size at the start, center or end |

The tuple forms allocate nothing, so use them in a view when you can.

## Percentages and limits

`split_sizes` takes a `btui.SplitSize` for each part. This makes a sidebar of 30 percent, between 18 and 32 columns, and gives the rest to the content:

```blood test
let screen = btui.Rect { columns: 80, rows: 24 }
let parts = btui.split_sizes(screen, .Columns, [
    btui.SplitSize { percent: 30.0, min: 18, max: .Some(32) },
    btui.SplitSize { grow: 1.0 },
], 1)
assert (parts[0].columns, parts[1].x, parts[1].columns) == (23, 24, 56)
```

Gaps are taken out first, then `cells`, then percentages of what the gaps left. `grow` divides the rest. `min` and `max` clamp each part. When the parts don't fit, the last ones shrink.

## Boxes and backgrounds

`btui.draw_box` draws a border and gives the rect inside it. `f.paint` fills a rect:

```blood view
let panel = btui.align(f.rect, width: .Some(30), height: .Some(5), horizontal: .Center, vertical: .Center)
let border = f.styles.style(f.theme.border)
let inside = btui.draw_box(mut f.cells, panel, title: "Panel", border: .Single, style: border)
f.paint(inside, bg: .Index(4))
f.text_in(inside, inside.x, inside.y, "On blue", bg: .Index(4))
```

The border is `.Rounded` unless you say `.Single`, `.Double`, `.Heavy` or `.Ascii`. `draw_box` works on cells, so it takes a style's number from `f.styles.style(..)`, not a `Style`.

Text replaces the background under it. Give text on a painted rect the same `bg`.

## Text that fits

- `f.text` clips at the edge of the screen, and `f.text_in(rect, ..)` at the edge of a rect.
- `f.cut_in(rect, x, y, text, columns)` ends a long text with an ellipsis.
- `btui.wrap(text, columns)` breaks it into lines at spaces.
- `f.width(text)` is the columns it takes. `text.len()` counts bytes, which is something else: "漢字" is 6 bytes and 4 columns.

```blood test
assert btui.width_of("漢字") == 4
assert btui.truncate("A long line", 6) == "A lon…"
assert btui.wrap("two short lines", 9) == ["two short", "lines"]
```

A wide character that doesn't fit at an edge is left out whole.

## f.rect and `mut f` in one call

A component takes `mut f`, and Blood refuses a call that also reads `f.rect`:

```blood ignore
btui.listbox(mut f, f.rect, id: "files", items: app.files) // refused: aliased_call_arguments
```

Read the rect into a variable first. A view that splits the screen has done that already.

<!-- blood
struct App { files: Vec<btui.ListboxItem> = [] }
-->

```blood view
let screen = f.rect
let list = btui.listbox(mut f, screen, id: "files", items: app.files)
if list.changed is .Some(change) { f.copy_text(change.value) }
```
