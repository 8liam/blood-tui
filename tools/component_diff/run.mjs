// Sends the same random keys, clicks, drags, wheel reports, pastes, pauses and resizes to
// upstream's components and to btui's, and after each compares what the app was told, the focus,
// the cursor, the text and the style of every cell.
//
//   node tools/component_diff/run.mjs [scripts] [seed] [steps in each] [kind]
//
// Needs .upstream (tools/setup.sh) and the pinned blood on PATH. For each kind of screen that
// differs, it prints the shortest input it found that shows the difference.
import { execFileSync } from "node:child_process"
import { cpSync, mkdirSync, rmSync, writeFileSync } from "node:fs"
import { dirname, join } from "node:path"
import { fileURLToPath, pathToFileURL } from "node:url"

const here = dirname(fileURLToPath(import.meta.url))
const root = join(here, "../..")
const work = join(root, "build/component_diff")
const tui = await import(pathToFileURL(join(root, ".upstream/packages/tui/src/index.ts")).href)
const SCRIPTS = Number(process.argv[2] ?? 390)
const SEED = Number(process.argv[3] ?? 1)
const STEPS = Number(process.argv[4] ?? 50)
const ONLY = process.argv[5]
const MOST_OUTPUT = 1 << 30
const PROBE_LIMIT_MS = 60_000

// The screens. component_diff.blood draws the same ones.

const LISTBOX = 0
const LISTBOX_MULTIPLE = 1
const TABLE = 2
const TREE = 3
const SCROLL_AREA = 4
const SCROLL_TO_END = 5
const INPUTS = 6
const TEXTAREA = 7
const LISTBOX_AUTOMATIC = 8
const CONTROLS = 9
const GROUPS = 10
const DIALOG = 11
const FORM = 12
const KINDS = 13

const item = (value, label) => ({ value, label })
const items = [
  item("a", "Alpha"), item("b", "Bravo"), item("zz", "gap"), item("c", "漢字 wide label"),
  item("d", "Delta"), item("e", "Echo"), item("f", undefined), item("g", "Golf"),
  item("dd", "delta two"), item("h", "Hotel"), item("i", "India é"), item("j", "Juliett"),
  item("", "None"),
]
const columns = [{ label: "Name" }, { label: "N", width: 4, align: "right" }, { label: "漢字col" }]
const rows = [
  ["r1", ["one", "1", "x"]], ["r2", ["two", "22222", "漢字漢字漢字"]], ["r3", ["three"]], ["r4", []],
  ["r5", ["five", "5", "y", "extra"]], ["r6", ["six\tz", "6", ""]], ["r7", ["seven", "-7", "e"]],
].map(([value, cells]) => ({ value, cells }))
const nodes = [
  { value: "a", label: "Alpha", children: [item("a1", "One"), { value: "a2", label: "Two", children: [item("x", "Deep")] }] },
  { value: "b", label: "Beta", disabled: true, children: [item("b1", "Bee")] },
  item("c", "漢字"),
  { value: "d", label: "Dee", children: [item("d1", "One")] },
]
const lines = [
  "line one", "second line is quite long, longer than wide", "", "漢字漢字漢字漢字漢字漢字漢字漢字", "tab\there",
  "e\u0301accent", "seven", "eight \u001b[31m", "nine", "ten", "eleven", "twelve",
]
const history = ["old one", "older", "new\nline"]
const fields = [
  { name: "n", label: "Name", required: true, maxLength: 5 },
  { name: "t", label: "Text", type: "textarea", rows: 2, description: "some words" },
  { name: "z", defaultValue: "zed" },
]

let log = []
let open = false
const joined = (values) => values.join(",")
const pairs = (values) => Object.entries(values).map(([name, value]) => `${name}=${value}`).join(";")
const decimal = (value) => (Number.isInteger(value) ? `${value}.0` : String(value))
const says = (what, text = String) => (value, details) => {
  log.push(`${what} ${text(value)} ${details.reason}/${details.source}`)
}
const row = (y, columns) => ({ x: 0, y, columns, rows: 1 })

