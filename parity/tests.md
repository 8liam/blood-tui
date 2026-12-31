# Test cases

Written by `tools/parity.py`. Don't edit it.

| Upstream | Status | Here | Why |
|---|---|---|---|
| agent-listen: a long agent name keeps its socket under the path limit and its client finds it | done | `btui/tests/agent_listen_tests.blood` |  |
| agent-listen: a name that fits keeps its own directory | done | `btui/tests/agent_listen_tests.blood` |  |
| agent-listen: a socket that can't be made is reported instead of crashing the app | done | `btui/tests/agent_listen_tests.blood` |  |
| agent-listen: a peer that closes without answering ends the ask instead of hanging it | done | `btui/tests/agent_listen_tests.blood` |  |
| agent-listen: a socket that answers nothing is skipped for the one that answers | done | `btui/tests/agent_listen_tests.blood` |  |
| agent-listen: a socket removed between listing and asking is skipped, not thrown out of the ask | done | `btui/tests/agent_listen_tests.blood` |  |
| agent-listen: an act a peer takes without answering is not run again on the next instance | done | `btui/tests/agent_listen_tests.blood` |  |
| agent-listen: an act still reaches the running app when the newest socket has nobody behind it | done | `btui/tests/agent_listen_tests.blood` |  |
| agent-listen: a client that hangs up before the answer doesn't take the listener down | done | `btui/tests/agent_listen_tests.blood` |  |
| agent: a snapshot lists the components with their state, items and actions | done | `btui/tests/agent_tests.blood` |  |
| agent: a secret component's values read redacted | done | `btui/tests/agent_tests.blood` |  |
| agent: a snapshot masks secret text and blanks hidden text, while the screen keeps it | done | `btui/tests/agent_tests.blood` |  |
| agent: a snapshot rounds a secret part's fractional rect out to whole cells | not applicable |  | A `Rect` holds whole cells, so a part can't have a fractional place |
| agent: a snapshot covers the row a negative fractional origin draws | not applicable |  | A `Rect` holds whole cells, so a part can't have a fractional place |
| agent: a private cell beside a wide character masks or blanks the whole character | done | `btui/tests/agent_tests.blood` |  |
| agent: act runs steps through actions and keys, and its changes report the agent | done | `btui/tests/agent_tests.blood` |  |
| agent: a step that can't run says why, and the steps after it don't run | done | `btui/tests/agent_tests.blood` |  |
| agent: allow can refuse a step before it runs | done | `btui/tests/agent_tests.blood` |  |
| agent: an agent opens and closes a dialog like a person does | done | `btui/tests/agent_tests.blood` |  |
| agent: the tools are snapshot and act | done | `btui/tests/agent_tests.blood` |  |
| agent: a component ref that matches another component's part id never delegates to it | done | `btui/tests/agent_tests.blood` |  |
| agent: an agent rejects a name that matches two components | done | `btui/tests/agent_tests.blood` |  |
| agent: type checks the receiving component before each character | done | `btui/tests/agent_tests.blood` |  |
| agent: press checks the receiving component before each shortcut | done | `btui/tests/agent_tests.blood` |  |
| agent: a hidden component that takes the keys is denied unless the policy allows it | done | `btui/tests/agent_tests.blood` |  |
| agent: a focus step refuses when its onFocus redirects to a denied component | done | `btui/tests/agent_tests.blood` |  |
| agent: a step with no ref checks the receiver before each key | done | `btui/tests/agent_tests.blood` |  |
| agent: a focus step refuses an app.focus redirect to a visible component | partial | `a focus step refuses an app.focus redirect to a visible component` | There is one way to move the focus, `f.focus`: the case runs with it, from the event or while drawing |
| agent: a focus step refuses an app.focus redirect to a hidden component | partial | `a focus step refuses an app.focus redirect to a hidden component` | There is one way to move the focus, `f.focus`: the case runs with it, from the event or while drawing |
| agent: a focus step follows a two-hop redirect and refuses the denied end | done | `btui/tests/agent_tests.blood` |  |
| agent: a focus step refuses a draw-time frame.focus redirect (visible) | done | `btui/tests/agent_tests.blood` |  |
| agent: a focus step refuses a draw-time frame.focus redirect (hidden) | done | `btui/tests/agent_tests.blood` |  |
| agent: a focus step refuses a draw-time app.focus redirect (visible) | partial | `a focus step refuses a draw-time app.focus redirect (visible)` | There is one way to move the focus, `f.focus`: the case runs with it, from the event or while drawing |
| agent: a focus step refuses a draw-time app.focus redirect (hidden) | partial | `a focus step refuses a draw-time app.focus redirect (hidden)` | There is one way to move the focus, `f.focus`: the case runs with it, from the event or while drawing |
| agent: a focus step follows exactly eight redirect callbacks | done | `btui/tests/agent_tests.blood` |  |
| agent: a ref'd type step refuses auto-advance via frame.focus (visible) | done | `btui/tests/agent_tests.blood` |  |
| agent: a ref'd type step refuses auto-advance via frame.focus (hidden) | done | `btui/tests/agent_tests.blood` |  |
| agent: a ref'd type step refuses auto-advance via app.focus (visible) | partial | `a ref'd type step refuses auto-advance via app.focus (visible)` | There is one way to move the focus, `f.focus`: the case runs with it, from the event or while drawing |
| agent: a ref'd type step refuses auto-advance via app.focus (hidden) | partial | `a ref'd type step refuses auto-advance via app.focus (hidden)` | There is one way to move the focus, `f.focus`: the case runs with it, from the event or while drawing |
| agent: a no-ref type step refuses auto-advance via frame.focus (visible) | done | `btui/tests/agent_tests.blood` |  |
| agent: a no-ref type step refuses auto-advance via frame.focus (hidden) | done | `btui/tests/agent_tests.blood` |  |
| agent: a no-ref type step refuses auto-advance via app.focus (visible) | partial | `a no-ref type step refuses auto-advance via app.focus (visible)` | There is one way to move the focus, `f.focus`: the case runs with it, from the event or while drawing |
| agent: a no-ref type step refuses auto-advance via app.focus (hidden) | partial | `a no-ref type step refuses auto-advance via app.focus (hidden)` | There is one way to move the focus, `f.focus`: the case runs with it, from the event or while drawing |
| agent: restoring a pre-focused part does not fire its onFocus again | done | `btui/tests/agent_tests.blood` |  |
| agent: Tab pressed by an agent does not fire the denied component's onFocus (visible) | done | `btui/tests/agent_tests.blood` |  |
| agent: Tab pressed by an agent does not fire the denied component's onFocus (hidden) | done | `btui/tests/agent_tests.blood` |  |
| agent: a refused dialog open does not fire the denied child's onFocus (visible) | done | `btui/tests/agent_tests.blood` |  |
| agent: a refused dialog open does not fire the denied child's onFocus (hidden) | done | `btui/tests/agent_tests.blood` |  |
| agent: an allowed action runs when an unrelated denied component keeps focus | done | `btui/tests/agent_tests.blood` |  |
| agent: eight allowed focus moves in one press step do not exhaust a redirect chain | done | `btui/tests/agent_tests.blood` |  |
| agent: a throwing focus callback leaves the focus gate open | not applicable |  | A view can't throw: a failure in it ends the app, so there is no step to restore |
| agent: moving focus off a denied component does not deliver its onBlur | done | `btui/tests/agent_tests.blood` |  |
| agent: a throwing callback after a redirect restores the pre-step focus | not applicable |  | A view can't throw: a failure in it ends the app, so there is no step to restore |
| agent: focus callbacks keep the reason a Tab caused | done | `btui/tests/agent_tests.blood` |  |
| agent: dialog restoration keeps the restore reason | done | `btui/tests/agent_tests.blood` |  |
| agent: act redacts a secret change when its component hides in the change | done | `btui/tests/agent_tests.blood` |  |
| agent: act still reports a visible component's change in plain text | done | `btui/tests/agent_tests.blood` |  |
| anchor: anchoredOffset keeps the end's distance and clamps | done | `btui/tests/anchor_tests.blood` |  |
| anchor: anchor end keeps the visible rows when content grows above them | done | `btui/tests/anchor_tests.blood` |  |
| anchor: anchor top keeps the absolute first row | done | `btui/tests/anchor_tests.blood` |  |
| anchor: returning to the end with anchor end follows new rows | done | `btui/tests/anchor_tests.blood` |  |
| anchor: a shrink below the viewport clamps and reports follow | done | `btui/tests/anchor_tests.blood` |  |
| anchor: a resize keeps the anchored row | done | `btui/tests/anchor_tests.blood` |  |
| anchor: the anchor keeps a list, table and tree view across content changes | done | `btui/tests/anchor_tests.blood` |  |
| anchor: a controlled anchor end view follows only the offset its owner passes | done | `btui/tests/anchor_tests.blood` |  |
| anchor: a canceled follow leaves a controlled anchor end view where it is | done | `btui/tests/anchor_tests.blood` |  |
| anchor: a shrink under a fixed controlled offset clamps the rendered row | done | `btui/tests/anchor_tests.blood` |  |
| anchor: a canceled follow after a shrink still renders a valid row | done | `btui/tests/anchor_tests.blood` |  |
| cells: writes clip to the edge, and a wide character never splits | done | `btui/tests/cells_tests.blood` |  |
| cells: overwriting half of a wide character clears the other half | done | `btui/tests/cells_tests.blood` |  |
| cells: control characters are drawn as symbols, never sent | done | `btui/tests/cells_tests.blood` |  |
| cells: emoji clusters live in one cell pair | done | `btui/tests/cells_tests.blood` |  |
| cells: a box draws its border and title, and gives the inside | done | `btui/tests/cells_tests.blood` |  |
| cells: a box draws each border style | done | `btui/tests/cells_tests.blood` |  |
| cells: a box title is cut to fit the top edge and never covers a corner | done | `btui/tests/cells_tests.blood` |  |
| cells: a box too small for a border draws nothing and has an empty inside | done | `btui/tests/cells_tests.blood` |  |
| cells: a joined BMP pictograph takes two cells | done | `btui/tests/cells_tests.blood` |  |
| cells: links are counted in the table, and a link drawn twice is one style | done | `btui/tests/cells_tests.blood` |  |
| cells: a flood of aliases of one link is bounded without taking a style id back | done | `btui/tests/cells_tests.blood` |  |
| cells: characters stay whole through writes, fills and clips | done | `btui/tests/cells_tests.blood` |  |
| cells: a size a screen can't have leaves it empty, and a fractional one rounds down | done | `btui/tests/cells_tests.blood` |  |
| cells: a cell is set to a code point, or to the replacement character for what isn't one | done | `btui/tests/cells_tests.blood` |  |
| cells: a lone surrogate is drawn as the replacement character, in a cell or a cluster | done | `btui/tests/cells_tests.blood` |  |
| cells: a fill mends the wide characters it cuts at either edge | done | `btui/tests/cells_tests.blood` |  |
| cells: a dither threshold, a color and a link are held to what they can be | done | `btui/tests/cells_tests.blood` |  |
| checkbox-group: Space checks and unchecks; the values keep the items' order; Enter submits | done | `btui/tests/checkbox_group_tests.blood` |  |
| checkbox-group: Ctrl+A checks every item, and again unchecks them all | done | `btui/tests/checkbox_group_tests.blood` |  |
| checkbox-group: a click checks or unchecks that item and leaves the other checks as they are | done | `btui/tests/checkbox_group_tests.blood` |  |
| checkbox-group: Enter submits a checkbox group that has no items | done | `btui/tests/checkbox_group_tests.blood` |  |
| checkbox-group: Shift, Ctrl or Alt with Enter is the app's, not a submit | done | `btui/tests/checkbox_group_tests.blood` |  |
| checkbox-group: a typeahead keystroke reads each checkbox item a few times, not once per candidate | done | `btui/tests/checkbox_group_tests.blood` |  |
| checkbox-group: an in-place edit in the middle of a long checkbox group reaches the next arrow | done | `btui/tests/checkbox_group_tests.blood` |  |
| checkbox-group: a multiselect prompt waits for one when it's required, and leaves the labels | done | `btui/tests/checkbox_group_tests.blood` |  |
| checkbox-group: a disabled checkbox group's api takes no toggle, submit or navigation | done | `btui/tests/checkbox_group_tests.blood` |  |
| checkbox-group: an agent cannot toggle or submit a disabled checkbox group | done | `btui/tests/checkbox_group_tests.blood` |  |
| checkbox-group: an agent checks items and submits | done | `btui/tests/checkbox_group_tests.blood` |  |
| cjk-line-breaks: wrap breaks a run of Chinese text beside its characters | done | `btui/tests/cjk_line_breaks_tests.blood` |  |
| cjk-line-breaks: markdown breaks a paragraph beside Chinese characters | done | `btui/tests/cjk_line_breaks_tests.blood` |  |
| cjk-line-breaks: a textarea wraps its rows beside Chinese characters | done | `btui/tests/cjk_line_breaks_tests.blood` |  |
| cjk-line-breaks: closing punctuation does not start a row and an opening bracket does not end one | done | `btui/tests/cjk_line_breaks_tests.blood` |  |
| cjk-line-breaks: Latin and Korean words stay whole | done | `btui/tests/cjk_line_breaks_tests.blood` |  |
| cjk-line-breaks: halfwidth kana small forms, voiced marks and prolonged marks do not start a row | done | `btui/tests/cjk_line_breaks_tests.blood` |  |
| cjk-line-breaks: no-break spaces and word joiners keep their text together | done | `btui/tests/cjk_line_breaks_tests.blood` |  |
| cjk-line-breaks: ASCII closing punctuation does not start a row beside Chinese text | done | `btui/tests/cjk_line_breaks_tests.blood` |  |
| cli-commands: build maps to scriptc build with release defaults | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: build names a project entry without its control characters | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: build keeps control characters out of the compiler's output | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: build --json keeps a compiler value's control characters as escapes | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: build on a terminal keeps a filename's escape sequences out of the output | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: build passes dev, speed, size, strip, defines, and json | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: build refuses two optimization modes | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: build adds .exe to an explicit output for a Windows target | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: build refuses --static for a non-Linux target | not applicable |  | Blood has no static flag: the target triple picks the C library |
| cli-commands: build finds src/index.ts when no entry is given | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: build explains a missing entry, and builds a project with no module type | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: a package.json that declares CommonJS names the one line that fixes it | not applicable |  | Blood has one kind of module, so a manifest can't declare a wrong one |
| cli-commands: run and check do not require a module type | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: check reports fully static coverage for tui, including unreached Select helpers | not applicable |  | Blood compiles every program ahead of time, so there is no coverage to report |
| cli-commands: check maps to scriptc coverage | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: check keeps control characters out of the compiler's output | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: check --json keeps a compiler value's control characters as escapes | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: check propagates a failing coverage result | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: check runs the package's tsc entry, not a .bin shim | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: typecheckCommand never returns a shell command | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: init does not write through a temporary entry swapped during placement | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: init keeps writing inside the target when its path is replaced | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: init writes into a real shared directory | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: init refuses an existing file inside a real shared directory | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: init refuses an example whose shared directory leaves the project | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: init never writes app.ts through a link that appears before the rename | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: init refuses a shared link that appears before the rename | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: run ignores a project output symlink planted during the build | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: run builds a dev executable and forwards program arguments | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: run names the built program without its control characters | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: run keeps control characters out of the compiler's output | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: run stops before running when the build fails | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: doctor --json reports the compiler, toolchain, and project | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: doctor prints a project name without its control characters | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: doctor --json escapes the control characters JSON leaves raw | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: doctor keeps control characters out of an unknown option | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: doctor keeps control characters out of TERM and COLORTERM | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: the output writer drops escape sequences and keeps lines | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: doctor fails when the compiler override is missing | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: doctor reports a linker that SCRIPTC_LINKER names but cannot find | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: doctor never runs a tool planted in the project directory | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: doctor rejects a compiler that cannot run | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: zig reports its version with the version command | not applicable |  | Blood builds with clang and needs no zig |
| cli-commands: an unmaterialized scriptc prints the one command that fixes it, for the manager in use | not applicable |  | the compiler is installed by Blood's own installer, not as a package's files |
| cli-commands: a scriptc installed with only its launcher is started through the launcher | not applicable |  | the compiler is one executable with no launcher script |
| cli-commands: dev and test say when they arrive | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: a misspelled command gets a suggestion | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: examples lists the examples, and a name runs one | done | `btui/tests/cli_commands_tests.blood` |  |
| cli-commands: init, check, build, and run work end to end | done | `btui/tests/real_build_tests.blood` |  |
| cli-toolchain: the package manager comes from the process, then a lockfile, then the manifest | not applicable |  | Blood has one package tool, blood pkg |
| cli-toolchain: hints give each package manager its own command | not applicable |  | Blood has one package tool, blood pkg |
| cli-toolchain: the native package name follows the host | not applicable |  | btui downloads no compiler: blood fetches the version a project pins, and checks it itself |
| cli-toolchain: registry URLs and published hashes | not applicable |  | btui downloads no compiler: blood fetches the version a project pins, and checks it itself |
| cli-toolchain: a tarball unpacks with its modes and long names | not applicable |  | btui downloads no compiler: blood fetches the version a project pins, and checks it itself |
| cli-toolchain: a tarball that leaves its package behind is refused | not applicable |  | btui downloads no compiler: blood fetches the version a project pins, and checks it itself |
| cli-toolchain: an entry name Windows would read as a parent directory is refused | not applicable |  | btui downloads no compiler: blood fetches the version a project pins, and checks it itself |
| cli-toolchain: a link in a tarball is refused, so no entry is written through one | not applicable |  | btui downloads no compiler: blood fetches the version a project pins, and checks it itself |
| cli-toolchain: a chain of links in a tarball is refused at its first link | not applicable |  | btui downloads no compiler: blood fetches the version a project pins, and checks it itself |
| cli-toolchain: a link that points outside the package is refused as a link | not applicable |  | btui downloads no compiler: blood fetches the version a project pins, and checks it itself |
| cli-toolchain: a link already at the destination is not written through | not applicable |  | btui downloads no compiler: blood fetches the version a project pins, and checks it itself |
| cli-toolchain: a package name that carries a path of its own is refused | not applicable |  | btui downloads no compiler: blood fetches the version a project pins, and checks it itself |
| cli-toolchain: a version that is not exact is refused before it becomes a directory | not applicable |  | btui downloads no compiler: blood fetches the version a project pins, and checks it itself |
| cli-toolchain: a missing platform package is downloaded once, then reused | not applicable |  | btui downloads no compiler: blood fetches the version a project pins, and checks it itself |
| cli-toolchain: runScriptc downloads the toolchain a package manager skipped, then runs it | not applicable |  | btui downloads no compiler: blood fetches the version a project pins, and checks it itself |
| cli-toolchain: a scriptc with no launcher is reported instead of downloaded | not applicable |  | btui downloads no compiler: blood fetches the version a project pins, and checks it itself |
| cli-toolchain: a failed download says what could not be fetched | not applicable |  | btui downloads no compiler: blood fetches the version a project pins, and checks it itself |
| cli-toolchain: a dependency that fails while another is pending leaves no staging directory | not applicable |  | btui downloads no compiler: blood fetches the version a project pins, and checks it itself |
| cli-toolchain: the mac host has its own native package | not applicable |  | btui downloads no compiler: blood fetches the version a project pins, and checks it itself |
| cli: init writes app.ts and package.json | done | `btui/tests/cli_tests.blood` |  |
| cli: the parent's restore gives a stopped app's cursor shape back | done | `btui/tests/cli_tests.blood` |  |
| cli: init refuses to overwrite an existing file | done | `btui/tests/cli_tests.blood` |  |
| cli: --help lists the commands | done | `btui/tests/cli_tests.blood` |  |
| cli: a command has its own help | done | `btui/tests/cli_tests.blood` |  |
| cli: --version prints the package version | done | `btui/tests/cli_tests.blood` |  |
| cli: init --example copies an example | done | `btui/tests/cli_tests.blood` |  |
| cli: init --example refuses an unknown name | done | `btui/tests/cli_tests.blood` |  |
| cli: tui <example> runs one directly | done | `btui/tests/cli_tests.blood` |  |
| cli: an unknown example name fails | done | `btui/tests/cli_tests.blood` |  |
| cli: npx tui without a terminal prints the examples | done | `btui/tests/cli_tests.blood` |  |
| cli: the launcher lists examples and picks one | done | `btui/tests/cli_tests.blood` |  |
| cli: the launcher quits with q | done | `btui/tests/cli_tests.blood` |  |
| cli: the launcher runs a chosen example and returns to the list | done | `btui/tests/cli_tests.blood` |  |
| cli: the generated app runs on Node.js | done | `btui/tests/real_build_tests.blood` |  |
| cli: the generated app builds with npx scriptc build | done | `btui/tests/real_build_tests.blood` |  |
| collection: a collection reads items, groups, and separators as rows | done | `btui/tests/collection_tests.blood` |  |
| collection: a collection skips a disabled first item and reports none when all are disabled | done | `btui/tests/collection_tests.blood` |  |
| collection: a collection reads in-place changes when the generation changes | done | `btui/tests/collection_tests.blood` |  |
| collection: a collection shrinks when its entries do | done | `btui/tests/collection_tests.blood` |  |
| collection: a collection reuses its rows and values between reads | done | `btui/tests/collection_tests.blood` |  |
| collection: a label falls back to the value | done | `btui/tests/collection_tests.blood` |  |
| collection: a collection keeps its indexes right when items reorder | done | `btui/tests/collection_tests.blood` |  |
| collection: a plain collection reads the caller's items where they are | done | `btui/tests/collection_tests.blood` |  |
| collection: a plain items option is read where it is and follows the generation | done | `btui/tests/collection_tests.blood` |  |
| collection: a large plain items option is read lazily and keeps its reads across frames | done | `btui/tests/collection_tests.blood` |  |
| collection: a collection follows its entries from plain to grouped and back | done | `btui/tests/collection_tests.blood` |  |
| collection: a collection keeps its values and rows between reads | done | `btui/tests/collection_tests.blood` |  |
| collection: a fixed-size collection refreshed with fresh values keeps its indexes bounded | done | `btui/tests/collection_tests.blood` |  |
| components: a listbox moves its highlight with the arrows and picks with Enter | done | `btui/tests/list_components_tests.blood` |  |
| components: a listbox scrolls to keep the highlight in view | done | `btui/tests/list_components_tests.blood` |  |
| components: letters typed one after another find an item as one query | done | `btui/tests/list_components_tests.blood` |  |
| components: a listbox follows its typeahead prop as it changes | done | `btui/tests/list_components_tests.blood` |  |
| components: typeahead finds an item by its label, and one letter again moves on | done | `btui/tests/list_components_tests.blood` |  |
| components: a controlled listbox keeps its value until the owner changes it | done | `btui/tests/list_components_tests.blood` |  |
| components: a listbox reads items changed in place on the next frame | done | `btui/tests/list_components_tests.blood` |  |
| components: a listbox reads a middle value changed in place on the next arrow | done | `btui/tests/list_components_tests.blood` |  |
| components: a listbox keeps its hint as items move, and when its owner refuses the keys | done | `btui/tests/list_components_tests.blood` |  |
| components: a listbox reads loop from the current props | done | `btui/tests/list_components_tests.blood` |  |
| components: a change can be canceled | done | `btui/tests/text_input_tests.blood` |  |
| components: an input's api clears its text | done | `btui/tests/text_input_tests.blood` |  |
| components: an input's maxLength keeps whole characters, as a textarea does | done | `btui/tests/text_input_tests.blood` |  |
| components: a listbox wraps by default, and automatic activation picks as it moves | done | `btui/tests/list_components_tests.blood` |  |
| components: canceling a highlight under automatic activation leaves the selection and highlight | done | `btui/tests/list_components_tests.blood` |  |
| components: an input edits like a shell and takes a paste whole | done | `btui/tests/text_input_tests.blood` |  |
| components: an input scrolls sideways to keep the cursor in view, wide characters included | done | `btui/tests/text_input_tests.blood` |  |
| components: a scrolled input starts at a character, so its cursor meets its text | done | `btui/tests/text_input_tests.blood` |  |
| components: a click on a scrolled input puts the cursor before the character clicked | done | `btui/tests/text_input_tests.blood` |  |
| components: a scrolled input keeps the cursor on a character through a long run of wide text | done | `btui/tests/text_input_tests.blood` |  |
| components: a placeholder shows while an input is empty | done | `btui/tests/text_input_tests.blood` |  |
| components: Tab moves the focus between parts, and Shift+Tab back | done | `btui/tests/list_components_tests.blood` |  |
| components: an open dialog keeps the keys and the focus, and Escape closes it | done | `btui/tests/list_components_tests.blood` |  |
| components: a scroll area scrolls by row, by page and to either end, with a bar | done | `btui/tests/list_components_tests.blood` |  |
| components: a scroll area that sticks to the end reports Home's row | done | `btui/tests/list_components_tests.blood` |  |
| components: state lasts while a component is drawn, and resets after it isn't | done | `btui/tests/text_input_tests.blood` |  |
| components: text editing moves by word and deletes by word | done | `btui/tests/text_input_tests.blood` |  |
| components: a word move lands where a walk back over the clusters lands, at every cursor | done | `btui/tests/text_input_tests.blood` |  |
| components: a word move over a long token lands at its start | done | `btui/tests/text_input_tests.blood` |  |
| components: typeahead matches labels whatever the case of the keys | done | `btui/tests/list_components_tests.blood` |  |
| components: typeahead skips items that cannot be chosen | done | `btui/tests/list_components_tests.blood` |  |
| components: typeahead cycles through values with repeated letters | done | `btui/tests/list_components_tests.blood` |  |
| components: typeahead finds an index and skips the items it cannot choose | done | `btui/tests/list_components_tests.blood` |  |
| components: typeahead reports a multi-letter query within its timeout | done | `btui/tests/list_components_tests.blood` |  |
| components: typeahead starts over after a pause | done | `btui/tests/list_components_tests.blood` |  |
| components: a scroll area scrolls to either end and says where it is | done | `btui/tests/list_components_tests.blood` |  |
| components: a controlled input keeps every key of a burst, its owner's value in between | done | `btui/tests/text_input_tests.blood` |  |
| compose: ten wheel reports in one read draw once and land where one at a time lands | done | `btui/tests/compose_tests.blood` |  |
| compose: a burst of arrows in one read draws once and lands where one at a time lands | done | `btui/tests/compose_tests.blood` |  |
| compose: every movement key in one read keeps its order | done | `btui/tests/compose_tests.blood` |  |
| compose: a key that types draws before the next, so a controlled input keeps both | done | `btui/tests/compose_tests.blood` |  |
| compose: a controlled movement value reaches its new props before the next key | done | `btui/tests/compose_tests.blood` |  |
| compose: movement is drawn before a key that acts in the same read | done | `btui/tests/compose_tests.blood` |  |
| compose: an arrow the app handles draws before the next arrow in the read | done | `btui/tests/compose_tests.blood` |  |
| compose: a wheel report the app handles draws before the next one in the read | done | `btui/tests/compose_tests.blood` |  |
| compose: a wheel after keyboard movement starts from the view the keys scrolled to | done | `btui/tests/compose_tests.blood` |  |
| compose: async redraws and timers still draw after a batch | done | `btui/tests/compose_tests.blood` |  |
| controls: a button presses with Enter, Space and a click, and only while it has the focus | done | `btui/tests/controls_tests.blood` |  |
| controls: a button's api presses its activation | done | `btui/tests/controls_tests.blood` |  |
| controls: a disabled button is skipped by Tab, draws muted, and takes no keys or clicks | done | `btui/tests/controls_tests.blood` |  |
| controls: a radio group moves with the arrows and chooses as it moves | done | `btui/tests/controls_tests.blood` |  |
| controls: a radio group reads loop from the current props | done | `btui/tests/controls_tests.blood` |  |
| controls: in-place radio item changes reach navigation after a redraw | done | `btui/tests/controls_tests.blood` |  |
| controls: an in-place edit in the middle of a long radio group reaches the next arrow | done | `btui/tests/controls_tests.blood` |  |
| controls: a typeahead keystroke reads each radio item a few times, not once per candidate | done | `btui/tests/controls_tests.blood` |  |
| controls: a controlled radio group reports a change but keeps the owner's value | done | `btui/tests/controls_tests.blood` |  |
| controls: a radio group clicks a row, and a disabled one is skipped | done | `btui/tests/controls_tests.blood` |  |
| controls: an agent chooses a radio item and reads its state | done | `btui/tests/controls_tests.blood` |  |
| controls: a switch toggles with Space, Enter and a click, and stays controlled when told | done | `btui/tests/controls_tests.blood` |  |
| controls: a canceled switch key bubbles to the app | done | `btui/tests/controls_tests.blood` |  |
| controls: a disabled switch draws muted and ignores keys | done | `btui/tests/controls_tests.blood` |  |
| controls: an agent toggles and sets a switch | done | `btui/tests/controls_tests.blood` |  |
| controls: a slider steps, jumps to either end, and clamps | done | `btui/tests/controls_tests.blood` |  |
| controls: a slider sets its value from a click on the track, and a controlled one stays | done | `btui/tests/controls_tests.blood` |  |
| controls: a slider with a positive min starts at min | done | `btui/tests/controls_tests.blood` |  |
| controls: a slider reaches max when the range is not divisible by step | done | `btui/tests/controls_tests.blood` |  |
| controls: a disabled slider draws muted and takes no keys | done | `btui/tests/controls_tests.blood` |  |
| controls: an agent sets a slider by value and by steps | done | `btui/tests/controls_tests.blood` |  |
| controls: a select opens below its field, moves, chooses and closes | done | `btui/tests/controls_tests.blood` |  |
| controls: Escape closes a select without choosing, and a click chooses a row | done | `btui/tests/controls_tests.blood` |  |
| controls: an open select reads a middle value changed in place on the next arrow | done | `btui/tests/controls_tests.blood` |  |
| controls: an open select reads each item's value once a frame | done | `btui/tests/controls_tests.blood` |  |
| controls: an open select finds the first of repeated values, as it draws and moves | done | `btui/tests/controls_tests.blood` |  |
| controls: an open select reads a value removed in place before the next key | done | `btui/tests/controls_tests.blood` |  |
| controls: an open select reads loop from the current props | done | `btui/tests/controls_tests.blood` |  |
| controls: a controlled select reports opening and choosing while the owner decides | done | `btui/tests/controls_tests.blood` |  |
| controls: a disabled select is skipped and does not open | done | `btui/tests/controls_tests.blood` |  |
| controls: a select scrolls its list to keep the highlight in view | done | `btui/tests/controls_tests.blood` |  |
| controls: an agent opens and chooses in a select | done | `btui/tests/controls_tests.blood` |  |
| custom-body-pointer: a text-only Slider body still takes a drag | done | `btui/tests/custom_body_pointer_tests.blood` |  |
| custom-body-pointer: a text-only Select body still chooses a row by position | done | `btui/tests/custom_body_pointer_tests.blood` |  |
| custom-body-pointer: a text-only Listbox body still picks a row by position | done | `btui/tests/custom_body_pointer_tests.blood` |  |
| custom-body-pointer: a text-only CheckboxGroup body still toggles a row by position | done | `btui/tests/custom_body_pointer_tests.blood` |  |
| custom-body-pointer: a text-only RadioGroup body still chooses a row by position | done | `btui/tests/custom_body_pointer_tests.blood` |  |
| custom-body-pointer: a text-only Tabs body still opens a tab by its column | done | `btui/tests/custom_body_pointer_tests.blood` |  |
| custom-body-pointer: a text-only Table body still picks a row by position | done | `btui/tests/custom_body_pointer_tests.blood` |  |
| custom-body-pointer: a text-only Tree body still selects a row and toggles a branch | done | `btui/tests/custom_body_pointer_tests.blood` |  |
| custom-body-pointer: a body that draws its own items keeps the precise hit areas | done | `btui/tests/custom_body_pointer_tests.blood` |  |
| custom-body-pointer: a text-only Table body ignores clicks on its header, even when scrolled | done | `btui/tests/custom_body_pointer_tests.blood` |  |
| custom-body-pointer: an Item-drawing Table body also ignores clicks on its header | done | `btui/tests/custom_body_pointer_tests.blood` |  |
| deadlines: a held lone Esc is delivered as Escape when its deadline passes | done | `btui/tests/deadlines_tests.blood` |  |
| deadlines: a held ESC [ never eats the next read's text | done | `btui/tests/deadlines_tests.blood` |  |
| deadlines: an unfinished prefix is discarded at its deadline, and input after it is normal | done | `btui/tests/deadlines_tests.blood` |  |
| deadlines: the deadlines are configurable for tests | done | `btui/tests/deadlines_tests.blood` |  |
| deadlines: a split mouse report arrives as one wheel key through the app | done | `btui/tests/deadlines_tests.blood` |  |
| dialog-keys: a dialog sees every key before its parts, and leaves unhandled keys to them | done | `btui/tests/dialog_keys_tests.blood` |  |
| dialog-keys: Escape closes a dialog its keys left alone, and not one they handled | done | `btui/tests/dialog_keys_tests.blood` |  |
| dialog-keys: Tab still moves the focus inside the dialog when its keys leave Tab alone | done | `btui/tests/dialog_keys_tests.blood` |  |
| dialog-keys: an agent presses a key into an open dialog the same way, and its actions still run | done | `btui/tests/dialog_keys_tests.blood` |  |
| dialog-keys: only the topmost open dialog's keys see a key | done | `btui/tests/dialog_keys_tests.blood` |  |
| dialog-keys: an agent's policy gates a dialog's own keys as well as its parts | done | `btui/tests/dialog_keys_tests.blood` |  |
| dialog-keys: an agent's policy keeps a denied dialog open on Escape | done | `btui/tests/dialog_keys_tests.blood` |  |
| dialog-keys: a keys handler can't forward a key onto a part the step doesn't allow | done | `btui/tests/dialog_keys_tests.blood` |  |
| dialog-keys: only the topmost layer hears Escape | done | `btui/tests/dialog_keys_tests.blood` |  |
| dialog-keys: an agent's policy keeps a denied layer's Escape from running | done | `btui/tests/dialog_keys_tests.blood` |  |
| dialog-keys: a nested layer can't run a denied ancestor's keys for an agent | done | `btui/tests/dialog_keys_tests.blood` |  |
| dialog-keys: nested dialogs keep each dialog's own policy | done | `btui/tests/dialog_keys_tests.blood` |  |
| dismiss: Escape closes an open layer and leaves other keys alone | done | `btui/tests/dismiss_tests.blood` |  |
| dismiss: a layer that refuses dismissal hears the attempt | done | `btui/tests/dismiss_tests.blood` |  |
| dismiss: register adds the open layer, with its keys-first handler and outside press | done | `btui/tests/dismiss_tests.blood` |  |
| dismiss: a closed layer registers nothing | done | `btui/tests/dismiss_tests.blood` |  |
| dismiss: an outside press reports a refusal only when it was asked to stay open | done | `btui/tests/dismiss_tests.blood` |  |
| dismiss: an app routes Escape and outside presses to the top layer | done | `btui/tests/dismiss_tests.blood` |  |
| drag: a press starts a drag and a release ends it | done | `btui/tests/drag_tests.blood` |  |
| drag: a threshold delays the start and the moves until it is passed | done | `btui/tests/drag_tests.blood` |  |
| drag: a refused start ends the drag canceled | done | `btui/tests/drag_tests.blood` |  |
| drag: Escape cancels through pointer capture, and cancel ends an active drag | done | `btui/tests/drag_tests.blood` |  |
| drag: a second capture cancels the one it replaces, once | done | `btui/tests/drag_tests.blood` |  |
| drag: a cancel that captures again keeps that capture and stops the chain | done | `btui/tests/drag_tests.blood` |  |
| drag: a capture ends on its button's release and the frame takes the next one | done | `btui/tests/drag_tests.blood` |  |
| drag: a second drag cancels the first, which can start again after the second ends | done | `btui/tests/drag_tests.blood` |  |
| drag: a refused start leaves the capture it took during onStart alone | done | `btui/tests/drag_tests.blood` |  |
| drag: a press that loses the pointer to a capture started by the cancel gives way | done | `btui/tests/drag_tests.blood` |  |
| drag: a drag released by the frame does not release its successor | done | `btui/tests/drag_tests.blood` |  |
| drag: a drag restarted from its own onCancel or onStart keeps the capture it starts | done | `btui/tests/drag_tests.blood` |  |
| drag: a non-left press, a wheel, or a second press is not a drag | done | `btui/tests/drag_tests.blood` |  |
| drag: a release from another button leaves a left drag active until left is released | done | `btui/tests/drag_tests.blood` |  |
| drag: a drag starts again on the same frame after it releases | done | `btui/tests/drag_tests.blood` |  |
| drag: a primitive can wire createDrag into a part's mouse handler | done | `btui/tests/drag_tests.blood` |  |
| draw: a blocks canvas packs two pixels into each cell, and leaves empty cells as they were | done | `btui/tests/draw_tests.blood` |  |
| draw: a solid canvas cell stays visible when colors are off | done | `btui/tests/draw_tests.blood` |  |
| draw: a braille canvas packs 2 by 4 dots into each cell | done | `btui/tests/draw_tests.blood` |  |
| draw: lines, rects and circles stay on the canvas whatever they're given | done | `btui/tests/draw_tests.blood` |  |
| draw: a canvas keeps its pixels' memory while its size stays | done | `btui/tests/draw_tests.blood` |  |
| draw: a meter fills in eighths of a cell, and clamps what it's given | done | `btui/tests/draw_tests.blood` |  |
| draw: a sparkline shows the newest values at the right, rising through its rows | done | `btui/tests/draw_tests.blood` |  |
| draw: setCell writes one cell and mends the wide character it breaks | done | `btui/tests/draw_tests.blood` |  |
| draw: a color pair is one style however often it's asked for | done | `btui/tests/draw_tests.blood` |  |
| draw: an app at fps draws a frame each time its clock moves, with its time and delta | done | `btui/tests/draw_tests.blood` |  |
| draw: a chart draws each series as a line, with the axis labeled by the top and bottom | done | `btui/tests/draw_tests.blood` |  |
| draw: a chart with nothing to show, or one value, still draws its axis | done | `btui/tests/draw_tests.blood` |  |
| draw: text skips what starts left of its clip instead of shifting it in | done | `btui/tests/draw_tests.blood` |  |
| ember: every drone starts where it fits | done | `btui/tests/ember_tests.blood` |  |
| ember: no drone is in rock, or flies on the spot for a second, in two minutes of the demo | done | `btui/tests/ember_tests.blood` |  |
| ember: a bolt fired beside a wall one tile thick stops at it | done | `btui/tests/ember_tests.blood` |  |
| filter: a query without a capital ignores case; one with a capital matches it | done | `btui/tests/filter_tests.blood` |  |
| filter: a mismatch anywhere in a long pattern leaves no match | done | `btui/tests/filter_tests.blood` |  |
| filter: a resumed search finds what a scan restarted at every position finds | done | `btui/tests/filter_tests.blood` |  |
| filter: long periodic and non-periodic queries find what the plain scan finds | done | `btui/tests/filter_tests.blood` |  |
| filter: a fractional, missing or resumed offset keeps the start it always had | partial | `a fractional, missing or resumed offset keeps the start it always had` | Offsets are whole numbers, so the fractional and NaN cases can't be written |
| filter: a long match allocates nothing | done | `btui/tests/filter_tests.blood` |  |
| filter: alternating long near misses allocate nothing | done | `btui/tests/filter_tests.blood` |  |
| filter: a near miss of many kilobytes allocates nothing | done | `btui/tests/filter_tests.blood` |  |
| filter: drawing repeated long matches allocates nothing | done | `btui/tests/filter_tests.blood` |  |
| filter: a long line and a long query take time in proportion to their length | done | `btui/tests/filter_tests.blood` |  |
| filter: a filter finds every match however its work is split, as the list grows and the query changes | done | `btui/tests/filter_tests.blood` |  |
| filter: an update that finishes says whether the matches changed | done | `btui/tests/filter_tests.blood` |  |
| filter: drawMatches styles each match's cells, after wide characters too | done | `btui/tests/filter_tests.blood` |  |
| filter: a table of many rows moves by key without searching them all | done | `btui/tests/filter_tests.blood` |  |
| filter: drawMatches keeps its highlights on the text after a left clip | done | `btui/tests/filter_tests.blood` |  |
| filter: drawMatches leaves a wide match that straddles the left clip unstyled | done | `btui/tests/filter_tests.blood` |  |
| focus-trap: a focus trap defaults to a modal trap that restores focus | done | `btui/tests/focus_trap_tests.blood` |  |
| focus-trap: a focus trap reads its targets and rules each time | done | `btui/tests/focus_trap_tests.blood` |  |
| focus-trap: a config object reads its options again on every access | done | `btui/tests/focus_trap_tests.blood` |  |
| focus-trap: a trap moves focus to its target on open and back on close | done | `btui/tests/focus_trap_tests.blood` |  |
| focus: an app focuses a root by id, reads the focused part, and hears each change once | done | `btui/tests/focus_tests.blood` |  |
| focus: Tab and Shift+Tab follow tabIndex, then draw order, and skip disabled parts | done | `btui/tests/focus_tests.blood` |  |
| focus: a negative tabIndex stays out of Tab order but focus still reaches it | done | `btui/tests/focus_tests.blood` |  |
| focus: a dialog saves the focus behind it and restores it when it closes | done | `btui/tests/focus_tests.blood` |  |
| focus: closing a dialog whose saved part is gone focuses the first eligible part | done | `btui/tests/focus_tests.blood` |  |
| focus: nested dialogs restore the focus in order | done | `btui/tests/focus_tests.blood` |  |
| focus: a part that accepts Tab gets it; Tab still moves the focus everywhere else | done | `btui/tests/focus_tests.blood` |  |
| focus: autoFocus takes the focus, and callbacks do not fire on every frame | done | `btui/tests/focus_tests.blood` |  |
| focus: opening and closing a dialog redraws the part that gains and loses the focus | done | `btui/tests/focus_tests.blood` |  |
| focus: disabling the last eligible part clears the focus and calls onBlur | done | `btui/tests/focus_tests.blood` |  |
| focus: a click reports the click reason to both focus callbacks | done | `btui/tests/focus_tests.blood` |  |
| focus: a layer's initialFocus takes the focus when it opens, and finalFocus when it closes | done | `btui/tests/focus_tests.blood` |  |
| focus: a non-modal layer leaves the keys behind it working and hears a press outside it | done | `btui/tests/focus_tests.blood` |  |
| focus: a non-modal layer that moves the focus gives it back when it closes | done | `btui/tests/focus_tests.blood` |  |
| focusable: a scroll area that isn't focusable scrolls with the wheel and takes no focus or keys | done | `btui/tests/focusable_tests.blood` |  |
| focusable: a listbox that isn't focusable scrolls its view with the wheel and leaves the highlight | done | `btui/tests/focusable_tests.blood` |  |
| focusable: disabled stops the wheel; not focusable does not | done | `btui/tests/focusable_tests.blood` |  |
| focusable: a negative tabIndex still reaches the focus; focusable false never does | done | `btui/tests/focusable_tests.blood` |  |
| focusable: a disabled focusable part blocks clicks and wheel on its items | done | `btui/tests/focusable_tests.blood` |  |
| focusable: a non-focusable scrollable still scrolls itself when the wheel is arrows | done | `btui/tests/focusable_tests.blood` |  |
| focusable: a wheel as arrows goes to the non-focusable view under the pointer, not the one around it | done | `btui/tests/focusable_tests.blood` |  |
| focusable: a wheel as arrows navigates a non-focusable listbox inside a scroll area | done | `btui/tests/focusable_tests.blood` |  |
| focusable: a canceled wheel-as-arrows change is reported once | done | `btui/tests/focusable_tests.blood` |  |
| form: a form submits only when its required field is valid, and focuses the error | done | `btui/tests/form_tests.blood` |  |
| form: disabled and readonly fields are skipped by Tab, and their values still render | done | `btui/tests/form_tests.blood` |  |
| form: the first invalid field takes the focus, and a field's error clears once it is valid | done | `btui/tests/form_tests.blood` |  |
| form: a custom validator's message shows until the value passes | done | `btui/tests/form_tests.blood` |  |
| form: controlled values follow the owner, and onValuesChange sees field order | done | `btui/tests/form_tests.blood` |  |
| form: maxLength stops an input and a textarea at their limit | done | `btui/tests/form_tests.blood` |  |
| form: maxLength rejects an insertion that would push existing text out | done | `btui/tests/form_tests.blood` |  |
| form: maxLength truncates only the inserted text when there is room | done | `btui/tests/form_tests.blood` |  |
| form: maxLength cuts a set field value at a whole character, rounded down | done | `btui/tests/form_tests.blood` |  |
| form: a secret form redacts its fields, and a hidden form hides them | done | `btui/tests/form_tests.blood` |  |
| form: a field's own agent setting is at least as strict as the form's | done | `btui/tests/form_tests.blood` |  |
| form: a secret field's values never reach act results or form changes | done | `btui/tests/form_tests.blood` |  |
| form: a hidden field emits no changes | done | `btui/tests/form_tests.blood` |  |
| form: a hidden field leaves no trace in an agent snapshot | done | `btui/tests/form_tests.blood` |  |
| form: a field's message stays inside Form.Content's rect | done | `btui/tests/form_tests.blood` |  |
| form: an input's error is drawn in the destructive style, and its message replaces the description | done | `btui/tests/form_tests.blood` |  |
| form: a disabled field is drawn muted and takes no edits | done | `btui/tests/form_tests.blood` |  |
| form: a disabled form takes no focus, edits, or submits | done | `btui/tests/form_tests.blood` |  |
| form: an agent reads a form's values and can submit it | done | `btui/tests/form_tests.blood` |  |
| form: a form with focusable: false takes no focus, typing or submissions | done | `btui/tests/form_tests.blood` |  |
| frame: percent, min and max keep a sidebar in range while the content fills the rest | done | `btui/tests/frame_tests.blood` |  |
| frame: percentages and cells never exceed the rect and rounding sums exactly | done | `btui/tests/frame_tests.blood` |  |
| frame: gaps are taken out before the parts are measured | done | `btui/tests/frame_tests.blood` |  |
| frame: a rect too small for its sizes gives zero-size parts, never negative ones | done | `btui/tests/frame_tests.blood` |  |
| frame: parts keep their minimum when their sizes exceed the rect | done | `btui/tests/frame_tests.blood` |  |
| frame: the numeric forms keep their old results | done | `btui/tests/frame_tests.blood` |  |
| frame: every small numeric split matches the old last-share results | done | `btui/tests/frame_tests.blood` |  |
| frame: grow parts share the rest and respect their limits | done | `btui/tests/frame_tests.blood` |  |
| frame: nested splits stay inside their parent and fill it | done | `btui/tests/frame_tests.blood` |  |
| frame: align places a rect at the start, center or end and clips it to its parent | done | `btui/tests/frame_tests.blood` |  |
| frame: align on an odd gap keeps every cell inside the parent | done | `btui/tests/frame_tests.blood` |  |
| frame: center clips, floors and clamps sizes the way align does | done | `btui/tests/frame_tests.blood` |  |
| fuzzy: an empty query matches with no positions; a missing character does not match | done | `btui/tests/fuzzy_tests.blood` |  |
| fuzzy: a match is a case-insensitive subsequence, at the indexes it takes | done | `btui/tests/fuzzy_tests.blood` |  |
| fuzzy: word starts and consecutive characters score higher | done | `btui/tests/fuzzy_tests.blood` |  |
| game: a sprite draws its art at a rounded cell, and a space shows what's under it | done | `btui/tests/game_tests.blood` |  |
| game: a sprite is clipped to its rect, and leaves out characters that aren't one cell wide | done | `btui/tests/game_tests.blood` |  |
| game: a tilemap draws what the camera sees, and the camera stays inside the map | done | `btui/tests/game_tests.blood` |  |
| game: a tilemap finds, reads and changes its tiles, and is solid outside | done | `btui/tests/game_tests.blood` |  |
| game: boxes overlap only when they share some area | done | `btui/tests/game_tests.blood` |  |
| game: a body stops flush against walls, and says which side it hit | done | `btui/tests/game_tests.blood` |  |
| game: a fast body doesn't pass through a thin wall | done | `btui/tests/game_tests.blood` |  |
| game: a body whose move or box isn't a number stays put, and a huge move stops at the edge | done | `btui/tests/game_tests.blood` |  |
| game: a box with no cell under it, or one the map can't hold, moves as far as it likes | done | `btui/tests/game_tests.blood` |  |
| game: a box the map can't hold is read only where the map is | done | `btui/tests/game_tests.blood` |  |
| game: a fixed step ticks at its rate whatever the frames, and keeps an app without fps drawing | done | `btui/tests/game_tests.blood` |  |
| game: lerp is between its ends | done | `btui/tests/game_tests.blood` |  |
| game: a fixed step falls back to 60 a second and 250 ms when its options can't be used | done | `btui/tests/game_tests.blood` |  |
| game: a fixed step runs 1000 ticks at most, however long a pause it catches up | done | `btui/tests/game_tests.blood` |  |
| game: a fixed step keeps its clock when a frame's time isn't a number | done | `btui/tests/game_tests.blood` |  |
| game: a tilemap stops a far-off view at the map's last column and row | done | `btui/tests/game_tests.blood` |  |
| game: a tilemap draws only what its screen holds, and nothing through a view that isn't a size | done | `btui/tests/game_tests.blood` |  |
| glyphs: components draw the default glyphs when they're given none | done | `btui/tests/glyphs_tests.blood` |  |
| glyphs: an app's glyphs take the place of the default ones in every component | done | `btui/tests/glyphs_tests.blood` |  |
| glyphs: an instance's glyphs go over the app's, and only the ones it gives | done | `btui/tests/glyphs_tests.blood` |  |
| glyphs: a wide glyph moves what's beside it and keeps its click | done | `btui/tests/glyphs_tests.blood` |  |
| glyphs: a select's list marks the chosen item with the selected glyph | done | `btui/tests/glyphs_tests.blood` |  |
| glyphs: mergeGlyphs keeps the base when it's given nothing | done | `btui/tests/glyphs_tests.blood` |  |
| glyphs: the classic look draws as components did before the new defaults | done | `btui/tests/glyphs_tests.blood` |  |
| glyphs: a chosen listbox row ends with a check, and the highlight is the accent | done | `btui/tests/glyphs_tests.blood` |  |
| grid-navigation: the arrows move one cell and stop at the edges | done | `btui/tests/grid_navigation_tests.blood` |  |
| grid-navigation: columns and rows wrap only when asked, and a wrap stays in its row or enters the next | done | `btui/tests/grid_navigation_tests.blood` |  |
| grid-navigation: disabled cells are skipped in the direction of travel | done | `btui/tests/grid_navigation_tests.blood` |  |
| grid-navigation: the page keys move by pages and clamp at the ends | done | `btui/tests/grid_navigation_tests.blood` |  |
| grid-navigation: Home and End move to a row's ends, and Ctrl with them to the grid's corners | done | `btui/tests/grid_navigation_tests.blood` |  |
| grid-navigation: Ctrl+Home and Ctrl+End skip a fully disabled edge row | done | `btui/tests/grid_navigation_tests.blood` |  |
| grid-navigation: page keys skip a disabled page row and prefer the direction | done | `btui/tests/grid_navigation_tests.blood` |  |
| grid-navigation: an empty or fully disabled grid reports no move | done | `btui/tests/grid_navigation_tests.blood` |  |
| held: a held key lasts a moment after each press until the terminal says it lets keys go | done | `btui/tests/held_tests.blood` |  |
| held: releases, modifiers and the focus never reach components or the app's keys | done | `btui/tests/held_tests.blood` |  |
| held: an app copies to the clipboard through the terminal, in base64 of its UTF-8 | done | `btui/tests/held_tests.blood` |  |
| image: without the graphics protocol, an image is drawn in half blocks, fit and centered | done | `btui/tests/image_tests.blood` |  |
| image: with the graphics protocol, an image is sent once and placed again only at a new size | done | `btui/tests/image_tests.blood` |  |
| image: an updated image is sent again under its id, and a freed one is deleted | done | `btui/tests/image_tests.blood` |  |
| image: an image updated and freed before it's drawn again is still deleted in the terminal | done | `btui/tests/image_tests.blood` |  |
| image: an updated image is fitted again in half blocks, and freeing one sends nothing there | done | `btui/tests/image_tests.blood` |  |
| image: a large image is sent in pieces of 4096, and an empty one draws nothing | done | `btui/tests/image_tests.blood` |  |
| image: the graphics protocol's replies never become keys | done | `btui/tests/image_tests.blood` |  |
| image: images use the graphics protocol in kitty, Ghostty and Rex, and not inside tmux or another terminal | done | `btui/tests/image_tests.blood` |  |
| image: inside tmux, images go through when the terminal outside draws them and tmux passes them on | done | `btui/tests/image_tests.blood` |  |
| image: tmux is asked through the socket in the environment, and a tmux that can't answer says nothing | done | `btui/tests/image_tests.blood` |  |
| image: inside tmux, each kitty escape is wrapped in a passthrough DCS that doubles its escapes | done | `btui/tests/image_tests.blood` |  |
| image: an image's bytes are its pixels in base64, padded, whatever their count | done | `btui/tests/image_tests.blood` |  |
| image: an image's data and placement go out in one update with the frame's cells | done | `btui/tests/image_tests.blood` |  |
| inline-print: the inline renderer prints a block above the frame, inside the frame's update | done | `btui/tests/inline_print_tests.blood` |  |
| inline-print: a full-screen renderer has no scrollback to print into | done | `btui/tests/inline_print_tests.blood` |  |
| inline-print: an inline app prints above its frame and draws below it | done | `btui/tests/inline_print_tests.blood` |  |
| inline-print: an inline app's rows change while it runs | done | `btui/tests/inline_print_tests.blood` |  |
| inline-print: a full-screen app has no scrollback and takes the screen's rows | done | `btui/tests/inline_print_tests.blood` |  |
| inline-print: a printed component draws on the app's surface, as the frame does | done | `btui/tests/inline_print_tests.blood` |  |
| inline-print: printing a component over and over does not keep its frames | done | `btui/tests/inline_print_tests.blood` |  |
| inline-print: the test app keeps what it printed as its scrollback | done | `btui/tests/inline_print_tests.blood` |  |
| input-history: Up walks back through the entries and Down walks forward to the draft | done | `btui/tests/input_history_tests.blood` |  |
| input-history: it only takes a plain Up or Down | done | `btui/tests/input_history_tests.blood` |  |
| input-history: it leaves the key to a multiline field that is not at the edge | done | `btui/tests/input_history_tests.blood` |  |
| input-history: an empty history and a refused write take nothing | done | `btui/tests/input_history_tests.blood` |  |
| input-history: reset forgets the position and keeps a new draft | done | `btui/tests/input_history_tests.blood` |  |
| input-history: an input walks its history with Up and Down, and keeps the draft after the newest | done | `btui/tests/input_history_tests.blood` |  |
| input-history: a textarea takes Up for its own rows and recalls only at the first one | done | `btui/tests/input_history_tests.blood` |  |
| input-history: a range selected in the field keeps Up and Down, and Enter starts the walk over | done | `btui/tests/input_history_tests.blood` |  |
| input-history: submitting through the api starts the next walk at the newest entry | done | `btui/tests/input_history_tests.blood` |  |
| input-history: a recalled entry is cut to the field's maxLength | done | `btui/tests/input_history_tests.blood` |  |
| input-history: a recall reports the key that asked for it | done | `btui/tests/input_history_tests.blood` |  |
| keymap: a focused scope wins over a global binding, and a false when falls through | done | `btui/tests/keymap_tests.blood` |  |
| keymap: every key in a binding runs its action, and scopes nest innermost first | done | `btui/tests/keymap_tests.blood` |  |
| keymap: a disabled scope is skipped, by option and while the app runs | done | `btui/tests/keymap_tests.blood` |  |
| keymap: help lists active bindings with descriptions, in declaration order | done | `btui/tests/keymap_tests.blood` |  |
| keymap: drawHelp draws one muted line and never splits a wide character | done | `btui/tests/keymap_tests.blood` |  |
| keymap: drawHelp puts a separator between hints and follows the rect | done | `btui/tests/keymap_tests.blood` |  |
| keymap: a binding matches every key it lists, with its modifiers and chords | done | `btui/tests/keymap_tests.blood` |  |
| keymap: matching agrees with matchesShortcut on modifiers, case and edges | done | `btui/tests/keymap_tests.blood` |  |
| keymap: case folds the way toLowerCase does, past ASCII | done | `btui/tests/keymap_tests.blood` |  |
| keymap: an ASCII key match lowercases nothing | done | `btui/tests/keymap_tests.blood` |  |
| keymap: when runs with its binding as this, and a false falls through | done | `btui/tests/keymap_tests.blood` |  |
| keymap: bindings edited or added after creation take effect | done | `btui/tests/keymap_tests.blood` |  |
| keys: keys, modifiers and sequences | done | `btui/tests/keys_tests.blood` |  |
| keys: Ctrl+H keeps its own key beside Backspace | done | `btui/tests/keys_tests.blood` |  |
| keys: a newline says which byte it came from | done | `btui/tests/keys_tests.blood` |  |
| keys: a held ESC O that times out is Alt+Shift+O | done | `btui/tests/keys_tests.blood` |  |
| keys: an escaped Enter keeps its alt modifier | done | `btui/tests/keys_tests.blood` |  |
| keys: a lone Esc is held for its deadline, then comes as Escape | done | `btui/tests/keys_tests.blood` |  |
| keys: a zero escape delay delivers a lone Esc with its read | done | `btui/tests/keys_tests.blood` |  |
| keys: a zero sequence delay releases an unfinished sequence with its read | done | `btui/tests/keys_tests.blood` |  |
| keys: a partial CSI waits longer than a lone Esc and is discarded, not typed | done | `btui/tests/keys_tests.blood` |  |
| keys: a held Esc joins the rest of a sequence in the next read | done | `btui/tests/keys_tests.blood` |  |
| keys: a split CSI with modifiers joins into one key | done | `btui/tests/keys_tests.blood` |  |
| keys: a held ESC [ does not eat the next read's text | done | `btui/tests/keys_tests.blood` |  |
| keys: an abandoned CSI prefix types a non-BMP character whole | done | `btui/tests/keys_tests.blood` |  |
| keys: an unknown CSI with parameters discards a non-BMP character whole | done | `btui/tests/keys_tests.blood` |  |
| keys: a trailing Esc keeps another key in its read from being alone | done | `btui/tests/keys_tests.blood` |  |
| keys: a split SGR mouse report is one event wherever it's split | done | `btui/tests/keys_tests.blood` |  |
| keys: a split bracketed paste stays one paste, start marker and all | done | `btui/tests/keys_tests.blood` |  |
| keys: an unfinished OSC prefix is discarded at its deadline | done | `btui/tests/keys_tests.blood` |  |
| keys: a paste is one key, across reads, and never acts | done | `btui/tests/keys_tests.blood` |  |
| keys: a paste's end marker is recognized across reads, wherever it is split | done | `btui/tests/keys_tests.blood` |  |
| keys: only a key alone in its read is a keystroke of its own | done | `btui/tests/keys_tests.blood` |  |
| keys: a reply is kept whole across reads and never typed | done | `btui/tests/keys_tests.blood` |  |
| keys: an oversize OSC reply is discarded whole, not typed | done | `btui/tests/keys_tests.blood` |  |
| keys: an oversize reply holds its control bytes back | done | `btui/tests/keys_tests.blood` |  |
| keys: an oversize APC reply is discarded up to its ST | done | `btui/tests/keys_tests.blood` |  |
| keys: an oversize reply finds its ST split across reads | done | `btui/tests/keys_tests.blood` |  |
| keys: an oversize reply with no terminator still gets a flush deadline | done | `btui/tests/keys_tests.blood` |  |
| keys: a flush ends an oversize reply's discard | done | `btui/tests/keys_tests.blood` |  |
| keys: a zero sequence delay ends an oversize reply's discard with the read | done | `btui/tests/keys_tests.blood` |  |
| keys: the kitty keyboard protocol's keys: Shift+Enter, Escape, Ctrl and Alt, and never Cmd as text | done | `btui/tests/keys_tests.blood` |  |
| keys: with every key's events: presses, repeats and releases, each key by its base | done | `btui/tests/keys_tests.blood` |  |
| keys: with every key's events: modifiers, the keypad, the focus, and what's never text | done | `btui/tests/keys_tests.blood` |  |
| keys: kitty's lock modifiers leave Enter the Enter key | done | `btui/tests/keys_tests.blood` |  |
| keys: a kitty key's code point has to be one a character can have | done | `btui/tests/keys_tests.blood` |  |
| keys: the space bar matches the shortcut space, with its modifiers | done | `btui/tests/keys_tests.blood` |  |
| keys: an escaped Escape and an escaped arrow keep their alt modifier | done | `btui/tests/keys_tests.blood` |  |
| keys: a stray Esc before a paste or a reply is a plain Escape | done | `btui/tests/keys_tests.blood` |  |
| keys: input without a doubled Esc reads as before | done | `btui/tests/keys_tests.blood` |  |
| keys: an Alt+Escape before an ordinary key keeps both keys | done | `btui/tests/keys_tests.blood` |  |
| keys: a burst ending in Alt+Escape marks neither key standalone | done | `btui/tests/keys_tests.blood` |  |
| keys: a modify-other-keys sequence with no character is skipped | done | `btui/tests/keys_tests.blood` |  |
| launcher: the examples are listed group by group, in name order within each | done | `btui/tests/launcher_tests.blood` |  |
| launcher: the launcher shows groups, a detail pane, and where the selection is | done | `btui/tests/launcher_tests.blood` |  |
| launcher: arrows, Page Down, Home and End move the selection | done | `btui/tests/launcher_tests.blood` |  |
| launcher: the list scrolls to keep the selection and its group's name on the screen | done | `btui/tests/launcher_tests.blood` |  |
| launcher: typing filters the list, and matches letters that aren't next to each other | done | `btui/tests/launcher_tests.blood` |  |
| launcher: a filter puts a title's match before a match in a description | done | `btui/tests/launcher_tests.blood` |  |
| launcher: a filter with no match says so, and Escape clears it before it quits | done | `btui/tests/launcher_tests.blood` |  |
| launcher: q quits only while the filter is empty | done | `btui/tests/launcher_tests.blood` |  |
| launcher: Ctrl+C quits with a filter typed | done | `btui/tests/launcher_tests.blood` |  |
| launcher: a narrow terminal gets one column with no detail pane | done | `btui/tests/launcher_tests.blood` |  |
| launcher: a short terminal drops the wordmark, then the filter line and the footer | done | `btui/tests/launcher_tests.blood` |  |
| launcher: the launcher draws at every size without leaving the screen | done | `btui/tests/launcher_tests.blood` |  |
| launcher: the selection's mark and fill move with it at once | done | `btui/tests/launcher_tests.blood` |  |
| launcher: the wordmark is Geist Pixel's letters where there are rows for them | done | `btui/tests/launcher_tests.blood` |  |
| launcher: the wordmark's light crosses it once, then the launcher draws only on a change | done | `btui/tests/launcher_tests.blood` |  |
| launcher: the colors are Geist's for a dark or a light background, once the terminal says which | done | `btui/tests/launcher_tests.blood` |  |
| launcher: the wheel scrolls the list and leaves the selection where it is | done | `btui/tests/launcher_tests.blood` |  |
| launcher: a click selects a row, and a second click soon after runs it | done | `btui/tests/launcher_tests.blood` |  |
| launcher: a click selects the row the wheel scrolled to | done | `btui/tests/launcher_tests.blood` |  |
| launcher: the launcher fits each size, and a resize while it runs | done | `btui/tests/launcher_tests.blood` |  |
| launcher: the launcher comes back where it was left | done | `btui/tests/launcher_tests.blood` |  |
| launcher: a fuzzy match takes letters in order and scores close ones higher | done | `btui/tests/launcher_tests.blood` |  |
| launcher: an example's header rows come from the manifest | done | `btui/tests/launcher_tests.blood` |  |
| launcher: a screen counts as painted once something shows on it | done | `btui/tests/launcher_tests.blood` |  |
| launcher: a screen keeps what a renderer writes to a terminal | done | `btui/tests/launcher_tests.blood` |  |
| launcher: a screen takes both halves of a wide character it writes over | done | `btui/tests/launcher_tests.blood` |  |
| launcher: a screen erases the styles of both halves of a wide character | done | `btui/tests/launcher_tests.blood` |  |
| launcher: a wide character on a one-column screen keeps the cluster below it | done | `btui/tests/launcher_tests.blood` |  |
| launcher: a screen moves, erases, wraps and scrolls as a terminal does | done | `btui/tests/launcher_tests.blood` |  |
| launcher: the preview pane shows the selected example running | done | `btui/tests/preview_tests.blood` |  |
| list-keys: a listbox leaves typed letters and Space to the app | done | `btui/tests/list_keys_tests.blood` |  |
| list-keys: a listbox can leave only Space to the app | done | `btui/tests/list_keys_tests.blood` |  |
| list-keys: a table leaves typed letters and Space to the app | done | `btui/tests/list_keys_tests.blood` |  |
| list-keys: a tree leaves typed letters and Space to the app | done | `btui/tests/list_keys_tests.blood` |  |
| list-keys: a select leaves typed letters and Space to the app, closed and open | done | `btui/tests/list_keys_tests.blood` |  |
| list-keys: a checkbox group leaves typed letters and Space to the app | done | `btui/tests/list_keys_tests.blood` |  |
| list-keys: a radio group leaves typed letters and Space to the app | done | `btui/tests/list_keys_tests.blood` |  |
| list-keys: typeahead and Space are the list's unless set false | done | `btui/tests/list_keys_tests.blood` |  |
| list-navigation: a vertical list moves with Up and Down, Home and End, and the page keys | done | `btui/tests/list_navigation_tests.blood` |  |
| list-navigation: a horizontal list moves with Left and Right | done | `btui/tests/list_navigation_tests.blood` |  |
| list-navigation: a both-way list moves with every arrow | done | `btui/tests/list_navigation_tests.blood` |  |
| list-navigation: a list skips disabled items in the direction it moves | done | `btui/tests/list_navigation_tests.blood` |  |
| list-navigation: Home and End land on enabled items, and an all-disabled list does not move | done | `btui/tests/list_navigation_tests.blood` |  |
| list-navigation: a looping list wraps past its ends to enabled items | done | `btui/tests/list_navigation_tests.blood` |  |
| list-navigation: a page key skips disabled items after its jump | done | `btui/tests/list_navigation_tests.blood` |  |
| list-navigation: a page key stops at the last enabled item before disabled ones | done | `btui/tests/list_navigation_tests.blood` |  |
| list-navigation: loop, page, and orientation functions are read per key | done | `btui/tests/list_navigation_tests.blood` |  |
| list-navigation: move reads values and skips disabled ones | done | `btui/tests/list_navigation_tests.blood` |  |
| list-navigation: the index hint is read first, and a stale one still finds the value | done | `btui/tests/list_navigation_tests.blood` |  |
| list-navigation: an Alt-modified key does not move | done | `btui/tests/list_navigation_tests.blood` |  |
| list: current takes the selected value, the highlight, then the first enabled item | done | `btui/tests/list_tests.blood` |  |
| list: the arrows follow the orientation its owner returns after the list is created | done | `btui/tests/list_tests.blood` |  |
| list: navigation skips disabled items and loops when asked | done | `btui/tests/list_tests.blood` |  |
| list: automatic activation selects the item the keys move to | done | `btui/tests/list_tests.blood` |  |
| list: manual activation moves the highlight and Enter selects | done | `btui/tests/list_tests.blood` |  |
| list: typeahead skips disabled labels | done | `btui/tests/list_tests.blood` |  |
| list: multiple picks toggle, Shift extends, and Ctrl+A toggles every enabled item | done | `btui/tests/list_tests.blood` |  |
| list: a canceled highlight does not select under automatic activation | done | `btui/tests/list_tests.blood` |  |
| list: Enter and Space are handled even when the selection does not change | done | `btui/tests/list_tests.blood` |  |
| list: onEnter runs only for a standalone Enter, before selection | done | `btui/tests/list_tests.blood` |  |
| list: a plain click replaces a multiple selection unless toggle is asked for | done | `btui/tests/list_tests.blood` |  |
| list: the wheel scrolls the view, or moves the highlight as arrows | done | `btui/tests/list_tests.blood` |  |
| list: Home reveals the highlighted row after the wheel scrolled it away | done | `btui/tests/list_tests.blood` |  |
| list: settle reveals the highlighted row | done | `btui/tests/list_tests.blood` |  |
| list: a primitive can compose createList for keys, wheel, and drawing | done | `btui/tests/list_tests.blood` |  |
| list: a plain list without a selection or typeahead only moves the highlight | done | `btui/tests/list_tests.blood` |  |
| list: a typeahead without a selection moves the highlight only | done | `btui/tests/list_tests.blood` |  |
| list: an item source reads a row by its index and sees an edit made in place | done | `btui/tests/list_tests.blood` |  |
| markdown-html: an HTML block shows its text without the tags | done | `btui/tests/markdown_html_tests.blood` |  |
| markdown-html: inline HTML drops its tags and keeps the text around it | done | `btui/tests/markdown_html_tests.blood` |  |
| markdown-html: a <br> starts a new line | done | `btui/tests/markdown_html_tests.blood` |  |
| markdown-html: an HTML block that holds no text takes no rows | done | `btui/tests/markdown_html_tests.blood` |  |
| markdown-html: a complete tag on its own line does not interrupt a paragraph | done | `btui/tests/markdown_html_tests.blood` |  |
| markdown-html: quoted angle brackets stay inside the tag and literal comparisons stay visible | done | `btui/tests/markdown_html_tests.blood` |  |
| markdown-html: an HTML block keeps its Markdown characters literally | done | `btui/tests/markdown_html_tests.blood` |  |
| markdown-html: adversarial tags and huge HTML blocks parse in linear time | done | `btui/tests/markdown_html_tests.blood` |  |
| markdown-html: an unpaired tag is a literal comparison | done | `btui/tests/markdown_html_tests.blood` |  |
| markdown-html: an autolink keeps an apostrophe in its URL | done | `btui/tests/markdown_html_tests.blood` |  |
| markdown-html: whitespace around an attribute's equals still starts an HTML block | done | `btui/tests/markdown_html_tests.blood` |  |
| markdown-html: a long run of < is scanned once in a paragraph and an HTML block | done | `btui/tests/markdown_html_tests.blood` |  |
| markdown-html: unmatched quotes and tag prefixes are scanned once in paragraphs and blocks | done | `btui/tests/markdown_html_tests.blood` |  |
| markdown-html: an unmatched quote only blocks its own fragment | done | `btui/tests/markdown_html_tests.blood` |  |
| markdown-html: quoted-only closes, unterminated comments and later tags stay linear at 2k to 64k | done | `btui/tests/markdown_html_tests.blood` |  |
| markdown-tables: a table is boxed by default, with a rule between body rows and wrapped cells | done | `btui/tests/markdown_tables_tests.blood` |  |
| markdown-tables: the open table style keeps the header rule and no border | done | `btui/tests/markdown_tables_tests.blood` |  |
| markdown-tables: a boxed table still breaks inside a word wider than its column | done | `btui/tests/markdown_tables_tests.blood` |  |
| markdown-tables: a narrow boxed table keeps wide characters aligned | done | `btui/tests/markdown_tables_tests.blood` |  |
| markdown-tables: a table with 200k columns fits its width in linear time | done | `btui/tests/markdown_tables_tests.blood` |  |
| markdown: paragraphs wrap and join their lines; blocks are a row apart | done | `btui/tests/markdown_tests.blood` |  |
| markdown: inline code, strong, emphasis, strikethrough, links, and escapes | done | `btui/tests/markdown_tests.blood` |  |
| markdown: a style table that fills doesn't rebind a cached render's links | done | `btui/tests/markdown_tests.blood` |  |
| markdown: a render that fills the table itself lays out every span in the table it leaves | done | `btui/tests/markdown_tests.blood` |  |
| markdown: aliases flooding one link keep every autolink its own target | done | `btui/tests/markdown_tests.blood` |  |
| markdown: a link address keeps balanced parentheses and an angle address loses its brackets | done | `btui/tests/markdown_tests.blood` |  |
| markdown: a link title in quotes or parentheses is dropped, not part of the address | done | `btui/tests/markdown_tests.blood` |  |
| markdown: a run of brackets looks for its label once | done | `btui/tests/markdown_tests.blood` |  |
| markdown: brackets that find no close are text, and a link after them still draws | done | `btui/tests/markdown_tests.blood` |  |
| markdown: an unmatched bracket still ends the address at the first close, as before | done | `btui/tests/markdown_tests.blood` |  |
| markdown: a link or image with no text shows its address | done | `btui/tests/markdown_tests.blood` |  |
| markdown: an image links its alt text to the address | done | `btui/tests/markdown_tests.blood` |  |
| markdown: angled addresses fall back when text or a stray `>` follows | done | `btui/tests/markdown_tests.blood` |  |
| markdown: parentheses inside an angle address are part of it | done | `btui/tests/markdown_tests.blood` |  |
| markdown: many short angle links without a close are scanned once | done | `btui/tests/markdown_tests.blood` |  |
| markdown: hostile link openers are scanned once | done | `btui/tests/markdown_tests.blood` |  |
| markdown: emphasis closes at the markers it always did | done | `btui/tests/markdown_tests.blood` |  |
| markdown: an opener that cannot close does not rescan the text after it | done | `btui/tests/markdown_tests.blood` |  |
| markdown: hostile nesting lays its words out instead of overflowing the stack | done | `btui/tests/markdown_tests.blood` |  |
| markdown: unclosed code fences are searched once | done | `btui/tests/markdown_tests.blood` |  |
| markdown: link and image openers are searched once | done | `btui/tests/markdown_tests.blood` |  |
| markdown: an address that finds no close is read once, however many openers share it | done | `btui/tests/markdown_tests.blood` |  |
| markdown: a quoted title after heavy whitespace is found without rescanning it | done | `btui/tests/markdown_tests.blood` |  |
| markdown: a title that never closes is searched once across the text | done | `btui/tests/markdown_tests.blood` |  |
| markdown: a whitespace-heavy table divider is tested once | done | `btui/tests/markdown_tests.blood` |  |
| markdown: a long paragraph is joined once | done | `btui/tests/markdown_tests.blood` |  |
| markdown: lists nest and hang their lines; tasks show their state; quotes have a bar | done | `btui/tests/markdown_tests.blood` |  |
| markdown: code blocks keep their spaces and break anywhere; tables fit their width | done | `btui/tests/markdown_tests.blood` |  |
| markdown: a table too large for a spread lays out without a RangeError | done | `btui/tests/markdown_tests.blood` |  |
| markdown: deeply nested quotes and lists lay their words out instead of overflowing | done | `btui/tests/markdown_tests.blood` |  |
| markdown: a source is laid out once for each width | done | `btui/tests/markdown_tests.blood` |  |
| markdown: a following scroll area keeps the end in view until it's scrolled up | done | `btui/tests/markdown_tests.blood` |  |
| motion: easings start at 0 and end at 1 | done | `btui/tests/motion_tests.blood` |  |
| motion: a spring moves an app without fps until it rests, and then stops drawing | done | `btui/tests/motion_tests.blood` |  |
| motion: a spring keeps its speed when its target changes, and a bouncy one overshoots | done | `btui/tests/motion_tests.blood` |  |
| motion: a transition takes its duration on its curve, and starts again from where it is | done | `btui/tests/motion_tests.blood` |  |
| mouse: the mouse arrives as keys: buttons, drags, moves, the wheel and modifiers | done | `btui/tests/mouse_tests.blood` |  |
| mouse: a click focuses the part under it and presses the item; the wheel scrolls the view | done | `btui/tests/mouse_tests.blood` |  |
| mouse: clicks check, open and pick in checkbox groups, tabs and tables, and place the cursor | done | `btui/tests/mouse_tests.blood` |  |
| mouse: while a dialog is open, the mouse reaches only what's inside it | done | `btui/tests/mouse_tests.blood` |  |
| mouse: a captured drag keeps reporting outside the part, and ends on release | done | `btui/tests/mouse_tests.blood` |  |
| mouse: Escape cancels a capture before the open dialog or the app sees it | done | `btui/tests/mouse_tests.blood` |  |
| mouse: a capture that doesn't take a report falls back to the app's keys | done | `btui/tests/mouse_tests.blood` |  |
| mouse: an agent step can't blur-cancel a capture it doesn't allow | done | `btui/tests/mouse_tests.blood` |  |
| mouse: an agent step can't escape-cancel a capture it doesn't allow | done | `btui/tests/mouse_tests.blood` |  |
| mouse: an agent's blur shortcut can't cancel a denied component's capture | done | `btui/tests/mouse_tests.blood` |  |
| mouse: an agent's Escape can't cancel a denied part nested in an allowed component | done | `btui/tests/mouse_tests.blood` |  |
| mouse: losing the terminal's focus cancels a capture | done | `btui/tests/mouse_tests.blood` |  |
| mouse: without cancelOnEscape, Escape reaches the app and the drag continues | done | `btui/tests/mouse_tests.blood` |  |
| mouse: a capture leaves wheel reports and other presses on their parts | done | `btui/tests/mouse_tests.blood` |  |
| mouse: a press on a second part cancels the capture the first holds | done | `btui/tests/mouse_tests.blood` |  |
| mouse: a slider follows a drag past its own rect until the release | done | `btui/tests/mouse_tests.blood` |  |
| mouse: a slider disabled partway through a drag stops following the pointer | done | `btui/tests/mouse_tests.blood` |  |
| multiline-editing: wrapTextRows breaks at spaces and keeps every index on a row | done | `btui/tests/multiline_editing_tests.blood` |  |
| multiline-editing: a run of spaces wraps, so no row draws past the room | done | `btui/tests/multiline_editing_tests.blood` |  |
| multiline-editing: textRowOf and textIndexAt map between cursors and rows | done | `btui/tests/multiline_editing_tests.blood` |  |
| multiline-editing: Up and Down stay on the wrapped row they target | done | `btui/tests/multiline_editing_tests.blood` |  |
| multiline-editing: multiline editing moves across rows with a sticky goal column | done | `btui/tests/multiline_editing_tests.blood` |  |
| multiline-editing: the arrows and Backspace and Delete cross a line break | done | `btui/tests/multiline_editing_tests.blood` |  |
| multiline-editing: Enter and a paste keep their line breaks | done | `btui/tests/multiline_editing_tests.blood` |  |
| multiline-editing: atEdge says whether history may leave the field | done | `btui/tests/multiline_editing_tests.blood` |  |
| native-startup: native startup builds a drag and a resize | not applicable |  | It checks that scriptc compiles two behaviors into a native executable; every Blood program is one |
| no-break-space: markdown keeps a no-break space inside its word | done | `btui/tests/no_break_space_tests.blood` |  |
| no-break-space: markdown still breaks at the next real space | done | `btui/tests/no_break_space_tests.blood` |  |
| no-break-space: wrap keeps a no-break space in its word | done | `btui/tests/no_break_space_tests.blood` |  |
| no-break-space: wrap keeps a trailing no-break space | done | `btui/tests/no_break_space_tests.blood` |  |
| no-break-space: wrap drops the ASCII spaces at the end of a line | done | `btui/tests/no_break_space_tests.blood` |  |
| no-break-space: textarea keeps a no-break space in its word | done | `btui/tests/no_break_space_tests.blood` |  |
| no-break-space: textarea breaks at a tab | done | `btui/tests/no_break_space_tests.blood` |  |
| parts: a checkbox group's items take clicks where a body puts them | done | `btui/tests/parts_tests.blood` |  |
| parts: a radio group's items take clicks where a body puts them | done | `btui/tests/parts_tests.blood` |  |
| parts: tabs take clicks where a body puts them | done | `btui/tests/parts_tests.blood` |  |
| parts: a table's rows take clicks where a body puts them | done | `btui/tests/parts_tests.blood` |  |
| parts: a table row draws its cells when a body gives it none of its own | done | `btui/tests/parts_tests.blood` |  |
| parts: a select's items take clicks where a body puts them | done | `btui/tests/parts_tests.blood` |  |
| parts: a disabled select's items draw with the disabled role | done | `btui/tests/parts_tests.blood` |  |
| parts: a slider's track takes clicks and drags where a body puts it | done | `btui/tests/parts_tests.blood` |  |
| parts: a body's track gets the style the slider would draw its knob in | done | `btui/tests/parts_tests.blood` |  |
| parts: a slider and a tab list in a rect with no rows draw nothing and take no clicks | done | `btui/tests/parts_tests.blood` |  |
| parts: a disabled component's items take no clicks | done | `btui/tests/parts_tests.blood` |  |
| parts: a disabled item takes no clicks or press, and the component can skip it | partial | `a disabled item takes no clicks or press, and the component can skip it` | The clicks are the same. Nothing looks an item up by its value afterwards: a component is a set of functions over its own props, so it knows which items it disabled, and no `isDisabled` or `press` can be asked |
| parts: unnamed components of one kind probe their id once each per frame | done | `btui/tests/parts_tests.blood` |  |
| parts: an explicit suffix keeps its place among unnamed components | done | `btui/tests/parts_tests.blood` |  |
| parts: CommitDetails names a settled change, with no way to cancel it | done | `btui/tests/parts_tests.blood` |  |
| plain: plainOutput asks for plain output off a terminal and on a dumb one | done | `btui/tests/plain_tests.blood` |  |
| plain: plain output follows the stream the app draws on, not stdout | done | `btui/tests/plain_tests.blood` |  |
| plain: a stream that is a terminal still gets escapes off a non-tty stdout | done | `btui/tests/plain_tests.blood` |  |
| plain: a prompt's plain lines go to the stream it's given | done | `tools/pty_check.py#a prompt's plain lines go to the stream it's given` |  |
| plain: a plain frame is its rows as text, without escapes, styles or trailing space | done | `btui/tests/plain_tests.blood` |  |
| plain: a plain frame builds each of its rows once | done | `btui/tests/plain_tests.blood` |  |
| plain: a plain frame draws a smaller one after a larger one as its own rows | done | `btui/tests/plain_tests.blood` |  |
| plain: a fullscreen app off a terminal writes its last frame, as text | done | `btui/tests/plain_tests.blood` |  |
| plain: a fullscreen app redirected to a file writes its last frame there | done | `tools/pty_check.py#a fullscreen app redirected to a file writes its last frame there` |  |
| plain: an inline app off a terminal writes a line for each update | done | `btui/tests/plain_tests.blood` |  |
| plain: a dumb terminal gets plain output even on a pty | done | `tools/pty_check.py#a dumb terminal gets plain output even on a pty` |  |
| plain: a dumb terminal draws plain frames while reading keys raw | done | `tools/pty_check.py#a dumb terminal draws plain frames while reading keys raw` |  |
| plain: a multiline paste into text from a tty can't answer the next confirm | done | `tools/pty_check.py#a multiline paste into text from a tty can't answer the next confirm` |  |
| plain: a pasted y can't approve a confirm when output is plain | done | `tools/pty_check.py#a pasted y can't approve a confirm when output is plain` |  |
| plain: a typed y still approves a confirm when output is plain | done | `tools/pty_check.py#a typed y still approves a confirm when output is plain` |  |
| plain: a terminal on a pty still gets the alternate screen and escapes | done | `tools/pty_check.py#a terminal on a pty still gets the alternate screen and escapes` |  |
| plain: piped answers reach text, select, multiselect and confirm | done | `btui/tests/prompt_tests.blood` |  |
| plain: a piped multiselect answer takes whole labels that have spaces | done | `btui/tests/prompt_tests.blood` |  |
| plain: a piped answer may take a default, and text checks it before taking it | done | `btui/tests/prompt_tests.blood` |  |
| plain: an answer with control codes is drawn as pictures, never sent as commands | done | `btui/tests/prompt_tests.blood` |  |
| plain: C1 controls in piped text and answers are drawn as pictures on a tty output | done | `btui/tests/prompt_tests.blood` |  |
| plain: a dumb terminal sanitizes a spinner's ending text on a tty output | done | `tools/pty_check.py#a dumb terminal sanitizes a spinner's ending text on a tty output` |  |
| plain: an answered prompt lets the process exit while stdin stays open | done | `tools/pty_check.py#an answered prompt lets the process exit while stdin stays open` |  |
| plain: a select takes numeric labels and values before the index | done | `btui/tests/prompt_tests.blood` |  |
| plain: a closed stdin is a clear error, not a canceled prompt | done | `tools/pty_check.py#a closed stdin is a clear error, not a canceled prompt` |  |
| plain: a select answer that names nothing is asked again | done | `btui/tests/prompt_tests.blood` |  |
| popup: a popup opens, closes, and toggles its controllable state | done | `btui/tests/popup_tests.blood` |  |
| popup: placing uses the popup's preferred side and bounds | done | `btui/tests/popup_tests.blood` |  |
| popup: a closed popup registers no layer | done | `btui/tests/popup_tests.blood` |  |
| popup: a registered popup carries dismissal and focus settings | done | `btui/tests/popup_tests.blood` |  |
| popup: a non-modal popup leaves the background keys and clicks working | done | `btui/tests/popup_tests.blood` |  |
| popup: keysFirst sees every key before the popup's parts and Escape | done | `btui/tests/popup_tests.blood` |  |
| popup: changing modal() after the slot is created updates the layer | done | `btui/tests/popup_tests.blood` |  |
| popup: changing initialFocus() before opening uses the new target | done | `btui/tests/popup_tests.blood` |  |
| popup: changing finalFocus() before closing uses the new target | done | `btui/tests/popup_tests.blood` |  |
| popup: changing restoreFocus() before closing follows it | done | `btui/tests/popup_tests.blood` |  |
| popup: changing dismissible() before Escape follows it | done | `btui/tests/popup_tests.blood` |  |
| popup: changing closeOnOutsidePress() follows it | done | `btui/tests/popup_tests.blood` |  |
| popup: Escape and an outside press close an app's popup and restore focus | done | `btui/tests/popup_tests.blood` |  |
| position: a popup opens below its anchor, lined up at the start | done | `btui/tests/position_tests.blood` |  |
| position: center and end align along the anchor's edge | done | `btui/tests/position_tests.blood` |  |
| position: it flips to the top when the bottom has no room | done | `btui/tests/position_tests.blood` |  |
| position: the side offset is the gap from the anchor | done | `btui/tests/position_tests.blood` |  |
| position: it shifts along the edge to stay inside the bounds | done | `btui/tests/position_tests.blood` |  |
| position: it keeps padding from the bounds | done | `btui/tests/position_tests.blood` |  |
| position: a popup larger than the room shrinks to fit and says so | done | `btui/tests/position_tests.blood` |  |
| position: shrink false keeps the requested size | done | `btui/tests/position_tests.blood` |  |
| position: flip false keeps the preferred side | done | `btui/tests/position_tests.blood` |  |
| position: an anchor inside the padding does not let a large popup cross the far padding | done | `btui/tests/position_tests.blood` |  |
| position: shrink and shift off keep the requested side and gap when the popup is oversized | done | `btui/tests/position_tests.blood` |  |
| position: a point anchor has no size of its own | done | `btui/tests/position_tests.blood` |  |
| press: Enter, Space, and a left click press a control | done | `btui/tests/press_tests.blood` |  |
| press: modified presses, other keys, and other mouse actions do not press | done | `btui/tests/press_tests.blood` |  |
| press: space can be left to the app | done | `btui/tests/press_tests.blood` |  |
| press: a press the control did not take lets the key bubble | done | `btui/tests/press_tests.blood` |  |
| press: a disabled control presses nothing | partial | `a disabled control presses nothing` | Keys, clicks and Enter press nothing. What `usePress` returns upstream has no copy here, so its `press()` and `disabled()` can't be asked |
| press: a primitive can wire createPress into its keys, mouse, and api | done | `btui/tests/press_tests.blood` |  |
| prompt: a text prompt takes a line, checks it, and leaves the answer | done | `btui/tests/prompt_tests.blood` |  |
| prompt: Enter on an empty text prompt takes its default; Escape cancels | done | `btui/tests/prompt_tests.blood` |  |
| prompt: a select prompt shows its items, moves, and picks | done | `btui/tests/prompt_tests.blood` |  |
| prompt: a burst of keys with Enter doesn't answer a confirm; a lone Enter does | done | `btui/tests/prompt_tests.blood` |  |
| prompt: a confirm prompt takes y, n, or Enter, and never a y inside a paste | done | `btui/tests/prompt_tests.blood` |  |
| prompt: a prompt given `input` reads its keys from it, and stops listening once answered | done | `btui/tests/prompt_tests.blood` |  |
| prompt: a prompt given an `input` that isn't a terminal reads lines from it, not from stdin | done | `btui/tests/prompt_tests.blood` |  |
| range: snapping keeps the step's decimals and reaches both ends | done | `btui/tests/range_tests.blood` |  |
| range: the arrows step, Shift steps large, Alt small, and the page keys use the large step | done | `btui/tests/range_tests.blood` |  |
| range: a modified key that is not a step is left alone | done | `btui/tests/range_tests.blood` |  |
| range: values are clamped and sorted, and the nearest thumb is found | done | `btui/tests/range_tests.blood` |  |
| range: thumbs stacked on one value take the direction of travel | done | `btui/tests/range_tests.blood` |  |
| range: three thumbs stacked on one value split the same way | done | `btui/tests/range_tests.blood` |  |
| range: a fractional step and a fractional origin stay on the same grid | done | `btui/tests/range_tests.blood` |  |
| range: a negative fractional origin keeps its precision | done | `btui/tests/range_tests.blood` |  |
| range: the maximum is reachable when it is off the step grid | done | `btui/tests/range_tests.blood` |  |
| range: an endpoint-only interval still offers the off-grid maximum | done | `btui/tests/range_tests.blood` |  |
| range: a neighbor limit that falls between grid points still keeps the gap | done | `btui/tests/range_tests.blood` |  |
| range: a neighbor just past a grid point stops on the next grid point in both directions | done | `btui/tests/range_tests.blood` |  |
| range: a gap next to an off-grid neighbor stops on the grid in both directions | done | `btui/tests/range_tests.blood` |  |
| range: a gap on fractional thirds holds without drifting a step | done | `btui/tests/range_tests.blood` |  |
| range: a gap on fractional sevenths holds without drifting a step | done | `btui/tests/range_tests.blood` |  |
| range: a vertical range puts the maximum at the top in both directions | done | `btui/tests/range_tests.blood` |  |
| range: a thumb clamps between its neighbors and their minimum gap | done | `btui/tests/range_tests.blood` |  |
| range: cell coordinates map both ways on a horizontal and a vertical track | done | `btui/tests/range_tests.blood` |  |
| range: commit fires once for a run of changes, and not when the value came back | done | `btui/tests/range_tests.blood` |  |
| range: a disabled range takes no keys or thumb changes | done | `btui/tests/range_tests.blood` |  |
| range: the pure cell helpers agree with the range's methods | done | `btui/tests/range_tests.blood` |  |
| range: a vertical pure cell reads the maximum at the top | done | `btui/tests/range_tests.blood` |  |
| range: a step that is not finite or above zero falls back to one | done | `btui/tests/range_tests.blood` |  |
| range: a bound that is not finite falls back and keeps the range in order | done | `btui/tests/range_tests.blood` |  |
| range: a thumb that is not a number lands on a finite end | done | `btui/tests/range_tests.blood` |  |
| range: a span as wide as a double keeps its middle and its ends | done | `btui/tests/range_tests.blood` |  |
| range: a step as wide as the span snaps on the grid, not on the overflow | done | `btui/tests/range_tests.blood` |  |
| range: a step too small to divide the span keeps the value itself | done | `btui/tests/range_tests.blood` |  |
| range: a gap keeps its size at every scale and next to an off-grid end | done | `btui/tests/range_tests.blood` |  |
| range: a grid point past the double range falls back to the finite endpoint | done | `btui/tests/range_tests.blood` |  |
| range: a gap narrower than the rounding precision still holds | done | `btui/tests/range_tests.blood` |  |
| range: a gap that lands on a grid point does not move a thumb on its own | done | `btui/tests/range_tests.blood` |  |
| range: an extreme range keeps every thumb finite, sorted and inside the bounds | done | `btui/tests/range_tests.blood` |  |
| range: a key moves a value on its step grid, and leaves Ctrl and Alt alone | done | `btui/tests/range_tests.blood` |  |
| renderer: the first frame draws everything; the next only what changed | done | `btui/tests/renderer_tests.blood` |  |
| renderer: the cursor's shape is written when it changes, and given back on leave | done | `btui/tests/renderer_tests.blood` |  |
| renderer: the shape's bytes are intact after the frame that follows them | done | `btui/tests/renderer_tests.blood` |  |
| renderer: a hidden cursor keeps its shape for when it shows again | done | `btui/tests/renderer_tests.blood` |  |
| renderer: a renderer that never set a shape writes none on leave | done | `btui/tests/renderer_tests.blood` |  |
| renderer: styles are written where they change, in the depth the terminal has | done | `btui/tests/renderer_tests.blood` |  |
| renderer: a changed wide character is drawn whole, and the cursor goes where asked | done | `btui/tests/renderer_tests.blood` |  |
| renderer: a cell after a wide one or a cluster is placed with a move, not after it | done | `btui/tests/renderer_tests.blood` |  |
| renderer: inline, a frame that ends on a wide cell counts the lines it wrapped | done | `btui/tests/renderer_tests.blood` |  |
| renderer: inline, a frame moves only relative to where it starts, and leaves its lines when it ends | done | `btui/tests/renderer_tests.blood` |  |
| renderer: characters of several code points are drawn as text, and redrawn when they change | done | `btui/tests/renderer_tests.blood` |  |
| renderer: inline, a narrower terminal's rewrapped lines are counted to find where the frame starts | done | `btui/tests/renderer_tests.blood` |  |
| renderer: a link opens where its style starts and ends where it stops, and at the frame's end | done | `btui/tests/renderer_tests.blood` |  |
| renderer: control codes in cells, sprites, and tilemaps never reach the terminal | done | `btui/tests/renderer_tests.blood` |  |
| renderer: a cursor off the screen is clamped, never written as a broken move | done | `btui/tests/renderer_tests.blood` |  |
| renderer: a lone surrogate is one replacement character wide, so what follows stays put | done | `btui/tests/renderer_tests.blood` |  |
| renderer: a change at each end of a row leaves out the unchanged middle | done | `btui/tests/renderer_tests.blood` |  |
| renderer: a cluster that moved in the cells' list but reads the same is not drawn again | done | `btui/tests/renderer_tests.blood` |  |
| renderer: a cell with nothing drawable in it draws one replacement character | done | `btui/tests/renderer_tests.blood` |  |
| renderer: a cluster index with nothing behind it draws one replacement character | done | `btui/tests/renderer_tests.blood` |  |
| renderer: a hole in the cluster list draws U+FFFD on the full, diff, and plain paths | done | `btui/tests/renderer_tests.blood` |  |
| renderer: randomized frames leave the screen the cells describe, at every color depth | done | `btui/tests/renderer_tests.blood` |  |
| renderer: a style table that fills leaves the caches of styles asking again | done | `btui/tests/renderer_tests.blood` |  |
| renderer: a style table that fills starts over, and the next frame is drawn whole | done | `btui/tests/renderer_tests.blood` |  |
| resize: the east edge grows and shrinks with the arrows and Shift | done | `btui/tests/resize_tests.blood` |  |
| resize: Alt with a key is left to the app, as the lists and grids leave it | done | `btui/tests/resize_tests.blood` |  |
| resize: Ctrl with a key is left to the app, so a pane keeps Ctrl+Left and Ctrl+End | done | `btui/tests/resize_tests.blood` |  |
| resize: Home and End go to the minimum and maximum, and other axes are left alone | done | `btui/tests/resize_tests.blood` |  |
| resize: the west and north edges keep their opposite edge in place | done | `btui/tests/resize_tests.blood` |  |
| resize: dividers resize their one axis | done | `btui/tests/resize_tests.blood` |  |
| resize: a drag resizes, commits on release, and clamps to the min and max | done | `btui/tests/resize_tests.blood` |  |
| resize: Home and End reach the limits on west and north edges | done | `btui/tests/resize_tests.blood` |  |
| resize: an omitted bounds uses the frame rectangle | done | `btui/tests/resize_tests.blood` |  |
| resize: a change that onChange cancels is not kept as the draft | done | `btui/tests/resize_tests.blood` |  |
| resize: a canceled drag restores the rect without a commit | done | `btui/tests/resize_tests.blood` |  |
| resize: bounds keep a growing edge inside the frame | done | `btui/tests/resize_tests.blood` |  |
| scroll: a view settles its offset and clamps it to the content | done | `btui/tests/scroll_tests.blood` |  |
| scroll: stickToEnd follows new rows while the view is at the end | done | `btui/tests/scroll_tests.blood` |  |
| scroll: scrolling away from the end reports the row stickToEnd drew | done | `btui/tests/scroll_tests.blood` |  |
| scroll: scrollToStart takes the row stickToEnd drew when its owner accepts it | done | `btui/tests/scroll_tests.blood` |  |
| scroll: a vetoed scrollToStart leaves the row stickToEnd drew in view | done | `btui/tests/scroll_tests.blood` |  |
| scroll: scrollToStart follows the row its owner answers with | done | `btui/tests/scroll_tests.blood` |  |
| scroll: reveal and scrollToIndex show an item | done | `btui/tests/scroll_tests.blood` |  |
| scroll: the keys scroll by a row, a page, and to the ends | done | `btui/tests/scroll_tests.blood` |  |
| scroll: the wheel scrolls by its step and bubbles at an end | done | `btui/tests/scroll_tests.blood` |  |
| scroll: the wheel as arrows moves one row and its own step wins | done | `btui/tests/scroll_tests.blood` |  |
| scroll: the thumb is the share of the content in view | done | `btui/tests/scroll_tests.blood` |  |
| scroll: a controlled offset follows its owner and waits for it | done | `btui/tests/scroll_tests.blood` |  |
| scroll: an end anchor keeps the distance to the end as rows arrive | done | `btui/tests/scroll_tests.blood` |  |
| select-items: a select moves past a hole in its items, and chooses the item after it | done | `btui/tests/select_items_tests.blood` |  |
| select-items: Home and End stop on an item, not on a hole at either end | done | `btui/tests/select_items_tests.blood` |  |
| select-items: the keys read a hole before the current item without throwing | done | `btui/tests/select_items_tests.blood` |  |
| select-items: a select whose first entry is a hole opens on the first item it holds | done | `btui/tests/select_items_tests.blood` |  |
| select-items: a hole with nothing chosen draws no chosen mark | done | `btui/tests/select_items_tests.blood` |  |
| select-items: an entry that holds no item is a hole, as the mouse handler reads it | done | `btui/tests/select_items_tests.blood` |  |
| select-items: drawing an open select reads the items a few times, not once per row | done | `btui/tests/select_items_tests.blood` |  |
| selection: Ctrl+A picks every item in a multiple listbox, and again clears them | done | `btui/tests/selection_tests.blood` |  |
| selection: createSelection keeps the values outside a range and shrinks the range | done | `btui/tests/selection_tests.blood` |  |
| selection: createSelection skips values it cannot select | done | `btui/tests/selection_tests.blood` |  |
| selection: createSelection keeps a selected value outside a range that it cannot select | done | `btui/tests/selection_tests.blood` |  |
| selection: createSelection draws a repeated value once for each time the values hold it | done | `btui/tests/selection_tests.blood` |  |
| selection: createSelection shrinks a range whose owner echoes it in another order | done | `btui/tests/selection_tests.blood` |  |
| selection: createSelection treats an owner's new values as external to a range | done | `btui/tests/selection_tests.blood` |  |
| selection: createSelection keeps its base when an owner ignores or refuses a write | done | `btui/tests/selection_tests.blood` |  |
| selection: createSelection keeps the base when an owner echoes an earlier range proposal | done | `btui/tests/selection_tests.blood` |  |
| selection: createSelection consumes pending range proposals oldest first | done | `btui/tests/selection_tests.blood` |  |
| selection: createSelection keeps pending proposals while the owner echoes the confirmed selection | done | `btui/tests/selection_tests.blood` |  |
| selection: createSelection keeps pending proposals from the first async range extend | done | `btui/tests/selection_tests.blood` |  |
| selection: createSelection treats an owner's edit of the values it was handed as external | done | `btui/tests/selection_tests.blood` |  |
| selection: createSelection notices in-place additions made to selected inside set | done | `btui/tests/selection_tests.blood` |  |
| selection: createSelection draws a long range in its own order with one read | done | `btui/tests/selection_tests.blood` |  |
| selection: createSelection selects and toggles every selectable value | done | `btui/tests/selection_tests.blood` |  |
| selection: createSelection selects all only in multiple mode | done | `btui/tests/selection_tests.blood` |  |
| selection: the first Shift range keeps a default selection outside it | done | `btui/tests/selection_tests.blood` |  |
| selection: a multiple listbox toggles with Space and Ctrl+Space | done | `btui/tests/selection_tests.blood` |  |
| selection: a multiple listbox extends a range with Shift and shrinks it back | done | `btui/tests/selection_tests.blood` |  |
| selection: a multiple table toggles with Space and extends with Shift | done | `btui/tests/selection_tests.blood` |  |
| selection: a multiple table toggles with Ctrl+click, extends with Shift+click, and replaces with a click | done | `btui/tests/selection_tests.blood` |  |
| selection: a multiple listbox extends with Shift+click and toggles with Ctrl+click | done | `btui/tests/selection_tests.blood` |  |
| selection: a multiple listbox starts from defaultSelectedValues and follows a controlled selection | done | `btui/tests/selection_tests.blood` |  |
| selection: an uncontrolled selection starts from defaultSelectedValues and a change can be canceled | done | `btui/tests/selection_tests.blood` |  |
| selection: a controlled selectedValues picks one value in single mode | done | `btui/tests/selection_tests.blood` |  |
| selection: automatic activation reports a controlled selectedValues in single mode | done | `btui/tests/selection_tests.blood` |  |
| selection: single mode keeps one value and ignores the new modifiers | done | `btui/tests/selection_tests.blood` |  |
| selection: a disabled list and table take no keys or clicks, and Tab skips them | done | `btui/tests/selection_tests.blood` |  |
| selection: selection stays while the focus moves to another part and back | done | `btui/tests/selection_tests.blood` |  |
| selection: a Shift range keeps the values a controlled owner set from outside | done | `btui/tests/selection_tests.blood` |  |
| selection: an agent reads selectedValues and toggles rows | done | `btui/tests/selection_tests.blood` |  |
| shader: rgb makes a color from channels of 0 to 1, clamped | done | `btui/tests/shader_tests.blood` |  |
| shader: a packed style keeps its colors in its id, and adds no style | done | `btui/tests/shader_tests.blood` |  |
| shader: the renderer writes a packed style's colors, and after another only the one that changed | done | `btui/tests/shader_tests.blood` |  |
| shader: a shader colors two pixels a cell, in the rect, with the frame's time in seconds | done | `btui/tests/shader_tests.blood` |  |
| shader: a shader's colors are dithered: a shade between two levels is drawn as a mix of both | done | `btui/tests/shader_tests.blood` |  |
| signals: SIGHUP puts the fullscreen terminal back and exits 129 | done | `tools/pty_check.py#SIGHUP puts the fullscreen terminal back and exits 129` |  |
| signals: SIGHUP puts the inline terminal back and exits 129 | done | `tools/pty_check.py#SIGHUP puts the inline terminal back and exits 129` |  |
| signals: SIGINT puts the fullscreen terminal back and exits 130 | done | `tools/pty_check.py#SIGINT puts the fullscreen terminal back and exits 130` |  |
| signals: SIGINT puts the inline terminal back and exits 130 | done | `tools/pty_check.py#SIGINT puts the inline terminal back and exits 130` |  |
| signals: SIGQUIT puts the fullscreen terminal back and exits 131 | done | `tools/pty_check.py#SIGQUIT puts the fullscreen terminal back and exits 131` |  |
| signals: SIGQUIT puts the inline terminal back and exits 131 | done | `tools/pty_check.py#SIGQUIT puts the inline terminal back and exits 131` |  |
| signals: SIGTERM puts the fullscreen terminal back and exits 143 | done | `tools/pty_check.py#SIGTERM puts the fullscreen terminal back and exits 143` |  |
| signals: SIGTERM puts the inline terminal back and exits 143 | done | `tools/pty_check.py#SIGTERM puts the inline terminal back and exits 143` |  |
| signals: a sync cleanup runs on SIGHUP after the fullscreen terminal is back | done | `tools/pty_check.py#a sync cleanup runs on SIGHUP after the fullscreen terminal is back` |  |
| signals: an async cleanup runs on SIGHUP after the fullscreen terminal is back | done | `tools/pty_check.py#an async cleanup runs on SIGHUP after the fullscreen terminal is back` |  |
| signals: a sync cleanup runs on SIGHUP after the inline terminal is back | done | `tools/pty_check.py#a sync cleanup runs on SIGHUP after the inline terminal is back` |  |
| signals: an async cleanup runs on SIGHUP after the inline terminal is back | done | `tools/pty_check.py#an async cleanup runs on SIGHUP after the inline terminal is back` |  |
| signals: a sync cleanup runs on SIGTERM after the fullscreen terminal is back | done | `tools/pty_check.py#a sync cleanup runs on SIGTERM after the fullscreen terminal is back` |  |
| signals: an async cleanup runs on SIGTERM after the fullscreen terminal is back | done | `tools/pty_check.py#an async cleanup runs on SIGTERM after the fullscreen terminal is back` |  |
| signals: a sync cleanup runs on SIGTERM after the inline terminal is back | done | `tools/pty_check.py#a sync cleanup runs on SIGTERM after the inline terminal is back` |  |
| signals: an async cleanup runs on SIGTERM after the inline terminal is back | done | `tools/pty_check.py#an async cleanup runs on SIGTERM after the inline terminal is back` |  |
| signals: an async cleanup stops a running loop before the terminal is restored | done | `tools/pty_check.py#an async cleanup stops a running loop before the terminal is restored` |  |
| signals: a cleanup still runs on a signal after a suspend and resume | done | `tools/pty_check.py#a cleanup still runs on a signal after a suspend and resume` |  |
| signals: a cleanup that throws still exits with the signal's code, after the terminal is back | not applicable |  | There is no cleanup callback: run_until_done returns once the terminal is back, and the caller handles its own failures and exits with the code it was given |
| signals: keyboard Ctrl+C puts the fullscreen terminal back and exits 130 | done | `tools/pty_check.py#keyboard Ctrl+C puts the fullscreen terminal back and exits 130` |  |
| signals: an uncaught exception puts the fullscreen terminal back and exits 1 | partial | `tools/pty_check.py#an uncaught exception puts the fullscreen terminal back and exits 1` | The terminal is put back and the error is shown, but a trap in a view exits 101, Blood's own code; a view can't fail, and only a failure that main doesn't handle exits 1 |
| signals: process.exit puts the fullscreen terminal back and keeps its code | done | `tools/pty_check.py#process.exit puts the fullscreen terminal back and keeps its code` |  |
| signals: keyboard Ctrl+C puts the inline terminal back and exits 130 | done | `tools/pty_check.py#keyboard Ctrl+C puts the inline terminal back and exits 130` |  |
| signals: an uncaught exception puts the inline terminal back and exits 1 | partial | `tools/pty_check.py#an uncaught exception puts the inline terminal back and exits 1` | The terminal is put back and the error is shown, but a trap in a view exits 101, Blood's own code; a view can't fail, and only a failure that main doesn't handle exits 1 |
| signals: process.exit puts the inline terminal back and keeps its code | done | `tools/pty_check.py#process.exit puts the inline terminal back and keeps its code` |  |
| signals: Ctrl+Z suspends a fullscreen app and SIGCONT takes the terminal again | done | `tools/pty_check.py#Ctrl+Z suspends a fullscreen app and SIGCONT takes the terminal again` |  |
| signals: SIGTSTP suspends a fullscreen app and SIGCONT takes the terminal again | done | `tools/pty_check.py#SIGTSTP suspends a fullscreen app and SIGCONT takes the terminal again` |  |
| signals: Ctrl+Z suspends a inline app and SIGCONT takes the terminal again | done | `tools/pty_check.py#Ctrl+Z suspends a inline app and SIGCONT takes the terminal again` |  |
| signals: SIGTSTP suspends a inline app and SIGCONT takes the terminal again | done | `tools/pty_check.py#SIGTSTP suspends a inline app and SIGCONT takes the terminal again` |  |
| signals: Ctrl+Z draws the fullscreen app again when the process can't be stopped | done | `tools/pty_check.py#Ctrl+Z draws the fullscreen app again when the process can't be stopped` |  |
| signals: Ctrl+Z draws the inline app again when the process can't be stopped | done | `tools/pty_check.py#Ctrl+Z draws the inline app again when the process can't be stopped` |  |
| signals: one key is handled once after three suspend/resume cycles in an fullscreen app | done | `tools/pty_check.py#one key is handled once after three suspend/resume cycles in an fullscreen app` |  |
| signals: one key is handled once after three suspend/resume cycles in an inline app | done | `tools/pty_check.py#one key is handled once after three suspend/resume cycles in an inline app` |  |
| signals: a custom stream without off handles one key once after three cycles in an fullscreen app | not applicable |  | An app draws on stdout or stderr, not on a stream object, and one wait reads every key: there are no listeners to remove or to add twice |
| signals: a custom stream without off handles one key once after three cycles in an inline app | not applicable |  | An app draws on stdout or stderr, not on a stream object, and one wait reads every key: there are no listeners to remove or to add twice |
| signals: a resize while suspended is replayed when the fullscreen app resumes | done | `tools/pty_check.py#a resize while suspended is replayed when the fullscreen app resumes` |  |
| signals: a resize while suspended is replayed when the inline app resumes | done | `tools/pty_check.py#a resize while suspended is replayed when the inline app resumes` |  |
| slider-fit: a slider cuts its value to the room its label leaves | done | `btui/tests/slider_fit_tests.blood` |  |
| slider-fit: a slider value wider than its rect shows its own digits, not the tail | done | `btui/tests/slider_fit_tests.blood` |  |
| slider-fit: a slider whose value exactly fills the room keeps the gap | done | `btui/tests/slider_fit_tests.blood` |  |
| slider-fit: a slider fits a wide value by its columns, not its length | done | `btui/tests/slider_fit_tests.blood` |  |
| slider-fit: a slider hiding its value gives the whole rect to the track | done | `btui/tests/slider_fit_tests.blood` |  |
| spacing: components keep their spacing when they're given none | done | `btui/tests/spacing_tests.blood` |  |
| spacing: an app's spacing moves every component's parts | done | `btui/tests/spacing_tests.blood` |  |
| spacing: an instance's spacing goes over the app's, and no spacing at all draws tight | done | `btui/tests/spacing_tests.blood` |  |
| spacing: a click lands on the tab and the tree marker the spacing moved | done | `btui/tests/spacing_tests.blood` |  |
| spacing: a slider draws its value as the app formats it, or not at all | done | `btui/tests/spacing_tests.blood` |  |
| spacing: a slider with its value hidden takes a click on its last cell | done | `btui/tests/spacing_tests.blood` |  |
| spacing: a scroll area without its bar gives the body every column | done | `btui/tests/spacing_tests.blood` |  |
| spacing: a dialog with no border gives its body the whole rect | done | `btui/tests/spacing_tests.blood` |  |
| spacing: mergeSpacing keeps whole cells from 0 up | done | `btui/tests/spacing_tests.blood` |  |
| surface: a terminal that says nothing about its background gets no surfaces | done | `btui/tests/surface_tests.blood` |  |
| surface: a known background raises fields, buttons and the row a list will come back to | done | `btui/tests/surface_tests.blood` |  |
| surface: the surface is a step toward black on a light background | done | `btui/tests/surface_tests.blood` |  |
| surface: the terminal's answer sets the background, and still reaches the app's keys | done | `btui/tests/surface_tests.blood` |  |
| surface: the answer draws the view once when something rests on a surface | done | `btui/tests/surface_tests.blood` |  |
| surface: the answer paints the same cells as a frame drawn with the background known | done | `btui/tests/surface_tests.blood` |  |
| surface: the answer paints a table's and a tree's resting rows too | done | `btui/tests/surface_tests.blood` |  |
| surface: components that draw no surface cost the answer nothing | done | `btui/tests/surface_tests.blood` |  |
| surface: the answer paints a dialog as if the background were known | done | `btui/tests/surface_tests.blood` |  |
| surface: a custom item body gets the resting row's surface | done | `btui/tests/surface_tests.blood` |  |
| surface: the answer keeps what was drawn over a surface part | done | `btui/tests/surface_tests.blood` |  |
| surface: a raised part's custom body survives the answer | done | `btui/tests/surface_tests.blood` |  |
| surface: a later background report repaints surfaces that appeared since | done | `btui/tests/surface_tests.blood` |  |
| surface: an answer changes nothing on a view with nothing on a surface | done | `btui/tests/surface_tests.blood` |  |
| surface: a surface that appears before the answer is painted when it comes | done | `btui/tests/surface_tests.blood` |  |
| surface: a custom view that asks for the surface is drawn when the answer comes | done | `btui/tests/surface_tests.blood` |  |
| surface: an app turns surfaces off, or keeps its own | done | `btui/tests/surface_tests.blood` |  |
| surface: an instance with a background of its own keeps it | done | `btui/tests/surface_tests.blood` |  |
| surface: one component takes a surface of its own, or asks for the terminal's in a theme without one | done | `btui/tests/surface_tests.blood` |  |
| surface: fewer than every color gets no surface | done | `btui/tests/surface_tests.blood` |  |
| surface: an app asks the terminal for its background once, after its first frame | done | `btui/tests/surface_tests.blood` |  |
| surface: a view with nothing on a surface asks for nothing | done | `btui/tests/surface_tests.blood` |  |
| surface: a view that asks for the surface asks for the background | done | `btui/tests/surface_tests.blood` |  |
| surface: a surface that appears later asks then | done | `btui/tests/surface_tests.blood` |  |
| surface: an app doesn't ask when it couldn't use the answer | done | `btui/tests/surface_tests.blood` |  |
| table: a table lays its columns out in its width, scrolls, and picks a row | done | `btui/tests/table_tests.blood` |  |
| table: an agent picks a row by its value | done | `btui/tests/table_tests.blood` |  |
| table: a table fits its cells at the frame's ambiguous character width | done | `btui/tests/table_tests.blood` |  |
| table: typeahead reads each row's label once, so a miss on a large table stays quick | done | `btui/tests/table_tests.blood` |  |
| table: Shift with a typed letter moves the highlight without extending the selection | done | `btui/tests/table_tests.blood` |  |
| table: rows added or removed in place are reached by the keys | done | `btui/tests/table_tests.blood` |  |
| table: Shift with Ctrl+N extends the selection, because it is still a navigation key | done | `btui/tests/table_tests.blood` |  |
| table: typeahead matches a row's first cell, and its value when it has none | done | `btui/tests/table_tests.blood` |  |
| table: typeahead tells duplicate row values apart by their first cell | done | `btui/tests/table_tests.blood` |  |
| table: a table finds the highlight again after its rows move in place | done | `btui/tests/table_tests.blood` |  |
| table: a table's selection reads rows changed in place | done | `btui/tests/table_tests.blood` |  |
| table: a large table moves from its last row without walking it | done | `btui/tests/table_tests.blood` |  |
| table: a large table's typeahead reads only the labels it searches | done | `btui/tests/table_tests.blood` |  |
| tabs: tabs open with Left, Right, Home and End, and the view draws the open one | done | `btui/tests/tabs_tests.blood` |  |
| tabs: Page Up and Page Down are left to the app | done | `btui/tests/tabs_tests.blood` |  |
| tabs: in-place item changes reach keyboard navigation after a redraw | done | `btui/tests/tabs_tests.blood` |  |
| tabs: an in-place edit in the middle of a long tab row reaches the next arrow | done | `btui/tests/tabs_tests.blood` |  |
| tabs: a tab row keeps its hint as tabs move, and when its owner refuses the keys | done | `btui/tests/tabs_tests.blood` |  |
| tabs: tabs wrap by default | done | `btui/tests/tabs_tests.blood` |  |
| tabs: a click past the tabs that fit does not open an undrawn tab | done | `btui/tests/tabs_tests.blood` |  |
| tabs: an agent opens a tab | done | `btui/tests/tabs_tests.blood` |  |
| terminal: an app draws on the stream it's given, such as stderr | done | `btui/tests/terminal_tests.blood` |  |
| terminal: a lone Esc reaches the app when its deadline passes | done | `btui/tests/terminal_tests.blood` |  |
| terminal: a read that completes the sequence cancels the lone Esc deadline | done | `btui/tests/terminal_tests.blood` |  |
| terminal: an app's cursor shape goes back when it stops | done | `btui/tests/terminal_tests.blood` |  |
| terminal: a terminal focus report reaches the app's onFocusChange | done | `btui/tests/terminal_tests.blood` |  |
| terminal: an escapeDelay of zero delivers a lone Esc without a timer | done | `btui/tests/terminal_tests.blood` |  |
| terminal: keyDelays reaches the reader runApp makes | done | `btui/tests/terminal_tests.blood` |  |
| terminal: done settles when the app stops, so cleanup runs after the terminal is back | done | `btui/tests/terminal_tests.blood` |  |
| terminal: an app that awaits done handles an unhandled Ctrl+C | done | `btui/tests/terminal_tests.blood` |  |
| terminal: giving back a stream with the mouse and key events puts every mode back | done | `btui/tests/terminal_tests.blood` |  |
| terminal: the mouse follows motion by default, or reports clicks and the wheel only | done | `btui/tests/terminal_tests.blood` |  |
| terminal: the mouse off keeps alternate scroll on, and gives it back | done | `btui/tests/terminal_tests.blood` |  |
| terminal: a mouse app asks for focus reports, so a blur ends a capture | done | `btui/tests/terminal_tests.blood` |  |
| terminal: focus reports follow the mouse and key events | done | `btui/tests/terminal_tests.blood` |  |
| terminal: focus reports follow a mouse capture changed while the app runs | done | `btui/tests/terminal_tests.blood` |  |
| terminal: either capture mode turns alternate scroll off, and gives it back | done | `btui/tests/terminal_tests.blood` |  |
| terminal: alternate scroll is given back on suspend and taken again on resume | done | `btui/tests/terminal_tests.blood` |  |
| terminal: a clicks-only mouse is given back on suspend and taken again on resume | done | `btui/tests/terminal_tests.blood` |  |
| terminal: mouse capture can change while the app runs, and suspend keeps the change | done | `btui/tests/terminal_tests.blood` |  |
| terminal: a view can switch mouse capture while the app runs | done | `btui/tests/terminal_tests.blood` |  |
| terminal: a read's keys arrive together when the terminal gives them, and one at a time otherwise | done | `btui/tests/terminal_tests.blood` |  |
| terminal: a suspended app puts the stream back, and takes it again on resume | done | `btui/tests/terminal_tests.blood` |  |
| terminal: the terminal's pixel-size answers reach the frame and never the keys | done | `btui/tests/terminal_tests.blood` |  |
| terminal: a terminal that doesn't answer leaves the pixel size unknown | done | `btui/tests/terminal_tests.blood` |  |
| terminal: a suspend whose stop is ignored takes the terminal back | done | `btui/tests/terminal_tests.blood` |  |
| terminal: a SIGCONT after a restore does not take the terminal back | done | `btui/tests/terminal_tests.blood` |  |
| terminal: a restore during an ignored suspend does not restart the app | done | `btui/tests/terminal_tests.blood` |  |
| test-app: a test app clicks what it finds on the screen, and turns the wheel | done | `btui/tests/test_app_tests.blood` |  |
| test-app: a test app with mouse motion off still clicks and scrolls | done | `btui/tests/test_app_tests.blood` |  |
| test-app: a view can turn the mouse off for its parts | done | `btui/tests/test_app_tests.blood` |  |
| test-app: press sends Space as a terminal does, with its modifiers | done | `btui/tests/test_app_tests.blood` |  |
| test-app: find counts wide characters as the two cells they take | done | `btui/tests/test_app_tests.blood` |  |
| test-app: a test app's cells say how they're drawn | done | `btui/tests/test_app_tests.blood` |  |
| test-app: a test app reports a cell's pixel size, follows a resize, and falls back to unknown | done | `btui/tests/test_app_tests.blood` |  |
| test-app: a view that fills the style table is drawn again from the table that's left | done | `btui/tests/test_app_tests.blood` |  |
| text-marks: a mark draws its own color over the field's and keeps what its style leaves out | done | `btui/tests/text_marks_tests.blood` |  |
| text-marks: a mark over a style of its own, such as a truecolor one, keeps that style | done | `btui/tests/text_marks_tests.blood` |  |
| text-marks: a mark covers whole characters, and one that starts inside a character starts after it | done | `btui/tests/text_marks_tests.blood` |  |
| text-marks: a wrapped textarea carries each mark across its rows, and scrolling moves it | done | `btui/tests/text_marks_tests.blood` |  |
| text-marks: the selection draws over a mark and keeps its own style | done | `btui/tests/text_marks_tests.blood` |  |
| text-marks: a later mark draws over an earlier one, and no mark draws outside its field | done | `btui/tests/text_marks_tests.blood` |  |
| text-marks: a mark scrolled out of an input draws nothing, and a partly seen one draws its columns | done | `btui/tests/text_marks_tests.blood` |  |
| text-marks: marks that make no sense draw nothing and never break the field | done | `btui/tests/text_marks_tests.blood` |  |
| text-marks: a field without marks, one with none, and a disabled one draw the same | done | `btui/tests/text_marks_tests.blood` |  |
| text-marks: marks rebuilt each frame with the same ranges keep their styles, and changed ones do not | done | `btui/tests/text_marks_tests.blood` |  |
| text-marks: a style changed in place draws again, without a new marks array | done | `btui/tests/text_marks_tests.blood` |  |
| text-marks: a field at a fractional cell draws its marks on the row it was drawn on | not applicable |  | A rect's cells are whole numbers, so a field can't start inside one |
| text-marks: a character the writer left out at the left edge keeps its style | done | `btui/tests/text_marks_tests.blood` |  |
| text-marks: marks past the text add no styles, however many there are | done | `btui/tests/text_marks_tests.blood` |  |
| text-marks: a mark whose range is not a number draws nothing | not applicable |  | A mark's offsets are whole numbers that can't be NaN or negative |
| text-marks: a field of no height paints nothing over what is behind it | done | `btui/tests/text_marks_tests.blood` |  |
| text-marks: a field whose height truncates to its own row still draws its marks | not applicable |  | A rect's height is a whole number of rows, so nothing truncates |
| text-selection: selection is opt-in per field and never intercepts Ctrl+C | done | `btui/tests/text_selection_tests.blood` |  |
| text-selection: a canceled deletion keeps the range, a limited paste keeps the suffix | done | `btui/tests/text_selection_tests.blood` |  |
| text-selection: wrapped selection keeps only real newlines across a resize | done | `btui/tests/text_selection_tests.blood` |  |
| text-selection: drag focuses a scrolled textarea and Shift-click extends across the wrap | done | `btui/tests/text_selection_tests.blood` |  |
| text-selection: a reverse drag in a scrolled pane excludes the scrollbar | done | `btui/tests/list_components_tests.blood` |  |
| text-selection: read-only form fields allow user copy but block edits and agent clipboard writes | done | `btui/tests/text_selection_tests.blood` |  |
| text-selection: release without a drag leaves the cursor ready for word selection | done | `btui/tests/text_selection_tests.blood` |  |
| text-selection: release after horizontal scrolling doesn't replace another character | done | `btui/tests/text_selection_tests.blood` |  |
| text-selection: textarea drag reaches a wrap boundary but stops on the last row dragged to | done | `btui/tests/text_selection_tests.blood` |  |
| text-selection: a drag uses visible graphemes and ends on blur or disable | done | `btui/tests/text_selection_tests.blood` |  |
| text-selection: external and ignored changes keep the cursor between graphemes | done | `btui/tests/text_selection_tests.blood` |  |
| text-selection: a paste replaces only whole clusters and keeps the range if none fit | done | `btui/tests/text_selection_tests.blood` |  |
| text-selection: newline markers paint empty rows and never spill onto unselected characters at a clip edge | done | `btui/tests/text_selection_tests.blood` |  |
| text-selection: a pane never highlights a clipped character, space, or offscreen newline | done | `btui/tests/text_selection_tests.blood` |  |
| text-selection: shift+click on an unfocused part and foreign-button releases do not create or move selections | done | `btui/tests/text_selection_tests.blood` |  |
| text-selection: pane selection scrolls with the keyboard and tracks edits between endpoints | done | `btui/tests/text_selection_tests.blood` |  |
| text-selection: removing a blank line clears the range that ended on it | done | `btui/tests/list_components_tests.blood` |  |
| text-selection: a custom viewport never selects the lines its body replaced | done | `btui/tests/list_components_tests.blood` |  |
| text-selection: Escape cancels a live press but reaches the app after the target disappears | done | `btui/tests/text_selection_tests.blood` |  |
| text-selection: wrapping and vertical selection use the terminal's ambiguous character width | done | `btui/tests/text_selection_tests.blood` |  |
| text-suggestion: an input draws a suggestion dimmed after the caret, and Tab takes it | done | `btui/tests/text_suggestion_tests.blood` |  |
| text-suggestion: Right at the end takes a suggestion; Right elsewhere just moves | done | `btui/tests/text_suggestion_tests.blood` |  |
| text-suggestion: Tab moves the focus when the caret is not at the end | done | `btui/tests/text_suggestion_tests.blood` |  |
| text-suggestion: a selection hides a suggestion, and Right collapses it before taking it | done | `btui/tests/text_suggestion_tests.blood` |  |
| text-suggestion: read-only and disabled fields neither draw nor take a suggestion | done | `btui/tests/text_suggestion_tests.blood` |  |
| text-suggestion: a suggestion shows and takes only the room maxLength leaves | done | `btui/tests/text_suggestion_tests.blood` |  |
| text-suggestion: a suggestion takes the placeholder's place while it is drawn | done | `btui/tests/text_suggestion_tests.blood` |  |
| text-suggestion: a textarea draws a suggestion from the caret and wraps it at the edge | done | `btui/tests/text_suggestion_tests.blood` |  |
| text-suggestion: a textarea draws its suggestion on the caret's row | done | `btui/tests/text_suggestion_tests.blood` |  |
| text-suggestion: only a suggestion's first line draws, and a wide character starts the next row | done | `btui/tests/text_suggestion_tests.blood` |  |
| text-suggestion: Tab takes a suggestion after the caret reaches the end in the same read | done | `btui/tests/text_suggestion_tests.blood` |  |
| text-suggestion: Tab moves the focus when maxLength leaves no room for the suggestion | done | `btui/tests/text_suggestion_tests.blood` |  |
| text-suggestion: a canceled suggestion leaves the text and the caret | done | `btui/tests/text_suggestion_tests.blood` |  |
| text-suggestion: a textarea ghost starts past a full row instead of over its characters | done | `btui/tests/text_suggestion_tests.blood` |  |
| text-suggestion: Tab and Shift+Tab reach the focus when a suggestion cannot be taken | done | `btui/tests/text_suggestion_tests.blood` |  |
| text-suggestion: an input previews and takes a suggestion the way it takes a paste | done | `btui/tests/text_suggestion_tests.blood` |  |
| text-suggestion: a suggestion is not cut inside a character at maxLength | done | `btui/tests/text_suggestion_tests.blood` |  |
| text-suggestion: an input draws its ghost on its first row only | done | `btui/tests/text_suggestion_tests.blood` |  |
| text-suggestion: a glyph wider than a textarea row does not hide the rest of the suggestion | done | `btui/tests/text_suggestion_tests.blood` |  |
| text: widths follow Unicode: narrow, wide, zero, and ambiguous at one unless asked | done | `btui/tests/text_tests.blood` |  |
| text: emoji sequences are one cluster | done | `btui/tests/text_tests.blood` |  |
| text: wrap breaks at spaces, inside words only when it must, and always moves on | done | `btui/tests/text_tests.blood` |  |
| text: truncate cuts to the width and says so | done | `btui/tests/text_tests.blood` |  |
| text: characters past ASCII keep what follows them: marks, selectors, joiners and skin tones | done | `btui/tests/text_tests.blood` |  |
| text: a joined BMP pictograph is two columns wide | done | `btui/tests/text_tests.blood` |  |
| text: truncate has nothing to show without a count of columns, and keeps what fits | done | `btui/tests/text_tests.blood` |  |
| text: clusterBoundary matches a full scan and stays linear | done | `btui/tests/text_tests.blood` |  |
| textarea: text wraps after the last space that fits, and a long word anywhere | done | `btui/tests/textarea_tests.blood` |  |
| textarea: Enter submits; Shift+Enter, Alt+Enter and Ctrl+J start a line; a paste keeps its lines | done | `btui/tests/textarea_tests.blood` |  |
| textarea: a line's edits stay on it, and the arrows and Backspace cross line breaks | done | `btui/tests/textarea_tests.blood` |  |
| textarea: typing at the start of text that begins with a line break goes before it | done | `btui/tests/textarea_tests.blood` |  |
| textarea: Up and Down keep their column across rows, and leave the first and last row to the app | done | `btui/tests/textarea_tests.blood` |  |
| textarea: it scrolls to keep the cursor in view, and an agent can set and submit it | done | `btui/tests/textarea_tests.blood` |  |
| textarea: Ctrl+J starts a line as the kitty keyboard protocol sends it too | done | `btui/tests/textarea_tests.blood` |  |
| textarea: mod+enter waits for Ctrl+Enter to submit, and clear empties the text | done | `btui/tests/textarea_tests.blood` |  |
| textarea: an empty focused textarea draws at a width of -1, 0 and 1 | done | `btui/tests/textarea_tests.blood` |  |
| textarea: maxLength keeps a textarea to whole characters | done | `btui/tests/textarea_tests.blood` |  |
| textarea: maxLength keeps the whole characters a paste leaves room for | done | `btui/tests/textarea_tests.blood` |  |
| textarea: maxLength counts an insertion that joins the text as one character | done | `btui/tests/textarea_tests.blood` |  |
| textarea: maxLength cuts a set textarea value at a whole character | done | `btui/tests/textarea_tests.blood` |  |
| theme: components and prompts draw with the app's theme | done | `btui/tests/theme_tests.blood` |  |
| theme: Markdown draws with the theme it's given | done | `btui/tests/theme_tests.blood` |  |
| theme: a merged style takes each setting from the style over it | done | `btui/tests/theme_tests.blood` |  |
| theme: a style is the same id however it's asked for, and a malformed color is the default | done | `btui/tests/theme_tests.blood` |  |
| theme: a theme prop overrides roles for one instance, and the keys keep their roles | done | `btui/tests/theme_tests.blood` |  |
| theme: a style prop draws an instance's content over its theme roles | done | `btui/tests/theme_tests.blood` |  |
| theme: tabs and checkboxes draw their instance's style over their roles | done | `btui/tests/theme_tests.blood` |  |
| theme: on a raised surface, a list's highlight keeps its own background | done | `btui/tests/theme_tests.blood` |  |
| theme: a custom surface's foreground and text attributes reach raised controls | done | `btui/tests/theme_tests.blood` |  |
| theme: an unfocused list's selected row keeps its own colors on a surface | done | `btui/tests/theme_tests.blood` |  |
| theme: buttons, radios, switches, selects and sliders draw their instance style | done | `btui/tests/theme_tests.blood` |  |
| theme: a controlled value and an uncontrolled one keep their instance's style by mouse and key | done | `btui/tests/theme_tests.blood` |  |
| theme: a custom primitive takes the instance's roles and style | done | `btui/tests/theme_tests.blood` |  |
| theme: an agent acts on a component with its own theme | done | `btui/tests/theme_tests.blood` |  |
| theme: the default theme has a style for each state, and a theme merges by role | done | `btui/tests/theme_tests.blood` |  |
| theme: a disabled component draws with the disabled role | done | `btui/tests/theme_tests.blood` |  |
| theme: every cell of a disabled slider, and a disabled field's placeholder, is the disabled role | done | `btui/tests/theme_tests.blood` |  |
| theme: a dialog's border and a scroll bar are drawn on the instance's style | done | `btui/tests/theme_tests.blood` |  |
| theme: a select with nothing chosen draws its placeholder muted | done | `btui/tests/theme_tests.blood` |  |
| tree-collection: a collection reads the visible rows and values | done | `btui/tests/tree_collection_tests.blood` |  |
| tree-collection: every node is found, including inside a folded branch | done | `btui/tests/tree_collection_tests.blood` |  |
| tree-collection: a value inside a folded branch points at its nearest visible ancestor | done | `btui/tests/tree_collection_tests.blood` |  |
| tree-collection: branch values cover the whole tree, a parent's children, and a subtree | done | `btui/tests/tree_collection_tests.blood` |  |
| tree-collection: a cycle does not repeat a branch or loop | not applicable |  | A node owns its children, so a tree can't hold itself |
| tree-collection: flattenTree keeps the old shape and adds disabled | done | `btui/tests/tree_collection_tests.blood` |  |
| tree-collection: the rows are cached until the items, expansion, or generation change | done | `btui/tests/tree_collection_tests.blood` |  |
| tree-collection: treeFromPaths nests paths, folds empty folders, and puts folders first | done | `btui/tests/tree_collection_tests.blood` |  |
| tree-collection: a chain twenty thousand levels deep flattens, and its indexes read | done | `btui/tests/tree_collection_tests.blood` |  |
| tree-collection: treeFromPaths builds a path ten thousand levels deep | done | `btui/tests/tree_collection_tests.blood` |  |
| tree-collection: subtree branches read a branch with two hundred thousand children | done | `btui/tests/tree_collection_tests.blood` |  |
| tree-collection: a label getter that throws leaves nothing behind for the next walk | not applicable |  | `ListItem.label` declares no failure, so it can't throw in a walk |
| tree-collection: a children getter that walks another tree leaves the outer rows alone | not applicable |  | A walk keeps its place on its own stack; there is no shared one for another walk to change |
| tree-collection: a node that contains itself is drawn once | not applicable |  | A node owns its children, so a tree can't hold itself |
| tree-collection: a test app can draw the rows the collection reads | done | `btui/tests/tree_collection_tests.blood` |  |
| tree: the keys expand, collapse and move through the visible rows | done | `btui/tests/tree_tests.blood` |  |
| tree: a controlled expanded prop wins, and its callback reports the reason | done | `btui/tests/tree_tests.blood` |  |
| tree: a controlled selected value wins, and its callback reports the reason | done | `btui/tests/tree_tests.blood` |  |
| tree: typeahead and the page keys follow the visible rows | done | `btui/tests/tree_tests.blood` |  |
| tree: a click on the marker toggles, and a click on the row selects | done | `btui/tests/tree_tests.blood` |  |
| tree: a thousand nodes draw only the rows in view, and scroll to the selection | done | `btui/tests/tree_tests.blood` |  |
| tree: a tree keeps its hint as rows move, and when its owner refuses the keys | done | `btui/tests/tree_tests.blood` |  |
| tree: rows follow items, labels, children and controlled expansion changed in place | done | `btui/tests/tree_tests.blood` |  |
| tree: an agent selects and expands nodes by value | done | `btui/tests/tree_tests.blood` |  |
| tree: folding a branch over the highlighted row leaves the highlight on the branch | done | `btui/tests/tree_tests.blood` |  |
| tree: a tree expanded twenty thousand levels deep draws, and End reaches the last row | done | `btui/tests/tree_tests.blood` |  |
| tree: an agent selects a node in a branch with two hundred thousand children | done | `btui/tests/tree_tests.blood` |  |
| tree: a controlled tree folded by its owner highlights the branch its row is inside | done | `btui/tests/tree_tests.blood` |  |
| tree: the keys and typeahead skip a disabled node | done | `btui/tests/tree_tests.blood` |  |
| tree: the keys stop at a disabled node below the fold | done | `btui/tests/tree_tests.blood` |  |
| wheel: the wheel scrolls a listbox's view and leaves the highlight alone | done | `btui/tests/wheel_tests.blood` |  |
| wheel: the wheel scrolls a table and a tree without picking anything | done | `btui/tests/wheel_tests.blood` |  |
| wheel: a wheel report scrolls the app's rows, and a scroll area's own count wins | done | `btui/tests/wheel_tests.blood` |  |
| wheel: the wheel bubbles to the scrollable part around it at an end | done | `btui/tests/wheel_tests.blood` |  |
| wheel: a controlled scroll area takes the wheel and its keys, not the parts around it | done | `btui/tests/wheel_tests.blood` |  |
| wheel: a component that opts in takes the wheel as arrow keys | done | `btui/tests/wheel_tests.blood` |  |
| wheel: the app can give every part the arrow keys back | done | `btui/tests/wheel_tests.blood` |  |
| wheel: the wheel neither focuses nor presses the part under it | done | `btui/tests/wheel_tests.blood` |  |
| wheel: Home scrolls the highlight back into view after the wheel, even when it didn't move | done | `btui/tests/wheel_tests.blood` |  |
| width: a code point is narrow, wide or zero columns | done | `btui/tests/width_tests.blood` |  |
| width: ambiguous code points take the width asked for, one by default | done | `btui/tests/width_tests.blood` |  |
| width: pictographic and regional indicator checks | done | `btui/tests/width_tests.blood` |  |
| width: the width tables say which Unicode version they were built from | done | `btui/tests/width_tests.blood` |  |
| width: every astral code point gets its width and flag from the tables | done | `btui/tests/width_tests.blood` |  |
