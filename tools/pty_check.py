#!/usr/bin/env python3
"""Runs the programs in tools/harness under pseudo-terminals of its own, and checks what a real
terminal sees: the modes taken and given back, termios, signals, stops, resizes, and slow or closed
terminals. live.blood is a bare terminal, app.blood an app, and prompt.blood asks questions. A case
named as an upstream test ports it, and parity/run_notes.tsv and prompt_notes.tsv list those.

usage: tools/pty_check.py [case ...]
"""

import argparse
import concurrent.futures
import fcntl
import json
import os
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
from pathlib import Path
from typing import Callable, NoReturn

import harness

JOBS = 8
CASE_TIMEOUT_S = 25
PATIENCE_S = 6.0
SETTLE_S = 0.3
IDLE_S = 3.0
# A 3 second idle run costs only its startup. A spinning wait would cost seconds.
IDLE_CPU_S = 0.1
COLUMNS, ROWS = 80, 24
# tools/parity.py looks up here what a real terminal has shown to work.
RESULTS = Path(__file__).resolve().parent.parent / ".cache" / "pty.json"

ENTER = b"\x1b[?1049h\x1b[?2004h\x1b[>1u\x1b[H\x1b[2J"
LEAVE = b"\x1b[0m\x1b[?25h\x1b[<u\x1b[?1007l\x1b[?2004l\x1b[?1049l"
SYNC_END = b"\x1b[?2026l"
MOUSE_ENTER = ENTER + b"\x1b[?1004h\x1b[?1007l\x1b[?1003h\x1b[?1006h"
MOUSE_GIVEN_BACK = b"\x1b[?1004l\x1b[?1006l\x1b[?1003l\x1b[?1000l"
MOUSE_LEAVE = SYNC_END + MOUSE_GIVEN_BACK + LEAVE
INLINE_ENTER = b"\x1b[?2004h\x1b[>1u"
INLINE_LEAVE = SYNC_END + b"\x1b[0m\x1b[?25h\x1b[<u\x1b[?2004l"
EVENTS_ENTER = ENTER + b"\x1b[<u\x1b[>27u\x1b[?1004h\x1b[?1007h"
EVENTS_LEAVE = SYNC_END + b"\x1b[?1004l" + LEAVE
ASK_PIXELS = b"\x1b[14t\x1b[16t"
PASTE_ON, PASTE_OFF = b"\x1b[?2004h", b"\x1b[?2004l"
CURSOR_DEFAULT = b"\x1b[0 q"

EXIT_CODES = {"SIGHUP": 129, "SIGINT": 130, "SIGQUIT": 131, "SIGTERM": 143}
NORMAL_CODE, CLOSED_CODE, FAIL_CODE, TRAP_CODE = 7, 9, 1, 101
FRAME_LINES = 20000

CASES: dict[str, Callable[[str], None]] = {}
APPS: list[int] = []


def case(name: str) -> Callable[[Callable[[str], None]], Callable[[str], None]]:
    def add(run: Callable[[str], None]) -> Callable[[str], None]:
        CASES[name] = run
        return run

    return add


def check(holds: bool, what: str) -> None:
    if not holds:
        raise AssertionError(what)


class App:
    """The program in a session of its own, as a shell's job in the foreground."""

    def __init__(self, program: str, *modes: str, term: str = "xterm-256color",
                 stdin: int | None = None, stdout: int | None = None, orphan: bool = False,
                 size: tuple[int, int] = (COLUMNS, ROWS)) -> None:
        self.orphan = orphan
        self.master, self.slave = os.openpty()
        self.set_size(*size)
        self.before = termios.tcgetattr(self.slave)
        self.out = b""
        self.status: dict[str, float] | None = None
        pid_read, pid_write = os.pipe()
        self.status_read, status_write = os.pipe()
        # The leader lives until this process ends: macOS takes the terminal away when it exits.
        hold, self.hold = os.pipe()
        if os.fork() == 0:
            os.close(self.hold)
            self.lead([program, *modes], {**os.environ, "TERM": term}, stdin, stdout, pid_write, status_write, hold)
        os.close(hold)
        os.close(pid_write)
        os.close(status_write)
        self.pid = int(os.read(pid_read, 32))
        APPS.append(self.pid)
        os.close(pid_read)

    def lead(self, command: list[str], env: dict[str, str], stdin: int | None, stdout: int | None,
             pid_write: int, status_write: int, hold: int) -> NoReturn:
        # An orphaned process group: its leader has no parent in its session, so the system drops a
        # stop asked for by a key or SIGTSTP.
        if not self.orphan:
            os.setsid()
            fcntl.ioctl(self.slave, termios.TIOCSCTTY, 0)
        signal.signal(signal.SIGHUP, signal.SIG_IGN)
        signal.signal(signal.SIGTTOU, signal.SIG_IGN)
        child = os.fork()
        if child == 0:
            if self.orphan:
                os.setsid()
                fcntl.ioctl(self.slave, termios.TIOCSCTTY, 0)
            else:
                os.setpgid(0, 0)
            os.tcsetpgrp(self.slave, os.getpid())
            signal.signal(signal.SIGHUP, signal.SIG_DFL)
            signal.signal(signal.SIGTTOU, signal.SIG_DFL)
            os.dup2(self.slave if stdin is None else stdin, 0)
            os.dup2(self.slave if stdout is None else stdout, 1)
            os.dup2(self.slave, 2)
            os.closerange(3, 64)
            os.execve(command[0], command, env)
        os.write(pid_write, str(child).encode())
        for fd in range(3, 64):
            if fd not in (pid_write, status_write, hold):
                try:
                    os.close(fd)
                except OSError:
                    pass
        os.close(pid_write)
        _, status, usage = os.wait4(child, 0)
        code = os.waitstatus_to_exitcode(status)
        os.write(status_write, json.dumps({"code": code, "cpu": usage.ru_utime + usage.ru_stime}).encode())
        os.read(hold, 1)
        os._exit(0)

    def set_size(self, columns: int, rows: int) -> None:
        fcntl.ioctl(self.master, termios.TIOCSWINSZ, struct.pack("HHHH", rows, columns, 0, 0))

    def pump(self, seconds: float, chunk: int = 65536) -> None:
        """Reads what the program writes for a while."""
        end = time.monotonic() + seconds
        while (left := end - time.monotonic()) > 0:
            if select.select([self.master], [], [], left)[0]:
                self.out += os.read(self.master, chunk)

    def until(self, marker: bytes, since: int = 0) -> int:
        """Reads until `marker` comes after `since`, and says where it ends."""
        end = time.monotonic() + PATIENCE_S
        while (at := self.out.find(marker, since)) < 0:
            check(time.monotonic() < end, f"no {marker!r} in {self.out[since:][-600:]!r}")
            self.pump(0.01)
        return at + len(marker)

    def ready(self) -> "App":
        self.until(b"READY")
        self.until(b"\n", self.out.index(b"READY"))
        return self

    def send(self, data: bytes) -> None:
        os.write(self.master, data)

    def ask(self, data: bytes, answer: bytes) -> int:
        since = len(self.out)
        self.send(data)
        return self.until(answer, since)

    def signal(self, name: str) -> None:
        os.kill(self.pid, getattr(signal, name))

    def state(self) -> str:
        return subprocess.run(["ps", "-o", "stat=", "-p", str(self.pid)], capture_output=True, text=True).stdout.strip()

    def until_stopped(self) -> None:
        end = time.monotonic() + PATIENCE_S
        while not self.state().startswith("T"):
            check(time.monotonic() < end, f"not stopped: {self.state()!r}")
            self.pump(0.02)
        self.pump(0.05)

    def finish(self, read: bool = True) -> int:
        """Waits for the program to end. Its exit code."""
        end = time.monotonic() + PATIENCE_S
        while not select.select([self.status_read], [], [], 0)[0]:
            if time.monotonic() > end:
                os.kill(self.pid, signal.SIGKILL)
                raise AssertionError(f"still running ({self.state()}): {self.out[-600:]!r}")
            if read:
                self.pump(0.01)
            else:
                time.sleep(0.01)
        self.status = json.loads(os.read(self.status_read, 256))
        if read:
            self.pump(0.05)
        return int(self.status["code"])

    def is_raw(self) -> bool:
        now = termios.tcgetattr(self.slave)
        local = termios.ICANON | termios.ECHO | termios.ISIG | termios.IEXTEN
        return now[3] & local == 0 and now[0] & (termios.ICRNL | termios.IXON) == 0 and now[1] == self.before[1]

    def check_raw(self) -> None:
        check(self.is_raw(), f"not raw: {termios.tcgetattr(self.slave)}")

    def check_cooked(self) -> None:
        now = termios.tcgetattr(self.slave)
        check(now == self.before, f"termios changed: {self.before} became {now}")


