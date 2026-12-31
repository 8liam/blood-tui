# Long lists

A scroll area that is given a `total` and a body draws only the rows in view. `btui.Filter` finds the lines that match without holding up the typing:

```blood
struct App {
    lines: Vec<str> = []
    query: str = ""
    filter: btui.Filter
}

fn view(mut app: App, mut f: btui.Frame) {
    let (search, body) = btui.rows2(f.rect, 1, -1)
    let input = btui.input(mut f, search, id: "search", label: "Filter", value: .Some(app.query))
    if input.changed is .Some(change) { app.query = change.value }

    if app.filter.update(app.lines, app.query) || !app.filter.done { f.redraw() }
    let count = app.filter.count().to_i64()
    let _ = btui.ScrollArea.root(mut f, id: "log", total: .Some(count), stick_to_end: true) { mut f, area =>
        area.viewport_with(mut f, body) { mut f, part =>
            let offset = area.offset(mut f)
            for row in 0..std.num.min(part.rect.rows, count - offset) {
                let line = app.lines[app.filter.at((offset + row).to_u64())]
                let _ = btui.draw_matches(mut f, part.rect.x, part.rect.y + row, line, app.query, clip: .Some(part.rect))
            }
        }
    }
}

test "typing leaves the lines that match" {
    let lines: Vec<str> = ["line $n" for n in 0..10000]
    let app = btui.test_app(App { lines: move lines, filter: btui.Filter.new() }, view, columns: 20, rows: 4)
    app.type_text("999")
    while !app.state().filter.done { app.advance(16.0) }
    assert app.state().filter.count() == 19
    assert app.screen()[3].starts_with("line 9999")
}
```

`update` tests lines for 4 ms and then lets the frame go on. `done` says whether it has seen them all, so ask for another frame until it has. `budget_ms` changes the 4.

- `count` is how many lines match so far, and `at(index)` gives the place of a match in the list.
- The list may only grow, like a log. Then only new lines are tested. After you change or remove lines, start a new `Filter`.
- When letters are added to the query, only the lines that matched are tested again.
- A query in small letters ignores case. One capital letter makes it exact.

`draw_matches` draws a line with its matches in the theme's `found` style. `btui.find_match(line, query)` gives the place of one, in bytes.

A `table` or a `listbox` also draws only its visible rows, but it takes the whole list of items.

## Rows that arrive above

A scroll area keeps its first row in place when its content changes. If older lines are added at the top, that moves what you were reading. `anchor: .End` keeps the distance to the last row instead:

```blood
struct History { lines: Vec<str> = ["four", "five", "six"] }

fn history_view(mut app: History, mut f: btui.Frame) {
    let screen = f.rect
    let _ = btui.scroll_area(mut f, screen, id: "history", lines: app.lines, anchor: .End, scrollbar: false)
}

test "older lines don't move the view" {
    let app = btui.test_app(History {}, history_view, columns: 12, rows: 2)
    app.press("end")
    app.press("up")
    assert app.screen() == ["four", "five"]
    app.update { mut app => app.lines = ["two", "three", "four", "five", "six"] }
    assert app.screen() == ["four", "five"]
}
```

`stick_to_end: true` follows new rows while the view is at the end, for a log or a chat. Scroll up and it holds still. Go back to the end and it follows again.

`listbox`, `table` and `tree` take `anchor` too.
