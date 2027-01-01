#!/usr/bin/env python3
"""Runs Pulse in a pseudo-terminal, and shows what a terminal would: pictures, a film, or numbers.

usage: film.py PROGRAM [--size 120x36] [--seconds 6] [--keys '2:t,4:down'] [--shots 3,5]
               [--film out.mp4] [--gif out.gif] [--out folder] [--args=--demo]

Keys are `seconds:key`, where a key is a character, a name from KEYS, or `move@x@y` and `click@x@y`.
Pictures need Pillow and numpy, and a film needs ffmpeg. Without any of them it prints the numbers:
the frames a second, the time between frames, the CPU time of a frame, and the bytes sent.
"""

import argparse
import fcntl
import os
import pty
import re
import resource
import select
import signal
import struct
import subprocess
import sys
import termios
import time
from pathlib import Path

CELL_W, CELL_H = 10, 20
FONT = "/System/Library/Fonts/Menlo.ttc"
FONT_PX = 16
FILM_FPS = 30
GIF_FPS, GIF_WIDTH = 12, 900
PATIENCE_S = 3.0
FRAME_END = b"\x1b[?2026l"
KEYS = {
    "up": "\x1b[A", "down": "\x1b[B", "right": "\x1b[C", "left": "\x1b[D", "esc": "\x1b", "enter": "\r",
    "space": " ", "comma": ",", "focus": "\x1b[I", "blur": "\x1b[O",
}
TOKEN = re.compile(r"\x1b\[([0-9;?<>=]*)([ -/]*)([@-~])|\x1b[\]_P].*?(?:\x07|\x1b\\)|\x1b.|([^\x1b])", re.S)


def keystroke(name: str) -> bytes:
    if name.startswith(("move@", "click@")):
        kind, x, y = name.split("@")
        at = f"{int(x) + 1};{int(y) + 1}"
        move = f"\x1b[<35;{at}M"
        return (move if kind == "move" else f"{move}\x1b[<0;{at}M\x1b[<0;{at}m").encode()
    return KEYS.get(name, name).encode()


def read(fd: int) -> bytes:
    """What's there, or nothing once the program has gone: an error on Linux, an empty read on macOS."""
    try:
        return os.read(fd, 1 << 20)
    except OSError:
        return b""


def run(command: list[str], size: tuple[int, int], seconds: float, keys: list[tuple[float, bytes]]):
    """What the program wrote, as (time, bytes), and the CPU seconds it and its children took."""
    before = resource.getrusage(resource.RUSAGE_CHILDREN)
    pid, fd = pty.fork()
    if pid == 0:
        os.environ.update(TERM="xterm-256color", COLORTERM="truecolor")
        os.environ.pop("TMUX", None)
        time.sleep(0.05)
        os.execv(command[0], command)
    fcntl.ioctl(fd, termios.TIOCSWINSZ, struct.pack("HHHH", size[1], size[0], 0, 0))
    started = time.monotonic()
    reads, waiting = [], sorted(keys)
    while (now := time.monotonic() - started) < seconds:
        while waiting and waiting[0][0] <= now:
            os.write(fd, waiting.pop(0)[1])
        if select.select([fd], [], [], 0.002)[0]:
            data = read(fd)
            if not data:
                break
            reads.append((time.monotonic() - started, data))
    if os.waitpid(pid, os.WNOHANG)[0] == 0:
        os.kill(pid, signal.SIGTERM)
    tail, until = b"", time.monotonic() + PATIENCE_S
    while time.monotonic() < until and select.select([fd], [], [], PATIENCE_S)[0]:
        data = read(fd)
        if not data:
            break
        tail += data
    try:
        os.waitpid(pid, 0)
    except ChildProcessError:
        pass
    after = resource.getrusage(resource.RUSAGE_CHILDREN)
    cpu = (after.ru_utime - before.ru_utime, after.ru_stime - before.ru_stime)
    restored = all(mode in tail for mode in (b"\x1b[?1049l", b"\x1b[?25h", b"\x1b[?1003l"))
    return reads, cpu, restored


