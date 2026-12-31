#!/usr/bin/env python3
"""Runs upstream's prompt examples and the ports of them with the same input, and compares them.

Under a pseudo-terminal, both get the same keys at the same size, and what the terminal shows after
each step has to match: every cell, with its colors and attributes, and the cursor. With a pipe on
standard input, what they write and their exit codes have to match.

usage: tools/prompt_diff.py [--upstream PATH] [case ...]
"""

import argparse
import concurrent.futures
import difflib
import fcntl
import os
import pty
import re
import select
import signal
import struct
import subprocess
import sys
import tempfile
import termios
import time
import traceback
from dataclasses import dataclass, field
from pathlib import Path

import harness

EXAMPLES = ("prompt", "prompts", "deploy")
JOBS = 12
BUILD_TIMEOUT_S = 300
RUN_TIMEOUT_S = 60.0
START_S = 10.0
# A step is over once nothing was written for this long.
QUIET_S = 0.3
ESCAPE_CODE = b"\x1b"
DOWN = b"\x1b[B"
KILLED = -1

SEQUENCE = re.compile(rb"\x1b\[([?<>=]?)([0-9;:]*)([@-~])|\x1b\][^\x07\x1b]*(?:\x07|\x1b\\)")


class Screen:
    """What a terminal shows: enough of one for an inline app. A sequence it doesn't know is an error."""

    def __init__(self, columns: int, rows: int) -> None:
        self.columns, self.rows = columns, rows
        self.lines = [self.blank() for _ in range(rows)]
        self.above: list[list[tuple[str, str]]] = []
        self.x = self.y = 0
        self.style = ""
        self.cursor_shown = True

    def blank(self) -> list[tuple[str, str]]:
        return [(" ", "")] * self.columns

    def feed(self, data: bytes) -> bytes:
        """Takes output, and gives back what may be the start of an unfinished sequence."""
        at = 0
        while at < len(data):
            if data[at] == 0x1B:
                found = SEQUENCE.match(data, at)
                if not found:
                    return data[at:]
                if found[3]:
                    self.control(found[1].decode(), found[2].decode(), found[3].decode())
                at = found.end()
                continue
            end = at
            while end < len(data) and data[end] != 0x1B:
                end += 1
            try:
                text = data[at:end].decode()
            except UnicodeDecodeError as error:
                if end < len(data) or error.reason != "unexpected end of data":
                    raise
                for char in data[at:at + error.start].decode():
                    self.write(char)
                return data[at + error.start:]
            for char in text:
                self.write(char)
            at = end
        return b""

    def write(self, char: str) -> None:
        if char == "\r":
            self.x = 0
        elif char == "\n":
            self.line_feed()
        elif char < " " or char == "\x7f":
            raise AssertionError(f"a control character {char!r}")
        else:
            if self.x >= self.columns:
                self.x = 0
                self.line_feed()
            self.lines[self.y][self.x] = (char, self.style)
            self.x += 1

    def line_feed(self) -> None:
        if self.y < self.rows - 1:
            self.y += 1
            return
        self.above.append(self.lines.pop(0))
        self.lines.append(self.blank())

    def control(self, mark: str, params: str, name: str) -> None:
        if mark:
            if mark == "?" and params == "25":
                self.cursor_shown = name == "h"
            return
        first = int(params.split(";")[0] or 0)
        count = max(1, first)
        if name == "m":
            self.set_style(params)
        elif name == "A":
            self.y = max(0, self.y - count)
        elif name == "B":
            self.y = min(self.rows - 1, self.y + count)
        elif name == "C":
            self.x = min(self.columns - 1, self.x + count)
        elif name == "D":
            self.x = max(0, min(self.x, self.columns - 1) - count)
        elif name == "G":
            self.x = min(self.columns, count) - 1
        elif name == "J" and first == 0:
            self.erase_line()
            for y in range(self.y + 1, self.rows):
                self.lines[y] = self.blank()
        elif name == "K" and first == 0:
            self.erase_line()
        elif name == "X":
            for x in range(self.x, min(self.columns, self.x + count)):
                self.lines[self.y][x] = (" ", "")
        elif name != "t":
            raise AssertionError(f"an unknown sequence CSI {params}{name}")

    def erase_line(self) -> None:
        for x in range(min(self.x, self.columns), self.columns):
            self.lines[self.y][x] = (" ", "")

    def set_style(self, params: str) -> None:
        """Every style here starts from a reset, so the parameters after it are the whole style."""
        fields = params.split(";")
        if fields[0] in ("", "0"):
            self.style = ";".join(fields[1:])
        else:
            self.style = f"{self.style};{params}".strip(";")

    def show(self) -> str:
        """The scrollback and the screen as lines: the text, then the styles of what isn't plain."""
        out = []
        for line in self.above + self.lines:
            text = "".join(char for char, _ in line).rstrip()
            spans = []
            start = 0
            for x in range(1, self.columns + 1):
                if x == self.columns or line[x][1] != line[start][1]:
                    if line[start][1]:
                        spans.append(f"{start}-{x - 1}:{line[start][1]}")
                    start = x
            out.append(f"{text}    [{' '.join(spans)}]" if spans else text)
        cursor = f"{self.x},{self.y}" if self.cursor_shown else "hidden"
        return "\n".join(out).rstrip() + f"\n(cursor {cursor})"