def modes_case(name: str, modes: list[str], enter: bytes, leave: bytes) -> None:
    @case(name)
    def run(program: str) -> None:
        app = App(program, *modes).ready()
        check(app.out.startswith(enter + ASK_PIXELS + b"READY 80x24"), f"entered with {app.out!r}")
        app.check_raw()
        # Raw mode gives these as keys, never as signals or line editing.
        app.ask(b"\x1a", b"KEY char 7a")
        app.ask(b"\x03", b"KEY char 63")
        app.send(b"q")
        check(app.finish() == NORMAL_CODE, f"exit code {app.status}")
        check(app.out.endswith(leave), f"left with {app.out[-200:]!r}")
        check(app.out.count(leave) == 1, "given back twice")
        app.check_cooked()


modes_case("normal exit", [], ENTER + b"\x1b[?1007h", SYNC_END + LEAVE)
modes_case("normal exit with the mouse", ["mouse"], MOUSE_ENTER, MOUSE_LEAVE)
modes_case("normal exit inline", ["inline"], INLINE_ENTER, INLINE_LEAVE)
modes_case("normal exit with key events", ["events"], EVENTS_ENTER, EVENTS_LEAVE)


def ending_case(name: str, key: bytes, code: int, message: bytes) -> None:
    @case(name)
    def run(program: str) -> None:
        for modes, leave in ((["mouse"], MOUSE_LEAVE), (["inline"], INLINE_LEAVE)):
            app = App(program, *modes).ready()
            app.send(key)
            check(app.finish() == code, f"exit code {app.status}: {app.out!r}")
            check(leave in app.out, f"left with {app.out!r}")
            check(message in app.out, f"no {message!r} in {app.out!r}")
            app.check_cooked()


ending_case("an uncaught failure", b"f", FAIL_CODE, b"blood failure")
ending_case("a trap", b"t", TRAP_CODE, b"blood trap")


@case("a trap after the mouse and cursor changed")
def trap_after_changes(program: str) -> None:
    app = App(program).ready()
    app.ask(b"m", b"\x1b[?1000h")
    app.ask(b"s", b"KEY char 73")
    since = app.ask(b"a", b"KEY char 61")
    app.send(b"t")
    check(app.finish() == TRAP_CODE, f"exit code {app.status}")
    left = app.out[since:]
    for given in (CURSOR_DEFAULT, MOUSE_GIVEN_BACK, LEAVE):
        check(given in left, f"no {given!r} in {left!r}")
    app.check_cooked()


def signal_case(name: str, code: int) -> None:
    @case(f"{name} ends the app with {code}")
    def run(program: str) -> None:
        for modes, leave in ((["mouse"], MOUSE_LEAVE), (["inline"], INLINE_LEAVE)):
            app = App(program, *modes).ready()
            app.signal(name)
            check(app.finish() == code, f"exit code {app.status}: {app.out!r}")
            clean = app.out.find(f"CLEAN {'SignalName.' + name[3:].title()}".encode())
            check(0 <= app.out.find(leave) < clean, f"cleanup before the terminal is back: {app.out!r}")
            check(app.out.count(leave) == 1, "given back twice")
            app.check_cooked()


for signal_name, exit_code in EXIT_CODES.items():
    signal_case(signal_name, exit_code)


