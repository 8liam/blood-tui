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
- Button and Dialog, as the pattern for the other components.
- The parity table and CI.

## Being ported

One branch each, merged into `main` when its report is checked:

| Part | Branch |
|---|---|
| Input, Textarea and text editing | `feat/port-text-inputs` |
| Listbox, Select, Table, Tree, ScrollArea and their behaviors | `feat/port-list-components` |
| Switch, CheckboxGroup, RadioGroup, Slider, Tabs, Form, drag, resize | `feat/port-control-components` |
| Drawing, motion, game helpers | `feat/port-draw-motion-game` |
| Markdown, search, keymap | `feat/port-markdown-search-keymap` |
| The command line tool | `feat/port-btui-cli` |
| Tests of a running app | not merged yet |

## Next

1. `examples/hello.blood` in a real terminal, once Input and ScrollArea are merged.
2. The app tests that need components: frame, focus, mouse, compose, anchor, parts, focusable,
   custom-body-pointer, theme, glyphs, spacing, surface, wheel, held, test-app.
3. `btui.prompt`, `btui.agent`, then the 45 examples with recorded screens.
4. Benchmarks against upstream's scriptc build and Node, run alone on an idle machine.
5. Docs for the public API, the agent skill, the README, and a parity audit by a reviewer who
   didn't write the code.

## Known gaps

- A component that is no longer drawn keeps its state in memory until the app ends.
- `cancel` does nothing for a change the program makes while drawing.
- Linux runs only in CI.