@dataclass
class Step:
    """Keys to send, or none to only wait, and what has to be on screen before it's compared."""

    keys: bytes = b""
    until: str = ""
    # Whether the screen moves by itself then, so it isn't compared.
    moving: bool = False


@dataclass
class Case:
    example: str
    steps: list[Step] = field(default_factory=list)
    answers: bytes | None = None
    size: tuple[int, int] = (80, 24)
    env: dict[str, str] = field(default_factory=dict)


@dataclass
class Outcome:
    shown: list[str]
    code: int


class Run:
    """A program under a pseudo-terminal of its own."""

    def __init__(self, command: list[str], case: Case) -> None:
        columns, rows = case.size
        # Eleven prompts in a row make Node warn, on the screen, about upstream's resize listeners.
        env = {**os.environ, "NODE_NO_WARNINGS": "1", "TERM": "xterm-256color", "COLORTERM": "truecolor", **case.env}
        for name in ("NO_COLOR", "TMUX", "FORCE_COLOR"):
            env.pop(name, None)
        self.pid, self.master = pty.fork()
        if self.pid == 0:
            time.sleep(0.05)
            os.execvpe(command[0], command, env)
        fcntl.ioctl(self.master, termios.TIOCSWINSZ, struct.pack("HHHH", rows, columns, 0, 0))
        self.before = termios.tcgetattr(self.master)
        self.screen = Screen(columns, rows)
        self.held = b""
        self.ended = False

    def read(self, seconds: float) -> bool:
        """Takes what comes within a while. False when nothing did."""
        if self.ended or not select.select([self.master], [], [], seconds)[0]:
            return False
        try:
            data = os.read(self.master, 65536)
        except OSError:
            data = b""
        self.ended = not data
        self.held = self.screen.feed(self.held + data)
        return bool(data)

    def until(self, text: str, seconds: float) -> None:
        end = time.monotonic() + seconds
        while text not in self.screen.show():
            if self.ended or time.monotonic() > end:
                raise AssertionError(f"no {text!r} on:\n{self.screen.show()}")
            self.read(0.02)

    def settle(self) -> None:
        while self.read(QUIET_S):
            pass

    def finish(self) -> int:
        end = time.monotonic() + RUN_TIMEOUT_S
        while time.monotonic() < end:
            self.read(0.02)
            pid, status = os.waitpid(self.pid, os.WNOHANG)
            if pid:
                while self.read(0.05):
                    pass
                self.pid = 0
                return os.waitstatus_to_exitcode(status)
        return KILLED

    def close(self) -> None:
        if self.pid:
            os.kill(self.pid, signal.SIGKILL)
            os.waitpid(self.pid, 0)
        os.close(self.master)


def on_terminal(command: list[str], case: Case) -> Outcome:
    run = Run(command, case)
    shown = []
    try:
        for step in case.steps:
            if step.keys:
                os.write(run.master, step.keys)
            if step.until:
                run.until(step.until, RUN_TIMEOUT_S)
            if not step.moving:
                run.settle()
                shown.append(run.screen.show())
        code = run.finish()
        shown.append(run.screen.show())
        return Outcome(shown, code)
    finally:
        run.close()


def on_pipe(command: list[str], case: Case) -> Outcome:
    done = subprocess.run(command, input=case.answers, capture_output=True, timeout=RUN_TIMEOUT_S)
    return Outcome([done.stdout.decode(), done.stderr.decode()], done.returncode)


