// Runs generated strings through upstream's text and cells, and through btui's, and compares
// every answer. Upstream counts UTF-16 units, so its offsets are turned into bytes first.
//
//   node tools/text_diff/run.mjs [cases] [seed]
//
// Needs .upstream (tools/setup.sh) and the pinned blood on PATH.
import { execFileSync } from "node:child_process"
import { cpSync, mkdirSync, rmSync, writeFileSync } from "node:fs"
import { dirname, join } from "node:path"
import { fileURLToPath } from "node:url"

const here = dirname(fileURLToPath(import.meta.url))
const root = join(here, "../..")
const upstream = join(root, ".upstream/packages/tui/src")
const work = join(root, "build/text_diff")
const CASES = Number(process.argv[2] ?? 6000)
const SCREEN = [12, 2]
const MOST_OUTPUT = 1 << 28
const SHOWN = 5

const text = await import(join(upstream, "text/text.ts"))
const width = await import(join(upstream, "text/width.ts"))
const cellsOf = await import(join(upstream, "cells/cells.ts"))

let state = Number(process.argv[3] ?? 1) >>> 0
function next(limit) {
  state = (state + 0x6d2b79f5) >>> 0
  let value = Math.imul(state ^ (state >>> 15), state | 1)
  value ^= value + Math.imul(value ^ (value >>> 7), value | 61)
  return ((value ^ (value >>> 14)) >>> 0) % limit
}
const pick = (list) => list[next(list.length)]
const between = (low, high) => String.fromCodePoint(low + next(high - low + 1))

const anyScalar = () => {
  const point = next(0x110000 - 0x800)
  return String.fromCodePoint(point >= 0xd800 ? point + 0x800 : point)
}
const kinds = [
  () => between(0x20, 0x7e),
  () => between(0x61, 0x7a) + between(0x61, 0x7a) + between(0x61, 0x7a),
  () => pick([" ", " ", "  ", "\t", "\n", "\r", "\r\n"]),
  () => between(0x4e00, 0x9fff) + between(0x3041, 0x30ff),
  () => pick([..."。、，（）「」『』…”“’ー々ｯﾞ！？!),.([{"]),
  () => between(0xac00, 0xd7a3),
  () => pick(["\u1100\u1161\u11a8", "\u1161", "\ud7b0"]),
  () => between(0x300, 0x36f),
  () => pick(["\u200d", "\ufe0f", "\ufe0e", "\u20e3", "\u200b", "\u2060", "\ufeff", "\u00a0", "\u202f", "\u00ad"]),
  () => between(0x1f1e6, 0x1f1ff),
  () => between(0x1f1e6, 0x1f1ff) + between(0x1f1e6, 0x1f1ff),
  () => pick([..."0123456789#*"]) + pick(["\ufe0f\u20e3", "\u20e3", "\ufe0f"]),
  () => pick(["👨‍👩‍👧‍👦", "👩🏽‍🚀", "❤️‍🔥", "🏳️‍🌈", "❤‍❤", "☝🏽", "👍", "☺", "©", "™"]),
  () => between(0x1f3fb, 0x1f3ff),
  () => between(0x1f300, 0x1faff),
  () => between(0, 0x1f) + between(0x7f, 0x9f),
  () => pick([..."±·°§×÷─│┌█①☆"]),
  () => between(0x590, 0x10ff),
  anyScalar,
]
function sample() {
  const few = [pick(kinds), pick(kinds), pick(kinds)]
  let out = ""
  for (let count = next(24); count > 0; count--) {
    out += (next(3) === 0 ? pick(kinds) : pick(few))()
  }
  return out
}

const hex = (value) => Buffer.from(value, "utf8").toString("hex")
const bytesTo = (value, end) => Buffer.byteLength(value.slice(0, end), "utf8")

function kindsLine() {
  const out = Buffer.alloc(0x110000)
  for (let point = 0; point < out.length; point++) {
    out[point] =
      0x30 +
      width.codePointWidth(point) * 3 +
      width.codePointWidth(point, 2) +
      (width.isPictographic(point) ? 9 : 0) +
      (width.isRegionalIndicator(point) ? 18 : 0)
  }
  return out.toString("latin1")
}

