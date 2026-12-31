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
- Listbox, Select, Table, Tree and ScrollArea, with collections, selection, typeahead, navigation,
  scrolling, popups and placement.
- Prompts (`btui/prompt`, `tools/prompt_diff.py`).
- Drawing, motion and game helpers (`tools/draw_diff`), Markdown, search and the keymap
  (`tools/markdown_diff`).
- The tests of a running app, in memory and under a pseudo-terminal.
- `tools/screens`: records upstream's examples cell by cell and replays them on the ports.
  `examples/unicode.blood` is the pattern. 16 examples are ported, hello among them.
- The benchmark programs and `bench/measure.py`: btui, upstream's scriptc build and upstream under Node, side by side.
- The parity table and CI.

## Being ported

One branch each, merged into `main` when its report is checked:

| Part | Branch |
|---|---|
| The command line tool | `feat/port-btui-cli` |
| `snapshot`, `act` and the MCP server | `feat/port-agent-server` |
| desktop, fireworks, ink, koi, radar, regions, rollout, runner, shooter, ember | `feat/port-game-examples` |
| dashboard, trace, events, keys, disk and `tools/run_examples.py` | `feat/port-data-examples` |
| chat, agent-chat, assistant, components, table, markdown, selection | `feat/port-chat-examples` |
| finder, logs, million, deploy | `feat/port-search-examples` |
| The tests of surface, theme, spacing, glyphs, parts, compose, anchor, custom-body-pointer, test-app | `test/port-look-tests` |
| The tests of mouse, focus, wheel, focusable, held, controls, form, dialog-keys and a few more; `choice_*` and `CheckedRange` give way to the list engine | `test/port-input-tests` |

## Next

1. picker, driven and agent, once the agent server is merged.
2. `bench/RESULTS.md`, run alone on an idle machine. It needs `examples/chat.blood`.
3. Docs for the public API, the agent skill, the README, and a parity audit by a reviewer who
   didn't write the code.

## Known gaps

- A component that is no longer drawn keeps its state in memory until the app ends.
- `cancel` does nothing for a change the program makes while drawing.
- Linux runs only in CI.
