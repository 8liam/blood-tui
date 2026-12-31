// Checks the renderer against upstream's, byte for byte: draws seeded sequences of frames with
// upstream's TypeScript, records each call and its bytes, runs the same calls on the port, and
// compares. Usage: node tools/renderer_diff/run.mjs [sequences] [first seed]
//
// The record is little-endian 32-bit numbers. It starts with how many sequences it has. One is
// its options, then calls, each a number from CALL and what it takes, up to CALL.end. Text is its
// size in bytes, then the bytes. A call that gives bytes writes them the same way to the output.
import { execFileSync } from "node:child_process"
import { cpSync, mkdirSync, readFileSync, rmSync, writeFileSync } from "node:fs"
import { dirname, join, resolve } from "node:path"
import { fileURLToPath, pathToFileURL } from "node:url"

const here = dirname(fileURLToPath(import.meta.url))
const root = resolve(here, "../..")
const upstream = process.env.UPSTREAM ?? join(root, ".upstream")
const { clear, createCells, createRenderer, createStyles, fill, setCell, setCluster, write } =
  await import(pathToFileURL(join(upstream, "packages/tui/src/index.ts")).href)

const CALL = {
  end: 0, render: 1, shapeBytes: 2, shapeReset: 3, print: 4, leave: 5, resize: 6, invalidate: 7,
  style: 8, fillStyles: 9,
}
const DEPTHS = ["none", "16", "256", "truecolor"]
const SHAPES = [undefined, "block", "underline", "bar"]
const LINES = [
  "hello", "世界", "👍🏽", "e\u0301 x", "漢字 and words", "═►", "abc", "a\r\nb", "\u1100\u1161\u11a8",
  "👨‍👩‍👧‍👦|", "🇦🇺🇯🇵", "tab\tstop", "\x1b]52;c;aGk=\x07", "trailing \u3000\u00a0", "ｆｕｌｌ", "x\u200b\ufeff",
]
const CLUSTERS = ["e\u0301", "x", "n\u0303", "a\x1b", " \u0301", "\u{10eeee}\u0305\u030d", " \u3000"]
const POINTS = [0x61, 0x7a, 0xe9, 0x3bb, 0x430, 0, 0x1f600, 0xd800, 0x20, 0x20, 0x110000, 0xa0]
const RAW = [0x07, 0x1b, 0x7f, 0x9b, 0xd900, 0x110000, 0x7fffffff, 0x80000384, 0x3000, 0x85, 0x0a, 0xfeff]
const URLS = ["", "", "https://example.com/x", "https://example.com/\x1b]b\x07", "https://é.example/漢"]

const sequences = Number(process.argv[2] ?? 600)
const firstSeed = Number(process.argv[3] ?? 1)

const expected = []
const counts = {}
let record = Buffer.alloc(1 << 20)
let recorded = 0
function reserve(more) {
  if (recorded + more > record.length) {
    record = Buffer.concat([record], Math.max(record.length * 2, recorded + more))
  }
}
function word(value) {
  reserve(4)
  recorded = record.writeUInt32LE(value >>> 0, recorded)
}
function text(value) {
  const bytes = Buffer.from(value, "utf8")
  word(bytes.length)
  reserve(bytes.length)
  recorded += bytes.copy(record, recorded)
}

function createRandom(seed) {
  let state = Math.imul(seed, 0x9e3779b1) >>> 0
  const next = () => {
    state = (state + 0x6d2b79f5) >>> 0
    let mixed = Math.imul(state ^ (state >>> 15), state | 1)
    mixed ^= mixed + Math.imul(mixed ^ (mixed >>> 7), mixed | 61)
    return ((mixed ^ (mixed >>> 14)) >>> 0) / 4294967296
  }
  const below = (limit) => Math.floor(next() * limit)
  return { below, chance: (odds) => next() < odds, pick: (values) => values[below(values.length)] }
}