def stop_and_continue(app: App, stop: Callable[[], None], leave: bytes, enter: bytes, size: tuple[int, int]) -> None:
    since = len(app.out)
    stop()
    app.until(leave, since)
    app.until_stopped()
    app.check_cooked()
    stopped = len(app.out)
    app.set_size(*size)
    app.signal("SIGCONT")
    app.until(b"RESUMED %dx%d" % size, stopped)
    check(app.out.count(enter, stopped) == 1, f"took it back with {app.out[stopped:]!r}")
    app.check_raw()
    app.ask(b"a", b"KEY char 61")


@case("a suspend asked for by a key")
def suspend_by_key(program: str) -> None:
    app = App(program, "mouse").ready()
    stop_and_continue(app, lambda: app.send(b"z"), MOUSE_LEAVE, MOUSE_ENTER, (100, 30))
    stop_and_continue(app, lambda: app.send(b"z"), MOUSE_LEAVE, MOUSE_ENTER, (70, 20))
    app.signal("SIGTERM")
    check(app.finish() == EXIT_CODES["SIGTERM"], f"exit code {app.status}")
    check(MOUSE_LEAVE in app.out[-200:], "given back after the signal")
    app.check_cooked()


@case("SIGTSTP and SIGCONT from outside")
def suspend_from_outside(program: str) -> None:
    app = App(program, "inline").ready()
    for size in ((100, 30), (100, 30), (60, 10)):
        stop_and_continue(app, lambda: app.signal("SIGTSTP"), INLINE_LEAVE, INLINE_ENTER, size)
    app.send(b"t")
    check(app.finish() == TRAP_CODE, f"exit code {app.status}")
    app.check_cooked()


@case("a suspend after the mouse was turned on")
def suspend_after_mouse(program: str) -> None:
    app = App(program).ready()
    app.ask(b"m", b"\x1b[?1000h")
    since = len(app.out)
    app.send(b"z")
    app.until(LEAVE, since)
    check(MOUSE_GIVEN_BACK in app.out[since:], f"stopped with {app.out[since:]!r}")
    app.until_stopped()
    since = len(app.out)
    app.signal("SIGCONT")
    app.until(b"RESUMED", since)
    check(b"\x1b[?1000h" in app.out[since:], "the mouse is taken again")
    app.send(b"q")
    check(app.finish() == NORMAL_CODE, f"exit code {app.status}")


@case("a resize, and the answers about pixels")
def resize(program: str) -> None:
    app = App(program).ready()
    app.set_size(100, 30)
    since = app.until(b"RESIZED 100x30")
    check(app.out.count(ASK_PIXELS) == 2, "asks for the pixels again")
    app.ask(b"\x1b[6;20;10t", b"PIXELS")
    app.set_size(90, 31)
    app.until(b"RESIZED 90x31")
    app.pump(SETTLE_S)
    check(b"KEY" not in app.out[since:], "an answer became a key")
    app.send(b"q")
    check(app.finish() == NORMAL_CODE, f"exit code {app.status}")


@case("a paste, a character and an Esc split across reads")
def split_input(program: str) -> None:
    app = App(program).ready()
    since = len(app.out)
    for piece in (b"\x1b[200~one\r", b"two\x1b[A\x1b[20", b"1~"):
        app.send(piece)
        app.pump(0.05)
    app.until(b"KEY paste " + b"one\rtwo\x1b[A".hex().encode() + b"\r\n", since)
    for piece in ("👋".encode()[:2], "👋".encode()[2:]):
        app.send(piece)
        app.pump(0.05)
    app.until(b"KEY char f09f918b\r\n", since)
    app.ask(b"\x1b", b"KEY escape")
    app.send(b"\x1b")
    app.send(b"[A")
    app.until(b"KEY up", since)
    check(app.out[since:].count(b"KEY") == 4, f"keys: {app.out[since:]!r}")
    app.send(b"q")
    check(app.finish() == NORMAL_CODE, f"exit code {app.status}")


@case("a wake from another thread")
def wake(program: str) -> None:
    app = App(program).ready()
    app.ask(b"w", b"WOKEN")
    app.ask(b"w", b"WOKEN")
    check(b"NOT WOKEN" not in app.out, "the wait ended for something else")
    app.send(b"q")
    check(app.finish() == NORMAL_CODE, f"exit code {app.status}")


@case("a slow terminal gets every byte of a frame")
def slow_terminal(program: str) -> None:
    app = App(program).ready()
    since = len(app.out)
    app.send(b"b")
    time.sleep(SETTLE_S)
    for _ in range(40):
        app.pump(0.005, 700)
        time.sleep(0.005)
    app.until(b"DRAWN", since)
    # macOS repeats the CR of a newline when its buffer fills between the CR and the LF.
    lines = [int(n) for n in re.findall(rb"line (\d+) of the frame\r+\n", app.out[since:])]
    check(lines == list(range(FRAME_LINES)), f"{len(lines)} whole lines of {FRAME_LINES}")
    app.send(b"q")
    check(app.finish() == NORMAL_CODE, f"exit code {app.status}")


@case("a signal ends an app whose terminal is stopped")
def signal_while_blocked(program: str) -> None:
    app = App(program, "quiet").ready()
    app.send(b"b")
    time.sleep(SETTLE_S)
    started = time.monotonic()
    app.signal("SIGTERM")
    code = app.finish(read=False)
    check(code == EXIT_CODES["SIGTERM"], f"exit code {app.status}")
    check(time.monotonic() - started < 2.0, "took too long to end")
    check(app.status is not None and app.status["cpu"] < IDLE_CPU_S * 2, f"spun while blocked: {app.status}")
    app.check_cooked()


@case("a stop in the middle of a frame")
def stop_while_blocked(program: str) -> None:
    app = App(program).ready()
    app.send(b"b")
    time.sleep(SETTLE_S)
    app.signal("SIGTSTP")
    app.until_stopped()
    app.check_cooked()
    since = len(app.out)
    app.signal("SIGCONT")
    app.until(b"RESUMED", since)
    check(ENTER in app.out[since:], "takes the terminal again")
    check(b"of the frame" not in app.out[app.out.index(ENTER, since) :], "the old frame went to the new screen")
    app.check_raw()
    app.send(b"q")
    check(app.finish() == NORMAL_CODE, f"exit code {app.status}")
    app.check_cooked()


