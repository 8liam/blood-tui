#!/usr/bin/env python3
"""Builds the examples and runs each in a pseudo-terminal of its own. It checks that an example draws
something in time, draws again after a resize, quits with a sensible exit code, and leaves the
terminal as it was: the main screen, the cursor, the mouse, pastes and termios.

usage: tools/run_examples.py [name ...]
"""

import argparse
import concurrent.futures
import multiprocessing
import os
import re
import signal
import subprocess
import sys
import time
from dataclasses import dataclass

import harness
from pty_check import App, check

SOURCES = harness.ROOT / "examples"
BUILT = harness.ROOT / "build" / "examples"
BUILD_JOBS = 4
RUN_JOBS = 12
BUILD_TIMEOUT_S = 300
FRAME_TIMEOUT_S = 5.0
# How long the terminal keeps its new size before the example is asked to quit.
SETTLE_S = 0.2
SIZE = (100, 30)
RESIZED = (90, 26)

CTRL_C = b"\x03"
CTRL_C_CODE = 130
TERM_CODE = 143

FRAME_END = b"\x1b[?2026l"
ERASE_SCREEN = b"\x1b[2J"
ALTERNATE_SCREEN = 1049
CURSOR = 25
BRACKETED_PASTE = 2004
# Clicks, drags, moves, focus, and how the reports are written.
MOUSE = (1000, 1002, 1003, 1004, 1006)
MODE = re.compile(rb"\x1b\[\?([\d;]+)([hl])")
# Commands to the terminal: strings such as titles and images, then the shorter escapes.
ESCAPES = re.compile(rb"\x1b[\]_P].*?(?:\x07|\x1b\\)|\x1b\[[0-?]*[ -/]*[@-~]|\x1b.", re.DOTALL)


@dataclass(frozen=True)
class Needs:
    """What an example needs that others don't."""

    args: tuple[str, ...] = ()
    # The key that ends it, or none: then SIGTERM does.
    quit: bytes | None = CTRL_C
    codes: tuple[int, ...] = (0, CTRL_C_CODE)
    # Drawn below the cursor, on the main screen.
    inline: bool = False
    # What it prints, for one that takes no terminal.
    prints: bytes = b""


NEEDS = {
    "agent": Needs(codes=(0,), prints=b'{"ok":true,'),
    "deploy": Needs(inline=True),
    # Reads a small folder, and quits by a key of its own.
    "disk": Needs(args=("examples",), quit=b"\x11", codes=(0,)),
    # Shows every key, Ctrl+C too.
    "events": Needs(quit=None, codes=(TERM_CODE,)),
    "prompt": Needs(inline=True),
    "prompts": Needs(inline=True),
}


def text_in(output: bytes) -> bytes:
    """What the output shows, without the commands to the terminal."""
    return ESCAPES.sub(b"", output).strip()


def modes_after(output: bytes) -> dict[int, bool]:
    """Whether each mode the output changes is on at its end."""
    modes: dict[int, bool] = {}
    for numbers, way in MODE.findall(output):
        modes.update({int(number): way == b"h" for number in numbers.split(b";")})
    return modes


def wait_for_frame(app: App, since: int, start: bytes, what: str) -> None:
    """Reads until a whole frame that shows something comes after `start`."""
    end = time.monotonic() + FRAME_TIMEOUT_S
    while True:
        at = app.out.find(start, since)
        if at >= 0 and text_in(app.out[at:max(at, app.out.rfind(FRAME_END))]):
            return
        check(time.monotonic() < end, f"{what}: {app.out[since:][-300:]!r}")
        app.pump(0.01)


def check_restored(app: App, needs: Needs) -> None:
    modes = modes_after(app.out)
    check(needs.inline or ALTERNATE_SCREEN in modes, "never took the alternate screen")
    check(not modes.get(ALTERNATE_SCREEN, False), "left on the alternate screen")
    check(modes.get(CURSOR, True), "left without a cursor")
    check(not modes.get(BRACKETED_PASTE, False), "left with pastes marked")
    left = [mode for mode in MOUSE if modes.get(mode, False)]
    check(not left, f"left with mouse modes {left}")
    app.check_cooked()


