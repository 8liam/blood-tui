// Lays generated documents out with upstream's Markdown and with btui's, and searches generated
// lines with both, and compares every answer: each span's text, colors, attributes and link; each
// match's place and the cells it highlights; and what a filter keeps, in order. Upstream counts
// UTF-16 units, so its offsets are turned into bytes first.
//
//   node tools/markdown_diff/run.mjs [cases] [seed]
//
// Needs .upstream (tools/setup.sh) and the pinned blood on PATH.
import { execFileSync } from "node:child_process"
import { cpSync, mkdirSync, rmSync, writeFileSync } from "node:fs"
import { dirname, join } from "node:path"
import { fileURLToPath } from "node:url"

const here = dirname(fileURLToPath(import.meta.url))
const root = join(here, "../..")
const upstream = join(root, ".upstream/packages/tui/src")
const work = join(root, "build/markdown_diff")
const CASES = Number(process.argv[2] ?? 12000)
const LINE_COLUMNS = 24
const MOST_OUTPUT = 1 << 29
const SHOWN = 5

const { createCells, createFilter, createMarkdown, createStyles, drawMatches, findMatch } = await import(
  join(upstream, "index.ts")
)
const { defaultTheme } = await import(join(upstream, "app/theme.ts"))
const { cellText } = await import(join(upstream, "cells/cells.ts"))

let state = Number(process.argv[3] ?? 1) >>> 0
function next(limit) {
  state = (state + 0x6d2b79f5) >>> 0
  let value = Math.imul(state ^ (state >>> 15), state | 1)
  value ^= value + Math.imul(value ^ (value >>> 7), value | 61)
  return ((value ^ (value >>> 14)) >>> 0) % limit
}
const pick = (list) => list[next(list.length)]
const many = (most, make, between = "") => Array.from({ length: 1 + next(most) }, make).join(between)

const WORDS = [
  ..."a b one two snake_case_name wrapping 日本語 讨论，估值。 😀 é e\u0301 👩🏽‍🚀 Ω \u{10428}z it's 12 x_y Σς".split(" "),
]
const word = () => pick(WORDS)
const spaces = () => pick([" ", " ", " ", "  ", "\t", "\u00a0", "\u3000", "\ufeff", "\u2028", "\u0085", ""])
const MARKS = [..."*_~`[]()<>!\\\"'#-+|&:/.=^", "**", "***", "__", "~~", "``", "](", "![", "<br>", "</", "<!--", "-->", "\\|"]
const noise = () => many(8, () => pick([word, spaces, () => pick(MARKS)])())
const address = () =>
  pick([
    () => "https://x.dev/" + word(),
    () => "https://x.dev/a_(b)",
    () => "<https://x.dev/a b>",
    () => "#part",
    () => "a\\)b",
    () => "",
    () => 'https://x.dev "a title"',
    () => "https://x.dev 'it (is'",
    () => "u (t)",
    noise,
  ])()
const tag = () =>
  pick([
    "<b>", "</b>", "<br>", "<br/>", "<BR >", "<span class=\"a>b\">", "</span>", "<a href='x'>", "</a>", "<img src=x>",
    "<!-- note -->", "<!-- open", "<https://x.dev/it's>", "<mailto:a@b.c>", "<x", "< y", "<b", "<i data-x = \"1\">", "</i >",
    "<?php ?>", "<!doctype html>", "<custom-element>", "<hr>",
  ])
function inline(depth = 0) {
  const inner = () => (depth < 3 ? inline(depth + 1) : word())
  return many(
    6,
    () =>
      pick([
        word, word, word, noise,
        () => `*${inner()}*`,
        () => `_${inner()}_`,
        () => `**${inner()}**`,
        () => `***${inner()}***`,
        () => `~~${inner()}~~`,
        () => "`" + noise() + "`",
        () => "`` " + noise() + " ``",
        () => `[${inner()}](${address()})`,
        () => `![${inner()}](${address()})`,
        tag,
        () => "\\" + pick(MARKS),
      ])(),
    pick([" ", " ", ""]),
  )
}
const indent = () => pick(["", "", "", " ", "  ", "   ", "    ", "\t"])
const under = (text, by) => text.split("\n").map((line, at) => (at === 0 || next(8) === 0 ? line : by + line)).join("\n")
const lineEnd = () => pick(["", "", "", "  ", "\\", " "])
const paragraph = () => many(4, () => indent() + inline() + lineEnd(), "\n")
const cells = () => pick(["|", "| ", ""]) + many(4, () => pick([word, inline, () => ""])(), pick(["|", " | "])) + pick(["|", " |", ""])
const table = () =>
  [cells(), pick(["|---|---|", "|:-:|", "-|-", "| --- | ---: | :--- |", "---", "|--|x|"]), many(4, cells, "\n")].join("\n")
