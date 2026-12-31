# Decisions

What was chosen, why, and what it was checked against. Upstream is `vercel-labs/tui` 0.5.3 at
`908ff8e08622523a56d7da4afe9beafde61723d7`. Blood is pinned to 0.0.28 in `workspace.blood`.

## Events are returned, not called back

Upstream keeps each component's key handler as a closure on the frame and calls it when a key
comes. Blood can't store a closure that captures, and it refuses a call whose props borrow app
state while a closure in the same call changes that state (`live_view`, `call_aliases`). Both were
checked with small programs on 0.0.28.

So a component returns what happened, and the view changes its own state:

```blood
let list = btui.listbox(mut f, body, id: "fruits", items: app.fruits)
if list.changed is .Some(change) {
    app.picked = change.value
}
```

When a key comes, the app loop finds the part that should hear it, from what the last frame
registered, and runs the view once more to deliver it. In that pass drawing is muted, the clock
doesn't move, and only the target part sees the event. If nothing takes the key, the next handler
in upstream's order is asked the same way. A handled event is followed by a normal frame.

The order in which handlers hear a key, the number of changes and their details are upstream's.
When one event changes two things of a component, such as a Shift click its selection and its
highlight, the struct it returns has both and doesn't say which came first. Upstream's callbacks do.
The cost is one extra view pass for each event. The gain is that a handler always reads current
props, where upstream reads those of the last frame.

A view must be repeatable: it can run several times for one frame. Upstream has the same rule,
since a focus change draws twice.

`change.cancel(mut f)` stops a change. The component is put back as it was before the event, and
the event is delivered again with that one change refused, so everything else it did still
happens.

## App state is a value

`btui.run(state, view, options)` owns the state and passes it to the view. Upstream closes over
module variables. A test reads the state back as `app.state()`.

The view is a closure parameter, not a stored function, so it can use services: a view may read
files when `main` provides them. `test_app` stores its view, so a tested view can't.

`run` gives the state back after `f.stop()`. After an unhandled Ctrl+C, a signal or `f.exit` it ends
the process with upstream's exit code. `run_until_done` is upstream's `done()`: it always returns,
with the code and the signal, so there is no `onSignal` option.

Upstream's `keys` and `onFocusChange` options are questions the view asks: `f.unhandled_key()` and
`f.window_focus()`. They run last, once no part took the key. Changes from other threads reach the
view through `f.waker()`, which ends the loop's wait.

## What is reused from Blood's packages

`pkg/tui` has a retained layout tree, its own widgets and a message type for each app, so
upstream's `frame`, parts and `definePrimitive` can't be built on it. `pkg/terminal` has a cell
grid, encoder and decoder, but its escape sequences, key fields and width rules differ from
upstream's, whose tests compare exact bytes. Those parts are ported instead. The standard library
gives raw mode, polling, signals and the exit cleanup that restores a terminal after a crash.

The agent server doesn't use `pkg/mcp`: it speaks other protocol versions, refuses a null id and
words its errors differently, and upstream's answers are compared byte for byte. `std.json` parses
requests and escapes strings, and `std.os` gives the sockets and polling.

## Agents reach the app through its own wait

An app with `agent` adds one descriptor, a kqueue or an epoll over the socket and its clients, to
the wait it already has. There are no threads, and an app without `agent` only checks an empty
option. Each client gets one request a turn, and nothing more is read from it until it has taken
its answer, so a slow client holds up only itself. At most 16 are served at once.

A request comes from another process, so it has limits upstream doesn't: 1 MiB for a line and 128
levels of nesting. The socket's directory must be a real directory that belongs to this user. A
name such as `..` gets a hashed directory, as a long name does.

An argument that is an object is written back as JSON with its keys in the order they came.
JavaScript puts keys that look like integers first.

The agent's types are in `btui` itself, not in a namespace of their own, because they need the
private parts of the app loop.

## Names

The package is `btui`, because Blood ships its own `tui`. Component roots and parts keep upstream's
names in Blood's casing: `Listbox.Root` is `Listbox.root`, `onValueChange` is `changed`.

## Offsets count bytes

Upstream's cursors, marks and match ranges count UTF-16 code units. Here they count UTF-8 bytes,
as every `str` in Blood does, and always fall between characters. `max_length` limits what a person
can type, so it still counts UTF-16 units: a limit of 30 takes 30 Chinese characters, as upstream.

## An unset attribute and a false one

Upstream tells `bold: undefined` from `bold: false` when it merges styles. `Style.bold: false`
means unset here, and `off: btui.BOLD` turns it off.

## State lives in one box for each component

A component's state is a value in a `std.hot` box, kept by the frame under the component's id and
freed by a stored function that knows its type. Taking it out and putting it back allocates
nothing. The copy that `cancel` restores is made only while an event is delivered.

`cancel` on a change that a program makes while drawing has nothing to restore, since no event is
being delivered. Upstream's `cancel` works there.

## Prompts take one line of a pipe, and the spinner is ticked

`btui.prompt.text`, `confirm`, `select` and `multiselect` are functions of the namespace
`btui.prompt`, and give `None` where upstream resolves to `null`. Each runs an inline app. The app
forms (`text_prompt` and the others) are values with `draw`, `rows`, `status` and `answer`, so
`test_app` or an app of your own can hold one. An app's state can't hold a function, so
`TextPrompt.draw` is given `validate`.

Off a terminal, upstream reads all of standard input into memory and hands out its lines. A prompt
here reads one byte at a time up to the end of its own line. No line is kept in the program between
two prompts, and a program started after a prompt still finds the rest. On a terminal, giving an
inline app's screen back no longer drops unread input: what's typed ahead answers the next prompt,
as upstream has it.

`spinner` and `progress` take a body and give it a handle, because Blood has no event loop to draw
from while the caller works, and the services that hold the terminal can't be used from another
thread. `tick`, `wait` and `update` draw what is due, which is when upstream draws too: when the
caller awaits. `wait` sleeps until the next frame, a key or a signal, and the terminal is given back
however the body ends. `fail` is a keyword, so upstream's `fail` is `fail_with`. A spinner on a
terminal leaves a pipe on standard input alone, so the next prompt loses no line.

`btui.start` runs an app a step at a time for this. It is what upstream's `runApp` returns.