function drawListbox(frame, more) {
  const props = { id: "l", items, onHighlight: says("hi"), onValueChange: says("ch"), ...more }
  tui.Listbox.Root(frame, props, (root) => tui.Listbox.Content(root, frame.rect))
}

function drawControls(frame) {
  const wide = frame.rect.columns
  tui.Select.Root(
    frame,
    { id: "se", items, label: "Pick", placeholder: "none", onHighlight: says("hi"), onValueChange: says("ch"), onOpenChange: says("op") },
    (root) => tui.Select.Content(root, { x: 0, y: 0, columns: wide, rows: 5 }),
  )
  tui.Slider.Root(frame, { id: "sl", label: "V", min: -5, max: 5, step: 0.5, onValueChange: says("sl", decimal) }, (root) =>
    tui.Slider.Content(root, row(1, wide)),
  )
  tui.Switch.Root(frame, { id: "sw", label: "Sw", onCheckedChange: says("sw") }, (root) => tui.Switch.Content(root, row(2, wide)))
  tui.Tabs.Root(frame, { id: "ta", items, onValueChange: says("ta") }, (root) => tui.Tabs.List(root, row(3, wide)))
  tui.Button.Root(frame, { id: "bu", label: "Go", onPress: () => log.push("press") }, (root) => tui.Button.Content(root, row(4, wide)))
}

function drawDialog(frame) {
  tui.Listbox.Root(frame, { id: "l", items, typeahead: false, onValueChange: says("ch") }, (root) => tui.Listbox.Content(root, frame.rect))
  const onOpenChange = (value, details) => {
    says("op")(value, details)
    open = value
  }
  tui.Dialog.Root(frame, { id: "d", open, title: "Title 漢", onOpenChange }, (root) =>
    tui.Dialog.Content(root, tui.center(frame.rect, 14, 4), (part) => {
      const [text, button] = tui.split(part.rect, "rows", [1, 1])
      tui.Input.Root(frame, { id: "di" }, (field) => tui.Input.Field(field, text))
      const onPress = () => {
        log.push("ok")
        open = false
      }
      tui.Button.Root(frame, { id: "db", label: "OK", onPress }, (ok) => tui.Button.Content(ok, button))
    }),
  )
}

