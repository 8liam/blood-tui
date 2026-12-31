// Runs upstream's key reader over seeded byte streams cut at random places. Prints the operations
// (`ops <seed> <streams>`) or the keys upstream gives for them (`keys <seed> <streams>`), in the
// form tools/harness/key_dump.blood uses.
import { pathToFileURL } from "node:url"

const [mode, seedText, countText, upstream] = process.argv.slice(2)
const { createKeyReader, matchesShortcut } = await import(
  pathToFileURL(`${upstream}/packages/tui/src/terminal/keys.ts`).href
)

let state = Number(seedText) >>> 0
function random() {
  state = (state + 0x6d2b79f5) >>> 0
  let t = state
  t = Math.imul(t ^ (t >>> 15), t | 1)
  t ^= t + Math.imul(t ^ (t >>> 7), t | 61)
  return ((t ^ (t >>> 14)) >>> 0) / 4294967296
}
const below = (n) => Math.floor(random() * n)
const pick = (items) => items[below(items.length)]
const bytes = (text) => Buffer.from(text, "utf8")

const CODES = [0, 1, 8, 9, 13, 27, 31, 32, 65, 97, 99, 127, 233, 304, 931, 7838, 55296, 57343, 57344,
  57376, 57399, 57410, 57413, 57414, 57415, 57416, 57417, 57426, 57427, 57441, 57444, 57449, 63743,
  63744, 128075, 1114111, 1114112, 4294967309]
const FINALS = [..."ABCDEFHIOMPQRSZmtuu~~~abqR@{ "]
const digits = () =>
  pick(["", "0", "01", "1", "2", "3", "27", "200", "201", String(below(30)), String(below(300)),
    String(pick(CODES)), String(1 + below(256)), "9007199254740993", "18014398509481989", "9".repeat(20)])
const field = () => {
  let out = digits()
  while (random() < 0.25) out += ":" + digits()
  return out
}
function csi() {
  const count = below(5)
  const fields = Array.from({ length: count }, field)
  const lead = pick(["", "", "", "", "?", "<", ">", "="])
  const middle = pick(["", "", "", "", "", " ", "!", "$"])
  return "\x1b" + pick(["[", "[", "[", "O"]) + lead + fields.join(";") + middle + pick(FINALS)
}
const mouse = () => `\x1b[<${below(140)};${below(300)};${below(100)}${pick(["M", "m"])}`
const key = () => `\x1b[${pick(CODES)};${1 + below(256)}${pick(["", ":1", ":2", ":3"])}${pick(["", ";" + pick(CODES), ";97:98:55296"])}u`
const reply = () =>
  pick(["\x1b]", "\x1b_"]) +
  pick(["x", "G", "é", "👋", "\x03"]).repeat(pick([0, 1, 20, 63, 126, 127, 128, 253, 254, 300, 2047, 4093, 4094, 5000])) +
  pick(["\x07", "\x1b\\", "\x1b\\", "", "\x1b"])
const paste = () => "\x1b[200~" + pick(["", "rm -rf\r", "é👋\x1b[A", "\x1b[201", "\x1b\x1b[20"]) + pick(["\x1b[201~", "\x1b[201~", ""])
const word = () => pick(["a", "yes\r", "É", "İ", "👋", "ß", "Σ", " ", "\x00", "\x03", "\n", "\x7f", "\t", "\x08", "\x1fz", "\ufeff", "é"])
const escape = () => pick(["\x1b", "\x1b", "\x1b\x1b", "\x1b\x1b\x1b", "\x1bO", "\x1b[", "\x1bx", "\x1b\r", "\x1b👋"])
const broken = () => Buffer.from(Array.from({ length: 1 + below(5) }, () => pick([
  0x80, 0xbf, 0xc0, 0xc2, 0xe0, 0xe2, 0x82, 0xed, 0xa0, 0xef, 0xbb, 0xf0, 0x9f, 0x91, 0x90, 0xf4, 0xf5, 0xff, 0x41, 0x1b,
])))
const noise = () => Buffer.from(Array.from({ length: 1 + below(12) }, () => below(256)))

const kinds = [csi, csi, csi, mouse, key, key, reply, paste, word, word, word, escape, escape, broken, noise]
const SHORTCUTS = ["ctrl+c", "alt+x", "Shift+Tab", "ctrl+space", "space", "cmd+c", "CMD+C", "ctrl++", "é",
  "ctrl+shift+a", "alt+newline", "up", "escape", "i\u0307"]

/** A name as Blood prints the enum case it became. */
const shown = (type, text) => `${type}.` + text.split("-").map((part) => part[0].toUpperCase() + part.slice(1)).join("")
/** The port clamps a mouse cell to what a double holds exactly; upstream keeps the rounded number. */
const cell = (at) => Math.min(at, Number.MAX_SAFE_INTEGER)
const hex = (text) => Buffer.from(text, "utf8").toString("hex")
function line(item) {
  const m = item.mouse
  return [
    item.name, hex(item.text), hex(item.base), shown("KeyEvent", item.event), item.ctrl, item.alt, item.shift, item.alone,
    item.newline ? shown("NewlineByte", item.newline) : "-",
    m ? `${shown("MouseAction", m.action)},${shown("MouseButton", m.button)},${cell(m.x)},${cell(m.y)}` : "-",
    SHORTCUTS.map((shortcut) => (matchesShortcut(item, shortcut) ? "1" : "0")).join(""),
  ].join(" ")
}

/**
 * Decodes a stream as the Encoding Standard says. Node 26's own byte order mark handling drops a
 * U+FEFF in the middle of a stream when the character before it was split across two reads.
 */
function streamDecoder() {
  const decoder = new TextDecoder("utf-8", { ignoreBOM: true })
  let started = false
  return (piece) => {
    const text = decoder.decode(piece, { stream: true })
    const kept = started || !text.startsWith("\ufeff") ? text : text.slice(1)
    started ||= text !== ""
    return kept
  }
}

const out = []
for (let stream = 0; stream < Number(countText); stream++) {
  const escapeDelay = pick([25, 25, 25, 0])
  const sequenceDelay = pick([250, 250, 250, 0])
  const reader = createKeyReader({ escapeDelay, sequenceDelay })
  const decode = streamDecoder()
  const input = Buffer.concat(Array.from({ length: 1 + below(8) }, () => {
    const part = pick(kinds)()
    return typeof part === "string" ? bytes(part) : part
  }))
  const step = (op, run) => {
    if (mode === "ops") {
      out.push(op)
      run()
      return
    }
    for (const item of run()) out.push(line(item))
    out.push(`= ${reader.flushDelay()}`)
  }
  step(`o ${escapeDelay} ${sequenceDelay}`, () => [])
  const longest = pick([1, 3, 12, 80, 6000])
  for (let at = 0; at < input.length; ) {
    const piece = input.subarray(at, at + 1 + below(longest))
    at += piece.length
    step(`r ${piece.toString("hex")}`, () => reader.read(decode(piece)))
    if (random() < 0.15) step("f", () => reader.flush())
  }
  step("f", () => reader.flush())
}
process.stdout.write(out.join("\n") + "\n")
