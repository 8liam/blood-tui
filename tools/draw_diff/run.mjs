// Draws random canvases, charts, bars, shaders, images, sprites, tilemaps and boxes, and moves
// springs, transitions, bodies and fixed steps, with upstream's TypeScript and with btui, and
// compares every cell and every number. Numbers cross as the hex of their 64 bits, so they must
// be equal to the last one.
//
//   node tools/draw_diff/run.mjs [cases of each kind] [seed]
//
// Needs .upstream (tools/setup.sh) and the pinned blood on PATH.
import { execFileSync } from "node:child_process"
import { cpSync, mkdirSync, rmSync, writeFileSync } from "node:fs"
import { dirname, join } from "node:path"
import { fileURLToPath, pathToFileURL } from "node:url"

const here = dirname(fileURLToPath(import.meta.url))
const root = join(here, "../..")
const work = join(root, "build/draw_diff")
const tui = await import(pathToFileURL(join(root, ".upstream/packages/tui/src/index.ts")).href)
const CASES = Number(process.argv[2] ?? 400)
const SHOWN = 5
const MOST_OUTPUT = 1 << 28
const COLUMNS = 24
const ROWS = 8
const MAX_CODE_POINT = 0x10ffff

let state = Number(process.argv[3] ?? 1) >>> 0
function next(limit) {
  state = (state + 0x6d2b79f5) >>> 0
  let value = Math.imul(state ^ (state >>> 15), state | 1)
  value ^= value + Math.imul(value ^ (value >>> 7), value | 61)
  return ((value ^ (value >>> 14)) >>> 0) % limit
}
const pick = (list) => list[next(list.length)]
const list = (count, make) => Array.from({ length: count }, make)
const unit = () => next(1 << 30) / (1 << 30)
const between = (low, high) => low + unit() * (high - low)
const whole = (low, high) => low + next(high - low + 1)
const ODD = [NaN, Infinity, -Infinity, 1e12, -1e12, 1e16, -1e16, 0.5, -0.5, 0, -0]

const view = new DataView(new ArrayBuffer(8))
function bits(value) {
  view.setFloat64(0, Number.isNaN(value) ? NaN : value === 0 ? 0 : value)
  return view.getBigUint64(0).toString(16).padStart(16, "0")
}
const bytesOf = (text) => Buffer.from(text, "utf8").toString("hex") || "-"

/** What a case tells btui: integers as they are, other numbers as bits, texts as hex. */
function recorder() {
  const parts = []
  return {
    parts,
    int: (value) => (parts.push(String(value)), value),
    real: (value) => (parts.push(bits(value)), value),
    text: (value) => (parts.push(bytesOf(value)), value),
  }
}

const app = tui.createTestApp({ columns: COLUMNS, rows: ROWS, view: () => {} })
const frame = app.frame
function screen() {
  const cells = frame.cells
  const styles = frame.styles
  let out = ""
  for (let at = 0; at < cells.chars.length; at++) {
    const id = cells.styles[at]
    const column = at % cells.columns
    const row = Math.floor(at / cells.columns)
    // A cluster's number is its place in a table. The row's text says what it is.
    const char = cells.chars[at]
    out += `${char > MAX_CODE_POINT ? "c" : char.toString(16)}/${cells.widths[at]}/`
    out += id >= 0x80000000 ? id.toString(16) : `${styles.foregrounds[id]}.${styles.backgrounds[id]}`
    out += column === cells.columns - 1 ? `;${bytesOf(tui.rowText(cells, row))};` : ","
  }
  return out
}
const clear = () => tui.fill(frame.cells, frame.rect)
const randomRect = (r) => ({
  x: r.int(whole(-6, COLUMNS)), y: r.int(whole(-3, ROWS)), columns: r.int(whole(-1, COLUMNS + 6)), rows: r.int(whole(-1, ROWS + 3)),
})
const coordinate = () => (next(12) === 0 ? pick(ODD) : next(3) === 0 ? whole(-4, 40) : between(-20, 60))
const values = (r) => {
  const scale = pick([1, 100, 1e6, 0.01])
  return list(r.int(next(30)), () => r.real(next(10) === 0 ? pick(ODD) : between(-scale, scale)))
}
const optional = (r, make) => (r.int(next(2)) ? r.real(make()) : undefined)

const ART = [..."#.*ab@ <>=", "界", "😀", "é", "\u0301"]
const art = (r) => list(r.int(whole(0, 7)), () => r.text(list(next(12), () => pick(ART)).join("")))