function sequence(seed) {
  const { below, chance, pick } = createRandom(seed)
  const depth = seed % 4
  const inline = below(5) < 2
  const plain = below(8) === 0
  // One in 60 draws ever-new colors, for how a color is reduced to what the terminal shows.
  const colorful = seed % 60 < 4
  word(depth)
  word(inline ? 1 : 0)
  word(plain ? 1 : 0)
  const styles = createStyles()
  const renderer = createRenderer(styles, { colors: DEPTHS[depth], inline, plain })
  let palette = [0]
  let call = 0

  const does = (name) => {
    word(CALL[name])
    counts[name] = (counts[name] ?? 0) + 1
    call++
  }
  const gives = (name, bytes) => expected.push({ seed, call, name, bytes: Buffer.from(bytes) })

  function putCells(cells) {
    word(cells.columns)
    word(cells.rows)
    for (let at = 0; at < cells.chars.length; at++) {
      word(cells.chars[at])
      word(cells.styles[at])
      word(cells.widths[at])
    }
    word(cells.clusters.length)
    cells.clusters.forEach(text)
  }

  function putCursor(cursor) {
    word(cursor ? 1 : 0)
    if (cursor) {
      word(cursor.x)
      word(cursor.y)
      word(SHAPES.indexOf(cursor.shape))
      word(cursor.blink === false ? 0 : 1)
    }
  }

  function color() {
    const kind = below(4)
    return kind === 0 ? "default" : kind === 1 ? below(256) : `#${hex(below(0x1000000))}`
  }

  function style(fg = color(), bg = color(), attrs = chance(0.5) ? below(64) : 0, link = pick(URLS)) {
    const on = (bit) => (attrs & bit) !== 0
    const id = styles.style({
      fg, bg, link, bold: on(1), dim: on(2), italic: on(4), underline: on(8), inverse: on(16),
      strikethrough: on(32),
    })
    does("style")
    for (const value of [fg, bg]) {
      word(value === "default" ? -1 : typeof value === "number" ? value : 0x1000000 | parseInt(value.slice(1), 16))
    }
    word(attrs)
    text(link)
    const bytes = Buffer.alloc(4)
    bytes.writeUInt32LE(id)
    gives("style", bytes)
    return id
  }

  function newPalette() {
    palette = [0, 0, styles.rgb(below(0x1000000), 0x203040), styles.rgb(0xff8800, below(0x1000000))]
    for (let index = 0; index < 5; index++) {
      palette.push(style())
    }
  }

  function draw(cells, moves) {
    const { columns, rows } = cells
    for (let move = 0; move < moves; move++) {
      const x = below(columns + 4) - 2
      const y = below(rows + 1)
      const id = pick(palette)
      const kind = below(20)
      if (kind < 8) {
        write(cells, x, y, pick(LINES), id)
      } else if (kind < 11) {
        setCell(cells, x, y, pick(POINTS), id)
      } else if (kind < 13) {
        setCluster(cells, x, y, pick(CLUSTERS), id)
      } else if (kind < 15) {
        fill(cells, { x, y, columns: 1 + below(8), rows: 1 + below(2) }, id)
      } else if (kind === 15) {
        write(cells, 0, y, " ".repeat(columns), 0)
      } else if (kind === 16) {
        clear(cells)
      } else if (kind === 17) {
        // Everything packed: a shader's cells.
        for (let at = 0; at < cells.styles.length; at++) {
          cells.styles[at] = styles.rgb(at * 2049 * (move + 1), below(3) * 0x404040)
        }
      } else if (kind === 18 && cells.chars.length > 0) {
        // What no drawing function leaves in a cell.
        cells.chars[below(cells.chars.length)] = pick(RAW)
      } else if (kind === 19 && cells.widths.length > 0) {
        const at = below(cells.widths.length)
        cells.widths[at] = below(3)
        cells.styles[at] = chance(0.2) ? 70000 : cells.styles[at]
      }
    }
  }

  function render(cells) {
    const cursor = chance(0.4) ? cursorFor(cells) : null
    does("render")
    putCells(cells)
    putCursor(cursor)
    gives("render", renderer.render(cells, cursor))
  }

  function cursorFor(cells) {
    const far = chance(0.1)
    return {
      x: far ? pick([-2147483648, 2147483647, -1]) : below(cells.columns + 1),
      y: far ? pick([-2147483648, 2147483647, -1]) : below(cells.rows + 1),
      shape: pick(SHAPES),
      blink: pick([undefined, true, false]),
    }
  }

  if (colorful) {
    const cells = createCells(64, 64)
    for (let frame = 0; frame < 3; frame++) {
      for (let at = 0; at < cells.chars.length; at++) {
        // Colors near each other's channels too, where a gray and a cube color compete.
        const base = below(256)
        const near = () => Math.max(0, Math.min(255, base + below(17) - 8))
        const gray = (near() << 16) | (near() << 8) | near()
        cells.chars[at] = 0x61 + (at % 26)
        cells.styles[at] = style(
          at % 3 === 0 ? below(256) : `#${hex(chance(0.5) ? gray : below(0x1000000))}`,
          `#${hex(below(0x1000000))}`, 0, "",
        )
      }
      render(cells)
    }
    word(CALL.end)
    return
  }

  newPalette()
  let cells = createCells(1 + below(40), 1 + below(8))
  const frames = 8 + below(24)
  for (let frame = 0; frame < frames; frame++) {
    draw(cells, below(5))
    const kind = below(30)
    if (kind === 0) {
      does("invalidate")
      renderer.invalidate()
    } else if (kind <= 3) {
      const columns = kind === 1 ? cells.columns : below(45)
      does("resize")
      word(columns)
      renderer.resize(columns)
      if (chance(0.9)) {
        cells = createCells(columns, below(9))
        draw(cells, 4)
      }
    } else if (kind <= 6) {
      const block = createCells(chance(0.7) ? cells.columns : 1 + below(40), 1 + below(3))
      draw(block, 4)
      does("print")
      putCells(block)
      renderer.print(block)
    } else if (kind === 7) {
      does("leave")
      gives("leave", renderer.leave())
    } else if (kind <= 10) {
      const cursor = chance(0.2) ? null : cursorFor(cells)
      does("shapeBytes")
      putCursor(cursor)
      gives("shapeBytes", renderer.shapeBytes(cursor))
    } else if (kind === 11) {
      does("shapeReset")
      gives("shapeReset", renderer.shapeReset())
    } else if (kind === 12) {
      newPalette()
    } else if (kind === 13 && seed % 25 === 0) {
      does("fillStyles")
      const started = styles.generation()
      for (let index = 0; styles.generation() === started; index++) {
        styles.style({ fg: `#${hex(index)}`, italic: true })
      }
    }
    render(cells)
  }
  does("leave")
  gives("leave", renderer.leave())
  word(CALL.end)
}

