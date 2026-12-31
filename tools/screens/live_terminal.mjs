// Stands in for the terminal and the renderer of an example that uses them itself, without
// `runApp`: record.mjs gives it these instead. Each frame it renders is copied to a test app's
// screen, where the recorder reads it like any other, and the test app's keys are its keys.
import { createTestApp } from "../../.upstream/packages/tui/src/app/app.ts?real"

let options = null
let restored = false
// The frame rendered last, and the one that was written.
let rendered = null
let shown = null

function view(frame) {
  const { cells } = frame
  if (!shown || shown.columns !== cells.columns || shown.rows !== cells.rows) {
    return
  }
  cells.chars.set(shown.chars)
  cells.styles.set(shown.styles)
  cells.widths.set(shown.widths)
  cells.clusters.splice(0, cells.clusters.length, ...shown.clusters)
  frame.cursor = shown.cursor
}

function keys(key) {
  options?.onKey(key)
  return true
}

/** The test app's own table, so that its cells and the example's name the same styles. */
export function createStyles() {
  const recorded = globalThis.recordedScreens
  recorded.app = createTestApp({ view, keys, colors: "truecolor", columns: recorded.columns, rows: recorded.rows })
  recorded.resized = () => options?.onResize?.()
  return recorded.app.frame.styles
}

export function createRenderer() {
  return {
    invalidate: () => {},
    render: (cells, cursor) => {
      rendered = {
        columns: cells.columns,
        rows: cells.rows,
        chars: cells.chars.slice(),
        styles: cells.styles.slice(),
        widths: cells.widths.slice(),
        clusters: [...cells.clusters],
        cursor: cursor ?? null,
      }
      return ""
    },
  }
}

export function bindTerminal(given) {
  options = given
  const { app } = globalThis.recordedScreens
  return {
    get columns() {
      return app.frame.cells.columns
    },
    get rows() {
      return app.frame.cells.rows
    },
    write: () => {
      if (!restored) {
        shown = rendered
        app.frame.redraw()
      }
    },
    restore: () => {
      restored = true
    },
  }
}