const kinds = {
  canvas(r) {
    const canvas = tui.createCanvas(r.int(next(2)) ? "braille" : "blocks")
    canvas.resize(r.int(whole(-1, 20)), r.int(whole(-1, 8)))
    for (let count = r.int(1 + next(8)); count > 0; count--) {
      const call = r.int(next(5))
      const at = list(4, () => r.real(coordinate()))
      const color = r.int(pick([-1, 0xff0000, 0x00ff00, 0x1234567, 0]))
      if (call === 0) canvas.set(at[0], at[1], color)
      if (call === 1) canvas.line(...at, color)
      if (call === 2) canvas.rect(...at, color)
      if (call === 3) canvas.circle(at[0], at[1], at[2], color)
      if (call === 4 && at[0] > 40) canvas.clear(color)
    }
    clear()
    tui.drawCanvas(frame, randomRect(r), canvas)
    return screen()
  },
  chart(r) {
    const series = list(r.int(next(4)), (_, index) => ({ style: { fg: index + 1 }, values: values(r) }))
    const options = { series, min: optional(r, () => between(-50, 50)), max: optional(r, () => between(-50, 50)) }
    clear()
    tui.createChart().draw(frame, randomRect(r), options)
    return screen()
  },
  bars(r) {
    clear()
    const options = { min: optional(r, () => between(-5, 5)), max: optional(r, () => between(-5, 50)) }
    tui.drawSparkline(frame, randomRect(r), values(r), options)
    tui.drawMeter(frame, randomRect(r), r.real(next(8) === 0 ? pick(ODD) : between(-0.2, 1.2)))
    return screen()
  },
  shader(r) {
    const [a, b, c] = list(3, () => r.real(between(-0.2, 0.2)))
    frame.time = r.real(between(0, 5000))
    clear()
    tui.drawShader(frame, randomRect(r), (x, y, time) => tui.rgb(a * x + time * c, b * y, a * y + c * x))
    return screen()
  },
  image(r) {
    const width = r.int(whole(0, 40))
    const height = r.int(whole(0, 40))
    const seed = r.int(next(1000))
    const pixels = new Uint8Array(Math.max(0, width * height * 4 - r.int(next(3))))
    for (let at = 0; at < pixels.length; at++) pixels[at] = (at * seed + (at >> 3) * 31) & 255
    clear()
    tui.drawImage(frame, randomRect(r), tui.createImage(pixels, width, height))
    return screen()
  },
  sprite(r) {
    const palette = { a: { char: "█", fg: "#ff0000" }, "@": { char: r.text(pick(["", "界", "xy"])), bg: 3 } }
    const sprite = tui.createSprite(art(r), palette)
    // Upstream draws every row of a sprite whose y isn't a number over the first row. btui draws none.
    const down = coordinate()
    const at = [r.real(coordinate()), r.real(Number.isNaN(down) ? 0 : down)]
    clear()
    if (r.int(next(2))) tui.drawSprite(frame, sprite, ...at, randomRect(r))
    else tui.drawSprite(frame, sprite, ...at)
    return `${sprite.columns} ${sprite.rows} ${screen()}`
  },
  tilemap(r) {
    const map = tui.createTilemap(art(r), TILES)
    const camera = tui.createCamera()
    camera.x = r.real(pick([whole(-5, 10), whole(-5, 10), between(-5, 10), whole(-5, 10) + 0.5]))
    camera.y = r.real(pick([whole(-3, 6), whole(-3, 6), between(-3, 6)]))
    clear()
    tui.drawTilemap(frame, map, randomRect(r), camera)
    camera.follow(r.real(coordinate()), r.real(coordinate()), r.int(whole(0, 12)), r.int(whole(0, 6)), map)
    return `${bits(camera.x)} ${bits(camera.y)} ${screen()}`
  },
  body(r) {
    const map = tui.createTilemap(art(r), TILES)
    const size = () => r.real(next(15) === 0 ? pick(ODD) : pick([1, 0.5, 2, between(0, 3)]))
    const body = { x: r.real(between(-1, 9)), y: r.real(between(-1, 7)), columns: size(), rows: size() }
    const other = { x: r.real(between(-1, 9)), y: r.real(between(-1, 7)), columns: size(), rows: size() }
    const out = []
    for (let count = r.int(1 + next(6)); count > 0; count--) {
      const move = () => r.real(next(15) === 0 ? pick(ODD) : between(-4, 4))
      out.push(tui.moveBody(map, body, move(), move()), bits(body.x), bits(body.y))
    }
    const key = r.text(pick(["#", "*", "", "?"]))
    out.push(Number(tui.overlaps(body, other)), Number(tui.touches(map, other, key)), map.find(key).length)
    out.push(bytesOf(map.get(other.x, other.y)), Number(map.solid(other.x, other.y)))
    return out.join(" ")
  },
  motion(r) {
    const spring = tui.createSpring(r.real(between(-5, 5)), {
      stiffness: r.real(between(20, 400)), damping: r.real(between(2, 40)), mass: r.real(between(-0.1, 3)), precision: r.real(pick([0.01, 0.1])),
    })
    const easing = r.int(next(4))
    const transition = tui.createTransition(r.real(between(-5, 5)), {
      duration: r.real(pick([0, 100, between(-10, 900)])), easing: [tui.linear, tui.easeIn, tui.easeOut, tui.easeInOut][easing],
    })
    const fixed = tui.createFixedStep(() => {}, { rate: r.real(pick([60, 50, 2000, 0, NaN, between(1, 240)])), most: r.real(pick([250, 1e6, -1, between(0, 400)])) })
    const out = []
    frame.time = 0
    for (let count = r.int(5 + next(40)); count > 0; count--) {
      if (r.int(next(6)) === 0) {
        const target = r.real(between(-20, 20))
        spring.to(target)
        transition.to(target)
      }
      frame.time += r.real(pick([16, 16.666, between(0, 40), between(0, 600)]))
      out.push(bits(spring.update(frame)), bits(spring.velocity), Number(spring.moving))
      out.push(bits(transition.update(frame)), Number(transition.moving), bits(fixed.update(frame)), fixed.ticks)
    }
    return out.join(" ")
  },
  box(r) {
    const cells = tui.createCells(COLUMNS, ROWS)
    cells.ambiguousWidth = r.int(1 + next(2))
    const border = r.int(next(5))
    const title = r.text(pick(["", "Chat", "漢字漢字", "\u0301mark", "a → b ─ c", "Conversation", "👍🏽 ok", "x\u001by"]))
    const rect = randomRect(r)
    const inside = tui.drawBox(cells, rect, { border: BORDERS[border], title, style: 1, titleStyle: 2 })
    const rows = list(ROWS, (_, row) => bytesOf(tui.rowText(cells, row)))
    return [inside.x, inside.y, inside.columns, inside.rows, ...rows, cells.styles.join("")].join(" ")
  },
}
const TILES = { "#": { solid: true, fg: "#888888" }, ".": { char: " " }, a: { char: "界" }, "*": { bg: 4 }, " ": { char: "_" } }
const BORDERS = ["rounded", "single", "double", "heavy", "ascii"]