@case("a terminal that closes ends the app")
def closed_terminal(program: str) -> None:
    for busy in (b"", b"b"):
        app = App(program).ready()
        if busy:
            app.send(busy)
            time.sleep(SETTLE_S)
        os.close(app.slave)
        os.close(app.master)
        code = app.finish(read=False)
        check(code in (CLOSED_CODE, EXIT_CODES["SIGHUP"]), f"exit code {app.status}")
        check(app.status is not None and app.status["cpu"] < IDLE_CPU_S * 2, f"spun: {app.status}")


@case("an idle wait uses no CPU")
def idle(program: str) -> None:
    app = App(program, "mouse").ready()
    app.pump(IDLE_S)
    app.send(b"q")
    check(app.finish() == NORMAL_CODE, f"exit code {app.status}")
    check(app.status is not None and app.status["cpu"] < IDLE_CPU_S, f"CPU used: {app.status}")
    print(f"idle for {IDLE_S:g} s: {app.status['cpu'] * 1000:.0f} ms of CPU, startup included")


@case("piped input: keys, its end, and resizes after it")
def piped_input(program: str) -> None:
    read_end, write_end = os.pipe()
    app = App(program, stdin=read_end).ready()
    os.close(read_end)
    os.write(write_end, b"a")
    app.until(b"KEY char 61")
    os.close(write_end)
    app.until(b"ENDED")
    app.set_size(100, 30)
    app.until(b"RESIZED 100x30")
    app.pump(IDLE_S)
    app.signal("SIGINT")
    check(app.finish() == EXIT_CODES["SIGINT"], f"exit code {app.status}")
    check(app.out.count(b"ENDED") == 1, "says the end once")
    check(app.status is not None and app.status["cpu"] < IDLE_CPU_S, f"CPU used: {app.status}")
    app.check_cooked()


def read_all(fd: int) -> bytes:
    data = b""
    while chunk := os.read(fd, 65536):
        data += chunk
    os.close(fd)
    return data


@case("piped output is plain, and pastes are framed on the input's terminal")
def piped_output(program: str) -> None:
    for key, code in ((b"q", NORMAL_CODE), (b"t", TRAP_CODE)):
        read_end, write_end = os.pipe()
        app = App(program, "mouse", stdout=write_end)
        os.close(write_end)
        app.until(PASTE_ON)
        app.pump(0.1)
        app.check_raw()
        app.send(key)
        check(app.finish() == code, f"exit code {app.status}")
        drawn = read_all(read_end)
        check(drawn.startswith(b"READY 80x24") and b"\x1b" not in drawn, f"drew {drawn!r}")
        check(app.out.startswith(PASTE_ON) and PASTE_OFF in app.out, f"the terminal got {app.out!r}")
        app.check_cooked()


@case("a dumb terminal gets no escapes but the paste framing")
def dumb_terminal(program: str) -> None:
    app = App(program, "mouse", term="dumb").ready()
    app.check_raw()
    app.send(b"q")
    check(app.finish() == NORMAL_CODE, f"exit code {app.status}")
    drawn = app.out.replace(PASTE_ON, b"").replace(PASTE_OFF, b"")
    check(b"\x1b" not in drawn, f"drew {drawn!r}")
    app.check_cooked()


@case("an app on stderr leaves stdout to another program")
def on_stderr(program: str) -> None:
    read_end, write_end = os.pipe()
    app = App(program, "stderr", stdout=write_end).ready()
    os.close(write_end)
    app.send(b"q")
    check(app.finish() == NORMAL_CODE, f"exit code {app.status}")
    check(read_all(read_end) == b"", "wrote to stdout")
    check(app.out.startswith(ENTER) and app.out.endswith(LEAVE), f"drew {app.out!r}")
    app.check_cooked()


@case("an app on a descriptor of its own leaves stdin and stdout alone")
def on_files(program: str) -> None:
    for key, code in ((b"q", NORMAL_CODE), (b"t", TRAP_CODE)):
        input_read, input_write = os.pipe()
        output_read, output_write = os.pipe()
        os.write(input_write, b"left alone")
        app = App(program, "files", stdin=input_read, stdout=output_write).ready()
        os.close(output_write)
        app.check_raw()
        app.send(b"a")
        app.until(b"KEY char 61")
        app.send(key)
        check(app.finish() == code, f"exit code {app.status}")
        check(read_all(output_read) == b"", "wrote to stdout")
        os.close(input_write)
        check(read_all(input_read) == b"left alone", "read stdin")
        check(app.out.startswith(ENTER) and LEAVE in app.out, f"drew {app.out!r}")
        app.check_cooked()


# Upstream's cases, by their titles, on tools/harness/app.blood.

FULL_OR_INLINE = (("fullscreen", [], MOUSE_ENTER, MOUSE_LEAVE), ("inline", ["inline"], INLINE_ENTER, INLINE_LEAVE))
KEYS_COUNTED = re.compile(rb"KEY (\d+)")
FRAME_START = b"\x1b[?2026h"
EXIT_CALL_CODE = 7


def app_program(program: str) -> str:
    return str(Path(program).with_name("app"))


def app_case(title: str) -> Callable[[Callable[[str], None]], Callable[[str], None]]:
    """A case of the app, which is built next to the bare terminal's program."""

    def add(run: Callable[[str], None]) -> Callable[[str], None]:
        return case(title)(lambda program: run(app_program(program)))

    return add


def check_ended(app: App, code: int, leave: bytes) -> None:
    check(app.finish() == code, f"exit code {app.status}: {app.out!r}")
    check(leave in app.out, f"left with {app.out!r}")


def next_ready(app: App, since: int) -> None:
    app.until(b"READY", since)
    app.pump(0.05)


def stop_app(app: App, leave: bytes, key: bytes = b"") -> None:
    since = len(app.out)
    if key:
        app.send(key)
    else:
        app.signal("SIGTSTP")
    app.until(leave, since)
    app.until_stopped()