function offsets(value) {
  const starts = []
  for (let at = 0; at <= value.length; at += (value.codePointAt(at) ?? 0) > 0xffff ? 2 : 1) {
    starts.push(at)
  }
  const total = Buffer.byteLength(value, "utf8")
  const third = starts.findLast((at) => bytesTo(value, at) <= Math.floor(total / 3))
  return starts
    .map((at) => {
      const kept = text.insertPrefixEnd(value, third, at)
      return [
        bytesTo(value, text.clusterBoundary(value, at)),
        bytesTo(value, text.prefixEnd(value, at)),
        bytesTo(value, third + kept) - bytesTo(value, third),
      ].join(":")
    })
    .map((part) => `${part},`)
    .join("")
}

const cells = cellsOf.createCells(...SCREEN)
function answer({ value, columns, ambiguous, x, y, right, left }) {
  let clusters = ""
  for (let at = 0; at < value.length; ) {
    const packed = text.clusterAt(value, at, ambiguous)
    at = text.clusterEnd(packed)
    clusters += `${bytesTo(value, at)}:${text.clusterWidth(packed)},`
  }
  cells.ambiguousWidth = ambiguous
  const column = cellsOf.write(cells, x, y, value, 0, right, left)
  const rows = Array.from({ length: SCREEN[1] }, (_, row) => `${hex(cellsOf.rowText(cells, row))},`)
  return [
    clusters,
    text.widthOf(value, ambiguous),
    text.wrap(value, columns, ambiguous).map((line) => `${hex(line)},`).join(""),
    hex(text.truncate(value, columns, undefined, ambiguous)),
    hex(text.truncate(value, columns, "漢.", ambiguous)),
    offsets(value),
    column,
    rows.join(""),
  ].join(" ")
}

const cases = Array.from({ length: CASES }, () => ({
  value: sample(),
  columns: next(30) - 1,
  ambiguous: 1 + next(2),
  x: next(18) - 5,
  y: next(4) - 1,
  right: next(18) - 2,
  left: next(8) - 2,
}))
const input = cases.map((one) =>
  [hex(one.value), one.columns, one.ambiguous, one.x, one.y, one.right, one.left].join(" "),
)

// The probe gets a workspace of its own, so it is never part of the repository's.
rmSync(work, { recursive: true, force: true })
mkdirSync(work, { recursive: true })
cpSync(join(root, "btui"), join(work, "btui"), { recursive: true })
cpSync(here, join(work, "text_diff"), { recursive: true })
writeFileSync(
  join(work, "workspace.blood"),
  `Workspace {\n    toolchain: "0.0.28"\n    members: ["btui", "text_diff"]\n}\n`,
)
writeFileSync(join(work, "cases.txt"), `${input.join("\n")}\n`)
execFileSync("blood", ["build", "text_diff.main", "-o", "probe"], { cwd: work, stdio: "inherit" })
const output = execFileSync(join(work, "probe"), [join(work, "cases.txt")], { maxBuffer: MOST_OUTPUT })
const got = output.toString("latin1").split("\n")

let wrong = 0
const wanted = kindsLine()
for (let point = 0; point < wanted.length; point++) {
  if (wanted[point] !== got[0][point] && wrong++ < SHOWN) {
    console.log(`U+${point.toString(16)}: upstream ${wanted[point]}, btui ${got[0][point]}`)
  }
}
cases.forEach((one, index) => {
  const want = answer(one)
  if (want !== got[index + 1] && wrong++ < SHOWN) {
    console.log(`case ${index}: ${JSON.stringify(one)}\n  upstream ${want}\n  btui     ${got[index + 1]}`)
  }
})
console.log(`${wanted.length} code points and ${cases.length} strings: ${wrong} differ`)
process.exitCode = wrong === 0 && got[0].length === wanted.length ? 0 : 1
