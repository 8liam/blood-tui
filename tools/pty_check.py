#!/usr/bin/env python3
"""Runs tools/harness/live.blood under pseudo-terminals of its own, and checks what a real terminal
sees: the modes taken and given back, termios, signals, stops, resizes, and slow or closed terminals.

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
                 stdin: int | None = None, stdout: int | None = None) -> None:
        self.master, self.slave = os.openpty()
        self.set_size(COLUMNS, ROWS)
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
        os.setsid()
        fcntl.ioctl(self.slave, termios.TIOCSCTTY, 0)
        signal.signal(signal.SIGHUP, signal.SIG_IGN)
        signal.signal(signal.SIGTTOU, signal.SIG_IGN)
        child = os.fork()
        if child == 0:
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
        program = harness.build(Path(folder), ["live"])["live"]
        with concurrent.futures.ThreadPoolExecutor(JOBS) as pool:
            results = list(pool.map(run_one, names))
    for name, (passed, said) in zip(names, results):
        print(f"{'ok  ' if passed else 'FAIL'} {name}" + (f"\n     {said}" if said else ""))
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