def continue_app(app: App, enter: bytes) -> int:
    since = len(app.out)
    app.signal("SIGCONT")
    app.until(enter, since)
    next_ready(app, since)
    return since


def signal_app_case(name: str, code: int, screen: str, modes: list[str], leave: bytes) -> None:
    @app_case(f"{name} puts the {screen} terminal back and exits {code}")
    def run(program: str) -> None:
        app = App(program, *modes)
        next_ready(app, 0)
        app.signal(name)
        check_ended(app, code, leave)
        full = screen == "fullscreen"
        check((b"\x1b[?1049l" in app.out) == full, "the alternate screen")
        check((b"\x1b[?1003h" in app.out) == full, "the mouse")
        app.check_cooked()


def cleanup_case(hook: str, name: str, screen: str, modes: list[str], leave: bytes) -> None:
    article = "an async" if hook == "async" else "a sync"

    @app_case(f"{article} cleanup runs on {name} after the {screen} terminal is back")
    def run(program: str) -> None:
        app = App(program, hook, *modes)
        next_ready(app, 0)
        app.signal(name)
        check_ended(app, EXIT_CODES[name], leave)
        after = app.out[app.out.index(leave) + len(leave) :].replace(b"\r", b"")
        check(after == f"CLEANSTART {name}\nCLEAN {name}\n".encode(), f"after the terminal is back: {after!r}")
        app.check_cooked()


def ending_app_cases(screen: str, modes: list[str], leave: bytes) -> None:
    @app_case(f"keyboard Ctrl+C puts the {screen} terminal back and exits 130")
    def interrupted(program: str) -> None:
        app = App(program, *modes)
        next_ready(app, 0)
        app.send(b"\x03")
        check_ended(app, EXIT_CODES["SIGINT"], leave)
        app.check_cooked()

    # A trap is Blood's uncaught exception, and has an exit code of its own.
    @app_case(f"an uncaught exception puts the {screen} terminal back and exits 1")
    def trapped(program: str) -> None:
        app = App(program, "trap", *modes)
        check_ended(app, TRAP_CODE, leave)
        check(b"READY" in app.out and b"blood trap" in app.out, f"said {app.out!r}")
        app.check_cooked()

    @app_case(f"process.exit puts the {screen} terminal back and keeps its code")
    def exited(program: str) -> None:
        app = App(program, "exit", *modes)
        check_ended(app, EXIT_CALL_CODE, leave)
        app.check_cooked()


def suspend_app_cases(screen: str, modes: list[str], enter: bytes, leave: bytes) -> None:
    for name, key in (("Ctrl+Z", b"\x1a"), ("SIGTSTP", b"")):

        @app_case(f"{name} suspends a {screen} app and SIGCONT takes the terminal again")
        def suspended(program: str, key: bytes = key) -> None:
            app = App(program, *modes)
            next_ready(app, 0)
            stop_app(app, leave, key)
            app.check_cooked()
            continue_app(app, enter)
            app.check_raw()
            app.signal("SIGTERM")
            check_ended(app, EXIT_CODES["SIGTERM"], leave)
            app.check_cooked()

    @app_case(f"Ctrl+Z draws the {screen} app again when the process can't be stopped")
    def not_stopped(program: str) -> None:
        app = App(program, *modes, orphan=True)
        next_ready(app, 0)
        since = len(app.out)
        app.send(b"\x1a")
        app.until(leave, since)
        next_ready(app, app.until(enter, since))
        check(not app.state().startswith("T"), f"stopped: {app.state()!r}")
        app.check_raw()
        app.signal("SIGTERM")
        check_ended(app, EXIT_CODES["SIGTERM"], leave)

    @app_case(f"one key is handled once after three suspend/resume cycles in an {screen} app")
    def one_key(program: str) -> None:
        app = App(program, *modes)
        next_ready(app, 0)
        for _ in range(3):
            stop_app(app, leave)
            continue_app(app, enter)
        app.send(b"x")
        app.pump(SETTLE_S)
        check(KEYS_COUNTED.findall(app.out) == [b"1"], f"keys in {app.out!r}")
        app.signal("SIGTERM")
        check_ended(app, EXIT_CODES["SIGTERM"], leave)

    @app_case(f"a resize while suspended is replayed when the {screen} app resumes")
    def resized(program: str) -> None:
        app = App(program, *modes)
        next_ready(app, 0)
        stop_app(app, leave, b"\x1a")
        app.set_size(100, 30)
        since = continue_app(app, enter)
        shown = re.findall(rb"size=(\d+x\d+)", app.out[since:])
        check(shown[-1] == (b"100x3" if modes else b"100x30"), f"drawn at {shown}")
        app.signal("SIGTERM")
        check_ended(app, EXIT_CODES["SIGTERM"], leave)


for screen_name, screen_modes, screen_enter, screen_leave in FULL_OR_INLINE:
    for signal_name, exit_code in EXIT_CODES.items():
        signal_app_case(signal_name, exit_code, screen_name, screen_modes, screen_leave)
    for signal_name in ("SIGHUP", "SIGTERM"):
        for hook_name in ("sync", "async"):
            cleanup_case(hook_name, signal_name, screen_name, screen_modes, screen_leave)
    ending_app_cases(screen_name, screen_modes, screen_leave)
    suspend_app_cases(screen_name, screen_modes, screen_enter, screen_leave)


@app_case("an async cleanup stops a running loop before the terminal is restored")
def cleanup_stops_loop(program: str) -> None:
    app = App(program, "async", "animate")
    next_ready(app, 0)
    app.pump(SETTLE_S)
    app.signal("SIGHUP")
    check_ended(app, EXIT_CODES["SIGHUP"], MOUSE_LEAVE)
    before, _, after = app.out.partition(MOUSE_LEAVE)
    check(before.count(FRAME_START) > 1, "the loop was running before the signal")
    check(after.replace(b"\r", b"") == b"CLEANSTART SIGHUP\nCLEAN SIGHUP\n", f"after it: {after!r}")


