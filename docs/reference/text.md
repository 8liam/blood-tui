# Text

Measure, wrap and cut text the way a terminal shows it.

```blood test
assert btui.width_of("漢字!") == 5
assert btui.wrap("a long line of text", 8) == ["a long", "line of", "text"]
assert btui.truncate("a long line", 7) == "a long…"
```

A column is one cell. An offset is a count of bytes. A cluster is one character as a reader sees it,
which can be several code points: an emoji with a skin tone is one cluster, two columns wide.

## Ambiguous width

Some characters, such as `→` in an East Asian font, are one column wide in most terminals and two in
some. The functions that measure take `ambiguous`, the width to count for them. It's 1 unless given.
In an app, `f.cells.ambiguous_width` holds the number, and `f.width` and `f.cut_in` follow it. `run` has
no option for it.

## Wrap and cut

<!-- functions: width_of, wrap, truncate, truncate_end -->
- `width_of(text: view str, ambiguous: i64 = 1) -> i64`<br>Columns `text` takes in a terminal, one line of it. Control characters count as one column, as they're drawn.
- `wrap(text: view str, columns: i64, ambiguous: i64 = 1) -> Vec<str>`<br>`text` in lines of at most `columns`, broken at spaces and beside Chinese and Japanese characters where it can, and inside a word only when the word is longer than a line. Its own line breaks start new lines, and a tab is a space. A character wider than `columns` goes on a line by itself. Empty text has no lines; text made only of line breaks keeps its empty lines.
- `truncate(text: view str, columns: i64, ellipsis: view str = ELLIPSIS, ambiguous: i64 = 1) -> str`<br>`text` cut to at most `columns`, ending in `ellipsis` when anything was cut. Without a number of columns to fit it, there's nothing to show.
- `truncate_end(text: view str, columns: i64, ellipsis: view str = ELLIPSIS, ambiguous: i64 = 1) -> Cut`<br>Where `truncate` cuts `text`, without building the result.
<!-- end -->

<!-- fields: Cut -->
| Field | Type | Meaning |
| --- | --- | --- |
| `end` | `u64` | The bytes kept. |
| `ellipsis` | `bool` | Whether an ellipsis follows them. |
<!-- end -->

<!-- consts: ELLIPSIS -->
| Constant | Type | Value | Meaning |
| --- | --- | --- | --- |
| `ELLIPSIS` | `str` | `"\u{2026}"` | An ellipsis, what `truncate` ends a cut text with. |
<!-- end -->

### Without allocating

```blood test
let text = "one two three"
let lines = btui.LineScan.new(text)
let count = 0i64
while lines.next(text, 7) is .Some(line) {
    if count == 0 { assert text[line.start..line.end] == "one two" }
    count += 1
}
assert count == 2
```

`LineScan` breaks a text as `wrap` does and gives offsets.

<!-- functions: LineScan -->
- `LineScan.new(text: view str) -> LineScan`<br>Starts a walk over the lines `text` wraps to. It allocates nothing: call `next` with the same text and columns until it gives `.None`.
- `LineScan.next(mut scan: LineScan, text: view str, columns: i64, ambiguous: i64 = 1) -> Option<TextLine>`<br>The next line of `text`, broken as `wrap` breaks it.
<!-- end -->

<!-- fields: TextLine -->
| Field | Type |
| --- | --- |
| `start` | `u64` |
| `end` | `u64` |
<!-- end -->

## Clusters

```blood test
let text = "e\u{301}x"
let first = btui.cluster_at(text, 0)
assert first.end == 3
assert first.width == 1
assert btui.cluster_boundary(text, 1) == 3
```

<!-- functions: cluster_at, cluster_boundary, is_cluster_start -->
- `cluster_at(text: view str, index: u64, ambiguous: i64 = 1) -> Cluster`<br>The grapheme cluster that starts at byte `index`: where it ends, and how many columns it takes. Every cluster takes at least one byte, so a loop over them always finishes. At the end of the text there is none: the cluster is empty.
- `cluster_boundary(text: view str, index: u64) -> u64`<br>`index` moved to the end of the cluster it falls in, so a cursor never sits inside a character.
- `is_cluster_start(text: view str, at: u64) -> bool`<br>Whether a cluster surely starts at byte `at`, from the characters on either side alone. An emoji can answer false where one does start: the caller looks further back.
<!-- end -->

