# Options and props

Written by `tools/parity.py`. Don't edit it.

| Upstream | Status | Here | Why |
|---|---|---|---|
| Rect.x | done | `btui.Rect.x` |  |
| Rect.y | done | `btui.Rect.y` |  |
| Rect.columns | done | `btui.Rect.columns` |  |
| Rect.rows | done | `btui.Rect.rows` |  |
| RendererOptions.colors | done | `btui.RendererOptions.colors` |  |
| RendererOptions.inline | done | `btui.RendererOptions.inline` |  |
| RendererOptions.plain | done | `btui.RendererOptions.plain` |  |
| StyleInput.fg | missing |  |  |
| StyleInput.bg | missing |  |  |
| StyleInput.bold | missing |  |  |
| StyleInput.dim | missing |  |  |
| StyleInput.italic | missing |  |  |
| StyleInput.underline | missing |  |  |
| StyleInput.inverse | missing |  |  |
| StyleInput.strikethrough | missing |  |  |
| StyleInput.link | missing |  |  |
| ChartOptions.series | done | `btui.ChartOptions.series` |  |
| ChartOptions.min | done | `btui.ChartOptions.min` |  |
| ChartOptions.max | done | `btui.ChartOptions.max` |  |
| ChartOptions.format | done | `btui.ChartOptions.format` |  |
| ChartSeries.values | done | `btui.ChartSeries.values` |  |
| ChartSeries.style | done | `btui.ChartSeries.style` |  |
| SpringOptions.stiffness | done | `btui.SpringOptions.stiffness` |  |
| SpringOptions.damping | done | `btui.SpringOptions.damping` |  |
| SpringOptions.mass | done | `btui.SpringOptions.mass` |  |
| SpringOptions.precision | done | `btui.SpringOptions.precision` |  |
| TransitionOptions.duration | done | `btui.TransitionOptions.duration` |  |
| TransitionOptions.easing | done | `btui.TransitionOptions.easing` |  |
| FixedStepOptions.rate | done | `btui.FixedStepOptions.rate` |  |
| FixedStepOptions.most | done | `btui.FixedStepOptions.most` |  |
| Paint.char | done | `btui.Paint.char` |  |
| Tile.solid | done | `btui.Tile.solid` |  |
| MeterOptions.style | done | `btui.MeterOptions.style` |  |
| MeterOptions.track | done | `btui.MeterOptions.track` |  |
| SparklineOptions.min | done | `btui.SparklineOptions.min` |  |
| SparklineOptions.max | done | `btui.SparklineOptions.max` |  |
| SparklineOptions.style | done | `btui.SparklineOptions.style` |  |
| Key.name | done | `btui.Key.name` |  |
| Key.text | done | `btui.Key.text` |  |
| Key.base | done | `btui.Key.base` |  |
| Key.event | done | `btui.Key.event` |  |
| Key.ctrl | done | `btui.Key.ctrl` |  |
| Key.alt | done | `btui.Key.alt` |  |
| Key.shift | done | `btui.Key.shift` |  |
| Key.newline | done | `btui.Key.newline` |  |
| Key.mouse | done | `btui.Key.mouse` |  |
| Key.alone | done | `btui.Key.alone` |  |
| KeyReaderOptions.escapeDelay | missing |  |  |
| KeyReaderOptions.sequenceDelay | missing |  |  |
| Mouse.action | done | `btui.Mouse.action` |  |
| Mouse.button | done | `btui.Mouse.button` |  |
| Mouse.x | done | `btui.Mouse.x` |  |
| Mouse.y | done | `btui.Mouse.y` |  |
| DrawHelpOptions.separator | missing |  |  |
| DrawHelpOptions.style | missing |  |  |
| DrawHelpOptions.empty | missing |  |  |
| KeyBinding.keys | done | `btui.KeyBinding.keys` |  |
| KeyBinding.action | done | `btui.KeyBinding.action` |  |
| KeyBinding.description | done | `btui.KeyBinding.description` |  |
| KeyBinding.when | done | `btui.KeyBinding.when` |  |
| KeyBinding.scope | done | `btui.KeyBinding.scope` |  |
| KeyHelpEntry.action | missing |  |  |
| KeyHelpEntry.keys | missing |  |  |
| KeyHelpEntry.description | missing |  |  |
| KeyHelpEntry.scope | missing |  |  |
| Keymap.handle | done | `btui.Keymap.handle` |  |
| Keymap.help | done | `btui.Keymap.help` |  |
| Keymap.setScopeEnabled | done | `btui.Keymap.set_scope_enabled` |  |
| Keymap.isScopeEnabled | done | `btui.Keymap.is_scope_enabled` |  |
| KeymapOptions.bindings | missing |  |  |
| KeymapOptions.disabledScopes | missing |  |  |
| MouseOptions.motion | missing |  |  |
| PixelSize.width | done | `btui.PixelSize.width` |  |
| PixelSize.height | done | `btui.PixelSize.height` |  |
| TerminalInput.isTTY | missing |  |  |
| TerminalInput.setRawMode | missing |  |  |
| TerminalInput.on | missing |  |  |
| TerminalInput.off | missing |  |  |
| TerminalInput.removeListener | missing |  |  |
| TerminalInput.write | missing |  |  |
| TerminalInput.resume | missing |  |  |
| TerminalInput.pause | missing |  |  |
| TerminalOptions.onKey | missing |  |  |
| TerminalOptions.onKeys | missing |  |  |
| TerminalOptions.input | missing |  |  |
| TerminalOptions.output | missing |  |  |
| TerminalOptions.onResize | missing |  |  |
| TerminalOptions.onPixels | missing |  |  |
| TerminalOptions.onResume | missing |  |  |
| TerminalOptions.inline | done | `btui.TerminalOptions.inline` |  |
| TerminalOptions.onRestore | missing |  |  |
| TerminalOptions.keyEvents | done | `btui.TerminalOptions.key_events` |  |
| TerminalOptions.keyDelays | done | `btui.TerminalOptions.key_delays` |  |
| TerminalOptions.onSignalStart | missing |  |  |
| TerminalOptions.onSignal | missing |  |  |
| TerminalOptions.mouse | done | `btui.TerminalOptions.mouse` |  |
| TerminalOptions.plain | done | `btui.TerminalOptions.plain` |  |
| TerminalOutput.isTTY | missing |  |  |
| TerminalOutput.columns | missing |  |  |
| TerminalOutput.rows | missing |  |  |
| TerminalOutput.write | missing |  |  |
| TerminalOutput.on | missing |  |  |
| TerminalOutput.off | missing |  |  |
| TerminalOutput.removeListener | missing |  |  |
| Cursor.x | done | `btui.Cursor.x` |  |
| Cursor.y | done | `btui.Cursor.y` |  |
| Cursor.shape | done | `btui.Cursor.shape` |  |
| Cursor.blink | done | `btui.Cursor.blink` |  |
| FocusDetails.id | done | `btui.FocusDetails.id` |  |
| FocusDetails.part | done | `btui.FocusDetails.part` |  |
| FocusDetails.reason | done | `btui.FocusDetails.reason` |  |
| Frame.cells | done | `btui.Frame.cells` |  |
| Frame.styles | done | `btui.Frame.styles` |  |
| Frame.theme | done | `btui.Frame.theme` |  |
| Frame.background | done | `btui.Frame.background` |  |
| Frame.tint | done | `btui.Frame.tint` |  |
| Frame.surfaces | missing |  |  |
| Frame.surfaceUsed | missing |  |  |
| Frame.glyphs | done | `btui.Frame.glyphs` |  |
| Frame.spacing | done | `btui.Frame.spacing` |  |
| Frame.rect | done | `btui.Frame.rect` |  |
| Frame.cellSize | done | `btui.Frame.cell_size` |  |
| Frame.pixelSize | done | `btui.Frame.pixel_size` |  |
| Frame.cursor | done | `btui.Frame.cursor` |  |
| Frame.time | done | `btui.Frame.time` |  |
| Frame.delta | done | `btui.Frame.delta` |  |
| Frame.fps | done | `btui.Frame.fps` |  |
| Frame.held | missing |  |  |
| Frame.copy | missing |  |  |
| Frame.animate | done | `btui.Frame.animate` |  |
| Frame.capturePointer | done | `btui.Frame.capture_pointer` |  |
| Frame.releasePointer | done | `btui.Frame.release_pointer` |  |
| Frame.captureKey | missing |  |  |
| Frame.dragBounds | done | `btui.Frame.drag_bounds` |  |
| Frame.captureEnd | missing |  |  |
| Frame.captureId | missing |  |  |
| Frame.pointerRoot | missing |  |  |
| Frame.animating | missing |  |  |
| Frame.pointer | missing |  |  |
| Frame.graphics | done | `btui.Frame.graphics` |  |
| Frame.graphicsOut | done | `btui.Frame.graphics_out` |  |
| Frame.mouse | done | `btui.Frame.mouse` |  |
| Frame.wheelRows | done | `btui.Frame.wheel_rows` |  |
| Frame.regions | missing |  |  |
| Frame.owner | missing |  |  |
| Frame.blocked | missing |  |  |
| Frame.keysHandler | missing |  |  |
| Frame.keysHandlerOwner | missing |  |  |
| Frame.focusables | missing |  |  |
| Frame.focused | missing |  |  |
| Frame.serial | missing |  |  |
| Frame.once | missing |  |  |
| Frame.generation | done | `btui.Frame.generation` |  |
| Frame.seen | missing |  |  |
| Frame.suffixes | missing |  |  |
| Frame.trapDepth | missing |  |  |
| Frame.trapIds | missing |  |  |
| Frame.agents | missing |  |  |
| Frame.privateParts | missing |  |  |
| Frame.layers | missing |  |  |
| Frame.keysFirstAllowed | missing |  |  |
| Frame.redraw | done | `btui.Frame.redraw` |  |
| Frame.focus | done | `btui.Frame.focus` |  |
| Frame.focusComponent | missing |  |  |
| Frame.beginFocusTransaction | missing |  |  |
| Frame.endFocusTransaction | missing |  |  |
| Frame.focusHooks | missing |  |  |
| Frame.focusTransaction | missing |  |  |
| PointerCaptureOptions.onCancel | missing |  |  |
| PointerCaptureOptions.cancelOnEscape | missing |  |  |
| PointerCaptureOptions.button | missing |  |  |
| SplitSizeOptions.cells | missing |  |  |
| SplitSizeOptions.percent | missing |  |  |
| SplitSizeOptions.min | missing |  |  |
| SplitSizeOptions.max | missing |  |  |
| SplitSizeOptions.grow | missing |  |  |
| AppAgent.serve | missing |  |  |
| AppAgent.listen | missing |  |  |
| AppOptions.view | missing |  |  |
| AppOptions.keys | missing |  |  |
| AppOptions.output | missing |  |  |
| AppOptions.input | missing |  |  |
| AppOptions.colors | done | `btui.AppOptions.colors` |  |
| AppOptions.theme | done | `btui.AppOptions.theme` |  |
| AppOptions.glyphs | done | `btui.AppOptions.glyphs` |  |
| AppOptions.spacing | done | `btui.AppOptions.spacing` |  |
| AppOptions.rows | done | `btui.AppOptions.rows` |  |
| AppOptions.fps | done | `btui.AppOptions.fps` |  |
| AppOptions.heldKeys | done | `btui.AppOptions.held_keys` |  |
| AppOptions.graphicsPassthrough | done | `btui.AppOptions.graphics_passthrough` |  |
| AppOptions.onFocusChange | missing |  |  |
| AppOptions.keyDelays | done | `btui.AppOptions.key_delays` |  |
| AppOptions.mouse | done | `btui.AppOptions.mouse` |  |
| AppOptions.wheelRows | done | `btui.AppOptions.wheel_rows` |  |
| AppOptions.surfaces | done | `btui.AppOptions.surfaces` |  |
| AppOptions.wheelAsArrows | done | `btui.AppOptions.wheel_as_arrows` |  |
| AppOptions.agent | missing |  |  |
| AppOptions.onSignal | not applicable |  | run_until_done returns the signal once the terminal is back, and its caller cleans up. The two second limit on an async cleanup has no equivalent: no callback runs, and a second signal ends a cleanup that hangs |
| TestCell.text | done | `btui.TestCell.text` |  |
| TestCell.fg | done | `btui.TestCell.fg` |  |
| TestCell.bg | done | `btui.TestCell.bg` |  |
| TestCell.bold | done | `btui.TestCell.bold` |  |
| TestCell.dim | done | `btui.TestCell.dim` |  |
| TestCell.italic | done | `btui.TestCell.italic` |  |
| TestCell.underline | done | `btui.TestCell.underline` |  |
| TestCell.inverse | done | `btui.TestCell.inverse` |  |
| TestCell.strikethrough | done | `btui.TestCell.strikethrough` |  |
| TestCell.link | done | `btui.TestCell.link` |  |
| Theme.primary | done | `btui.Theme.primary` |  |
| Theme.success | done | `btui.Theme.success` |  |
| Theme.destructive | done | `btui.Theme.destructive` |  |
| Theme.muted | done | `btui.Theme.muted` |  |
| Theme.highlight | done | `btui.Theme.highlight` |  |
| Theme.selected | done | `btui.Theme.selected` |  |
| Theme.code | done | `btui.Theme.code` |  |
| Theme.link | done | `btui.Theme.link` |  |
| Theme.heading | done | `btui.Theme.heading` |  |
| Theme.border | done | `btui.Theme.border` |  |
| Theme.match | missing |  |  |
| Theme.disabled | done | `btui.Theme.disabled` |  |
| Theme.hover | done | `btui.Theme.hover` |  |
| Theme.active | done | `btui.Theme.active` |  |
| Theme.warning | done | `btui.Theme.warning` |  |
| Theme.info | done | `btui.Theme.info` |  |
| Theme.selection | done | `btui.Theme.selection` |  |
| Theme.focusBorder | done | `btui.Theme.focus_border` |  |
| Theme.surface | done | `btui.Theme.surface` |  |
| Glyphs.checked | done | `btui.Glyphs.checked` |  |
| Glyphs.unchecked | done | `btui.Glyphs.unchecked` |  |
| Glyphs.radioOn | done | `btui.Glyphs.radio_on` |  |
| Glyphs.radioOff | done | `btui.Glyphs.radio_off` |  |
| Glyphs.switchOn | done | `btui.Glyphs.switch_on` |  |
| Glyphs.switchOff | done | `btui.Glyphs.switch_off` |  |
| Glyphs.expanded | done | `btui.Glyphs.expanded` |  |
| Glyphs.collapsed | done | `btui.Glyphs.collapsed` |  |
| Glyphs.selectOpen | done | `btui.Glyphs.select_open` |  |
| Glyphs.selectClosed | done | `btui.Glyphs.select_closed` |  |
| Glyphs.selected | done | `btui.Glyphs.selected` |  |
| Glyphs.check | done | `btui.Glyphs.check` |  |
| Glyphs.sliderFilled | done | `btui.Glyphs.slider_filled` |  |
| Glyphs.sliderEmpty | done | `btui.Glyphs.slider_empty` |  |
| Glyphs.sliderKnob | done | `btui.Glyphs.slider_knob` |  |
| Glyphs.scrollThumb | done | `btui.Glyphs.scroll_thumb` |  |
| Glyphs.scrollTrack | done | `btui.Glyphs.scroll_track` |  |
| Glyphs.buttonStart | done | `btui.Glyphs.button_start` |  |
| Glyphs.buttonEnd | done | `btui.Glyphs.button_end` |  |
| Glyphs.border | done | `btui.Glyphs.border` |  |
| Spacing.gap | done | `btui.Spacing.gap` |  |
| Spacing.padding | done | `btui.Spacing.padding` |  |
| Spacing.indent | done | `btui.Spacing.indent` |  |
| Spacing.columnGap | done | `btui.Spacing.column_gap` |  |
| ChangeDetails.reason | missing |  |  |
| ChangeDetails.source | missing |  |  |
| ChangeDetails.key | missing |  |  |
| ChangeDetails.cancel | missing |  |  |
| ChangeDetails.canceled | missing |  |  |
| CommitDetails.reason | missing |  |  |
| CommitDetails.source | missing |  |  |
| CommitDetails.key | missing |  |  |
| Controllable.get | missing |  |  |
| Controllable.set | missing |  |  |
| Controllable.canceled | missing |  |  |
| LayerOptions.modal | done | `btui.LayerOptions.modal` |  |
| LayerOptions.modalRule | missing |  |  |
| LayerOptions.initialFocus | done | `btui.LayerOptions.initial_focus` |  |
| LayerOptions.initialFocusRule | missing |  |  |
| LayerOptions.finalFocus | done | `btui.LayerOptions.final_focus` |  |
| LayerOptions.finalFocusRule | missing |  |  |
| LayerOptions.restoreFocus | done | `btui.LayerOptions.restore_focus` |  |
| LayerOptions.restoreFocusRule | missing |  |  |
| LayerOptions.contains | missing |  |  |
| LayerOptions.escape | done | `btui.LayerOptions.escape` |  |
| LayerOptions.outsidePress | done | `btui.LayerOptions.outside_press` |  |
| LayerOptions.keysFirst | done | `btui.LayerOptions.keys_first` |  |
| Part.frame | missing |  |  |
| Part.rect | done | `btui.Part.rect` |  |
| Part.state | missing |  |  |
| Part.api | missing |  |  |
| Part.props | missing |  |  |
| Part.theme | missing |  |  |
| Part.glyphs | missing |  |  |
| Part.spacing | missing |  |  |
| Part.style | done | `btui.Part.style` |  |
| Part.raised | missing |  |  |
| Part.focused | done | `btui.Part.focused` |  |
| Part.focusWithin | missing |  |  |
| Part.value | missing |  |  |
| Part.label | missing |  |  |
| Part.core | missing |  |  |
| Part.trapped | missing |  |  |
| Part.drew | missing |  |  |
| PartOptions.focusable | done | `btui.PartOptions.focusable` |  |
| PartOptions.keys | done | `btui.PartOptions.keys` |  |
| PartOptions.keysFirst | missing |  |  |
| PartOptions.style | done | `btui.PartOptions.style` |  |
| PartOptions.present | missing |  |  |
| PartOptions.press | done | `btui.PartOptions.press` |  |
| PartOptions.mouse | done | `btui.PartOptions.mouse` |  |
| PartOptions.wheel | done | `btui.PartOptions.wheel` |  |
| PartOptions.trap | missing |  |  |
| PartOptions.fill | done | `btui.PartOptions.fill` |  |
| PartOptions.decorate | missing |  |  |
| PartOptions.draw | missing |  |  |
| PartOptions.disabled | done | `btui.PartOptions.disabled` |  |
| PartOptions.acceptsTab | done | `btui.PartOptions.accepts_tab` |  |
| PartProps.value | missing |  |  |
| PartProps.label | missing |  |  |
| PartProps.disabled | missing |  |  |
| PrimitiveContext.id | missing |  |  |
| PrimitiveContext.props | missing |  |  |
| PrimitiveContext.generation | missing |  |  |
| PrimitiveContext.theme | missing |  |  |
| PrimitiveContext.items | missing |  |  |
| PrimitiveContext.labelOf | missing |  |  |
| PrimitiveContext.isDisabled | missing |  |  |
| PrimitiveContext.press | missing |  |  |
| PrimitiveContext.redraw | missing |  |  |
| RootProps.id | done | `btui.RootProps.id` |  |
| RootProps.label | done | `btui.RootProps.label` |  |
| RootProps.agent | done | `btui.RootProps.agent` |  |
| RootProps.theme | missing |  |  |
| RootProps.glyphs | missing |  |  |
| RootProps.spacing | missing |  |  |
| RootProps.style | done | `btui.RootProps.style` |  |
| RootProps.autoFocus | done | `btui.RootProps.auto_focus` |  |
| RootProps.tabIndex | done | `btui.RootProps.tab_index` |  |
| RootProps.focusable | done | `btui.RootProps.focusable` |  |
| RootProps.disabled | done | `btui.RootProps.disabled` |  |
| RootProps.onFocus | missing |  |  |
| RootProps.onBlur | missing |  |  |
| CollectionGroup.type | missing |  |  |
| CollectionGroup.label | missing |  |  |
| CollectionGroup.items | missing |  |  |
| CollectionItem.value | missing |  |  |
| CollectionItem.label | missing |  |  |
| CollectionItem.disabled | missing |  |  |
| CollectionItem.keywords | missing |  |  |
| CollectionRow.kind | missing |  |  |
| CollectionRow.value | missing |  |  |
| CollectionRow.label | missing |  |  |
| CollectionRow.disabled | missing |  |  |
| CollectionRow.itemIndex | missing |  |  |
| CollectionRow.item | missing |  |  |
| CollectionSeparator.type | missing |  |  |
| DismissAttempt.reason | missing |  |  |
| DismissAttempt.key | missing |  |  |
| DismissOptions.open | missing |  |  |
| DismissOptions.close | missing |  |  |
| DismissOptions.dismissible | missing |  |  |
| DismissOptions.closeOnOutsidePress | missing |  |  |
| DismissOptions.onDismissAttempt | missing |  |  |
| DismissOptions.keysFirst | missing |  |  |
| DragOptions.threshold | done | `btui.DragOptions.threshold` |  |
| DragOptions.cancelOnEscape | done | `btui.DragOptions.cancel_on_escape` |  |
| DragOptions.button | done | `btui.DragOptions.button` |  |
| DragOptions.onStart | missing |  |  |
| DragOptions.onMove | missing |  |  |
| DragOptions.onEnd | missing |  |  |
| DragSample.x | done | `btui.DragSample.x` |  |
| DragSample.y | done | `btui.DragSample.y` |  |
| DragSample.startX | done | `btui.DragSample.start_x` |  |
| DragSample.startY | done | `btui.DragSample.start_y` |  |
| DragSample.dx | done | `btui.DragSample.dx` |  |
| DragSample.dy | done | `btui.DragSample.dy` |  |
| DragSample.stepX | done | `btui.DragSample.step_x` |  |
| DragSample.stepY | done | `btui.DragSample.step_y` |  |
| DragSample.key | missing |  |  |
| FocusTrapConfig.modal | missing |  |  |
| FocusTrapConfig.initialFocus | missing |  |  |
| FocusTrapConfig.finalFocus | missing |  |  |
| FocusTrapConfig.restoreFocus | missing |  |  |
| FocusTrapOptions.initialFocus | missing |  |  |
| FocusTrapOptions.finalFocus | missing |  |  |
| FocusTrapOptions.restoreFocus | missing |  |  |
| FocusTrapOptions.modal | missing |  |  |
| GridCell.row | missing |  |  |
| GridCell.column | missing |  |  |
| GridNavigationOptions.rows | missing |  |  |
| GridNavigationOptions.columns | missing |  |  |
| GridNavigationOptions.loopRows | missing |  |  |
| GridNavigationOptions.loopColumns | missing |  |  |
| GridNavigationOptions.wrapRow | missing |  |  |
| GridNavigationOptions.page | missing |  |  |
| GridNavigationOptions.isDisabled | missing |  |  |
| InputHistoryOptions.entries | missing |  |  |
| InputHistoryOptions.read | missing |  |  |
| InputHistoryOptions.write | missing |  |  |
| InputHistoryOptions.atEdge | missing |  |  |
| ListBehaviorOptions.source | missing |  |  |
| ListBehaviorOptions.highlighted | missing |  |  |
| ListBehaviorOptions.selected | missing |  |  |
| ListBehaviorOptions.hasSelected | missing |  |  |
| ListBehaviorOptions.setSelected | missing |  |  |
| ListBehaviorOptions.selectionMode | missing |  |  |
| ListBehaviorOptions.activation | missing |  |  |
| ListBehaviorOptions.orientation | missing |  |  |
| ListBehaviorOptions.loop | missing |  |  |
| ListBehaviorOptions.current | missing |  |  |
| ListBehaviorOptions.generation | missing |  |  |
| ListBehaviorOptions.selection | missing |  |  |
| ListBehaviorOptions.typeahead | missing |  |  |
| ListBehaviorOptions.typeaheadEnabled | missing |  |  |
| ListBehaviorOptions.spaceSelects | missing |  |  |
| ListBehaviorOptions.selectAll | missing |  |  |
| ListBehaviorOptions.disabled | missing |  |  |
| ListBehaviorOptions.anchor | missing |  |  |
| ListBehaviorOptions.wheelAsArrows | missing |  |  |
| ListBehaviorOptions.onItemPress | missing |  |  |
| ListBehaviorOptions.onEnter | missing |  |  |
| ListBehaviorOptions.onKey | missing |  |  |
| ListBehaviorOptions.multipleClick | missing |  |  |
| ListEntry.value | missing |  |  |
| ListEntry.label | missing |  |  |
| ListEntry.disabled | missing |  |  |
| ListKeyHooks.disabled | missing |  |  |
| ListKeyHooks.onKey | missing |  |  |
| ListKeyHooks.onEnter | missing |  |  |
| ListKeyHooks.onPick | missing |  |  |
| ListKeyHooks.onMove | missing |  |  |
| ListSource.rowCount | missing |  |  |
| ListSource.values | missing |  |  |
| ListSource.has | missing |  |  |
| ListSource.isDisabled | missing |  |  |
| ListSource.valueAt | missing |  |  |
| ListSource.labelAt | missing |  |  |
| ListSource.rowDisabled | missing |  |  |
| ListSource.labelOf | missing |  |  |
| ListSource.rowIndexOf | missing |  |  |
| ListSource.resolve | missing |  |  |
| ListViewState.offset | missing |  |  |
| ListViewState.shownTotal | missing |  |  |
| ListViewState.shownRows | missing |  |  |
| ListViewState.shownIndex | missing |  |  |
| ListViewState.reveal | missing |  |  |
| ListNavigationOptions.loop | missing |  |  |
| ListNavigationOptions.page | missing |  |  |
| ListNavigationOptions.orientation | missing |  |  |
| PopupOptions.open | missing |  |  |
| PopupOptions.modal | missing |  |  |
| PopupOptions.dismissible | missing |  |  |
| PopupOptions.closeOnOutsidePress | missing |  |  |
| PopupOptions.onDismissAttempt | missing |  |  |
| PopupOptions.keysFirst | missing |  |  |
| PopupOptions.initialFocus | missing |  |  |
| PopupOptions.finalFocus | missing |  |  |
| PopupOptions.restoreFocus | missing |  |  |
| PopupOptions.placement | missing |  |  |
| PositionOptions.side | missing |  |  |
| PositionOptions.align | missing |  |  |
| PositionOptions.sideOffset | missing |  |  |
| PositionOptions.alignOffset | missing |  |  |
| PositionOptions.padding | missing |  |  |
| PositionOptions.flip | missing |  |  |
| PositionOptions.shift | missing |  |  |
| PositionOptions.shrink | missing |  |  |
| PositionedRect.rect | missing |  |  |
| PositionedRect.side | missing |  |  |
| PositionedRect.align | missing |  |  |
| PositionedRect.clipped | missing |  |  |
| PressOptions.disabled | missing |  |  |
| PressOptions.onPress | missing |  |  |
| PressOptions.space | missing |  |  |
| RangeOptions.min | done | `btui.RangeOptions.min` |  |
| RangeOptions.max | done | `btui.RangeOptions.max` |  |
| RangeOptions.step | done | `btui.RangeOptions.step` |  |
| RangeOptions.largeStep | done | `btui.RangeOptions.large_step` |  |
| RangeOptions.smallStep | done | `btui.RangeOptions.small_step` |  |
| RangeOptions.minStepsBetween | done | `btui.RangeOptions.min_steps_between` |  |
| RangeOptions.orientation | done | `btui.RangeOptions.orientation` |  |
| RangeOptions.disabled | done | `btui.RangeOptions.disabled` |  |
| RangeOptions.values | missing |  |  |
| RangeOptions.set | missing |  |  |
| RangeOptions.onCommit | missing |  |  |
| ResizeOptions.rect | done | `btui.ResizeOptions.rect` |  |
| ResizeOptions.edge | done | `btui.ResizeOptions.edge` |  |
| ResizeOptions.bounds | done | `btui.ResizeOptions.bounds` |  |
| ResizeOptions.min | done | `btui.ResizeOptions.min` |  |
| ResizeOptions.max | done | `btui.ResizeOptions.max` |  |
| ResizeOptions.step | done | `btui.ResizeOptions.step` |  |
| ResizeOptions.largeStep | done | `btui.ResizeOptions.large_step` |  |
| ResizeOptions.cancelOnEscape | done | `btui.ResizeOptions.cancel_on_escape` |  |
| ResizeOptions.onChange | missing |  |  |
| ResizeOptions.onCommit | missing |  |  |
| ScrollOptions.total | missing |  |  |
| ScrollOptions.offset | missing |  |  |
| ScrollOptions.anchor | missing |  |  |
| ScrollOptions.stickToEnd | missing |  |  |
| ScrollOptions.wheelRows | missing |  |  |
| ScrollOptions.wheelAsArrows | missing |  |  |
| ScrollThumb.top | missing |  |  |
| ScrollThumb.height | missing |  |  |
| Selection.selected | missing |  |  |
| Selection.has | missing |  |  |
| Selection.selectOnly | missing |  |  |
| Selection.toggle | missing |  |  |
| Selection.extendTo | missing |  |  |
| Selection.pick | missing |  |  |
| Selection.selectAll | missing |  |  |
| Selection.toggleAll | missing |  |  |
| Selection.clear | missing |  |  |
| SelectionOptions.mode | missing |  |  |
| SelectionOptions.values | missing |  |  |
| SelectionOptions.selected | missing |  |  |
| SelectionOptions.has | missing |  |  |
| SelectionOptions.set | missing |  |  |
| SelectionOptions.current | missing |  |  |
| SelectionOptions.selectable | missing |  |  |
| MultilineEditingState.goal | missing |  |  |
| TextEditingState.value | done | `btui.TextEditingState.value` |  |
| TextEditingState.cursor | done | `btui.TextEditingState.cursor` |  |
| TextEditingState.anchor | done | `btui.TextEditingState.anchor` |  |
| TextRow.start | done | `btui.TextRow.start` |  |
| TextRow.end | done | `btui.TextRow.end` |  |
| Typeahead.find | missing |  |  |
| Typeahead.findIndex | missing |  |  |
| Typeahead.isTyping | missing |  |  |
| Typeahead.reset | missing |  |  |
| TypeaheadOptions.timeout | missing |  |  |
| TypeaheadOptions.now | missing |  |  |
| TypeaheadState.timeout | missing |  |  |
| TypeaheadState.now | missing |  |  |
| TypeaheadState.query | missing |  |  |
| TypeaheadState.last | missing |  |  |
| TreeCollectionOptions.items | missing |  |  |
| TreeCollectionOptions.expanded | missing |  |  |
| TreeCollectionOptions.generation | missing |  |  |
| DialogProps.open | done | `btui.DialogProps.open` |  |
| DialogProps.defaultOpen | done | `btui.DialogProps.default_open` |  |
| DialogProps.onOpenChange | missing |  |  |
| DialogProps.title | done | `btui.DialogProps.title` |  |
| DialogProps.keys | done | `btui.DialogProps.keys` |  |
| DialogProps.dismissible | done | `btui.DialogProps.dismissible` |  |
| FormField.name | done | `btui.FormField.name` |  |
| FormField.label | done | `btui.FormField.label` |  |
| FormField.type | missing |  |  |
| FormField.defaultValue | done | `btui.FormField.default_value` |  |
| FormField.placeholder | done | `btui.FormField.placeholder` |  |
| FormField.description | done | `btui.FormField.description` |  |
| FormField.required | done | `btui.FormField.required` |  |
| FormField.readOnly | done | `btui.FormField.read_only` |  |
| FormField.selectable | done | `btui.FormField.selectable` |  |
| FormField.disabled | done | `btui.FormField.disabled` |  |
| FormField.maxLength | done | `btui.FormField.max_length` |  |
| FormField.rows | done | `btui.FormField.rows` |  |
| FormField.agent | done | `btui.FormField.agent` |  |
| FormField.validate | done | `btui.FormField.validate` |  |
| FormProps.disabled | done | `btui.FormProps.disabled` |  |
| FormProps.fields | done | `btui.FormProps.fields` |  |
| FormProps.values | done | `btui.FormProps.values` |  |
| FormProps.defaultValues | done | `btui.FormProps.default_values` |  |
| FormProps.onValuesChange | missing |  |  |
| FormProps.onSubmit | missing |  |  |
| FormProps.onCancel | missing |  |  |
| InputProps.value | done | `btui.InputProps.value` |  |
| InputProps.defaultValue | done | `btui.InputProps.default_value` |  |
| InputProps.onValueChange | missing |  |  |
| InputProps.placeholder | done | `btui.InputProps.placeholder` |  |
| InputProps.onSubmit | missing |  |  |
| InputProps.disabled | done | `btui.InputProps.disabled` |  |
| InputProps.readOnly | done | `btui.InputProps.read_only` |  |
| InputProps.selectable | done | `btui.InputProps.selectable` |  |
| InputProps.error | done | `btui.InputProps.error` |  |
| InputProps.description | done | `btui.InputProps.description` |  |
| InputProps.required | done | `btui.InputProps.required` |  |
| InputProps.maxLength | done | `btui.InputProps.max_length` |  |
| InputProps.marks | done | `btui.InputProps.marks` |  |
| InputProps.suggestion | done | `btui.InputProps.suggestion` |  |
| InputProps.history | done | `btui.InputProps.history` |  |
| InputProps.onKey | missing |  |  |
| ListboxItem.value | done | `btui.ListboxItem.value` |  |
| ListboxItem.label | done | `btui.ListboxItem.label` |  |
| ListboxProps.items | missing |  |  |
| ListboxProps.value | missing |  |  |
| ListboxProps.defaultValue | missing |  |  |
| ListboxProps.onValueChange | missing |  |  |
| ListboxProps.highlighted | missing |  |  |
| ListboxProps.defaultHighlighted | missing |  |  |
| ListboxProps.onHighlight | missing |  |  |
| ListboxProps.loop | missing |  |  |
| ListboxProps.activation | missing |  |  |
| ListboxProps.selectionMode | missing |  |  |
| ListboxProps.selectedValues | missing |  |  |
| ListboxProps.defaultSelectedValues | missing |  |  |
| ListboxProps.onSelectedValuesChange | missing |  |  |
| ListboxProps.wheelAsArrows | missing |  |  |
| ListboxProps.anchor | missing |  |  |
| ScrollAreaProps.lines | missing |  |  |
| ScrollAreaProps.selectable | missing |  |  |
| ScrollAreaProps.total | missing |  |  |
| ScrollAreaProps.scrollbar | missing |  |  |
| ScrollAreaProps.offset | missing |  |  |
| ScrollAreaProps.defaultOffset | missing |  |  |
| ScrollAreaProps.onOffsetChange | missing |  |  |
| ScrollAreaProps.anchor | missing |  |  |
| ScrollAreaProps.stickToEnd | missing |  |  |
| ScrollAreaProps.wheelRows | missing |  |  |
| ScrollAreaProps.wheelAsArrows | missing |  |  |
| TextareaProps.onSubmit | missing |  |  |
| TextareaProps.submitShortcut | done | `btui.TextareaProps.submit_shortcut` |  |
| TextMark.start | done | `btui.TextMark.start` |  |
| TextMark.end | done | `btui.TextMark.end` |  |
| TextMark.style | done | `btui.TextMark.style` |  |
| MarkdownOptions.tables | done | `btui.MarkdownOptions.tables` |  |
| MarkdownTableOptions.border | missing |  |  |
| Span.text | done | `btui.Span.text` |  |
| Span.style | done | `btui.Span.style` |  |
| CheckboxGroupProps.items | done | `btui.CheckboxGroupProps.items` |  |
| CheckboxGroupProps.value | done | `btui.CheckboxGroupProps.value` |  |
| CheckboxGroupProps.defaultValue | done | `btui.CheckboxGroupProps.default_value` |  |
| CheckboxGroupProps.onValueChange | missing |  |  |
| CheckboxGroupProps.highlighted | done | `btui.CheckboxGroupProps.highlighted` |  |
| CheckboxGroupProps.defaultHighlighted | done | `btui.CheckboxGroupProps.default_highlighted` |  |
| CheckboxGroupProps.onHighlight | missing |  |  |
| CheckboxGroupProps.loop | missing |  |  |
| CheckboxGroupProps.onSubmit | missing |  |  |
| TabsProps.items | done | `btui.TabsProps.items` |  |
| TabsProps.value | done | `btui.TabsProps.value` |  |
| TabsProps.defaultValue | done | `btui.TabsProps.default_value` |  |
| TabsProps.onValueChange | missing |  |  |
| TabsProps.loop | missing |  |  |
| TableColumn.label | missing |  |  |
| TableColumn.width | missing |  |  |
| TableColumn.align | missing |  |  |
| TableProps.columns | missing |  |  |
| TableProps.rows | missing |  |  |
| TableProps.value | missing |  |  |
| TableProps.defaultValue | missing |  |  |
| TableProps.onValueChange | missing |  |  |
| TableProps.highlighted | missing |  |  |
| TableProps.defaultHighlighted | missing |  |  |
| TableProps.onHighlight | missing |  |  |
| TableProps.loop | missing |  |  |
| TableProps.selectionMode | missing |  |  |
| TableProps.selectedValues | missing |  |  |
| TableProps.defaultSelectedValues | missing |  |  |
| TableProps.onSelectedValuesChange | missing |  |  |
| TableProps.wheelAsArrows | missing |  |  |
| TableProps.anchor | missing |  |  |
| TableRow.value | missing |  |  |
| TableRow.cells | missing |  |  |
| TreeItem.value | missing |  |  |
| TreeItem.label | missing |  |  |
| TreeItem.children | missing |  |  |
| TreeItem.disabled | missing |  |  |
| TreeProps.items | missing |  |  |
| TreeProps.expanded | missing |  |  |
| TreeProps.defaultExpanded | missing |  |  |
| TreeProps.onExpandedChange | missing |  |  |
| TreeProps.value | missing |  |  |
| TreeProps.defaultValue | missing |  |  |
| TreeProps.onValueChange | missing |  |  |
| TreeProps.highlighted | missing |  |  |
| TreeProps.defaultHighlighted | missing |  |  |
| TreeProps.onHighlight | missing |  |  |
| TreeProps.loop | missing |  |  |
| TreeProps.wheelAsArrows | missing |  |  |
| TreeProps.anchor | missing |  |  |
| TreeRow.value | missing |  |  |
| TreeRow.label | missing |  |  |
| TreeRow.depth | missing |  |  |
| TreeRow.parent | missing |  |  |
| TreeRow.hasChildren | missing |  |  |
| TreeRow.expanded | missing |  |  |
| TreeRow.disabled | missing |  |  |
| ButtonProps.disabled | done | `btui.ButtonProps.disabled` |  |
| ButtonProps.onPress | missing |  |  |
| RadioGroupProps.items | done | `btui.RadioGroupProps.items` |  |
| RadioGroupProps.value | done | `btui.RadioGroupProps.value` |  |
| RadioGroupProps.defaultValue | done | `btui.RadioGroupProps.default_value` |  |
| RadioGroupProps.onValueChange | missing |  |  |
| RadioGroupProps.highlighted | done | `btui.RadioGroupProps.highlighted` |  |
| RadioGroupProps.defaultHighlighted | done | `btui.RadioGroupProps.default_highlighted` |  |
| RadioGroupProps.onHighlight | missing |  |  |
| RadioGroupProps.loop | missing |  |  |
| RadioGroupProps.disabled | done | `btui.RadioGroupProps.disabled` |  |
| SelectProps.items | missing |  |  |
| SelectProps.value | missing |  |  |
| SelectProps.defaultValue | missing |  |  |
| SelectProps.onValueChange | missing |  |  |
| SelectProps.open | missing |  |  |
| SelectProps.defaultOpen | missing |  |  |
| SelectProps.onOpenChange | missing |  |  |
| SelectProps.highlighted | missing |  |  |
| SelectProps.defaultHighlighted | missing |  |  |
| SelectProps.onHighlight | missing |  |  |
| SelectProps.placeholder | missing |  |  |
| SelectProps.loop | missing |  |  |
| SelectProps.disabled | missing |  |  |
| SliderProps.value | done | `btui.SliderProps.value` |  |
| SliderProps.defaultValue | done | `btui.SliderProps.default_value` |  |
| SliderProps.onValueChange | missing |  |  |
| SliderProps.min | done | `btui.SliderProps.min` |  |
| SliderProps.max | done | `btui.SliderProps.max` |  |
| SliderProps.step | done | `btui.SliderProps.step` |  |
| SliderProps.format | done | `btui.SliderProps.format` |  |
| SliderProps.showValue | done | `btui.SliderProps.show_value` |  |
| SliderProps.disabled | done | `btui.SliderProps.disabled` |  |
| SwitchProps.checked | done | `btui.SwitchProps.checked` |  |
| SwitchProps.defaultChecked | done | `btui.SwitchProps.default_checked` |  |
| SwitchProps.onCheckedChange | missing |  |  |
| SwitchProps.disabled | done | `btui.SwitchProps.disabled` |  |
| AgentAction.ref | missing |  |  |
| AgentAction.component | done | `btui.AgentAction.component` |  |
| AgentAction.label | done | `btui.AgentAction.label` |  |
| AgentAction.action | done | `btui.AgentAction.action` |  |
| AgentAction.args | done | `btui.AgentAction.args` |  |
| AgentApp.frame | missing |  |  |
| AgentApp.press | missing |  |  |
| AgentApp.type | missing |  |  |
| AgentApp.screen | missing |  |  |
| AgentApp.settle | missing |  |  |
| AgentChange.ref | missing |  |  |
| AgentChange.key | missing |  |  |
| AgentChange.value | done | `btui.AgentChange.value` |  |
| AgentComponent.ref | missing |  |  |
| AgentComponent.component | missing |  |  |
| AgentComponent.label | missing |  |  |
| AgentComponent.state | missing |  |  |
| AgentComponent.items | missing |  |  |
| AgentComponent.actions | missing |  |  |
| AgentComponent.focused | missing |  |  |
| AgentResult.ok | missing |  |  |
| AgentResult.error | missing |  |  |
| AgentResult.changes | missing |  |  |
| AgentResult.snapshot | missing |  |  |
| AgentSnapshot.components | missing |  |  |
| AgentSnapshot.screen | missing |  |  |
| AgentStep.ref | missing |  |  |
| AgentStep.action | missing |  |  |
| AgentStep.args | missing |  |  |
| AgentServerOptions.name | missing |  |  |
| AgentServerOptions.allow | missing |  |  |
| ConfirmOptions.message | missing |  |  |
| ConfirmOptions.defaultValue | missing |  |  |
| MultiselectOptions.message | missing |  |  |
| MultiselectOptions.items | missing |  |  |
| MultiselectOptions.defaultValues | missing |  |  |
| MultiselectOptions.visible | missing |  |  |
| MultiselectOptions.required | missing |  |  |
| ProgressOptions.message | missing |  |  |
| ProgressOptions.max | missing |  |  |
| PromptOptions.theme | missing |  |  |
| PromptOptions.output | missing |  |  |
| PromptOptions.input | missing |  |  |
| SelectOptions.message | missing |  |  |
| SelectOptions.items | missing |  |  |
| SelectOptions.defaultValue | missing |  |  |
| SelectOptions.visible | missing |  |  |
| SpinnerOptions.message | missing |  |  |
| TextOptions.message | missing |  |  |
| TextOptions.placeholder | missing |  |  |
| TextOptions.defaultValue | missing |  |  |
| TextOptions.validate | missing |  |  |