@app_case("a cleanup still runs on a signal after a suspend and resume")
def cleanup_after_suspend(program: str) -> None:
    app = App(program, "sync")
    next_ready(app, 0)
    stop_app(app, MOUSE_LEAVE)
    since = continue_app(app, MOUSE_ENTER)
    app.signal("SIGHUP")
    check_ended(app, EXIT_CODES["SIGHUP"], MOUSE_LEAVE)
    check(app.out.index(MOUSE_LEAVE, since) < app.out.index(b"CLEAN SIGHUP", since), f"wrote {app.out[since:]!r}")


@app_case("a second signal ends a cleanup that hangs")
def second_signal(program: str) -> None:
    app = App(program, "async")
    next_ready(app, 0)
    app.signal("SIGHUP")
    app.until(b"CLEANSTART SIGHUP")
    app.signal("SIGTERM")
    check_ended(app, -signal.SIGTERM, MOUSE_LEAVE)
    check(b"CLEAN SIGHUP" not in app.out, "the cleanup went on")


@app_case("a fullscreen app redirected to a file writes its last frame there")
def redirected(program: str) -> None:
    with tempfile.TemporaryFile() as saved, open(os.devnull, "rb") as nothing:
        done = subprocess.run([program, "stop"], stdin=nothing, stdout=saved, stderr=subprocess.PIPE, timeout=PATIENCE_S)
        saved.seek(0)
        drawn = saved.read()
    check(done.returncode == 0, f"exit code {done.returncode}: {done.stderr!r}")
    check(drawn == b"drawn\n", f"wrote {drawn!r}")


@app_case("a dumb terminal gets plain output even on a pty")
def dumb_app(program: str) -> None:
    app = App(program, "stop", term="dumb")
    check(app.finish() == 0, f"exit code {app.status}")
    drawn = app.out.replace(PASTE_ON, b"").replace(PASTE_OFF, b"").replace(b"\r\n", b"\n")
    check(drawn == b"drawn\n", f"wrote {drawn!r}")


@app_case("a terminal on a pty still gets the alternate screen and escapes")
def shiny_app(program: str) -> None:
    app = App(program, "stop")
    check(app.finish() == 0, f"exit code {app.status}")
    check(app.out.startswith(MOUSE_ENTER) and app.out.endswith(MOUSE_LEAVE), f"wrote {app.out!r}")
    check(b"drawn" in app.out, f"wrote {app.out!r}")


def prompt_case(title: str) -> Callable[[Callable[[str], None]], Callable[[str], None]]:
    """A case of the prompts, which are built next to the bare terminal's program."""

    def add(run: Callable[[str], None]) -> Callable[[str], None]:
        return case(title)(lambda program: run(str(Path(program).with_name("prompt"))))

    return add


def shown_plain(app: App) -> str:
    return app.out.replace(PASTE_ON, b"").replace(PASTE_OFF, b"").replace(b"\r\n", b"\n").decode()


def check_plain(text: str) -> None:
    check(not re.search(r"[\x00-\x09\x0b-\x1f\x7f-\x9f]", text), f"a control character in {text!r}")


def piped(program: str, *modes: str, answers: bytes) -> subprocess.CompletedProcess[bytes]:
    return subprocess.run([program, *modes], input=answers, capture_output=True, timeout=PATIENCE_S)


@prompt_case("a prompt's plain lines go to the stream it's given")
def prompt_to_stderr(program: str) -> None:
    done = piped(program, "stderr", answers=b"Ada\n")
    check(done.returncode == 0, f"exit code {done.returncode}")
    check(done.stdout == b"RESULT Ada\n", f"stdout got {done.stdout!r}")
    check(done.stderr.decode() == "? Name\n✔ Name Ada\n", f"stderr got {done.stderr!r}")


@prompt_case("each prompt takes its own line of a pipe")
def prompts_on_pipe(program: str) -> None:
    done = piped(program, "between", answers=b"Ada\nno\nrest\n")
    want = "? Name\n✔ Name Ada\n✔ Worked\n? Confirm? (Y/n)\n✔ Confirm? No\nRESULT Ada false\n"
    check(done.stdout.decode() == want, f"wrote {done.stdout.decode()!r}")


@prompt_case("a spinner on a terminal leaves a pipe's lines to the next prompt")
def spinner_leaves_pipe(program: str) -> None:
    read_end, write_end = os.pipe()
    os.write(write_end, b"Ada\nno\n")
    app = App(program, "between", stdin=read_end)
    app.until(b"RESULT Ada false")
    check(app.finish() == 0, f"exit code {app.status}")
    check("⠹".encode() in app.out, f"the spinner turned in {app.out!r}")


@prompt_case("a dumb terminal draws plain frames while reading keys raw")
def dumb_text(program: str) -> None:
    app = App(program, "text", term="dumb")
    app.until(b"? Name")
    for key in b"Ada\r":
        app.send(bytes([key]))
        app.pump(0.05)
    check(app.finish() == 0, f"exit code {app.status}")
    shown = shown_plain(app)
    for part in ("? Name", "✔ Name Ada", "RESULT Ada"):
        check(part in shown, f"no {part!r} in {shown!r}")
    check_plain(shown)
    app.check_cooked()


@prompt_case("a multiline paste into text from a tty can't answer the next confirm")
def paste_over_two(program: str) -> None:
    out_read, out_write = os.pipe()
    app = App(program, "both", stdout=out_write)
    os.close(out_write)
    output = read_until(out_read, b"? Name")
    app.send(b"\x1b[200~Ada\nDeploy?\nyes\n\x1b[201~")
    app.pump(SETTLE_S)
    app.send(b"\r")
    output += read_until(out_read, b"Confirm?")
    app.pump(SETTLE_S)
    check(not select.select([out_read], [], [], 0)[0], "the paste answered the confirm")
    app.send(b"n")
    app.pump(SETTLE_S)
    app.send(b"\r")
    output += read_until(out_read, b"RESULT")
    check(b"RESULT Ada Deploy? yes  false" in output, f"wrote {output!r}")