function hex(value) {
  return value.toString(16).padStart(6, "0")
}

word(sequences)
for (let index = 0; index < sequences; index++) {
  sequence(firstSeed + index)
}

// A folder for each first seed, so ranges of seeds can run at the same time.
const build = join(root, "build", "renderer_diff", String(firstSeed))
mkdirSync(build, { recursive: true })
const input = join(build, "calls.bin")
const output = join(build, "port.bin")
const program = join(build, "renderer_diff")
writeFileSync(input, record.subarray(0, recorded))
// A workspace of copies: the repository's own doesn't list this program, and a workspace can't
// reach outside its folder.
const workspace = join(build, "workspace")
rmSync(workspace, { recursive: true, force: true })
cpSync(join(root, "btui"), join(workspace, "btui"), { recursive: true })
cpSync(here, join(workspace, "renderer_diff"), { recursive: true })
const manifest = readFileSync(join(root, "workspace.blood"), "utf8")
writeFileSync(
  join(workspace, "workspace.blood"),
  manifest.replace(/members: \[[^\]]*\]/, 'members: ["btui", "renderer_diff"]'),
)
execFileSync("blood", ["build", "renderer_diff.main", "-o", program], { cwd: workspace, stdio: "inherit" })
execFileSync(program, [input, output], { stdio: "inherit" })

const actual = readFileSync(output)
let at = 0
let bytes = 0
let different = 0
for (const { seed, call, name, bytes: wanted } of expected) {
  const size = at + 4 <= actual.length ? actual.readUInt32LE(at) : -1
  const got = actual.subarray(at + 4, at + 4 + Math.max(0, size))
  at += 4 + Math.max(0, size)
  bytes += wanted.length
  if (size !== wanted.length || !got.equals(wanted)) {
    different++
    if (different <= 5) {
      console.error(`seed ${seed}, call ${call} (${name})`)
      console.error(`  upstream ${JSON.stringify(wanted.toString("latin1").slice(0, 400))}`)
      console.error(`  port     ${JSON.stringify(got.toString("latin1").slice(0, 400))}`)
    }
  }
}
if (at !== actual.length) {
  console.error(`the port wrote ${actual.length} bytes, and ${at} were expected`)
  different++
}
console.log(`${sequences} sequences, ${expected.length} results, ${bytes} bytes, ${different} different`)
console.log(Object.entries(counts).map(([name, count]) => `${name} ${count}`).join(", "))
process.exit(different === 0 ? 0 : 1)