const VIEWS = {
  [LISTBOX]: (frame) => drawListbox(frame, {}),
  [LISTBOX_MULTIPLE]: (frame) =>
    drawListbox(frame, { selectionMode: "multiple", anchor: "end", loop: false, onSelectedValuesChange: says("sel", joined) }),
  [LISTBOX_AUTOMATIC]: (frame) => drawListbox(frame, { activation: "automatic", wheelAsArrows: true, defaultValue: "e" }),
  [TABLE]: (frame) =>
    tui.Table.Root(
      frame,
      { id: "t", columns, rows, selectionMode: "multiple", onHighlight: says("hi"), onValueChange: says("ch"), onSelectedValuesChange: says("sel", joined) },
      (root) => tui.Table.Content(root, frame.rect),
    ),
  [TREE]: (frame) =>
    tui.Tree.Root(
      frame,
      { id: "t", items: nodes, defaultExpanded: ["a", "b"], onExpandedChange: says("ex", joined), onHighlight: says("hi"), onValueChange: says("ch") },
      (root) => tui.Tree.Content(root, frame.rect),
    ),
  [SCROLL_AREA]: (frame) =>
    tui.ScrollArea.Root(frame, { id: "s", lines, selectable: true, onOffsetChange: says("off") }, (root) => tui.ScrollArea.Viewport(root, frame.rect)),
  [SCROLL_TO_END]: (frame) =>
    tui.ScrollArea.Root(frame, { id: "s", lines, stickToEnd: true, anchor: "end", onOffsetChange: says("off") }, (root) =>
      tui.ScrollArea.Viewport(root, frame.rect),
    ),
  [INPUTS]: (frame) => {
    const [one, two] = tui.split(frame.rect, "rows", [1, 1])
    const onSubmit = (value) => log.push(`sub ${value}`)
    tui.Input.Root(
      frame,
      { id: "i", defaultValue: "hello 漢字 world", history, suggestion: "sug\tgest", selectable: true, onValueChange: says("ch"), onSubmit },
      (root) => tui.Input.Field(root, one),
    )
    tui.Input.Root(frame, { id: "j", placeholder: "place", maxLength: 9, onValueChange: says("ch2") }, (root) => tui.Input.Field(root, two))
  },
  [TEXTAREA]: (frame) =>
    tui.Textarea.Root(
      frame,
      {
        id: "x",
        maxLength: 66,
        defaultValue: "first line here\n\n漢字漢字漢字 mixed words wrap\nlast",
        history,
        selectable: true,
        onValueChange: says("ch"),
        onSubmit: (value) => log.push(`sub ${value}`),
      },
      (root) => tui.Textarea.Field(root, frame.rect),
    ),
  [CONTROLS]: drawControls,
  [GROUPS]: (frame) => {
    const [left, right] = tui.split(frame.rect, "columns", [10, -1])
    const onSubmit = (values) => log.push(`sub ${joined(values)}`)
    tui.CheckboxGroup.Root(frame, { id: "c", items, onHighlight: says("hi"), onValueChange: says("ch", joined), onSubmit }, (root) =>
      tui.CheckboxGroup.Content(root, left),
    )
    tui.RadioGroup.Root(frame, { id: "r", items, onHighlight: says("rhi"), onValueChange: says("rch") }, (root) => tui.RadioGroup.Content(root, right))
  },
  [DIALOG]: drawDialog,
  [FORM]: (frame) =>
    tui.Form.Root(
      frame,
      { id: "f", fields, onValuesChange: says("ch", pairs), onSubmit: (values) => log.push(`sub ${pairs(values)}`), onCancel: () => log.push("cancel") },
      (root) => tui.Form.Content(root, frame.rect),
    ),
}

/** What the dialog's app does with a key no component takes: `o` opens the dialog. */
function dialogKeys(key) {
  if (!key.mouse) {
    log.push(`key ${key.base}`)
  }
  if (!tui.matchesShortcut(key, "o")) {
    return false
  }
  open = true
  return true
}

function start(kind, columns, rows) {
  log = []
  open = false
  const keys = kind === DIALOG ? dialogKeys : undefined
  return tui.createTestApp({ columns, rows, mouse: true, colors: "truecolor", view: VIEWS[kind], keys })
}

// What a step left

const color = (value) => (value === "default" ? "-" : typeof value === "number" ? `i${value}` : `r${Number.parseInt(value.slice(1), 16)}`)
const FLAGS = [["bold", "b"], ["dim", "d"], ["underline", "u"], ["inverse", "v"], ["strikethrough", "s"], ["italic", "i"]]
const styleOf = (cell) => color(cell.fg) + color(cell.bg) + FLAGS.map(([name, mark]) => (cell[name] ? mark : "")).join("")

/** The events come in btui's order, which has none within a step: a component returns them all at once. */
const inOrder = (events) => [...events].sort().join("; ").replaceAll("\n", "\\n")

function seen(app, step) {
  const events = inOrder(log)
  log = []
  // btui settles after every step.
  app.frame.redraw()
  app.settle()
  let out = `${step} | ${app.focused()} | ${events} |`
  const cursor = app.frame.cursor
  if (cursor) {
    out += ` ${cursor.x},${cursor.y}`
  }
  for (const line of app.screen()) {
    out += ` [${line}]`
  }
  let last = ""
  const { columns, rows } = app.frame.rect
  for (let y = 0; y < rows; y++) {
    for (let x = 0; x < columns; x++) {
      const style = styleOf(app.cell(x, y))
      if (style !== last) {
        out += ` ${x},${y}:${style}`
        last = style
      }
    }
  }
  return out
}