const cases = Object.entries(kinds).flatMap(([name, run], kind) =>
  list(CASES, () => {
    const r = recorder()
    r.int(kind)
    const wanted = run(r)
    return { name, wanted, line: r.parts.join(" ") }
  }),
)

// The probe gets a workspace of its own, so it is never part of the repository's.
rmSync(work, { recursive: true, force: true })
mkdirSync(work, { recursive: true })
cpSync(join(root, "btui"), join(work, "btui"), { recursive: true })
cpSync(here, join(work, "draw_diff"), { recursive: true })
writeFileSync(
  join(work, "workspace.blood"),
  `Workspace {\n    toolchain: "0.0.28"\n    members: ["btui", "draw_diff"]\n}\n`,
)
writeFileSync(join(work, "cases.txt"), `${cases.map((one) => one.line).join("\n")}\n`)
execFileSync("blood", ["build", "draw_diff.main", "-o", "probe"], { cwd: work, stdio: "inherit" })
const got = execFileSync(join(work, "probe"), [join(work, "cases.txt")], { maxBuffer: MOST_OUTPUT })
  .toString("latin1")
  .split("\n")

const wrong = {}
cases.forEach((one, index) => {
  if (one.wanted === got[index]) return
  wrong[one.name] = (wrong[one.name] ?? 0) + 1
  if (wrong[one.name] > SHOWN) return
  let at = 0
  while (one.wanted[at] === got[index]?.[at]) at++
  const near = (text) => text?.slice(Math.max(0, at - 40), at + 60)
  console.log(`${one.name} ${index}: ${one.line.slice(0, 300)}\n  at ${at}\n  upstream ${near(one.wanted)}\n  btui     ${near(got[index])}`)
})
const count = Object.values(wrong).reduce((sum, value) => sum + value, 0)
console.log(`${CASES} cases each of ${Object.keys(kinds).join(", ")}: ${count} differ ${JSON.stringify(wrong)}`)
process.exitCode = count === 0 && got.length === cases.length + 1 ? 0 : 1
