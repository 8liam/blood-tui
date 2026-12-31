# Agents

Give `run` an `agent`, and an AI agent can use the app while it runs in someone's terminal:

```blood
struct App { file: str = "" }

fn view(mut app: App, mut f: btui.Frame) {
    let items: Vec<btui.ListboxItem> = [btui.ListboxItem { value: "a.txt" }, btui.ListboxItem { value: "b.txt" }]
    let rect = f.rect
    let list = btui.listbox(mut f, rect, id: "files", label: "Files", items: items, value: .Some(app.file))
    if list.changed is .Some(change) { app.file = change.value }
}

/// An agent may do anything but answer a dialog.
fn allow(action: btui.AgentAction) -> bool { action.component != "dialog" }

fn main() fails { btui.TerminalError } {
    provide { btui.Live } {
        btui.run(App {}, view, agent: .Some(btui.AgentServer { name: "files", allow: allow }))?
        ()
    }
}
```

`files` runs the app. `files mcp` is an MCP server for the `files` that's running. Add it to an agent
the way you add any other server, with the command `files` and the argument `mcp`.

## What an agent gets

The server has two tools.

`snapshot` lists every component that's drawn, with its state, its items and the actions it takes. It
also has the screen as text.

`act` runs steps in order and stops at the first that fails. It returns the changes they made and a
new snapshot. A step names a component by its id or label:

```json
{ "steps": [
  { "ref": "Search", "action": "type", "args": ["read"] },
  { "ref": "Files", "action": "select", "args": ["b.txt"] }
] }
```

Every component takes `focus`, `press` with shortcuts such as `enter` or `ctrl+k`, and `type` with
text. A step with an empty `ref` presses or types into whatever has the focus.

When the app isn't running, a call says to start it. With several running, the newest answers.

## Decide what it may do

`allow` is asked about each step before it runs. It gets the component's id, kind and label, the
action, and its arguments. Keys count too: a refused component gets no keys and no focus from an
agent, even when another component passes them on.

A change an agent makes has the source `.Agent`, so a view can tell it from a person's:

```blood view
let rect = f.rect
let name = btui.input(mut f, rect, id: "name", label: "Name")
if name.changed is .Some(change) && change.source is .Agent { f.text(0, 1, "renamed by the agent") }
```

## Keep something private

`agent: .Secret` hides a component's values: they read `"[redacted]"`, and its cells read `#`.
`agent: .Hidden` leaves the component out, and its cells are blank. The person still sees both.

```blood view
let rect = f.rect
let token = btui.input(mut f, rect, id: "token", label: "Token", agent: .Secret)
```

Text you draw yourself with `f.text` isn't part of a component, so an agent can read it.

## The socket

A running app listens on a Unix socket in a directory under the temporary directory that only its
user can open. Nothing listens on the network. When the socket can't be made, the app says so on
stderr and runs without it. An app without `agent` opens no socket.

## An agent in the same program

`snapshot` and `act` are also methods. A test app has them, and so does an app you run step by step
with `btui.start`. [`examples/driven.blood`](../../../examples/driven.blood) runs a script against
itself, and [`examples/agent.blood`](../../../examples/agent.blood) needs no terminal.

The types are in [the agent reference](../../reference/agent.md).