def read_until(fd: int, marker: bytes) -> bytes:
    """Reads a pipe until a line with `marker` ends, or a moment after it."""
    out = b""
    end = time.monotonic() + PATIENCE_S
    while marker not in out or not out.endswith(b"\n"):
        check(time.monotonic() < end, f"no {marker!r} in {out!r}")
        if select.select([fd], [], [], 0.05)[0]:
            out += os.read(fd, 65536)
    return out


def confirm_by(program: str, steps: list[bytes], answer: bytes) -> None:
    """Answers a confirm whose output is a pipe. Only the last step may resolve it."""
    out_read, out_write = os.pipe()
    app = App(program, "confirm", stdout=out_write, term="dumb")
    os.close(out_write)
    output = read_until(out_read, b"Proceed?")
    for step in steps:
        check(b"RESULT" not in output, f"answered before {step!r}")
        app.send(step)
        app.pump(SETTLE_S)
        while select.select([out_read], [], [], 0)[0] and (some := os.read(out_read, 65536)):
            output += some
    check(b"RESULT " + answer in output, f"wrote {output!r}")
    check(b"\x1b" not in output, "no escape sequence reaches stdout")
    check(PASTE_ON in app.out, "paste framing is on for the input terminal")
    check(app.finish() == 0, f"exit code {app.status}")
    check(PASTE_OFF in app.out, "and given back")
    app.check_cooked()


@prompt_case("a pasted y can't approve a confirm when output is plain")
def pasted_yes(program: str) -> None:
    confirm_by(program, [b"\x1b[200~y\x1b[201~", b"n", b"\r"], b"false")
    confirm_by(program, [b"y", b"n", b"\r"], b"false")


@prompt_case("a typed y still approves a confirm when output is plain")
def typed_yes(program: str) -> None:
    confirm_by(program, [b"y", b"\r"], b"true")


@prompt_case("what is typed ahead of a prompt answers the next one")
def typed_ahead(program: str) -> None:
    app = App(program, "slow")
    app.until(b"Name")
    app.send(b"Ada")
    app.until(b"Ada")
    # The first prompt is still checking its answer when this comes.
    app.send(b"\r")
    app.pump(0.1)
    check(b"Confirm?" not in app.out, "the second prompt asks already")
    app.send(b"n")
    app.until(b"RESULT Ada false")
    check(app.finish() == 0, f"exit code {app.status}")
    app.check_cooked()


@prompt_case("a dumb terminal sanitizes a spinner's ending text on a tty output")
def dumb_endings(program: str) -> None:
    app = App(program, "endings", term="dumb")
    check(app.finish() == 0, f"exit code {app.status}")
    shown = shown_plain(app)
    check(shown == "✔ done␛[31m\ufffd red\n✖ bad␛[2J\ufffd\nRESULT ended\n", f"wrote {shown!r}")
    check_plain(shown)


