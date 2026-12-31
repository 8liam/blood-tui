// The form of parity/screens/*.txt.
//
//     size 80 24                the screen; `args ...` gives the example its command line
//     > press down ; advance 16 what to do before the next screen, `start` for nothing
//     > resize 60 20 8 16       the last two, when given, are a cell's size in device pixels
//     |first row's text         one line a row, without trailing spaces
//     =0 12 #ff0000 - b         under it, runs of cells with a style: column, length, colors, attributes
//     cursor 3 4                only when it's shown
//
// `-` is no color, `iN` one of the palette's. Attributes are b, d, i, u, v (inverse), s, and
// `@url` for a link.

const ATTRIBUTES = [["bold", "b"], ["dim", "d"], ["italic", "i"], ["underline", "u"], ["inverse", "v"], ["strikethrough", "s"]]

export function parse(source) {
  const script = { columns: 80, rows: 24, args: [], graphics: false, header: [], steps: [] }
  for (const line of source.split("\n")) {
    if (line.startsWith("> ")) {
      script.steps.push({ line, actions: line.slice(2).split(" ; "), screen: [] })
    } else if (script.steps.length === 0 && line) {
      script.header.push(line)
      const [name, ...rest] = line.split(" ")
      if (name === "size") {
        script.columns = Number(rest[0])
        script.rows = Number(rest[1])
      } else if (name === "args") {
        script.args = rest
      } else if (name === "graphics") {
        script.graphics = true
      } else if (name !== "#") {
        throw new Error(`no header "${name}"`)
      }
    }
  }
  return script
}

export function format(script) {
  return `${[...script.header, ...script.steps.flatMap((step) => [step.line, ...step.screen])].join("\n")}\n`
}

function color(value) {
  if (!value || value === "default") {
    return "-"
  }
  return typeof value === "number" ? `i${value}` : String(value)
}

function styleOf(cell) {
  const letters = ATTRIBUTES.filter(([name]) => cell[name]).map(([, letter]) => letter).join("")
  const attributes = letters + (cell.link ? `@${cell.link}` : "")
  return [color(cell.fg), color(cell.bg), attributes].join(" ").trimEnd()
}

/** One row as its text and its runs of styled cells. */
export function runs(row, _y) {
  const lines = [`|${row.map((cell) => cell.text).join("").trimEnd()}`]
  let start = 0
  for (let x = 1; x <= row.length; x++) {
    if (x < row.length && styleOf(row[x]) === styleOf(row[start])) {
      continue
    }
    const style = styleOf(row[start])
    if (style !== "- -") {
      lines.push(`=${start} ${x - start} ${style}`)
    }
    start = x
  }
  return lines
}