class Screen:
    """As much of a terminal as btui writes to: places, colors and text."""

    def __init__(self, columns: int, rows: int) -> None:
        self.columns, self.rows = columns, rows
        self.cells = [[(" ", 0xD0D0D0, 0, False)] * columns for _ in range(rows)]
        self.x = self.y = 0
        self.fg, self.bg, self.bold, self.inverse = 0xD0D0D0, 0, False, False

    def feed(self, text: str) -> None:
        for token in TOKEN.finditer(text):
            params, _, final, char = token.groups()
            if char is not None:
                self.put(char)
            elif final == "H":
                y, x = ([int(p or 1) for p in params.split(";")] + [1, 1])[:2]
                self.x, self.y = x - 1, y - 1
            elif final == "J" and params == "2":
                self.cells = [[(" ", self.fg, self.bg, False)] * self.columns for _ in range(self.rows)]
            elif final == "m":
                self.style([int(p or 0) for p in params.split(";")])

    def put(self, char: str) -> None:
        if char in "\r\n":
            return
        if 0 <= self.y < self.rows and 0 <= self.x < self.columns:
            fg, bg = (self.bg, self.fg) if self.inverse else (self.fg, self.bg)
            self.cells[self.y][self.x] = (char, fg, bg, self.bold)
        self.x += 1

    def style(self, codes: list[int]) -> None:
        while codes:
            code = codes.pop(0)
            if code == 0:
                self.fg, self.bg, self.bold, self.inverse = 0xD0D0D0, 0, False, False
            elif code == 1:
                self.bold = True
            elif code == 7:
                self.inverse = True
            elif code in (38, 48) and codes[:1] == [2]:
                color = codes[1] << 16 | codes[2] << 8 | codes[3]
                codes = codes[4:]
                if code == 38:
                    self.fg = color
                else:
                    self.bg = color


