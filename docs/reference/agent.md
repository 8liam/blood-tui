# Agent

Lets a program or an AI agent read a btui app and use it. [The guide](../guide/guides/agents.md) shows
it at work.

## AgentServer

```blood
fn allow(action: btui.AgentAction) -> bool { action.action != "submit" }

fn options() -> btui.AppOptions {
    btui.AppOptions { agent: .Some(btui.AgentServer { name: "files", allow: allow }) }
}
```

| Field | Type | |
|---|---|---|
| `name` | `view str` | The app's command. `name mcp` is its MCP server, and the socket's directory is named after it. |
| `allow` | `fn(AgentAction) -> bool` | Decides each step before it runs. |

When the first argument of the program is `mcp`, `run` serves MCP on stdin and stdout until stdin
ends, and never takes the terminal.

`AgentAction` is what `allow` gets: `component_id`, `component` (such as `"listbox"`), `label`,
`action` and `args`. For a component agents don't see, `component` is empty.

## snapshot and act

| Function | Returns |
|---|---|
| `TestApp.snapshot(mut app)` | `AgentSnapshot` |
| `TestApp.act(mut app, steps, allow)` | `AgentResult` |
| `RunningApp.snapshot(mut app, view)` | `AgentSnapshot` |
| `RunningApp.act(mut app, view, steps, allow)` | `AgentResult` |

`allow` is optional here and is also given the app's state. Without it, every step runs.

```blood
struct Counter { count: i64 = 0 }

fn view(mut counter: Counter, mut f: btui.Frame) {
    let rect = f.rect
    if btui.button(mut f, rect, id: "add", label: "Add").pressed { counter.count += 1 }
}

test "an agent adds one" {
    let app = btui.test_app(Counter {}, view, columns: 10, rows: 1)
    let result = app.act([btui.AgentStep { component_id: "Add", action: "press", args: ["enter"] }])
    assert result.ok && app.state().count == 1
}
```

`AgentStep` is one step:

| Field | Default | |
|---|---|---|
| `component_id` | `""` | The component's id or label. Empty for whatever has the focus. |
| `action` | | One of the component's actions, or `focus`, `press` or `type`. |
| `args` | `[]` | The action's arguments. |

`AgentResult` says how it went:

| Field | |
|---|---|
| `ok` | Whether every step ran. |
| `error` | Why a step failed, or `""`. The steps after it didn't run. |
| `changes` | Each `AgentChange`: `component_id`, `name` (such as `"value"`) and `value`. |
| `snapshot` | The app afterwards. |

`AgentSnapshot` has the `screen`, a line of text for each row, and `components`. Each
`AgentComponent` has a `component_id`, `component`, `label`, `state`, `items`, `actions` and
`focused`. A value is an `AgentValue`: `.Text`, `.Number`, `.Flag` or `.List`.

`AgentSnapshot.to_json` and `AgentResult.to_json` write what the MCP server sends. In JSON,
`component_id` is `ref` and a change's `name` is `key`.

## agent_tools

`btui.agent_tools()` describes `snapshot` and `act` as tools for a model: a name, a description and
the JSON schema of the input. Use it with a model's own API when there's no MCP client.

## Describing your own component

A component made with [the primitives](primitives.md) tells agents about itself while
`f.describes(root)` holds:

```blood
fn describe_dial(mut f: btui.Frame, root: btui.Root, value: f64) {
    if !f.describes(root) { return }
    f.describe(root, "dial", "Volume", state: [btui.state_number("value", value)], actions: ["increment"])
}
```

## Limits

A request is at most 1 MiB, JSON nests at most 128 levels, and 16 clients are served at once. The
others wait.