const hexOf = (text) => Buffer.from(text).toString("hex")

function replay(script) {
  let app
  return script.map((step) => {
    const [what, one, two, three] = step.split(" ")
    if (what === "S") {
      app = start(Number(one), Number(two), Number(three))
    } else if (what === "p") {
      app.press(one)
    } else if (what === "t") {
      app.type(one)
    } else if (what === "h") {
      app.input(Buffer.from(one, "hex").toString())
    } else if (what === "a") {
      app.advance(Number(one))
    } else {
      app.resize(Number(one), Number(two))
    }
    return seen(app, step)
  })
}

function replayHere(script) {
  const file = join(work, "script.txt")
  writeFileSync(file, script.join("\n"))
  const out = execFileSync(join(work, "probe"), [file], { maxBuffer: MOST_OUTPUT, timeout: PROBE_LIMIT_MS })
  return out.toString().split("\n")
}

// The input

let state = SEED >>> 0
function next(limit) {
  state = (state + 0x6d2b79f5) >>> 0
  let value = Math.imul(state ^ (state >>> 15), state | 1)
  value ^= value + Math.imul(value ^ (value >>> 7), value | 61)
  return ((value ^ (value >>> 14)) >>> 0) % limit
}
const pick = (list) => list[next(list.length)]

const KEYS = (
  "down up down up left right home end pageup pagedown space enter tab shift+tab escape shift+down shift+up " +
  "shift+left shift+right shift+home shift+end shift+pagedown ctrl+a ctrl+e ctrl+w ctrl+u ctrl+k ctrl+y ctrl+b ctrl+f " +
  "ctrl+d ctrl+j ctrl+z ctrl+c ctrl+t ctrl+_ ctrl+p ctrl+n ctrl+left ctrl+right ctrl+home ctrl+end ctrl+space " +
  "ctrl+shift+left alt+b alt+f alt+d alt+backspace alt+enter alt+left alt+right alt+up alt+down backspace delete " +
  "shift+enter shift+space insert f1 d o a x J"
).split(" ")
const TYPED = ["del", "al", "n", "漢", "e\u0301", "x", "2", "in", "👨‍👩‍👧", "🇺", "ß"]
const PASTED = ["pa\nste", "漢字", "\t\r\nq", "\u0007x", ""]
const ESC = "\u001b"
const RAW = [`ab${ESC}[Dc`, `${ESC}[I`, `${ESC}[O`, "\u0001x"]
/** Keys that move, of which several may come in one read. */
const MOVES = ["A", "B", "C", "D", "F", "H", "5~", "6~", "1;2A", "1;2B"].map((end) => `${ESC}[${end}`)
const LEFT = 0
const RIGHT = 2
const SHIFT = 4
const CTRL = 16
const DRAG = 32
const MOVE = 35
const WHEEL_UP = 64
const WHEEL_DOWN = 65

function mouseStep(columns, rows) {
  const x = next(columns + 1) + 1
  const y = next(rows + 1) + 1
  const report = (button, end = "M") => `${ESC}[<${button};${x};${y}${end}`
  const click = (button) => report(button) + report(button, "m")
  return hexOf(
    pick([
      click(LEFT), click(LEFT) + click(LEFT), report(LEFT), report(LEFT, "m"), report(DRAG), report(MOVE), click(RIGHT),
      click(SHIFT), click(CTRL), report(WHEEL_UP), report(WHEEL_DOWN), report(WHEEL_DOWN) + report(WHEEL_DOWN),
      report(WHEEL_UP) + report(WHEEL_UP) + report(WHEEL_DOWN),
    ]),
  )
}

const KEY_STEPS = 12
const TYPED_STEPS = 14
const MOUSE_STEPS = 18
const PASTE_STEPS = 19
const BURST_STEPS = 21
const ALL_STEPS = 22
const PAUSE_MS = 10

