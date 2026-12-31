// Runs upstream's examples on a screen of their own, with a clock that only moves when told to, and
// writes every cell they draw to parity/screens/<name>.txt. The same file says what to do: its
// header and the lines that start with `>` are kept, and the screens under them are written again.
//
//     node tools/screens/record.mjs unicode shader     (needs .upstream: tools/setup.sh)
//
// `examples/tests/<name>_tests.blood` replays the file on the port and compares each screen.
import { registerHooks } from "node:module"
import { mkdirSync, mkdtempSync, readFileSync, rmSync, truncateSync, writeFileSync } from "node:fs"
import { spawnSync } from "node:child_process"
import { tmpdir } from "node:os"
import { dirname, join, resolve } from "node:path"
import { fileURLToPath, pathToFileURL } from "node:url"
import { format, parse, runs } from "./format.mjs"

const root = resolve(dirname(fileURLToPath(import.meta.url)), "../..")
const upstream = join(root, ".upstream")
const APP = pathToFileURL(join(upstream, "packages/tui/src/app/app.ts")).href
const REAL = `${APP}?real`
const INDEX = pathToFileURL(join(upstream, "packages/tui/src/index.ts")).href
// What an example that takes the terminal itself gets from live_terminal.mjs instead.
const LIVE = new Map(
  Object.entries({ "terminal/terminal.ts": "bindTerminal", "cells/renderer.ts": "createRenderer", "cells/style.ts": "createStyles" })
    .map(([file, name]) => [pathToFileURL(join(upstream, "packages/tui/src", file)).href, name]),
)

const [first, ...others] = process.argv.slice(2)
if (!first) {
  throw new Error("usage: record.mjs <example>...")
}
if (others.length > 0) {
  // One process each: an example's module is its app.
  for (const name of [first, ...others]) {
    const done = spawnSync(process.execPath, [fileURLToPath(import.meta.url), name], { stdio: "inherit" })
    if (done.status !== 0) {
      process.exit(done.status ?? 1)
    }
  }
  process.exit(0)
}

// The clock, and the timers that wait on it.
let now = 0
let serial = 0
const timers = new Map()
performance.now = () => now
Date.now = () => now
globalThis.setTimeout = (run, ms = 0, ...args) => {
  timers.set(++serial, { at: now + ms, run: () => run(...args) })
  return serial
}
globalThis.clearTimeout = (id) => timers.delete(id)
globalThis.setInterval = (run, ms = 0, ...args) => {
  const id = ++serial
  const again = () => {
    timers.set(id, { at: now + Math.max(1, ms), run: again })
    run(...args)
  }
  timers.set(id, { at: now + Math.max(1, ms), run: again })
  return id
}
globalThis.clearInterval = globalThis.clearTimeout
let exited = null
process.exit = (code = 0) => {
  exited ??= code
}

const path = join(root, "parity", "screens", `${first}.txt`)
const script = parse(readFileSync(path, "utf8"))
Object.defineProperty(process.stdout, "columns", { value: script.columns })
Object.defineProperty(process.stdout, "rows", { value: script.rows })
process.argv = [process.argv[0], join(upstream, "examples", `${first}.ts`), ...script.args]

const home = script.files.length > 0 ? mkdtempSync(join(tmpdir(), "screens-")) : null
if (home) {
  for (const { path, size } of script.files) {
    const file = join(home, path)
    mkdirSync(dirname(file), { recursive: true })
    // No bytes are written, so a large file costs nothing.
    writeFileSync(file, "")
    truncateSync(file, size)
  }
  process.chdir(home)
  process.env.HOME = process.cwd()
}

