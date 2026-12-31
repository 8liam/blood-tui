# Compiler problems found on 0.0.28

Each one stopped working code or gave a message that points at the wrong thing. The programs below
are whole: put one in a `*_tests.blood` file of an empty package and run `blood test`. None of
them has been reported yet. `docs/PORTING.md` has the rest of what a port needs to know.

## A function that takes a `mut` argument can't return a view of another one

```blood
struct Screen { text: str = "" }
@derive(Copy)
struct Props { label: view str = "" }
@derive(Copy)
struct Handle { props: Props, id: i64 }
fn open(mut s: Screen, props: Props) -> Handle from { props } {
    s.text.push("x")
    Handle { props, id: 1 }
}
test "a handle that keeps only a view of props" {
    let s = Screen {}
    let label = "name".clone()
    let h = open(mut s, Props { label })
    s.text.push(h.props.label)
    assert s.text == "xname"
}
```

`from { props }` says what the result borrows, and `open` is accepted. The caller is refused with
`LenderKilled`, as if the handle borrowed `s`. Here, a component's root passes its handle to a body
closure, and the few functions that need one build it in the caller.

## An `Option` can't hold a borrowed slice of bytes

```blood
fn find(bytes: view [u8], at: u64) -> Option<view [u8]> from { bytes } {
    if at < bytes.len { .Some(bytes[at..]) } else { .None }
}
test "an optional view of bytes" {
    let bytes: Vec<u8> = [1, 2, 3]
    assert find(bytes.view_of(), 1) is .Some(_)
}
```

Refused with `view_escapes`, though `Option<view str>` works the same way. Here, such a function
returns the offsets.

## A default for an options struct is ignored in a generic function

```blood
pub struct Options<S> { pub size: i64 = 3, pub keep: Option<S> = .None }
pub fn make<S>(move state: S, options: Options<S> = .{}) -> i64 { options.size }
test "a default options struct of a generic function" { assert make(1i64) == 3 }
```

Refused with `argument_arity_mismatch`. This is why `btui.AppOptions` isn't generic, and why
`btui.test_app` takes at least one label.

## A tuple as a field's default is refused far from the field

```blood
struct Kept { at: (i64, i64) = (0, 0) }
struct Holder<S> { state: S }
pub fn hold<S>(move state: S) -> Holder<S> { Holder { state } }
test "a tuple default" { assert hold(Kept {}).state.at.0 == 0 }
```

The message `field_default` is reported at the test's call, not at the field. A tuple of literals
isn't in its list of closed values either. Two fields, or a small struct, work.

## `blood check` accepts a constant view that `blood test` refuses

```blood
const NAME: view str = "a"
test "a constant view" { assert NAME == "a" }
```

`blood check` passes. `blood test` says `invalid_const_expression: const value/type mismatch`.
`const NAME: str` works.

## Three refusals without a small program

All are `UseUninit`, on code where every path sets the value, and all went away in smaller
programs.

- `let events = if lines { Textarea.root(mut f, a) {..} } else { Input.root(mut f, b) {..} }`, where
  the closures assign captured locals. Two functions that return early work.
- A closure assigns a captured `let errors`, then `app.push(errors)` runs, then
  `change.cancel(mut f)`. `errors.clone()` works.
- A closure passed to `f.print` inside an `if` uses a string built by interpolation in the same
  branch. A function that builds the string and prints it works.
