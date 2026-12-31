# Exports

Written by `tools/parity.py`. Don't edit it.

| Upstream | Status | Here | Why |
|---|---|---|---|
| btui: Cells | done | `btui.Cells` |  |
| btui: clear | done | `btui.Cells.clear` | a method of the cells it changes |
| btui: createCells | done | `btui.Cells.new` |  |
| btui: fill | done | `btui.Cells.fill` | a method of the cells it changes |
| btui: Rect | done | `btui.Rect` |  |
| btui: rowText | done | `btui.Cells.row_text` | a method of the cells it changes |
| btui: setCell | done | `btui.Cells.set_cell` | a method of the cells it changes |
| btui: setCluster | done | `btui.Cells.set_cluster` | a method of the cells it changes |
| btui: write | done | `btui.Cells.write` | a method of the cells it changes |
| btui: ColorDepth | done | `btui.ColorDepth` |  |
| btui: colorDepthOf | done | `btui.color_depth_of` |  |
| btui: createRenderer | done | `btui.Renderer.new` |  |
| btui: RendererOptions | done | `btui.RendererOptions` |  |
| btui: Color | done | `btui.Color` |  |
| btui: createStyles | done | `btui.Styles.new` |  |
| btui: StyleInput | done | `btui.Style` | one type: `.{}` with the fields that are set |
| btui: Styles | done | `btui.Styles` |  |
| btui: Border | done | `btui.Border` |  |
| btui: drawBox | done | `btui.draw_box` |  |
| btui: Canvas | done | `btui.Canvas` |  |
| btui: CanvasMode | done | `btui.CanvasMode` |  |
| btui: createCanvas | done | `btui.Canvas.new` |  |
| btui: drawCanvas | done | `btui.draw_canvas` |  |
| btui: Chart | done | `btui.Chart` |  |
| btui: ChartOptions | done | `btui.ChartOptions` |  |
| btui: ChartSeries | done | `btui.ChartSeries` |  |
| btui: createChart | done | `btui.Chart.new` |  |
| btui: createImage | done | `btui.Image.new` |  |
| btui: drawImage | done | `btui.draw_image` |  |
| btui: freeImage | done | `btui.free_image` |  |
| btui: Image | done | `btui.Image` |  |
| btui: updateImage | done | `btui.update_image` |  |
| btui: drawShader | done | `btui.draw_shader` |  |
| btui: rgb | done | `btui.rgb` |  |
| btui: Shade | done | `btui.draw_shader` | a closure from a cell to a color |
| btui: createFilter | done | `btui.Filter.new` |  |
| btui: drawMatches | done | `btui.draw_matches` |  |
| btui: Filter | done | `btui.Filter` |  |
| btui: findMatch | done | `btui.find_match` |  |
| btui: createSpring | done | `btui.Spring.new` |  |
| btui: createTransition | done | `btui.Transition.new` |  |
| btui: Easing | done | `btui.ease_linear` | any `fn(f64) -> f64` |
| btui: easeIn | done | `btui.ease_in` |  |
| btui: easeInOut | done | `btui.ease_in_out` |  |
| btui: easeOut | done | `btui.ease_out` |  |
| btui: linear | done | `btui.ease_linear` |  |
| btui: Spring | done | `btui.Spring` |  |
| btui: SpringOptions | done | `btui.SpringOptions` |  |
| btui: Transition | done | `btui.Transition` |  |
| btui: TransitionOptions | done | `btui.TransitionOptions` |  |
| btui: Camera | done | `btui.Camera` |  |
| btui: createCamera | done | `btui.Camera` | `Camera {}` |
| btui: createFixedStep | done | `btui.FixedStep.new` |  |
| btui: createSprite | done | `btui.Sprite.new` |  |
| btui: createTilemap | done | `btui.Tilemap.new` |  |
| btui: drawSprite | done | `btui.draw_sprite` |  |
| btui: drawTilemap | done | `btui.draw_tilemap` |  |
| btui: FixedStep | done | `btui.FixedStep` |  |
| btui: FixedStepOptions | done | `btui.FixedStepOptions` |  |
| btui: Hit | done | `btui.HIT_LEFT` | the four sides as bits, so a hit allocates nothing |
| btui: lerp | done | `btui.lerp` |  |
| btui: moveBody | done | `btui.move_body` |  |
| btui: overlaps | done | `btui.overlaps` |  |
| btui: Paint | done | `btui.Paint` |  |
| btui: Sprite | done | `btui.Sprite` |  |
| btui: Tile | done | `btui.Tile` |  |
| btui: Tilemap | done | `btui.Tilemap` |  |
| btui: touches | done | `btui.touches` |  |
| btui: drawMeter | done | `btui.draw_meter` |  |
| btui: MeterOptions | done | `btui.MeterOptions` |  |
| btui: drawSparkline | done | `btui.draw_sparkline` |  |
| btui: SparklineOptions | done | `btui.SparklineOptions` |  |
| btui: createKeyReader | done | `btui.KeyReader.new` |  |
| btui: Key | done | `btui.Key` |  |
| btui: KeyEvent | done | `btui.KeyEvent` |  |
| btui: KeyName | done | `btui.KeyName` |  |
| btui: KeyReader | done | `btui.KeyReader` |  |
| btui: KeyReaderOptions | done | `btui.KeyReaderOptions` |  |
| btui: matchesShortcut | done | `btui.matches_shortcut` |  |
| btui: Mouse | done | `btui.Mouse` |  |
| btui: MouseAction | done | `btui.MouseAction` |  |
| btui: MouseButton | done | `btui.MouseButton` |  |
| btui: createKeymap | done | `btui.Keymap.new` |  |
| btui: drawHelp | done | `btui.draw_help` |  |
| btui: DrawHelpOptions | done | `btui.HelpOptions` |  |
| btui: KeyBinding | done | `btui.KeyBinding` |  |
| btui: KeyHelpEntry | done | `btui.KeyHelp` |  |
| btui: Keymap | done | `btui.Keymap` |  |
| btui: KeymapOptions | done | `btui.Keymap.new` | its arguments |
| btui: bindTerminal | done | `btui.Terminal.open` |  |
| btui: MouseOptions | done | `btui.MouseMode` |  |
| btui: PixelSize | done | `btui.PixelSize` |  |
| btui: SignalName | done | `btui.SignalName` |  |
| btui: Terminal | done | `btui.Terminal` |  |
| btui: TerminalInput | done | `btui.TerminalStreams` | `.Memory` stands in for a terminal in tests |
| btui: TerminalOptions | done | `btui.TerminalOptions` |  |
| btui: TerminalOutput | done | `btui.TerminalStreams` | `.Memory` stands in for a terminal in tests |
| btui: clusterAt | done | `btui.cluster_at` |  |
| btui: clusterEnd | done | `btui.cluster_at` | one call returns the end and the width |
| btui: clusterWidth | done | `btui.cluster_at` | one call returns the end and the width |
| btui: truncate | done | `btui.truncate` |  |
| btui: widthOf | done | `btui.width_of` |  |
| btui: wrap | done | `btui.wrap` |  |
| btui: codePointWidth | done | `btui.code_point_width` |  |
| btui: isPictographic | done | `btui.is_pictographic` |  |
| btui: unicodeVersion | done | `btui.UNICODE_VERSION` |  |
| btui: align | done | `btui.align` |  |
| btui: Align | done | `btui.Align` |  |
| btui: center | done | `btui.center` |  |
| btui: Cursor | done | `btui.Cursor` |  |
| btui: CursorShape | done | `btui.CursorShape` |  |
| btui: FocusDetails | done | `btui.FocusDetails` |  |
| btui: Frame | done | `btui.Frame` |  |
| btui: PointerCaptureOptions | done | `btui.CaptureOptions` |  |
| btui: inset | done | `btui.inset` |  |
| btui: paint | done | `btui.Frame.paint` |  |
| btui: split | done | `btui.split` |  |
| btui: SplitSize | done | `btui.SplitSize` |  |
| btui: SplitSizeOptions | done | `btui.SplitSize` |  |
| btui: text | done | `btui.Frame.text` | `Frame.write` is the one that returns the next column |
| btui: AppAgent | done | `btui.AgentServer` | `AppOptions.agent` takes the server itself, as nothing else implements the interface |
| btui: AppOptions | done | `btui.AppOptions` |  |
| btui: createTestApp | done | `btui.test_app` |  |
| btui: runApp | done | `btui.run` |  |
| btui: TestCell | done | `btui.TestCell` |  |
| btui: classicTheme | done | `btui.classic_theme` |  |
| btui: defaultTheme | done | `btui.default_theme` |  |
| btui: mergeStyles | done | `btui.merge_styles` |  |
| btui: mergeThemes | done | `btui.merge_themes` |  |
| btui: surfaceFor | done | `btui.surface_for` |  |
| btui: surfaceOf | done | `btui.surface_of` |  |
| btui: Theme | done | `btui.Theme` |  |
| btui: asciiGlyphs | done | `btui.ascii_glyphs` |  |
| btui: classicGlyphs | done | `btui.classic_glyphs` |  |
| btui: defaultGlyphs | done | `btui.default_glyphs` |  |
| btui: Glyphs | done | `btui.Glyphs` |  |
| btui: mergeGlyphs | done | `btui.merge_glyphs` |  |
| btui: classic | done | `btui.classic` |  |
| btui: defaultSpacing | done | `btui.default_spacing` |  |
| btui: mergeSpacing | done | `btui.merge_spacing` |  |
| btui: Spacing | done | `btui.Spacing` |  |
| btui: ChangeDetails | done | `btui.Change` | returned from the part instead of passed to a callback |
| btui: ChangeSource | done | `btui.ChangeSource` |  |
| btui: CommitDetails | done | `btui.Commit` | returned from the part instead of passed to a callback |
| btui: Controllable | done | `btui.Value` |  |
| btui: controllable | done | `btui.Value.new` |  |
| btui: definePrimitive | done | `btui.Frame.open_root` | `open_root`, `open_part` and the state box are what a component is made of; docs/PORTING.md shows one |
| btui: LayerOptions | done | `btui.LayerOptions` |  |
| btui: Part | done | `btui.Part` |  |
| btui: PartFunction | not applicable |  | a component's part is a plain method |
| btui: PartOptions | done | `btui.PartOptions` |  |
| btui: PartProps | done | `btui.PartOptions` |  |
| btui: PrimitiveContext | done | `btui.Root` | what the context held is on the root and the frame |
| btui: RootFunction | not applicable |  | a component's root is a plain function |
| btui: RootProps | done | `btui.RootProps` |  |
| btui: capturePointer | done | `btui.Frame.capture_pointer` |  |
| btui: installPointerCapture | not applicable |  | the loop always has the pointer capture |
| btui: releasePointer | done | `btui.Frame.release_pointer` |  |
| btui: createCollection | done | `btui.Collection.read` | `Collection {}`, then `read` or `read_items` |
| btui: CollectionEntry | done | `btui.CollectionEntry` |  |
| btui: CollectionGroup | done | `btui.CollectionEntry` | `.Group { label, items }` |
| btui: CollectionItem | done | `btui.CollectionItem` |  |
| btui: CollectionRow | done | `btui.CollectionRow` |  |
| btui: CollectionSeparator | done | `btui.CollectionEntry` | `.Separator` |
| btui: createDismiss | done | `btui.Dismiss` | `Dismiss { open: .. }` |
| btui: DismissAttempt | done | `btui.Dismissal` | `.Refused(reason)`, returned rather than called back |
| btui: DismissOptions | done | `btui.Dismiss` | its options are its fields |
| btui: DismissReason | done | `btui.DismissReason` |  |
| btui: createDrag | done | `btui.Drag` |  |
| btui: DragOptions | done | `btui.DragOptions` |  |
| btui: DragSample | done | `btui.DragSample` |  |
| btui: createFocusTrap | done | `btui.FocusTrap` |  |
| btui: FocusTrapConfig | done | `btui.FocusTrap` |  |
| btui: FocusTrapLayerOptions | done | `btui.FocusTrap.layer` |  |
| btui: FocusTrapOptions | done | `btui.FocusTrap` |  |
| btui: createGridNavigation | done | `btui.GridNavigation.move_from` | `GridNavigation { rows, columns }` |
| btui: GridCell | done | `btui.GridCell` |  |
| btui: GridNavigationOptions | done | `btui.GridNavigation` | its options are its fields |
| btui: createInputHistory | done | `btui.InputHistory.new` |  |
| btui: InputHistoryOptions | done | `btui.InputHistory.keys` | its arguments |
| btui: createList | done | `btui.List.new` |  |
| btui: createListSource | done | `btui.ListItem` | any slice of a type with the `ListItem` trait |
| btui: createListViewState | done | `btui.List` | the list holds its own view |
| btui: listCurrent | done | `btui.List.current_value` |  |
| btui: listHighlight | done | `btui.List.highlight` |  |
| btui: listKeys | done | `btui.List.keys` |  |
| btui: listResolved | done | `btui.List.current` |  |
| btui: listSettle | done | `btui.List.settle` |  |
| btui: listWheel | done | `btui.List.wheel` |  |
| btui: ListBehaviorOptions | done | `btui.ListOptions` |  |
| btui: ListEntry | done | `btui.CollectionItem` | or any type with the `ListItem` trait |
| btui: ListKeyHooks | done | `btui.List.moves` | `moves` and `pick_current` are the two halves of `keys`, with the caller's own keys between |
| btui: ListSource | done | `btui.ListItem` | any slice of a type with the `ListItem` trait |
| btui: ListViewState | done | `btui.List` | the list holds its own view |
| btui: createListNavigation | done | `btui.Navigation` | `Navigation {}` |
| btui: ListNavigationOptions | done | `btui.Navigation` | its options are its fields |
| btui: NavigationOrientation | done | `btui.Orientation` |  |
| btui: createPopup | done | `btui.Popup.new` |  |
| btui: PopupOptions | done | `btui.PopupOptions` |  |
| btui: positionRect | done | `btui.position_rect` |  |
| btui: PositionOptions | done | `btui.PositionOptions` |  |
| btui: PositionedRect | done | `btui.PositionedRect` |  |
| btui: Side | done | `btui.Side` |  |
| btui: createPress | done | `btui.Press` |  |
| btui: PressOptions | done | `btui.Press` |  |
| btui: cellOfValue | done | `btui.cell_of_value` |  |
| btui: createRange | done | `btui.Range` |  |
| btui: fractionOfValue | done | `btui.fraction_of_value` |  |
| btui: rangeKey | done | `btui.range_key` |  |
| btui: snapToStep | done | `btui.snap_to_step` |  |
| btui: stepValue | done | `btui.step_value` |  |
| btui: valueAtCellValue | done | `btui.value_at_cell` |  |
| btui: RangeOptions | done | `btui.RangeOptions` |  |
| btui: RangeOrientation | done | `btui.RangeOrientation` |  |
| btui: createResize | done | `btui.Resize` |  |
| btui: ResizeEdge | done | `btui.ResizeEdge` |  |
| btui: ResizeOptions | done | `btui.ResizeOptions` |  |
| btui: anchoredOffset | done | `btui.anchored_offset` |  |
| btui: createScroll | done | `btui.Scroll.new` |  |
| btui: ScrollAnchor | done | `btui.ScrollAnchor` |  |
| btui: ScrollOptions | done | `btui.ScrollOptions` |  |
| btui: ScrollThumb | done | `btui.ScrollThumb` |  |
| btui: scrollByKey | done | `btui.scroll_by_key` |  |
| btui: scrollIntoView | done | `btui.scroll_into_view` |  |
| btui: wheelOffset | done | `btui.wheel_offset` |  |
| btui: createSelection | done | `btui.Selection` | `Selection {}` |
| btui: Selection | done | `btui.Selection` |  |
| btui: SelectionMode | done | `btui.SelectionMode` |  |
| btui: SelectionOptions | done | `btui.SelectionNow` |  |
| btui: createMultilineEditing | done | `btui.edit_multiline` |  |
| btui: createTextEditing | done | `btui.edit_text` |  |
| btui: MultilineEditingState | done | `btui.TextEditingState` |  |
| btui: textIndexAt | done | `btui.text_index_at` |  |
| btui: textRowOf | done | `btui.text_row_of` |  |
| btui: TextEditReason | done | `btui.TextEditReason` |  |
| btui: TextEditingState | done | `btui.TextEditingState` |  |
| btui: TextRow | done | `btui.TextRow` |  |
| btui: wrapTextRows | done | `btui.wrap_text_rows` |  |
| btui: createTypeahead | done | `btui.Typeahead` | `Typeahead {}` |
| btui: createTypeaheadState | done | `btui.Typeahead` | `Typeahead {}` |
| btui: Typeahead | done | `btui.Typeahead` |  |
| btui: TypeaheadOptions | done | `btui.Typeahead` | its options are its fields |
| btui: TypeaheadState | done | `btui.Typeahead` |  |
| btui: createTreeCollection | done | `btui.TreeCollection.read` | `TreeCollection {}`, then `read` |
| btui: treeFromPaths | done | `btui.tree_from_paths` |  |
| btui: TreeCollectionOptions | done | `btui.TreeCollection.read` | arguments of `read` |
| btui: Dialog | done | `btui.Dialog` |  |
| btui: DialogProps | done | `btui.DialogProps` |  |
| btui: Form | done | `btui.Form` |  |
| btui: FormField | done | `btui.FormField` |  |
| btui: FormProps | done | `btui.FormProps` |  |
| btui: Input | done | `btui.Input` |  |
| btui: InputProps | done | `btui.InputProps` |  |
| btui: Listbox | done | `btui.Listbox` |  |
| btui: ListboxItem | done | `btui.ListboxItem` |  |
| btui: ListboxProps | done | `btui.ListboxProps` |  |
| btui: ScrollArea | done | `btui.ScrollArea` |  |
| btui: ScrollAreaProps | done | `btui.ScrollAreaProps` |  |
| btui: Textarea | done | `btui.Textarea` |  |
| btui: TextareaProps | done | `btui.TextareaProps` |  |
| btui: TextMark | done | `btui.TextMark` |  |
| btui: createMarkdown | done | `btui.Markdown.new` |  |
| btui: drawLines | done | `btui.draw_lines` |  |
| btui: Line | done | `btui.draw_lines` | `Vec<Span>` |
| btui: MarkdownOptions | done | `btui.MarkdownOptions` |  |
| btui: MarkdownTableOptions | done | `btui.MarkdownOptions` |  |
| btui: Span | done | `btui.Span` |  |
| btui: CheckboxGroup | done | `btui.CheckboxGroup` |  |
| btui: CheckboxGroupProps | done | `btui.CheckboxGroupProps` |  |
| btui: Tabs | done | `btui.Tabs` |  |
| btui: TabsProps | done | `btui.TabsProps` |  |
| btui: Table | done | `btui.Table` |  |
| btui: TableColumn | done | `btui.TableColumn` |  |
| btui: TableProps | done | `btui.TableProps` |  |
| btui: TableRow | done | `btui.TableRow` |  |
| btui: flattenTree | done | `btui.flatten_tree` |  |
| btui: Tree | done | `btui.Tree` |  |
| btui: TreeItem | done | `btui.TreeItem` |  |
| btui: TreeProps | done | `btui.TreeProps` |  |
| btui: TreeRow | done | `btui.TreeRow` |  |
| btui: Button | done | `btui.Button` |  |
| btui: ButtonProps | done | `btui.ButtonProps` |  |
| btui: RadioGroup | done | `btui.RadioGroup` |  |
| btui: RadioGroupProps | done | `btui.RadioGroupProps` |  |
| btui: Select | done | `btui.Select` |  |
| btui: SelectProps | done | `btui.SelectProps` |  |
| btui: Slider | done | `btui.Slider` |  |
| btui: SliderProps | done | `btui.SliderProps` |  |
| btui: Switch | done | `btui.Switch` |  |
| btui: SwitchProps | done | `btui.SwitchProps` |  |
| btui.agent: AgentAction | done | `btui.agent.AgentAction` |  |
| btui.agent: AgentApp | done | `btui.TestApp` | the methods are on the test app, and `run` uses the same code, so no interface is needed |
| btui.agent: AgentChange | done | `btui.agent.AgentChange` |  |
| btui.agent: AgentComponent | done | `btui.agent.AgentComponent` |  |
| btui.agent: AgentResult | done | `btui.agent.AgentResult` |  |
| btui.agent: AgentSnapshot | done | `btui.agent.AgentSnapshot` |  |
| btui.agent: AgentStep | done | `btui.agent.AgentStep` |  |
| btui.agent: agentTools | done | `btui.agent.agent_tools` |  |
| btui.agent: createAgent | done | `btui.TestApp.act` | a method of the test app, with the policy as its argument |
| btui.agent: agentServer | done | `btui.AgentServer` | a value given to `run` |
| btui.agent: AgentServerOptions | done | `btui.AgentServer` | the options are the value |
| btui.prompt: confirm | done | `btui.prompt.confirm` |  |
| btui.prompt: ConfirmOptions | done | `btui.prompt.ConfirmOptions` |  |
| btui.prompt: confirmPrompt | done | `btui.prompt.confirm_prompt` |  |
| btui.prompt: multiselect | done | `btui.prompt.multiselect` |  |
| btui.prompt: MultiselectOptions | done | `btui.prompt.MultiselectOptions` |  |
| btui.prompt: multiselectPrompt | done | `btui.prompt.multiselect_prompt` |  |
| btui.prompt: progress | done | `btui.prompt.progress` |  |
| btui.prompt: ProgressOptions | done | `btui.LineOptions` | the message, and progress's max, are arguments |
| btui.prompt: PromptOptions | done | `btui.TextOptions` | each prompt has its own struct of options |
| btui.prompt: select | done | `btui.prompt.select` |  |
| btui.prompt: SelectOptions | done | `btui.prompt.SelectOptions` |  |
| btui.prompt: selectPrompt | done | `btui.prompt.select_prompt` |  |
| btui.prompt: spinner | done | `btui.prompt.spinner` |  |
| btui.prompt: SpinnerOptions | done | `btui.LineOptions` | the message, and progress's max, are arguments |
| btui.prompt: text | done | `btui.prompt.text` |  |
| btui.prompt: TextOptions | done | `btui.prompt.TextOptions` |  |
| btui.prompt: textPrompt | done | `btui.prompt.text_prompt` |  |