@prompt_case("an answered prompt lets the process exit while stdin stays open")
def open_stdin(program: str) -> None:
    child = subprocess.Popen([program, "text"], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    assert child.stdin and child.stdout
    child.stdin.write(b"Ada\n")
    child.stdin.flush()
    check(child.wait(PATIENCE_S) == 0, f"exit code {child.returncode}")
    check(b"RESULT Ada" in child.stdout.read(), "no result")


@prompt_case("a closed stdin is a clear error, not a canceled prompt")
def closed_stdin(program: str) -> None:
    done = subprocess.run([program, "text"], stdin=subprocess.DEVNULL, capture_output=True, timeout=PATIENCE_S)
    check(done.returncode == 1, f"exit code {done.returncode}")
    check(done.stdout == b"? Name\n", f"wrote {done.stdout!r}")
    check(done.stderr == b'No answer to "Name": standard input is closed.\n', f"said {done.stderr!r}")


@prompt_case("Ctrl+C during a spinner exits with 130, and the terminal is back")
def interrupted_spinner(program: str) -> None:
    app = App(program, "work")
    app.until("⠹".encode())
    app.send(b"x\x1a")
    app.pump(SETTLE_S)
    check(not app.state().startswith("T"), "Ctrl+Z stopped it")
    app.send(b"\x03")
    check_ended(app, EXIT_CODES["SIGINT"], INLINE_LEAVE)
    check(b"RESULT" not in app.out, "the program went on")
    app.check_cooked()


@prompt_case("a spinner whose body fails gives the terminal back")
def failed_spinner(program: str) -> None:
    app = App(program, "fail")
    check_ended(app, FAIL_CODE, INLINE_LEAVE)
    check(b"blood failure" in app.out[app.out.index(INLINE_LEAVE):], f"said {app.out!r}")
    app.check_cooked()


@prompt_case("a waiting spinner uses no processor time")
def idle_spinner(program: str) -> None:
    app = App(program, "work")
    app.until(b"Working")
    app.pump(IDLE_S)
    app.send(b"\x03")
    app.finish()
    check(app.status is not None and app.status["cpu"] < IDLE_CPU_S, f"used {app.status}")


class McpClient:
    """`picker mcp`, asked over its stdin and stdout."""

    def __init__(self, program: str) -> None:
        self.process = subprocess.Popen([program, "mcp"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        self.last_id = 0
        self.held = b""

    def write(self, line: str) -> None:
        self.process.stdin.write(line.encode() + b"\n")
        self.process.stdin.flush()

    def read(self, app: App | None) -> dict:
        """The next answer. The app's terminal is read meanwhile, or drawing would block it."""
        out = self.process.stdout.fileno()
        end = time.monotonic() + PATIENCE_S
        while b"\n" not in self.held:
            check(time.monotonic() < end, f"no answer, only {self.held!r}")
            if app is not None:
                app.pump(0.01)
            if select.select([out], [], [], 0.01)[0]:
                chunk = os.read(out, 65536)
                check(chunk != b"", "the server ended")
                self.held += chunk
        line, _, self.held = self.held.partition(b"\n")
        return json.loads(line)

    def ask(self, app: App | None, method: str, params: dict) -> dict:
        self.last_id += 1
        self.write(json.dumps({"jsonrpc": "2.0", "id": self.last_id, "method": method, "params": params}))
        answer = self.read(app)
        check(answer["jsonrpc"] == "2.0" and answer["id"] == self.last_id, f"answered {answer}")
        return answer

    def call(self, app: App | None, tool: str, arguments: dict) -> tuple[bool, str]:
        """Whether the tool call is an error, and its text."""
        result = self.ask(app, "tools/call", {"name": tool, "arguments": arguments})["result"]
        return result["isError"], result["content"][0]["text"]

    def end(self) -> None:
        self.process.stdin.close()
        check(self.process.wait(PATIENCE_S) == 0, "the server ends with its input")
        said = self.process.stderr.read()
        check(said == b"", f"wrote {said!r} to stderr")


def picker_case(name: str) -> Callable[[Callable[[str], None]], None]:
    def add(run: Callable[[str], None]) -> None:
        @case(name)
        def isolated(program: str) -> None:
            # Its own folder for sockets, so no other picker on this computer is asked.
            with tempfile.TemporaryDirectory(prefix="btui-agents-", dir="/tmp") as folder:
                os.environ["TMPDIR"] = folder
                run(str(Path(program).with_name("picker")))

    return add


def sockets() -> list[Path]:
    return list(Path(os.environ["TMPDIR"]).glob("btui-agent-*/picker/*.sock"))


@picker_case("an agent drives a running app through its mcp command")
def agent_drives_app(program: str) -> None:
    app = App(program)
    app.until(b"Lemon")
    check([path.stat().st_mode & 0o777 for path in sockets()] == [0o600], "one socket, only for this user")
    client = McpClient(program)
    started = client.ask(app, "initialize", {"protocolVersion": "2025-06-18"})["result"]
    check(started["protocolVersion"] == "2025-06-18" and started["serverInfo"]["name"] == "picker", f"{started}")
    client.write('{"jsonrpc":"2.0","method":"notifications/initialized"}')
    tools = client.ask(app, "tools/list", {})["result"]["tools"]
    check([tool["name"] for tool in tools] == ["snapshot", "act"], f"tools: {tools}")

    is_error, seen = client.call(app, "snapshot", {})
    check(not is_error, seen)
    refs = [component["ref"] for component in json.loads(seen)["components"]]
    check(refs == ["tabs", "search", "fruits", "log", "add"], f"components: {refs}")

    since = len(app.out)
    steps = [{"ref": "Filter", "action": "type", "args": ["ch"]}, {"ref": "fruits", "action": "select", "args": ["Cherry"]}]
    is_error, acted = client.call(app, "act", {"steps": steps})
    result = json.loads(acted)
    check(not is_error and result["ok"], acted)
    check(any("Picked Cherry" in line for line in result["snapshot"]["screen"]), acted)
    app.until(b"Picked Cherry", since)

    client.write("nope")
    check(client.read(app)["error"]["code"] == -32700, "bad JSON is answered")
    app.send(b"\x03")
    check(app.finish() == EXIT_CODES["SIGINT"], f"exit code {app.status}")
    check(sockets() == [], "the socket goes with the app")
    is_error, gone = client.call(None, "act", {"steps": steps})
    check(is_error and gone.startswith("picker isn't running."), gone)
    client.end()


@picker_case("an app that agents can use costs nothing while it waits")
def agent_app_idles(program: str) -> None:
    app = App(program)
    app.until(b"Lemon")
    client = McpClient(program)
    client.call(app, "snapshot", {})
    app.pump(IDLE_S)
    app.signal("SIGTERM")
    check(app.finish() == EXIT_CODES["SIGTERM"], f"exit code {app.status}")
    check(app.status["cpu"] < IDLE_CPU_S, f"used {app.status['cpu']} s of CPU")
    check(sockets() == [], "the socket goes with the app")
    client.end()


@picker_case("an app whose agent socket can't be made says why, and runs")
def agent_socket_fails(program: str) -> None:
    os.environ["TMPDIR"] = "/dev/null"
    app = App(program)
    app.until(b"Lemon")
    check(app.out.startswith(b"btui: picker can't listen for agents: "), f"wrote {app.out[:200]!r}")
    app.send(b"\x03")
    check(app.finish() == EXIT_CODES["SIGINT"], f"exit code {app.status}")
    app.check_cooked()


def run_all(names: list[str]) -> int:
    started = time.monotonic()

    def run_one(name: str) -> tuple[bool, str]:
        command = [sys.executable, __file__, "--program", str(program), name]
        try:
            done = subprocess.run(command, capture_output=True, text=True, timeout=CASE_TIMEOUT_S)
        except subprocess.TimeoutExpired:
            return False, f"no end after {CASE_TIMEOUT_S} s"
        return done.returncode == 0, (done.stdout + done.stderr).strip()

    with harness.workspace() as folder:
        program = harness.build(Path(folder), ["harness.live", "harness.app", "harness.prompt", "examples.picker"])["harness.live"]
        with concurrent.futures.ThreadPoolExecutor(JOBS) as pool:
            results = list(pool.map(run_one, names))
    for name, (passed, said) in zip(names, results):
        print(f"{'ok  ' if passed else 'FAIL'} {name}" + (f"\n     {said}" if said else ""))
    if len(names) == len(CASES):
        RESULTS.parent.mkdir(exist_ok=True)
        RESULTS.write_text(json.dumps([name for name, (passed, _) in zip(names, results) if passed]))
    failed = sum(not passed for passed, _ in results)
    print(f"{len(names) - failed} passed, {failed} failed in {time.monotonic() - started:.1f} s")
    return 1 if failed else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cases", nargs="*", help="the cases to run: every one unless given")
    parser.add_argument("--program", help=argparse.SUPPRESS)
    args = parser.parse_args()
    unknown = [name for name in args.cases if name not in CASES]
    if unknown:
        parser.error(f"no such case: {', '.join(unknown)}")
    if args.program is None:
        return run_all(args.cases or list(CASES))
    try:
        CASES[args.cases[0]](args.program)
    except (AssertionError, OSError):
        traceback.print_exc(limit=-1)
        return 1
    finally:
        for pid in APPS:
            try:
                os.kill(pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