const screens = { app: null, options: null, columns: script.columns, rows: script.rows, graphics: script.graphics, ownInput: false, resized: null }
globalThis.recordedScreens = screens
const SHIM = `
export * from ${JSON.stringify(REAL)}
import { createTestApp } from ${JSON.stringify(REAL)}
export function runApp(options) {
  const recorded = globalThis.recordedScreens
  const rows = options.rows ?? recorded.rows
  const app = createTestApp({ ...options, colors: "truecolor", columns: recorded.columns, rows, graphics: recorded.graphics })
  recorded.app = app
  // An example with an input of its own hears the terminal through it.
  if (options.input) {
    recorded.ownInput = true
    options.input.on("data", (chunk) => app.input(new TextDecoder().decode(chunk)))
  }
  return { ...app, redraw: () => app.frame.redraw(), stop: () => process.exit(0), exit: (code) => process.exit(code) }
}`
const example = join(upstream, "examples", `${first}.ts`)
const takesTerminal = readFileSync(example, "utf8").includes("bindTerminal(")
const shims = new Map([[`${APP}?shim`, SHIM]])
for (const [url, name] of LIVE) {
  const live = new URL("live_terminal.mjs", import.meta.url).href
  shims.set(`${url}?shim`, `export * from ${JSON.stringify(`${url}?real`)}\nexport { ${name} } from ${JSON.stringify(live)}`)
}
registerHooks({
  resolve(specifier, context, next) {
    const found = next(specifier, context)
    if (specifier.includes("?real")) {
      // The shim itself asks for the real file by its own name. The live parts have one copy.
      const url = found.url.replace("?real", "")
      return LIVE.has(url) ? { ...found, url } : found
    }
    const live = takesTerminal && context.parentURL === INDEX && LIVE.has(found.url)
    return found.url === APP || live ? { ...found, url: `${found.url}?shim` } : found
  },
  load(url, context, next) {
    const source = shims.get(url)
    return source ? { format: "module", source, shortCircuit: true } : next(url, context)
  },
})

await import(pathToFileURL(example).href)
let app = screens.app

async function advance(ms) {
  const end = now + ms
  for (;;) {
    const due = [...timers].filter(([, timer]) => timer.at <= end).sort((a, b) => a[1].at - b[1].at || a[0] - b[0])[0]
    if (!due) {
      break
    }
    timers.delete(due[0])
    now = Math.max(now, due[1].at)
    due[1].run()
    await null
  }
  now = end
  app.advance(ms)
}

const actions = {
  start: () => {},
  press: (...keys) => keys.forEach((key) => app.press(key)),
  type: (...words) => app.type(words.join(" ")),
  input: (...pieces) => {
    const data = JSON.parse(`"${pieces.join(" ")}"`)
    if (screens.ownInput) {
      process.stdin.emit("data", Buffer.from(data))
    } else {
      app.input(data)
    }
  },
  click: (x, y) => app.click(Number(x), Number(y)),
  wheel: (x, y, way) => app.wheel(Number(x), Number(y), way),
  resize: (columns, rows, width, height) => {
    const pixels = width ? { cellSize: { width: Number(width), height: Number(height) } } : {}
    app.resize(Number(columns), Number(rows), pixels)
    screens.resized?.()
  },
  advance: async (ms, times = "1") => {
    for (let count = Number(times); count > 0; count--) {
      await advance(Number(ms))
    }
  },
}

async function act(action) {
  const [name, ...args] = action.split(" ")
  if (!actions[name]) {
    throw new Error(`${first}: no action "${name}"`)
  }
  await actions[name](...args)
  await null
}

for (const action of script.before) {
  await act(action)
  // An app that ended gives way to the next once every promise that waits on it has run.
  await new Promise((done) => setImmediate(done))
  app = screens.app
  exited = null
}
for (const step of script.steps) {
  for (const action of step.actions) {
    await act(action)
  }
  const lines = []
  const cells = app.frame.cells
  app.settle()
  for (let y = 0; y < cells.rows; y++) {
    const row = Array.from({ length: cells.columns }, (_, x) => app.cell(x, y))
    lines.push(...runs(row, y))
  }
  const cursor = app.frame.cursor
  if (cursor) {
    lines.push(`cursor ${cursor.x} ${cursor.y}`)
  }
  if (exited !== null) {
    lines.push(`exit ${exited}`)
  }
  step.screen = lines
}
writeFileSync(path, format(script))
if (home) {
  rmSync(home, { recursive: true })
}
// Whatever the example still waits on doesn't matter now.
process.reallyExit(0)
