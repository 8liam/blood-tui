# btui guide

btui is a library for terminal apps in [Blood](https://github.com/anomalyco/blood): full-screen apps, inline prompts, and games. It is an unofficial port of [vercel-labs/tui](https://github.com/vercel-labs/tui) 0.5.3, which is written in TypeScript, and it targets Blood 0.0.28.

<!-- planned: guides/agents.md ../reference/components.md ../reference/behaviors.md ../reference/app.md
../reference/drawing.md ../reference/cells.md ../reference/text.md ../reference/utilities.md
../reference/prompts.md ../reference/cli.md ../reference/agent.md -->

## Start

- [Installation](installation.md): add btui to a package, and what `package.blood` needs.
- [Quick start](quick-start.md): build, run and test a small chat.

## Concepts

- [Rendering model](concepts/rendering-model.md): when the view runs, and what reaches the terminal.
- [Input](concepts/input.md): keys, pastes, focus and the mouse.
- [Keybindings](concepts/keybindings.md): named actions and a help line.
- [Components](concepts/components.md): the built-in components and the way they keep state.
- [Layout](concepts/layout.md): rects, splits and boxes.

## Guides

- [Agents](guides/agents.md): let an agent read and use a running app.
- [Shaders and images](guides/graphics.md): a color for every pixel, and pictures.
- [Games](guides/games.md): sprites, maps, collision and a fixed step.
- [Prompts](guides/prompts.md): ask questions and show progress in the shell.
- [Testing](guides/testing.md): run an app without a terminal.
- [Design](guides/design.md): surfaces, accents, spacing and clean streams.
- [Performance](guides/performance.md): what a frame costs and how to measure it.
- [Long lists](guides/long-lists.md): scroll and filter many lines.
- [Motion](guides/motion.md): springs, spinners, timers and other threads.
- [Customizing components](guides/customizing.md): change how a component looks and keep how it works.
- [Examples](guides/examples.md): the programs in this repository.

## Reference

- [Components](../reference/components.md)
- [Behaviors](../reference/behaviors.md)
- [App](../reference/app.md)
- [Drawing](../reference/drawing.md)
- [Cells](../reference/cells.md)
- [Text](../reference/text.md)
- [Utilities](../reference/utilities.md)
- [Prompts](../reference/prompts.md)
- [Command line](../reference/cli.md)
- [Agent server](../reference/agent.md)

## If you know tui

The names and the parts are the same in Blood's casing. These things work differently:

| In tui | In btui |
|---|---|
| `onValueChange` and other callbacks | The component returns events, and the view acts on them |
| State in module variables | A state value that `run` passes to the view |
| `runApp` returns at once | `btui.run` returns when the app ends. `btui.start` runs one a step at a time |
| `keys(key)` option | `f.unhandled_key()` in the view |
| `app.redraw()` from a timer | `f.redraw_after(ms)`, or a `Waker` from another thread |
| Cursors and marks count UTF-16 units | They count UTF-8 bytes |

[docs/DECISIONS.md](../DECISIONS.md) has the reasons.
