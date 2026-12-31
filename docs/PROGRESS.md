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
  `examples/unicode.blood` is the pattern. All 45 examples are ported.
- `tools/run_examples.py` runs every example in a pseudo-terminal.
- `snapshot`, `act` and the MCP server for agents (`btui/agent`).
- The command line tool, `btui` (`launcher/`).
- The benchmark programs and `bench/measure.py`: btui, upstream's scriptc build and upstream under Node, side by side.
- The parity table and CI.

- The tests of the mouse, focus, wheel, controls and forms.
- The API reference (`docs/reference`). `tools/api_docs.py` writes its tables from the source, and
  `tools/check_docs.py` compiles the code in the docs.
- The guides, the concepts (`docs/guide`) and the agent skill (`skills/btui`).

## Next

1. A parity audit by a reviewer who didn't write the code, and fixes for what it finds.
2. `bench/RESULTS.md` again after the last change to `btui/`, alone on an idle machine.

## Known gaps

- A component that is no longer drawn keeps its state in memory until the app ends.
- `cancel` does nothing for a change the program makes while drawing.
- Linux runs only in CI.
