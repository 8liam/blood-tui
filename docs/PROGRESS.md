# Progress

What is done, what is running and what comes next, for whoever picks this up. `parity/README.md` has
the counts, written by `tools/parity.py write --run`. The plan and its reasons are in
`docs/DECISIONS.md`, and how to port a part is in `docs/PORTING.md`.

## Done

- Text, widths, cells, styles and the renderer. Compared with upstream by `tools/text_diff` and
  `tools/renderer_diff`.
- Keys and the terminal takeover: `tools/key_diff.py`, `tools/pty_check.py`.
- The frame, parts, component state, layers, focus, mouse and event delivery (`btui/app`,
  `btui/primitive`).
- `btui.run`, `btui.run_until_done` and `btui.test_app`.
- Button, Dialog, Input, Textarea, Switch, CheckboxGroup, RadioGroup, Slider, Tabs and Form, with
  text editing, input history, press, drag, range, resize and the focus trap.
- Drawing, motion and game helpers (`tools/draw_diff`), Markdown, search and the keymap
  (`tools/markdown_diff`).
- The tests of a running app, in memory and under a pseudo-terminal.
- `tools/screens`: records upstream's examples cell by cell and replays them on the ports.
  `examples/unicode.blood` is the pattern.
- `bench/measure.py`: btui, upstream's scriptc build and upstream under Node, side by side.
- The parity table and CI.

## Being ported

One branch each, merged into `main` when its report is checked:

| Part | Branch |
|---|---|
| Listbox, Select, Table, Tree, ScrollArea and their behaviors | `feat/port-list-components` |
| The command line tool | `feat/port-btui-cli` |
| `snapshot`, `act` and the MCP server | `feat/port-agent-server` |
| Prompts, and their two examples | `feat/port-prompts` |
| earth, fluid, globe, shader, maze, motion, ridgeline, graph, rendering, glide, layout, image | `feat/port-drawing-examples` |
| desktop, fireworks, ink, koi, radar, regions, rollout, runner, shooter, ember | `feat/port-game-examples` |
| dashboard, trace, events, keys, disk and `tools/run_examples.py` | `feat/port-data-examples` |

## Next

1. `examples/hello.blood` in a real terminal, once ScrollArea is merged, with `bench/table10k.blood`
   and `bench/stream10k.blood`.
2. `CheckedRange` and the private `choice_*` helpers in `btui/components` give way to the list
   branch's selection and typeahead.
3. The app tests that need the lists: frame, focus, mouse, compose, anchor, parts, focusable,
   custom-body-pointer, theme, glyphs, spacing, surface, wheel, held, test-app, and what
   `parity/tests.md` still lists for form, dialog-keys and controls.
4. The other examples: hello, chat, agent-chat, assistant, components, deploy, finder, logs,
   million, selection, table, markdown, picker, driven, agent.
5. `bench/RESULTS.md`, run alone on an idle machine.
6. Docs for the public API, the agent skill, the README, and a parity audit by a reviewer who
   didn't write the code.

## Known gaps

- A component that is no longer drawn keeps its state in memory until the app ends.
- `cancel` does nothing for a change the program makes while drawing.
- Linux runs only in CI.