def keys(*each: bytes) -> list[Step]:
    return [Step(key) for key in each]


ENTER = b"\r"
# The first question, answered with a name that doesn't check out, then with one that does.
NAMED = [Step(until="Project name"), *keys(b"My app", ENTER, b"\x15", b"shop-2", ENTER)]
PROMPT_ANSWERS = [*NAMED, *keys(DOWN, DOWN, DOWN, DOWN, ENTER), *keys(b" ", DOWN, b" ", b" ", ENTER)]
WORKED = [Step(b"y", until="Installed 20 packages", moving=True)]
PROMPTS_ANSWERS = [
    *NAMED, *keys(b"l", ENTER),
    Step(b"y", until="? Use TypeScript?"), Step(b"n"), *keys(DOWN, ENTER),
    Step(ENTER, until="? Database name"),
    Step(ENTER, until="? Deploy now?"),
    Step(b"y", until="Done. Next", moving=True),
]
# Each question refused once first: nothing checked, then a name that doesn't check out.
DEPLOY_PROJECT = [Step(until="tui-docs"), *keys(DOWN, DOWN, DOWN, DOWN, ENTER)]
DEPLOY_ENVIRONMENTS = keys(ENTER, b" ", DOWN, DOWN, b" ", ENTER)
DEPLOY_NAME = keys(b"My app", ENTER, b"\x15", b"shop-2", ENTER)
DEPLOY_ANSWERS = [*DEPLOY_PROJECT, *DEPLOY_ENVIRONMENTS, *DEPLOY_NAME]
PIPED_PROMPT = b"my-shop\n2\nlint, types\ny\n"
PIPED_PROMPTS = b"\nLibrary\nyes\n\n3\ny\norders\nno\n"

CASES = {
    "prompt answered by hand": Case("prompt", [*PROMPT_ANSWERS, *WORKED]),
    "prompt answered with its defaults": Case(
        "prompt", [Step(until="Project name"), *keys(ENTER, ENTER, ENTER), Step(ENTER, until="Installed 20", moving=True)]),
    "prompt on a small terminal": Case("prompt", [*PROMPT_ANSWERS, *WORKED], size=(30, 6)),
    "prompt on a dumb terminal": Case(
        "prompt", [Step(until="? Project name"), *keys(b"a", ENTER, DOWN, ENTER, b" ", ENTER, b"y"),
                   Step(ENTER, until="Installed 20", moving=True)], env={"TERM": "dumb"}),
    "prompt without installing": Case("prompt", [*PROMPT_ANSWERS, Step(b"n", until="Done.", moving=True)]),
    "prompt canceled at its first question": Case("prompt", [Step(until="Project name"), Step(b"abc"), Step(b"\x03")]),
    "prompt canceled at its list": Case("prompt", [*NAMED, Step(DOWN), Step(ESCAPE_CODE)]),
    "prompt canceled at its checks": Case("prompt", [*NAMED, *keys(ENTER, ESCAPE_CODE)]),
    "prompt canceled at its confirm": Case("prompt", [*PROMPT_ANSWERS, Step(b"\x03")]),
    "prompt interrupted while it copies": Case(
        "prompt", [*PROMPT_ANSWERS, Step(b"y", until="Copying", moving=True), Step(b"\x03", moving=True)]),
    "prompt with piped answers": Case("prompt", answers=PIPED_PROMPT),
    "prompt with piped answers it refuses": Case(
        "prompt", answers=b"My App\r\nmy-app\r\nnone\r\nAPI\r\n1 9\r\n1 3\r\nmaybe\r\nNO\r\n"),
    "prompt with empty piped lines": Case("prompt", answers=b"\n\n\n\n"),
    "prompt with a last line without a break": Case("prompt", answers=b"a\nb\napp\n\nn"),
    "prompt with too few piped answers": Case("prompt", answers=b"my-shop\n2\n"),
    "prompt with hostile piped answers": Case("prompt", answers=b"\x1b[2J\x9b\xff\n\na\x1b]0;x\x07\n1\n1,1\nn\n"),
    "prompts answered by hand": Case("prompts", PROMPTS_ANSWERS),
    "prompts answered by its script": Case("prompts", [Step(until="Done. Next", moving=True)]),
    "prompts canceled at its second list": Case(
        "prompts", [*NAMED, Step(ENTER), Step(b"n", until="? Use TypeScript?"), Step(b"y"), Step(b"\x03")]),
    "prompts with piped answers": Case("prompts", answers=PIPED_PROMPTS),
    "deploy answered by hand": Case("deploy", [*DEPLOY_ANSWERS, Step(b"x"), Step(b"y", until="Ready in", moving=True)]),
    "deploy answered with its defaults": Case(
        "deploy", [Step(until="tui-docs"), *keys(ENTER, b" ", ENTER, ENTER), Step(ENTER, until="Ready in", moving=True)]),
    "deploy on a small terminal": Case(
        "deploy", [*DEPLOY_ANSWERS, Step(b"y", until="Ready in", moving=True)], size=(36, 12)),
    "deploy answered in bursts": Case(
        "deploy", [Step(until="tui-docs"), *keys(DOWN + ENTER, ENTER, DOWN + b" ", b" ", ENTER, b"next", ENTER, b"yy"),
                   Step(b"Y", until="Ready in", moving=True)]),
    "deploy refused at its confirm": Case("deploy", [*DEPLOY_ANSWERS, Step(b"N")]),
    "deploy canceled at its first question": Case("deploy", [Step(until="tui-docs"), Step(DOWN), Step(ESCAPE_CODE)]),
    "deploy canceled at its checks": Case("deploy", [*DEPLOY_PROJECT, Step(b" "), Step(b"\x03")]),
    "deploy canceled at its name": Case("deploy", [*DEPLOY_PROJECT, *DEPLOY_ENVIRONMENTS, Step(b"abc"), Step(b"\x03")]),
    "deploy canceled at its confirm": Case("deploy", [*DEPLOY_ANSWERS, Step(ESCAPE_CODE)]),
}


