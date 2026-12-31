# Examples

The programs in [examples](../../../examples/package.blood) are ports of tui's own. Clone the repository and run one by its name:

```console
$ git clone https://github.com/8liam/blood-tui.git
$ cd blood-tui
$ blood run examples.hello.main
```

Ctrl+C ends each of them. The [command line](../../reference/cli.md) has a browser for them.

## Start here

| Example | What it shows |
|---|---|
| [hello](../../../examples/hello.blood) | A chat: an input at the bottom and a log that stays at its newest line |
| [components](../../../examples/components.blood) | A list, tabs, an input, a table and a dialog that change each other |
| [chat](../../../examples/chat.blood) | A textarea that grows with its text, and a transcript in Markdown |
| [table](../../../examples/table.blood) | A table of runs. The value of one goes to the clipboard |
| [picker](../../../examples/picker.blood) | A list that you filter, tabs, a log and a dialog. Agents can use it |
| [markdown](../../../examples/markdown.blood) | A message that streams in as Markdown |
| [selection](../../../examples/selection.blood) | Selecting text |
| [prompt](../../../examples/prompt.blood) | One prompt after another, then a spinner |
| [prompts](../../../examples/prompts.blood) | A command that asks three questions and then works |

## Drawing and input

| Example | What it shows |
|---|---|
| [layout](../../../examples/layout.blood) | `split`, `inset` and `center`, with sizes that move |
| [rendering](../../../examples/rendering.blood) | Which cells a frame sends |
| [unicode](../../../examples/unicode.blood) | How wide characters and emoji line up |
| [events](../../../examples/events.blood) | Every key, paste and click beside the bytes it arrived as |
| [keys](../../../examples/keys.blood) | The terminal and the cells without `btui.run` |
| [motion](../../../examples/motion.blood) | Balls on a canvas, a chart, a meter, and a player moved by held keys |
| [glide](../../../examples/glide.blood) | Springs: a list of projects and a panel that slides in |
| [image](../../../examples/image.blood) | A Mandelbrot set at the terminal's own resolution |
| [shader](../../../examples/shader.blood) | A torus, a tunnel and a plasma, a color for each pixel |

## Larger programs

| Example | What it shows |
|---|---|
| [dashboard](../../../examples/dashboard.blood) | A service's dashboard on made-up numbers, drawn in pixels |
| [desktop](../../../examples/desktop.blood) | Four windows to drag by their title bars |
| [disk](../../../examples/disk.blood) | What takes up the space in a folder |
| [trace](../../../examples/trace.blood) | One request's trace, a lane for each span |
| [graph](../../../examples/graph.blood) | A monorepo's packages on springs. Drag one |
| [ridgeline](../../../examples/ridgeline.blood) | Latency over time as ridges, one behind the other |
| [regions](../../../examples/regions.blood) | A deploy going live round the world |
| [rollout](../../../examples/rollout.blood) | A rolling deploy across nine nodes, seen as a city |
| [radar](../../../examples/radar.blood) | A storm on a weather radar |

## Agents

| Example | What it shows |
|---|---|
| [agent](../../../examples/agent.blood) | A list that agents can read and use over MCP |
| [driven](../../../examples/driven.blood) | A file picker, and a script using it as an agent would |
| [agent_chat](../../../examples/agent_chat.blood) | A coding agent's chat, played by a script |
| [assistant](../../../examples/assistant.blood) | An assistant's screen, played by a script |

## Games and scenes

| Example | What it shows |
|---|---|
| [ember](../../../examples/ember.blood) | A cave shooter with sprites, a map and a camera |
| [shooter](../../../examples/shooter.blood) | A first-person shooter |
| [runner](../../../examples/runner.blood) | Three lanes down a data center's aisle |
| [maze](../../../examples/maze.blood) | A walk in first person |
| [earth](../../../examples/earth.blood) | The earth with sunlight and clouds |
| [globe](../../../examples/globe.blood) | The earth in braille dots |
| [fluid](../../../examples/fluid.blood) | Ink in water |
| [ink](../../../examples/ink.blood) | Ink on paper, stirred with the pointer |
| [koi](../../../examples/koi.blood) | A pond. A click drops food |
| [fireworks](../../../examples/fireworks.blood) | Fireworks over a bay |

## Start from one

Copy its file into your package and change the `namespace` line to your own. If the file names `examples.shared`, copy those files from `examples/shared` too, and rename them the same way.

tui has more examples than these. The rest aren't ported here yet.
