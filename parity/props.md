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
| StyleInput.fg | done | `btui.Style` |  |
| StyleInput.bg | done | `btui.Style` |  |
| StyleInput.bold | done | `btui.Style` |  |
| StyleInput.dim | done | `btui.Style` |  |
| StyleInput.italic | done | `btui.Style` |  |
| StyleInput.underline | done | `btui.Style` |  |
| StyleInput.inverse | done | `btui.Style` |  |
| StyleInput.strikethrough | done | `btui.Style` |  |
| StyleInput.link | done | `btui.Style` |  |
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
| TransitionOptions.easing | done | `btui.Transition.update` | an argument of `update`, since an app's state can't hold a function |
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
| DrawHelpOptions.separator | done | `btui.HelpOptions` |  |
| DrawHelpOptions.style | done | `btui.HelpOptions` |  |
| DrawHelpOptions.empty | done | `btui.HelpOptions` |  |
| KeyBinding.keys | done | `btui.KeyBinding.keys` |  |
| KeyBinding.action | done | `btui.KeyBinding.action` |  |
| KeyBinding.description | done | `btui.KeyBinding.description` |  |
| KeyBinding.when | done | `btui.KeyBinding.when` |  |
| KeyBinding.scope | done | `btui.KeyBinding.scope` |  |
| KeyHelpEntry.action | done | `btui.KeyHelp` |  |
| KeyHelpEntry.keys | done | `btui.KeyHelp` |  |
| KeyHelpEntry.description | done | `btui.KeyHelp` |  |
| KeyHelpEntry.scope | done | `btui.KeyHelp` |  |
| Keymap.handle | done | `btui.Keymap.handle` |  |
| Keymap.help | done | `btui.Keymap.help` |  |
| Keymap.setScopeEnabled | done | `btui.Keymap.set_scope_enabled` |  |
| Keymap.isScopeEnabled | done | `btui.Keymap.is_scope_enabled` |  |
| KeymapOptions.bindings | done | `btui.Keymap.new` |  |
| KeymapOptions.disabledScopes | done | `btui.Keymap.set_scope_enabled` |  |
| MouseOptions.motion | done | `btui.MouseMode` |  |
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
| Frame.glyphs | done | `btui.Frame.glyphs` |  |
| Frame.spacing | done | `btui.Frame.spacing` |  |
| Frame.rect | done | `btui.Frame.rect` |  |
| Frame.cellSize | done | `btui.Frame.cell_size` |  |
| Frame.pixelSize | done | `btui.Frame.pixel_size` |  |
| Frame.cursor | done | `btui.Frame.cursor` |  |
| Frame.time | done | `btui.Frame.time` |  |
| Frame.delta | done | `btui.Frame.delta` |  |
| Frame.fps | done | `btui.Frame.fps` |  |
| Frame.held | done | `btui.Frame.is_held` |  |
| Frame.copy | done | `btui.Frame.copy_text` | `copy` is a keyword |
| Frame.animate | done | `btui.Frame.animate` |  |
| Frame.capturePointer | done | `btui.Frame.capture_pointer` |  |
| Frame.releasePointer | done | `btui.Frame.release_pointer` |  |
| Frame.pointer | done | `btui.Frame.pointer_x` | `pointer_x` and `pointer_y` |
| Frame.mouse | done | `btui.Frame.mouse` |  |
| Frame.focus | done | `btui.Frame.focus` |  |
| PointerCaptureOptions.onCancel | done | `btui.Hear` | `Hear.CaptureEnd` |
| PointerCaptureOptions.cancelOnEscape | done | `btui.CaptureOptions` |  |
| PointerCaptureOptions.button | done | `btui.CaptureOptions` |  |
| SplitSizeOptions.cells | done | `btui.SplitSize` |  |
| SplitSizeOptions.percent | done | `btui.SplitSize` |  |
| SplitSizeOptions.min | done | `btui.SplitSize` |  |
| SplitSizeOptions.max | done | `btui.SplitSize` |  |
| SplitSizeOptions.grow | done | `btui.SplitSize` |  |
| AppAgent.serve | missing |  |  |
| AppAgent.listen | missing |  |  |
| AppOptions.view | done | `btui.run` | the second argument, as a view of the app's own state |
| AppOptions.keys | done | `btui.Frame.unhandled_key` | asked for in the view |
| AppOptions.output | done | `btui.AppOptions.streams` | `.Memory` stands in for both |
| AppOptions.input | done | `btui.AppOptions.streams` | `.Memory` stands in for both |
| AppOptions.colors | done | `btui.AppOptions.colors` |  |
| AppOptions.theme | done | `btui.AppOptions.theme` |  |
| AppOptions.glyphs | done | `btui.AppOptions.glyphs` |  |
| AppOptions.spacing | done | `btui.AppOptions.spacing` |  |
| AppOptions.rows | done | `btui.AppOptions.rows` |  |
| AppOptions.fps | done | `btui.AppOptions.fps` |  |
| AppOptions.heldKeys | done | `btui.AppOptions.held_keys` |  |
| AppOptions.graphicsPassthrough | done | `btui.AppOptions.graphics_passthrough` |  |
| AppOptions.onFocusChange | done | `btui.Frame.window_focus` | asked for in the view |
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
| Theme.match | done | `btui.Theme.found` |  |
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
| ChangeDetails.reason | done | `btui.Change` |  |
| ChangeDetails.source | done | `btui.Change` |  |
| ChangeDetails.key | done | `btui.Change` |  |
| ChangeDetails.cancel | done | `btui.Change.cancel` |  |
| ChangeDetails.canceled | not applicable |  | only the view that cancels a change hears it, so nothing is left to ask |
| CommitDetails.reason | done | `btui.Commit` |  |
| CommitDetails.source | done | `btui.Commit` |  |
| CommitDetails.key | done | `btui.Commit` |  |
| Controllable.get | done | `btui.Value.get` |  |
| Controllable.set | done | `btui.Frame.set_value` | it returns false when the change was canceled |
| Controllable.canceled | done | `btui.Frame.set_value` | it returns false when the change was canceled |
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
| Part.frame | not applicable |  | the frame is the first argument of the body: a part can't hold it |
| Part.rect | done | `btui.Part.rect` |  |
| Part.state | not applicable |  | a component's body is handed the component, whose methods are its state and API, and the caller still has the props |
| Part.api | not applicable |  | a component's body is handed the component, whose methods are its state and API, and the caller still has the props |
| Part.props | not applicable |  | a component's body is handed the component, whose methods are its state and API, and the caller still has the props |
| Part.theme | done | `btui.Frame.theme_of` |  |
| Part.glyphs | done | `btui.Frame.glyphs_of` |  |
| Part.spacing | done | `btui.Frame.spacing_of` |  |
| Part.style | done | `btui.Part.style` |  |
| Part.raised | done | `btui.Part.root` | `part.root.raised` and `part.root.focus_within` |
| Part.focused | done | `btui.Part.focused` |  |
| Part.focusWithin | done | `btui.Part.root` | `part.root.raised` and `part.root.focus_within` |
| Part.value | not applicable |  | an item part's body closure already has the item |
| Part.label | not applicable |  | an item part's body closure already has the item |
| PartOptions.focusable | done | `btui.PartOptions.focusable` |  |
| PartOptions.keys | done | `btui.PartOptions.keys` |  |
| PartOptions.keysFirst | done | `btui.LayerOptions.keys_first` | for a layer; `Frame.first_key` is the prop |
| PartOptions.style | done | `btui.PartOptions.style` |  |
| PartOptions.present | not applicable |  | a part that isn't drawn isn't opened: an `if` around it |
| PartOptions.press | done | `btui.PartOptions.press` |  |
| PartOptions.mouse | done | `btui.PartOptions.mouse` |  |
| PartOptions.wheel | done | `btui.PartOptions.wheel` |  |
| PartOptions.trap | done | `btui.PartOptions.layer` |  |
| PartOptions.fill | done | `btui.PartOptions.fill` |  |
| PartOptions.decorate | not applicable |  | a part's body is a closure, so what draws before or after it is written there |
| PartOptions.draw | not applicable |  | a part's body is a closure, so what draws before or after it is written there |
| PartOptions.disabled | done | `btui.PartOptions.disabled` |  |
| PartOptions.acceptsTab | done | `btui.PartOptions.accepts_tab` |  |
| PartProps.value | not applicable |  | a part's own props are arguments of its method |
| PartProps.label | not applicable |  | a part's own props are arguments of its method |
| PartProps.disabled | not applicable |  | a part's own props are arguments of its method |
| PrimitiveContext.id | done | `btui.Frame.id_of` |  |
| PrimitiveContext.props | not applicable |  | a component is a set of functions over its own props, so there is no context to hand them through |
| PrimitiveContext.generation | done | `btui.Frame.generation` |  |
| PrimitiveContext.theme | done | `btui.Frame.theme_of` |  |
| PrimitiveContext.items | not applicable |  | a component is a set of functions over its own props, so there is no context to hand them through |
| PrimitiveContext.labelOf | not applicable |  | a component is a set of functions over its own props, so there is no context to hand them through |
| PrimitiveContext.isDisabled | not applicable |  | a component is a set of functions over its own props, so there is no context to hand them through |
| PrimitiveContext.press | not applicable |  | a component is a set of functions over its own props, so there is no context to hand them through |
| PrimitiveContext.redraw | done | `btui.Frame.redraw` |  |
| RootProps.id | done | `btui.RootProps.id` |  |
| RootProps.label | done | `btui.RootProps.label` |  |
| RootProps.agent | done | `btui.RootProps.agent` |  |
| RootProps.theme | done | `btui.Look` |  |
| RootProps.glyphs | done | `btui.Look` |  |
| RootProps.spacing | done | `btui.Look` |  |
| RootProps.style | done | `btui.RootProps.style` |  |
| RootProps.autoFocus | done | `btui.RootProps.auto_focus` |  |
| RootProps.tabIndex | done | `btui.RootProps.tab_index` |  |
| RootProps.focusable | done | `btui.RootProps.focusable` |  |
| RootProps.disabled | done | `btui.RootProps.disabled` |  |
| RootProps.onFocus | done | `btui.Frame.focus_gained` | asked for in the view |
| RootProps.onBlur | done | `btui.Frame.focus_lost` | asked for in the view |
| CollectionGroup.type | missing |  |  |
| CollectionGroup.label | missing |  |  |
| CollectionGroup.items | missing |  |  |
| CollectionItem.value | done | `btui.CollectionItem.value` |  |
| CollectionItem.label | done | `btui.CollectionItem.label` |  |
| CollectionItem.disabled | done | `btui.CollectionItem.disabled` |  |
| CollectionItem.keywords | done | `btui.CollectionItem.keywords` |  |
| CollectionRow.kind | done | `btui.CollectionRow.kind` |  |
| CollectionRow.value | done | `btui.CollectionRow.value` |  |
| CollectionRow.label | done | `btui.CollectionRow.label` |  |
| CollectionRow.disabled | done | `btui.CollectionRow.disabled` |  |
| CollectionRow.itemIndex | done | `btui.CollectionRow.item_index` |  |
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
| FocusTrapConfig.modal | done | `btui.FocusTrap` |  |
| FocusTrapConfig.initialFocus | done | `btui.FocusTrap` |  |
| FocusTrapConfig.finalFocus | done | `btui.FocusTrap` |  |
| FocusTrapConfig.restoreFocus | done | `btui.FocusTrap` |  |
| FocusTrapOptions.initialFocus | done | `btui.FocusTrap` |  |
| FocusTrapOptions.finalFocus | done | `btui.FocusTrap` |  |
| FocusTrapOptions.restoreFocus | done | `btui.FocusTrap` |  |
| FocusTrapOptions.modal | done | `btui.FocusTrap` |  |
| GridCell.row | done | `btui.GridCell.row` |  |
| GridCell.column | done | `btui.GridCell.column` |  |
| GridNavigationOptions.rows | missing |  |  |
| GridNavigationOptions.columns | missing |  |  |
| GridNavigationOptions.loopRows | missing |  |  |
| GridNavigationOptions.loopColumns | missing |  |  |
| GridNavigationOptions.wrapRow | missing |  |  |
| GridNavigationOptions.page | missing |  |  |
| GridNavigationOptions.isDisabled | missing |  |  |
| InputHistoryOptions.entries | done | `btui.InputHistory.keys` | arguments and results of one call |
| InputHistoryOptions.read | done | `btui.InputHistory.keys` | arguments and results of one call |
| InputHistoryOptions.write | done | `btui.InputHistory.keys` | arguments and results of one call |
| InputHistoryOptions.atEdge | done | `btui.InputHistory.keys` | arguments and results of one call |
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
| PopupOptions.open | done | `btui.PopupOptions.open` |  |
| PopupOptions.modal | done | `btui.PopupOptions.modal` |  |
| PopupOptions.dismissible | done | `btui.PopupOptions.dismissible` |  |
| PopupOptions.closeOnOutsidePress | done | `btui.PopupOptions.close_on_outside_press` |  |
| PopupOptions.onDismissAttempt | missing |  |  |
| PopupOptions.keysFirst | done | `btui.PopupOptions.keys_first` |  |
| PopupOptions.initialFocus | done | `btui.PopupOptions.initial_focus` |  |
| PopupOptions.finalFocus | done | `btui.PopupOptions.final_focus` |  |
| PopupOptions.restoreFocus | done | `btui.PopupOptions.restore_focus` |  |
| PopupOptions.placement | done | `btui.PopupOptions.placement` |  |
| PositionOptions.side | done | `btui.PositionOptions.side` |  |
| PositionOptions.align | done | `btui.PositionOptions.align` |  |
| PositionOptions.sideOffset | done | `btui.PositionOptions.side_offset` |  |
| PositionOptions.alignOffset | done | `btui.PositionOptions.align_offset` |  |
| PositionOptions.padding | done | `btui.PositionOptions.padding` |  |
| PositionOptions.flip | done | `btui.PositionOptions.flip` |  |
| PositionOptions.shift | done | `btui.PositionOptions.shift` |  |
| PositionOptions.shrink | done | `btui.PositionOptions.shrink` |  |
| PositionedRect.rect | done | `btui.PositionedRect.rect` |  |
| PositionedRect.side | done | `btui.PositionedRect.side` |  |
| PositionedRect.align | done | `btui.PositionedRect.align` |  |
| PositionedRect.clipped | done | `btui.PositionedRect.clipped` |  |
| PressOptions.disabled | done | `btui.Press` |  |
| PressOptions.onPress | done | `btui.Press.keys` | it returns whether the key pressed |
| PressOptions.space | done | `btui.Press` |  |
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
| ScrollOptions.total | done | `btui.ScrollOptions.total` |  |
| ScrollOptions.offset | done | `btui.ScrollOptions.offset` |  |
| ScrollOptions.anchor | done | `btui.ScrollOptions.anchor` |  |
| ScrollOptions.stickToEnd | done | `btui.ScrollOptions.stick_to_end` |  |
| ScrollOptions.wheelRows | done | `btui.ScrollOptions.wheel_rows` |  |
| ScrollOptions.wheelAsArrows | done | `btui.ScrollOptions.wheel_as_arrows` |  |
| ScrollThumb.top | done | `btui.ScrollThumb.top` |  |
| ScrollThumb.height | done | `btui.ScrollThumb.height` |  |
| Selection.selected | missing |  |  |
| Selection.has | missing |  |  |
| Selection.selectOnly | done | `btui.Selection.select_only` |  |
| Selection.toggle | done | `btui.Selection.toggle` |  |
| Selection.extendTo | done | `btui.Selection.extend_to` |  |
| Selection.pick | done | `btui.Selection.pick` |  |
| Selection.selectAll | done | `btui.Selection.select_all` |  |
| Selection.toggleAll | done | `btui.Selection.toggle_all` |  |
| Selection.clear | done | `btui.Selection.clear` |  |
| SelectionOptions.mode | missing |  |  |
| SelectionOptions.values | missing |  |  |
| SelectionOptions.selected | missing |  |  |
| SelectionOptions.has | missing |  |  |
| SelectionOptions.set | missing |  |  |
| SelectionOptions.current | missing |  |  |
| SelectionOptions.selectable | missing |  |  |
| MultilineEditingState.goal | done | `btui.TextEditingState.goal` |  |
| TextEditingState.value | done | `btui.TextEditingState.value` |  |
| TextEditingState.cursor | done | `btui.TextEditingState.cursor` |  |
| TextEditingState.anchor | done | `btui.TextEditingState.anchor` |  |
| TextRow.start | done | `btui.TextRow.start` |  |
| TextRow.end | done | `btui.TextRow.end` |  |
| Typeahead.find | done | `btui.Typeahead.find` |  |
| Typeahead.findIndex | missing |  |  |
| Typeahead.isTyping | done | `btui.Typeahead.is_typing` |  |
| Typeahead.reset | done | `btui.Typeahead.reset` |  |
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
| DialogProps.onOpenChange | done | `btui.DialogEvents.open_changed` |  |
| DialogProps.title | done | `btui.DialogProps.title` |  |
| DialogProps.keys | done | `btui.DialogProps.keys` |  |
| DialogProps.dismissible | done | `btui.DialogProps.dismissible` |  |
| FormField.name | done | `btui.FormField.name` |  |
| FormField.label | done | `btui.FormField.label` |  |
| FormField.type | done | `btui.FormField.kind` |  |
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
| FormProps.onValuesChange | done | `btui.FormEvents.changed` |  |
| FormProps.onSubmit | done | `btui.FormEvents.submitted` |  |
| FormProps.onCancel | done | `btui.FormEvents.canceled` |  |
| InputProps.value | done | `btui.InputProps.value` |  |
| InputProps.defaultValue | done | `btui.InputProps.default_value` |  |
| InputProps.onValueChange | done | `btui.InputEvents.changed` |  |
| InputProps.placeholder | done | `btui.InputProps.placeholder` |  |
| InputProps.onSubmit | done | `btui.InputEvents.submitted` |  |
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
| InputProps.onKey | done | `btui.InputEvents.key` |  |
| ListboxItem.value | done | `btui.ListboxItem.value` |  |
| ListboxItem.label | done | `btui.ListboxItem.label` |  |
| ListboxProps.items | done | `btui.ListboxProps.items` |  |
| ListboxProps.value | done | `btui.ListboxProps.value` |  |
| ListboxProps.defaultValue | done | `btui.ListboxProps.default_value` |  |
| ListboxProps.onValueChange | done | `btui.ListboxEvents.changed` |  |
| ListboxProps.highlighted | done | `btui.ListboxProps.highlighted` |  |
| ListboxProps.defaultHighlighted | done | `btui.ListboxProps.default_highlighted` |  |
| ListboxProps.onHighlight | done | `btui.ListboxEvents.highlighted` |  |
| ListboxProps.loop | done | `btui.ListboxProps.loops` |  |
| ListboxProps.activation | done | `btui.ListboxProps.activation` |  |
| ListboxProps.selectionMode | done | `btui.ListboxProps.selection_mode` |  |
| ListboxProps.selectedValues | done | `btui.ListboxProps.selected_values` |  |
| ListboxProps.defaultSelectedValues | done | `btui.ListboxProps.default_selected_values` |  |
| ListboxProps.onSelectedValuesChange | missing |  |  |
| ListboxProps.wheelAsArrows | done | `btui.ListboxProps.wheel_as_arrows` |  |
| ListboxProps.anchor | done | `btui.ListboxProps.anchor` |  |
| ScrollAreaProps.lines | done | `btui.ScrollAreaProps.lines` |  |
| ScrollAreaProps.selectable | done | `btui.ScrollAreaProps.selectable` |  |
| ScrollAreaProps.total | done | `btui.ScrollAreaProps.total` |  |
| ScrollAreaProps.scrollbar | done | `btui.ScrollAreaProps.scrollbar` |  |
| ScrollAreaProps.offset | done | `btui.ScrollAreaProps.offset` |  |
| ScrollAreaProps.defaultOffset | done | `btui.ScrollAreaProps.default_offset` |  |
| ScrollAreaProps.onOffsetChange | missing |  |  |
| ScrollAreaProps.anchor | done | `btui.ScrollAreaProps.anchor` |  |
| ScrollAreaProps.stickToEnd | done | `btui.ScrollAreaProps.stick_to_end` |  |
| ScrollAreaProps.wheelRows | done | `btui.ScrollAreaProps.wheel_rows` |  |
| ScrollAreaProps.wheelAsArrows | done | `btui.ScrollAreaProps.wheel_as_arrows` |  |
| TextareaProps.onSubmit | done | `btui.InputEvents.submitted` |  |
| TextareaProps.submitShortcut | done | `btui.TextareaProps.submit_shortcut` |  |
| TextMark.start | done | `btui.TextMark.start` |  |
| TextMark.end | done | `btui.TextMark.end` |  |
| TextMark.style | done | `btui.TextMark.style` |  |
| MarkdownOptions.tables | done | `btui.MarkdownOptions.tables` |  |
| MarkdownTableOptions.border | done | `btui.MarkdownOptions` |  |
| Span.text | done | `btui.Span.text` |  |
| Span.style | done | `btui.Span.style` |  |
| CheckboxGroupProps.items | done | `btui.CheckboxGroupProps.items` |  |
| CheckboxGroupProps.value | done | `btui.CheckboxGroupProps.value` |  |
| CheckboxGroupProps.defaultValue | done | `btui.CheckboxGroupProps.default_value` |  |
| CheckboxGroupProps.onValueChange | done | `btui.CheckboxGroupEvents.changed` |  |
| CheckboxGroupProps.highlighted | done | `btui.CheckboxGroupProps.highlighted` |  |
| CheckboxGroupProps.defaultHighlighted | done | `btui.CheckboxGroupProps.default_highlighted` |  |
| CheckboxGroupProps.onHighlight | done | `btui.CheckboxGroupEvents.highlighted` |  |
| CheckboxGroupProps.loop | done | `btui.CheckboxGroupProps.loops` |  |
| CheckboxGroupProps.onSubmit | done | `btui.CheckboxGroupEvents.submitted` |  |
| TabsProps.items | done | `btui.TabsProps.items` |  |
| TabsProps.value | done | `btui.TabsProps.value` |  |
| TabsProps.defaultValue | done | `btui.TabsProps.default_value` |  |
| TabsProps.onValueChange | done | `btui.TabsEvents.changed` |  |
| TabsProps.loop | done | `btui.TabsProps.loops` |  |
| TableColumn.label | done | `btui.TableColumn.label` |  |
| TableColumn.width | done | `btui.TableColumn.width` |  |
| TableColumn.align | done | `btui.TableColumn.align` |  |
| TableProps.columns | done | `btui.TableProps.columns` |  |
| TableProps.rows | done | `btui.TableProps.rows` |  |
| TableProps.value | done | `btui.TableProps.value` |  |
| TableProps.defaultValue | done | `btui.TableProps.default_value` |  |
| TableProps.onValueChange | done | `btui.TableEvents.changed` |  |
| TableProps.highlighted | done | `btui.TableProps.highlighted` |  |
| TableProps.defaultHighlighted | done | `btui.TableProps.default_highlighted` |  |
| TableProps.onHighlight | done | `btui.TableEvents.highlighted` |  |
| TableProps.loop | done | `btui.TableProps.loops` |  |
| TableProps.selectionMode | done | `btui.TableProps.selection_mode` |  |
| TableProps.selectedValues | done | `btui.TableProps.selected_values` |  |
| TableProps.defaultSelectedValues | done | `btui.TableProps.default_selected_values` |  |
| TableProps.onSelectedValuesChange | missing |  |  |
| TableProps.wheelAsArrows | done | `btui.TableProps.wheel_as_arrows` |  |
| TableProps.anchor | done | `btui.TableProps.anchor` |  |
| TableRow.value | done | `btui.TableRow.value` |  |
| TableRow.cells | done | `btui.TableRow.cells` |  |
| TreeItem.value | done | `btui.TreeItem.value` |  |
| TreeItem.label | done | `btui.TreeItem.label` |  |
| TreeItem.children | done | `btui.TreeItem.children` |  |
| TreeItem.disabled | done | `btui.TreeItem.disabled` |  |
| TreeProps.items | done | `btui.TreeProps.items` |  |
| TreeProps.expanded | done | `btui.TreeProps.expanded` |  |
| TreeProps.defaultExpanded | done | `btui.TreeProps.default_expanded` |  |
| TreeProps.onExpandedChange | done | `btui.TreeEvents.expanded_changed` |  |
| TreeProps.value | done | `btui.TreeProps.value` |  |
| TreeProps.defaultValue | done | `btui.TreeProps.default_value` |  |
| TreeProps.onValueChange | done | `btui.TreeEvents.changed` |  |
| TreeProps.highlighted | done | `btui.TreeProps.highlighted` |  |
| TreeProps.defaultHighlighted | done | `btui.TreeProps.default_highlighted` |  |
| TreeProps.onHighlight | done | `btui.TreeEvents.highlighted` |  |
| TreeProps.loop | done | `btui.TreeProps.loops` |  |
| TreeProps.wheelAsArrows | done | `btui.TreeProps.wheel_as_arrows` |  |
| TreeProps.anchor | done | `btui.TreeProps.anchor` |  |
| TreeRow.value | done | `btui.TreeRow.value` |  |
| TreeRow.label | done | `btui.TreeRow.label` |  |
| TreeRow.depth | done | `btui.TreeRow.depth` |  |
| TreeRow.parent | done | `btui.TreeRow.parent` |  |
| TreeRow.hasChildren | done | `btui.TreeRow.has_children` |  |
| TreeRow.expanded | done | `btui.TreeRow.expanded` |  |
| TreeRow.disabled | done | `btui.TreeRow.disabled` |  |
| ButtonProps.disabled | done | `btui.ButtonProps.disabled` |  |
| ButtonProps.onPress | done | `btui.ButtonEvents.pressed` |  |
| RadioGroupProps.items | done | `btui.RadioGroupProps.items` |  |
| RadioGroupProps.value | done | `btui.RadioGroupProps.value` |  |
| RadioGroupProps.defaultValue | done | `btui.RadioGroupProps.default_value` |  |
| RadioGroupProps.onValueChange | done | `btui.RadioGroupEvents.changed` |  |
| RadioGroupProps.highlighted | done | `btui.RadioGroupProps.highlighted` |  |
| RadioGroupProps.defaultHighlighted | done | `btui.RadioGroupProps.default_highlighted` |  |
| RadioGroupProps.onHighlight | done | `btui.RadioGroupEvents.highlighted` |  |
| RadioGroupProps.loop | done | `btui.RadioGroupProps.loops` |  |
| RadioGroupProps.disabled | done | `btui.RadioGroupProps.disabled` |  |
| SelectProps.items | done | `btui.SelectProps.items` |  |
| SelectProps.value | done | `btui.SelectProps.value` |  |
| SelectProps.defaultValue | done | `btui.SelectProps.default_value` |  |
| SelectProps.onValueChange | done | `btui.SelectEvents.changed` |  |
| SelectProps.open | done | `btui.SelectProps.open` |  |
| SelectProps.defaultOpen | done | `btui.SelectProps.default_open` |  |
| SelectProps.onOpenChange | done | `btui.SelectEvents.open_changed` |  |
| SelectProps.highlighted | done | `btui.SelectProps.highlighted` |  |
| SelectProps.defaultHighlighted | done | `btui.SelectProps.default_highlighted` |  |
| SelectProps.onHighlight | done | `btui.SelectEvents.highlighted` |  |
| SelectProps.placeholder | done | `btui.SelectProps.placeholder` |  |
| SelectProps.loop | done | `btui.SelectProps.loops` |  |
| SelectProps.disabled | done | `btui.SelectProps.disabled` |  |
| SliderProps.value | done | `btui.SliderProps.value` |  |
| SliderProps.defaultValue | done | `btui.SliderProps.default_value` |  |
| SliderProps.onValueChange | done | `btui.SliderEvents.changed` |  |
| SliderProps.min | done | `btui.SliderProps.min` |  |
| SliderProps.max | done | `btui.SliderProps.max` |  |
| SliderProps.step | done | `btui.SliderProps.step` |  |
| SliderProps.format | done | `btui.SliderProps.format` |  |
| SliderProps.showValue | done | `btui.SliderProps.show_value` |  |
| SliderProps.disabled | done | `btui.SliderProps.disabled` |  |
| SwitchProps.checked | done | `btui.SwitchProps.checked` |  |
| SwitchProps.defaultChecked | done | `btui.SwitchProps.default_checked` |  |
| SwitchProps.onCheckedChange | done | `btui.SwitchEvents.changed` |  |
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
| ConfirmOptions.message | done | `btui/prompt/confirm_prompt.blood#confirm` | the first argument |
| ConfirmOptions.defaultValue | done | `btui.ConfirmOptions.default_value` |  |
| MultiselectOptions.message | done | `btui/prompt/multiselect_prompt.blood#multiselect` | the first argument |
| MultiselectOptions.items | done | `btui/prompt/multiselect_prompt.blood#multiselect` | the second argument |
| MultiselectOptions.defaultValues | done | `btui.MultiselectOptions.default_values` |  |
| MultiselectOptions.visible | done | `btui.MultiselectOptions.visible` |  |
| MultiselectOptions.required | done | `btui.MultiselectOptions.required` |  |
| ProgressOptions.message | done | `btui/prompt/live_line.blood#progress` | the first argument |
| ProgressOptions.max | done | `btui/prompt/live_line.blood#progress` | the second argument |
| PromptOptions.theme | done | `btui.prompt.TextOptions.theme` | each prompt's options have it, and `LineOptions` for the spinner and progress |
| PromptOptions.output | done | `btui.prompt.TextOptions.streams` | `.Stderr` keeps stdout for data |
| PromptOptions.input | partial | `btui.prompt.TextOptions.streams` | Keys and lines come from stdin, or from `.Memory` in a test. An app that types for itself runs the prompt's app form with `btui.start`, as examples/prompts.blood does |
| SelectOptions.message | done | `btui/prompt/select_prompt.blood#select` | the first argument |
| SelectOptions.items | done | `btui/prompt/select_prompt.blood#select` | the second argument |
| SelectOptions.defaultValue | done | `btui.SelectOptions.default_value` |  |
| SelectOptions.visible | done | `btui.SelectOptions.visible` |  |
| SpinnerOptions.message | done | `btui/prompt/live_line.blood#spinner` | the first argument |
| TextOptions.message | done | `btui/prompt/text_prompt.blood#text` | the first argument |
| TextOptions.placeholder | done | `btui.TextOptions.placeholder` |  |
| TextOptions.defaultValue | done | `btui.TextOptions.default_value` |  |
| TextOptions.validate | done | `btui.TextOptions.validate` |  |