const HTML = ["div", "p", "script", "pre", "style", "h1", "section", "my-tag", "span", "details"]
const html = () => {
  const name = pick(HTML)
  const body = many(3, () => pick([inline, noise, () => ""])(), "\n")
  return pick([
    () => `${indent()}<${name}>${pick(["\n", ""])}${body}${pick(["\n", ""])}</${name}>`,
    () => `<${name} class = "x" id=y>\n${body}`,
    () => `<!-- ${body} -->${word()}`,
    () => `<?x ${body} ?>`,
    () => `<!X ${body} >`,
    () => `<![CDATA[ ${body} ]]>`,
    () => `</${name}>\n${body}`,
  ])()
}
function block(depth = 0) {
  const inner = () => (depth < 3 ? many(2, () => block(depth + 1), pick(["\n", "\n\n"])) : paragraph())
  return pick([
    paragraph,
    paragraph,
    () => indent() + "#".repeat(1 + next(7)) + pick([" ", "", "\t"]) + inline() + pick(["", " ##", "#"]),
    () => indent() + pick(["---", "***", "___", "- - -", "--", "* * *x", "-----"]),
    () => {
      const fence = pick(["```", "~~~", "````"])
      return `${indent()}${fence}${pick(["", "ts", " a b"])}\n${many(4, () => indent() + noise(), "\n")}\n${pick([fence, "", "``", indent() + fence + "x"])}`
    },
    () => many(3, () => `${indent()}>${pick([" ", "", "  "])}${under(inner(), "> ")}`, "\n"),
    () => {
      const mark = pick(["- ", "* ", "+ ", "-\t", "1. ", "2) ", "10. ", "- [ ] ", "- [x] ", "1. [X] ", "-", "1234567890. "])
      return many(3, () => indent() + mark + under(inner(), " ".repeat(next(5))), pick(["\n", "\n", "\n\n", "\n\n\n"]))
    },
    table,
    html,
    () => many(5, noise, "\n"),
  ])()
}
const document = () => many(4, () => block(), pick(["\n", "\n\n", "\n\n", "\r\n", "\r", "\n \n"]))

const hex = (value) => Buffer.from(value, "utf8").toString("hex")
const bytesTo = (value, end) => Buffer.byteLength(value.slice(0, end), "utf8")
const well = (value) => value.toWellFormed()

const styles = createStyles()
const boxed = createMarkdown(styles)
const open = createMarkdown(styles, undefined, { tables: { border: "open" } })
function answerMarkdown({ columns, bare, source }) {
  return (bare ? open : boxed)
    .lines(source, columns)
    .map((row) =>
      row
        .map(({ text, style }) =>
          [hex(text), styles.foregrounds[style], styles.backgrounds[style], styles.attributes[style], hex(styles.links[style])].join(":"),
        )
        .map((span) => `${span},`)
        .join(""),
    )
    .map((row) => `${row}/`)
    .join("")
}

const drawn = createStyles()
const found = drawn.style(defaultTheme.match)
function answerMatches({ x, left, columns, value, query }) {
  let places = ""
  for (let at = findMatch(value, query); at >= 0; at = findMatch(value, query, at + 1)) {
    places += `${bytesTo(value, at)},`
  }
  const cells = createCells(LINE_COLUMNS, 1)
  const rect = { x: 0, y: 0, columns: LINE_COLUMNS, rows: 1 }
  const frame = { cells, styles: drawn, rect, theme: defaultTheme }
  const after = drawMatches(frame, x, 0, value, query, 0, { x: left, y: 0, columns, rows: 1 })
  let row = ""
  for (let at = 0; at < LINE_COLUMNS; at++) {
    row += hex(cellText(cells, at)) + (cells.styles[at] === found ? "^" : ".")
  }
  return `${places} ${after} ${row}`
}