<!-- fields: Cluster -->
| Field | Type | Meaning |
| --- | --- | --- |
| `end` | `u64` | The byte after it. |
| `width` | `i64` | The columns it takes. |
<!-- end -->

## Length limits

These cut a text to a length without halving a character, as `max_length` does. The length counts
UTF-16 code units, and the answer is a byte offset.

<!-- functions: text_length, prefix_end, insert_prefix_end, whole_limit -->
- `text_length(text: view str) -> u64`<br>How long text is where a length is limited: in UTF-16 code units, as upstream and a web page's `maxlength` count. A Chinese character is 1, an emoji 2 or more.
- `prefix_end(text: view str, limit: u64) -> u64`<br>The end of the longest prefix of `text`, cut at a cluster boundary, that takes at most `limit` UTF-16 code units: a cluster that would cross `limit` is left out rather than halved.
- `insert_prefix_end(text: view str, start: u64, limit: u64) -> u64`<br>How many bytes an insertion at byte `start` keeps when the text up to its end can be `limit` UTF-16 code units: it counts from the end of the cluster `start` falls in, so a cluster that crosses `limit` keeps nothing rather than half.
- `whole_limit(limit: i64) -> u64`<br>`limit` as a count: a negative one is 0, so a maximum length that makes no sense still cuts cleanly.
<!-- end -->

## Line breaks

The rules `wrap` follows. It doesn't hyphenate, and it breaks Thai, Lao and Khmer as it does Latin
text, at spaces.

<!-- functions: breaks_between, breaks_between_codes, is_breaking_space, trim_trailing_spaces -->
- `breaks_between(before: view str, after: view str) -> bool`<br>Whether a line may break between two clusters, from the clusters' text.
- `breaks_between_codes(first: u32, last: u32, next: u32) -> bool`<br>Whether a line may break between two clusters, from the first and last code points of the one before and the first of the one after: beside a Chinese or Japanese character, unless that would put a nonstarter first or an opening bracket last. No-break spaces, word joiners and zero width joiners join the characters on both sides. Korean and Latin text break only at spaces.
- `is_breaking_space(byte: u8) -> bool`<br>Whether a line may break at this byte: a space, a tab, or a line break. A no-break space (U+00A0), a narrow no-break space (U+202F) and a word joiner (U+2060) are not.
- `trim_trailing_spaces(line: view str) -> view str`<br>`line` without the ASCII spaces at its end. A no-break space stays: it is part of the word it holds together, so a wrapped line keeps it.
<!-- end -->

## Code points

<!-- functions: code_point_width, is_control, is_pictographic, is_regional_indicator -->
- `code_point_width(code_point: u32, ambiguous: i64 = 1) -> i64`<br>Columns a code point takes on its own: 0, 1 or 2. Control characters take 1, because they're drawn as visible symbols. `ambiguous` is how wide East Asian Ambiguous characters are: 1, like most terminals and libraries, unless the terminal is set for CJK. It is held to 0 to 3.
- `is_control(code_point: u32) -> bool`<br>Whether a code point is a control character, which is drawn as a symbol and never sent.
- `is_pictographic(code_point: u32) -> bool`<br>Whether a code point is an Extended_Pictographic, which a variation selector or a joiner can turn into an emoji.
- `is_regional_indicator(code_point: u32) -> bool`<br>Whether a code point is one of the 26 letters that make a flag in pairs.
<!-- end -->

<!-- consts: UNICODE_VERSION -->
| Constant | Type | Value | Meaning |
| --- | --- | --- | --- |
| `UNICODE_VERSION` | `str` | `"17.0.0"` | The Unicode version the width tables were built from. |
<!-- end -->