class Painter:
    """Draws a screen as a picture, with block and braille characters filling their cells."""

    def __init__(self) -> None:
        import numpy
        from PIL import Image, ImageDraw, ImageFont

        self.np, self.image, self.draw = numpy, Image, ImageDraw
        self.fonts = [ImageFont.truetype(FONT, FONT_PX, index=i) for i in (0, 1)]
        self.masks: dict = {}

    def mask(self, char: str, bold: bool):
        key = (char, bold)
        if key not in self.masks:
            np = self.np
            full = np.zeros((CELL_H, CELL_W), np.float32)
            code = ord(char)
            if char == "▀":
                full[: CELL_H // 2] = 1
            elif 0x2581 <= code <= 0x2588:
                full[CELL_H - round((code - 0x2580) * CELL_H / 8):] = 1
            elif 0x2589 <= code <= 0x258F:
                full[:, : round((0x2590 - code) * CELL_W / 8)] = 1
            elif 0x2800 <= code <= 0x28FF:
                places = [(0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1), (3, 0), (3, 1)]
                for bit, (row, column) in enumerate(places):
                    if code >> bit & 1:
                        top, left = row * 5 + 1, column * 5 + 1
                        full[top: top + 3, left: left + 3] = 1
            elif char != " ":
                picture = self.image.new("L", (CELL_W, CELL_H), 0)
                self.draw.Draw(picture).text((0, 0), char, font=self.fonts[bold], fill=255)
                full = np.asarray(picture, np.float32) / 255
            self.masks[key] = full[:, :, None]
        return self.masks[key]

    def paint(self, screen: Screen):
        np = self.np
        out = np.zeros((screen.rows * CELL_H, screen.columns * CELL_W, 3), np.float32)
        channels = lambda color: np.array([color >> 16, color >> 8 & 255, color & 255], np.float32)
        for y, line in enumerate(screen.cells):
            for x, (char, fg, bg, bold) in enumerate(line):
                mask = self.mask(char, bold)
                cell = out[y * CELL_H: (y + 1) * CELL_H, x * CELL_W: (x + 1) * CELL_W]
                cell[:] = channels(bg) * (1 - mask) + channels(fg) * mask
        return out.astype(np.uint8)


def numbers(reads, cpu: tuple[float, float], seconds: float, warm: float = 1.5) -> str:
    """The rate and evenness of the frames after a warm-up, and what one costs."""
    ends, tail = [], b""
    for at, data in reads:
        ends += [at] * ((tail + data).count(FRAME_END) - tail.count(FRAME_END))
        tail = data[-len(FRAME_END) + 1:]
    late = [at for at in ends if at > warm]
    gaps = sorted((b - a) * 1000 for a, b in zip(late, late[1:]))
    sent = sum(len(data) for at, data in reads if at > warm)
    if len(gaps) < 10:
        return f"{len(ends)} frames, {sum(cpu):.2f} s CPU"
    return (
        f"{len(gaps) / (late[-1] - late[0]):.1f} fps  gap median {gaps[len(gaps) // 2]:.1f} ms "
        f"p99 {gaps[len(gaps) * 99 // 100]:.1f} ms  CPU {sum(cpu) / seconds * 100:.2f}% of a core "
        f"({cpu[1] / seconds * 100:.2f}% in the system), {sum(cpu) / len(ends) * 1000:.2f} ms a frame  {sent / (seconds - warm) / 1024:.0f} KB/s"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("program")
    parser.add_argument("--args", default="")
    parser.add_argument("--size", default="120x36")
    parser.add_argument("--seconds", type=float, default=6)
    parser.add_argument("--keys", default="")
    parser.add_argument("--shots", default="")
    parser.add_argument("--film")
    parser.add_argument("--gif")
    parser.add_argument("--start", type=float, default=0, help="where a film starts, in seconds")
    parser.add_argument("--out", default="build")
    parser.add_argument("--name", default="pulse")
    options = parser.parse_args()

    size = tuple(int(part) for part in options.size.split("x"))
    keys = []
    for item in filter(None, options.keys.split(",")):
        at, name = item.split(":", 1)
        keys.append((float(at), keystroke(name)))
    command = [str(Path(options.program).resolve()), *options.args.split()]
    reads, cpu, restored = run(command, size, options.seconds, keys)
    print(f"{options.size}: {numbers(reads, cpu, options.seconds)}  restored={restored}")

    shots = [float(part) for part in options.shots.split(",") if part]
    filming = options.film or options.gif
    if not shots and not filming:
        return
    painter, screen = Painter(), Screen(*size)
    folder = Path(options.out)
    folder.mkdir(parents=True, exist_ok=True)
    due = sorted([(at, "shot") for at in shots] + (
        [(options.start + n / FILM_FPS, "film") for n in range(int((options.seconds - options.start) * FILM_FPS))] if filming else []
    ))
    film = None
    if filming:
        film = subprocess.Popen(
            ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s",
             f"{size[0] * CELL_W}x{size[1] * CELL_H}", "-r", str(FILM_FPS), "-i", "-", "-c:v", "libx264", "-crf", "16",
             "-pix_fmt", "yuv420p", "-movflags", "+faststart", options.film or str(folder / f"{options.name}.mp4")],
            stdin=subprocess.PIPE,
        )
    rest = b""
    for at, data in [*reads, (float("inf"), b"")]:
        while due and due[0][0] < at:
            when, what = due.pop(0)
            picture = painter.paint(screen)
            if what == "film":
                film.stdin.write(picture.tobytes())
            else:
                path = folder / f"{options.name}-{options.size}-{when:g}.png"
                painter.image.fromarray(picture).save(path)
                print(path)
        # A frame is shown whole, as a terminal that knows synchronized output does.
        whole, end, rest_now = (rest + data).rpartition(FRAME_END)
        if end:
            screen.feed((whole + end).decode("utf-8", "replace"))
        rest = rest_now
    if film:
        film.stdin.close()
        film.wait()
    if options.gif:
        source = options.film or str(folder / f"{options.name}.mp4")
        subprocess.run(
            ["ffmpeg", "-y", "-loglevel", "error", "-i", source, "-vf",
             f"fps={GIF_FPS},scale={GIF_WIDTH}:-1:flags=area,split[a][b];[a]palettegen=max_colors=96:stats_mode=full[p];"
             "[b][p]paletteuse=dither=none:diff_mode=rectangle",
             options.gif], check=True,
        )


if __name__ == "__main__":
    sys.exit(main())