def drive(app: App, needs: Needs) -> None:
    if needs.prints:
        app.until(needs.prints)
        check((code := app.finish()) in needs.codes, f"exit code {code}")
        return
    # An app below the cursor doesn't clear the screen.
    start = b"" if needs.inline else ERASE_SCREEN
    wait_for_frame(app, 0, start, "no first frame")
    app.pump(SETTLE_S)
    since = len(app.out)
    app.set_size(*RESIZED)
    wait_for_frame(app, since, start, "no frame after a resize")
    app.pump(SETTLE_S)
    if needs.quit is None:
        app.signal("SIGTERM")
    else:
        app.send(needs.quit)
    code = app.finish()
    check(code in needs.codes, f"exit code {code}, not one of {needs.codes}: {app.out[-300:]!r}")
    check_restored(app, needs)


def run(name: str) -> str | None:
    """Runs a built example. What went wrong, or None."""
    needs = NEEDS.get(name, Needs())
    app = App(str(BUILT / name), *needs.args, size=SIZE)
    try:
        drive(app, needs)
    except (AssertionError, OSError) as error:
        return str(error)
    finally:
        if app.status is None:
            stop(app)
    return None


def stop(app: App) -> None:
    try:
        os.kill(app.pid, signal.SIGKILL)
    except ProcessLookupError:
        pass


def build(name: str) -> str | None:
    """Builds an example into `BUILT`. What went wrong, or None."""
    command = [harness.blood(), "build", f"examples.{name}.main", "-o", str(BUILT / name)]
    env = {**os.environ, "BLOOD_TOOLCHAIN": harness.TOOLCHAIN}
    try:
        done = subprocess.run(
            command, cwd=harness.ROOT, env=env, capture_output=True, text=True, timeout=BUILD_TIMEOUT_S,
        )
    except subprocess.TimeoutExpired:
        return f"not built in {BUILD_TIMEOUT_S} s"
    return None if done.returncode == 0 else f"not built:\n{done.stdout}{done.stderr}"


def example_names() -> list[str]:
    main = re.compile(r"^(pub )?fn main\(", re.MULTILINE)
    return sorted(path.stem for path in SOURCES.glob("*.blood") if main.search(path.read_text()))


def prepare() -> None:
    """The examples run here, on a terminal that shows every color."""
    os.chdir(harness.ROOT)
    os.environ["COLORTERM"] = "truecolor"
    for name in ("NO_COLOR", "TUI_SDK_FIRST_FRAME"):
        os.environ.pop(name, None)


def run_all(names: list[str]) -> dict[str, str | None]:
    """Builds and runs the examples, several at once, and says how each went."""
    BUILT.mkdir(parents=True, exist_ok=True)
    with concurrent.futures.ThreadPoolExecutor(BUILD_JOBS) as pool:
        results = dict(zip(names, pool.map(build, names)))
    built = [name for name, wrong in results.items() if wrong is None]
    # Processes, as each forks the example's session.
    spawn = multiprocessing.get_context("spawn")
    with concurrent.futures.ProcessPoolExecutor(RUN_JOBS, mp_context=spawn, initializer=prepare) as pool:
        results.update(zip(built, pool.map(run, built)))
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("names", nargs="*", help="the examples to run: every one unless given")
    given: list[str] = parser.parse_args().names
    names = example_names()
    unknown = [name for name in given if name not in names]
    if unknown:
        parser.error(f"no such example: {', '.join(unknown)}")
    results = run_all(given or names)
    for name, wrong in results.items():
        print(f"ok   {name}" if wrong is None else f"FAIL {name}: {wrong}")
    failed = sum(wrong is not None for wrong in results.values())
    print(f"{len(results) - failed} passed, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