def compare(want: Outcome, got: Outcome) -> list[str]:
    out = []
    for index, (theirs, ours) in enumerate(zip(want.shown, got.shown, strict=True)):
        if theirs != ours:
            lines = difflib.unified_diff(theirs.splitlines(), ours.splitlines(), "upstream", "btui", lineterm="")
            out.append(f"step {index} differs:\n" + "\n".join(lines))
    if want.code != got.code:
        out.append(f"upstream exits with {want.code}, btui with {got.code}")
    return out


def run_case(case: Case, upstream: Path, programs: dict[str, Path]) -> list[str]:
    run = on_terminal if case.answers is None else on_pipe
    commands = (["node", str(upstream / "examples" / f"{case.example}.ts")], [str(programs[case.example])])
    try:
        with concurrent.futures.ThreadPoolExecutor(len(commands)) as pool:
            want, got = pool.map(lambda command: run(command, case), commands)
    except (AssertionError, OSError, subprocess.TimeoutExpired):
        return [traceback.format_exc(limit=-2)]
    return compare(want, got)


def build(folder: Path) -> dict[str, Path]:
    programs = {}
    for name in EXAMPLES:
        programs[name] = folder / name
        done = subprocess.run(
            [harness.blood(), "build", f"examples.{name}.main", "-o", str(programs[name])], cwd=harness.ROOT,
            env={**os.environ, "BLOOD_TOOLCHAIN": harness.TOOLCHAIN}, capture_output=True, text=True, timeout=BUILD_TIMEOUT_S)
        if done.returncode != 0:
            raise SystemExit(f"building {name} failed:\n{done.stdout}{done.stderr}")
    return programs


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("cases", nargs="*", help="the cases to run: every one unless given")
    parser.add_argument("--upstream", type=Path, default=harness.ROOT / ".upstream")
    args = parser.parse_args()
    unknown = [name for name in args.cases if name not in CASES]
    if unknown:
        parser.error(f"no such case: {', '.join(unknown)}")
    names = args.cases or list(CASES)
    with tempfile.TemporaryDirectory(prefix="btui-prompt-") as folder:
        programs = build(Path(folder))
        with concurrent.futures.ThreadPoolExecutor(JOBS) as pool:
            found = list(pool.map(lambda name: run_case(CASES[name], args.upstream.resolve(), programs), names))
    for name, problems in zip(names, found):
        print(f"{'FAIL' if problems else 'ok  '} {name}")
        for problem in problems:
            print(problem)
    failed = sum(bool(problems) for problems in found)
    print(f"{len(names) - failed} passed, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