function randomStep(size) {
  const roll = next(ALL_STEPS)
  if (roll < KEY_STEPS) {
    return `p ${pick(KEYS)}`
  }
  if (roll < TYPED_STEPS) {
    return `t ${pick(TYPED)}`
  }
  if (roll < MOUSE_STEPS) {
    return `h ${mouseStep(size.columns, size.rows)}`
  }
  if (roll < PASTE_STEPS) {
    return `h ${hexOf(next(2) ? `${ESC}[200~${pick(PASTED)}${ESC}[201~` : pick(RAW))}`
  }
  if (roll < BURST_STEPS) {
    return `h ${hexOf(Array.from({ length: next(3) + 2 }, () => pick(MOVES)).join(""))}`
  }
  if (next(3)) {
    return `a ${PAUSE_MS}`
  }
  size.columns = next(40) + 1
  size.rows = next(12) + 1
  return `r ${size.columns} ${size.rows}`
}

function randomScript(kind) {
  const size = { columns: next(35) + 4, rows: next(9) + 1 }
  const script = [`S ${kind} ${size.columns} ${size.rows}`]
  for (let step = 0; step < STEPS; step++) {
    script.push(randomStep(size))
  }
  return script
}

// The comparison

/** Upstream's typeahead forgets by the real clock, which a test can't move: so do both sides here. */
const firstDifference = (wanted, got) => wanted.findIndex((line, index) => line !== got[index])

/** Drops the steps a difference doesn't need. */
function shortest(script) {
  let kept = script
  for (let size = 16; size >= 1; size = Math.floor(size / 2)) {
    for (let at = kept.length - 1 - size; at >= 1; at -= size) {
      const shorter = [...kept.slice(0, at), ...kept.slice(at + size)]
      const found = firstDifference(replay(shorter), replayHere(shorter))
      if (found >= 0) {
        kept = shorter.slice(0, found + 1)
        at = Math.min(at, kept.length - size)
      }
    }
  }
  return kept
}

const readable = (step) => (step.startsWith("h ") ? `h ${JSON.stringify(Buffer.from(step.slice(2), "hex").toString())}` : step)

// The probe gets a workspace of its own, so it is never part of the repository's.
rmSync(work, { recursive: true, force: true })
mkdirSync(work, { recursive: true })
cpSync(join(root, "btui"), join(work, "btui"), { recursive: true })
cpSync(here, join(work, "component_diff"), { recursive: true })
writeFileSync(join(work, "workspace.blood"), 'Workspace {\n    toolchain: "0.0.28"\n    members: ["btui", "component_diff"]\n}\n')
execFileSync("blood", ["build", "component_diff.main", "-o", "probe"], { cwd: work, stdio: "inherit" })

const scripts = Array.from({ length: SCRIPTS }, (_, index) => randomScript(ONLY === undefined ? index % KINDS : Number(ONLY)))
const got = replayHere(scripts.flat())
let at = 0
const different = new Map()
for (const script of scripts) {
  const found = firstDifference(replay(script), got.slice(at, at + script.length))
  at += script.length
  if (found >= 0) {
    const kind = script[0].split(" ")[1]
    different.set(kind, [...(different.get(kind) ?? []), script.slice(0, found + 1)])
  }
}
for (const [kind, failed] of different) {
  const script = shortest(failed[0])
  console.error(`\nscreen ${kind}: ${failed.length} scripts differ, such as`)
  console.error(`  ${script.map(readable).join("\n  ")}`)
  console.error(`upstream ${replay(script).at(-1)}`)
  console.error(`btui     ${replayHere(script)[script.length - 1]}`)
}
const count = [...different.values()].flat().length
console.log(`${SCRIPTS} scripts of ${STEPS} steps, ${count} different`)
process.exitCode = count === 0 ? 0 : 1