const filter = createFilter()
const lines = []
function answerFilter({ query, settle }) {
  filter.update(lines, query, 0)
  if (!settle) return ""
  while (!filter.done) filter.update(lines, query, 0)
  let out = ""
  for (let index = 0; index < filter.count; index++) out += `${filter.at(index)},`
  return out
}

const TERMS = ["api", "Auth", "error", "GET", "post", "aab", "aaab", "日本", "😀", "é", "É", "ok", " ", "-", "e\u0301"]
const phrase = (most) => many(most, () => pick(TERMS), pick([" ", ""]))
/** Part of a text in the case it has, or in lower case, or something else. */
function queryFor(value) {
  const from = next(value.length)
  const part = well(value.slice(from, from + 1 + next(6))).replaceAll("\ufffd", "a")
  return pick([part, part.toLowerCase(), part.toLowerCase(), pick(TERMS), phrase(2)])
}

const cases = []
const documents = Math.ceil(CASES / 2)
for (let index = 0; index < documents; index++) {
  cases.push({ kind: "m", columns: pick([next(12), next(40), 80, 120]), bare: next(4) === 0, source: well(document()) })
}
for (let index = documents; index < CASES; index++) {
  const value = pick([() => phrase(8), () => well(noise())])()
  const query = queryFor(value)
  cases.push({ kind: "d", x: next(14) - 6, left: next(6), columns: next(26), value, query })
}
// A filter's list grows while its query is typed, changed and cleared.
for (let round = 0; round < 60; round++) {
  for (let index = next(200); index >= 0; index--) cases.push({ kind: "l", value: phrase(5) })
  let query = ""
  for (let step = 0; step < 4; step++) {
    query = pick([query + pick(TERMS), query + pick(TERMS), pick(TERMS), ""])
    cases.push({ kind: "f", query, settle: next(3) > 0 })
  }
}

const written = {
  m: (one) => ["m", one.columns, one.bare ? 1 : 0, hex(one.source)],
  d: (one) => ["d", one.x, one.left, one.columns, hex(one.value), hex(one.query)],
  f: (one) => ["f", hex(one.query), one.settle ? 1 : 0],
  l: (one) => ["l", hex(one.value)],
}
const answers = {
  m: answerMarkdown,
  d: answerMatches,
  f: answerFilter,
  l: ({ value }) => (lines.push(value), ""),
}

// The probe gets a workspace of its own, so it is never part of the repository's.
rmSync(work, { recursive: true, force: true })
mkdirSync(work, { recursive: true })
cpSync(join(root, "btui"), join(work, "btui"), { recursive: true })
cpSync(here, join(work, "markdown_diff"), { recursive: true })
writeFileSync(
  join(work, "workspace.blood"),
  `Workspace {\n    toolchain: "0.0.28"\n    members: ["btui", "markdown_diff"]\n}\n`,
)
writeFileSync(join(work, "cases.txt"), cases.map((one) => `${written[one.kind](one).join(" ")}\n`).join(""))
execFileSync("blood", ["build", "markdown_diff.main", "-o", "probe"], { cwd: work, stdio: "inherit" })
const output = execFileSync(join(work, "probe"), [join(work, "cases.txt")], { maxBuffer: MOST_OUTPUT })
const got = output.toString("latin1").split("\n")

const readable = (answer) =>
  answer.replace(/(?<=^|[,/ .^])[0-9a-f]{2,}(?=[:.^])/g, (text) => JSON.stringify(Buffer.from(text, "hex").toString("utf8")))
const counts = { m: 0, d: 0, f: 0, l: 0 }
let wrong = 0
cases.forEach((one, index) => {
  counts[one.kind]++
  const want = answers[one.kind](one)
  if (want !== got[index] && wrong++ < SHOWN) {
    console.log(`case ${index}: ${JSON.stringify(one)}\n  upstream ${readable(want)}\n  btui     ${readable(got[index] ?? "")}`)
  }
})
console.log(`${counts.m} documents, ${counts.d} searched lines and ${counts.f} filter queries: ${wrong} differ`)
process.exitCode = wrong === 0 && got.length === cases.length + 1 ? 0 : 1
