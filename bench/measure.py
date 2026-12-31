#!/usr/bin/env python3
"""Compares btui with upstream's scriptc build and with upstream under Node.

    tools/setup.sh                      # clones upstream into .upstream
    python3 bench/measure.py --upstream DIR [--quick] [--only first,exit,...] [--write]

DIR is a copy of upstream with its dependencies installed, so scriptc can build there. Each program
is upstream's own and its port, measured by upstream's `benchmarks/pty-measure.py`: the same screen,
the same window, the three interleaved so that a busy moment falls on all of them. Run it alone on an
idle machine. `--write` puts the tables in bench/RESULTS.md.
"""

import argparse
import json
import os
import platform
import re
import shutil
import statistics
import subprocess
import sys
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "build" / "bench"
SIDES = ("btui", "scriptc", "node")
COMMAND_TIMEOUT_S = 300
WARM_S = "0.5"
WORKLOAD_WARM_S = "1"


@dataclass(frozen=True)
class Program:
    name: str
    blood: str
    upstream: str


HELLO = Program("hello", "examples.hello", "examples/hello.ts")
APPS = (
    HELLO,
    Program("chat", "examples.chat", "examples/chat.ts"),
    Program("table-10k", "bench.table10k", "benchmarks/programs/table10k.ts"),
)
WORKLOADS = (
    Program("animation", "bench.anim", "benchmarks/programs/anim.ts"),
    Program("stream-10k", "bench.stream10k", "benchmarks/programs/stream10k.ts"),
)
SCROLL = Program("scroll-10k", "bench.frames", "benchmarks/programs/frames.ts")
RENDER = Program("render", "bench.render", "benchmarks/render.ts")


@dataclass
class Bench:
    upstream: Path
    runs: int
    samples: int
    commands: dict[tuple[str, str], list[str]] = field(default_factory=dict)
    lines: list[str] = field(default_factory=list)

    def say(self, line: str = "") -> None:
        self.lines.append(line)
        print(line, flush=True)

    def pty(self, mode: str, command: list[str], env: dict[str, str] | None = None, **options: str) -> dict[str, float | str]:
        flags = [part for name, value in options.items() for part in (f"--{name}", value)]
        helper = self.upstream / "benchmarks" / "pty-measure.py"
        return json.loads(run([sys.executable, str(helper), "--mode", mode, *flags, "--", *command], self.upstream, env))

    def compare(self, program: Program, count: int, measure: Callable[[list[str]], float]) -> dict[str, list[float]]:
        """Measures each side `count` times, a different one first each time."""
        found: dict[str, list[float]] = {side: [] for side in SIDES}
        for turn in range(count):
            first = turn % len(SIDES)
            for side in SIDES[first:] + SIDES[:first]:
                found[side].append(measure(self.commands[side, program.name]))
        return found

    def table(self, title: str, rows: dict[str, dict[str, list[float]]], unit: str, digits: int) -> None:
        self.say(f"## {title}\n")
        self.say("| | btui | upstream, scriptc | upstream, Node | btui against scriptc |")
        self.say("|---|---:|---:|---:|---|")
        for name, found in rows.items():
            cells = [spread(found[side], unit, digits) for side in SIDES]
            self.say(f"| {name} | {' | '.join(cells)} | {versus(middle(found['btui']), middle(found['scriptc']))} |")
        self.say()


def run(command: list[str], cwd: Path, env: dict[str, str] | None = None) -> str:
    done = subprocess.run(command, cwd=cwd, env={**os.environ, **(env or {})}, capture_output=True, text=True, timeout=COMMAND_TIMEOUT_S)
    if done.returncode != 0:
        sys.exit(f"{' '.join(command)} failed ({done.returncode}):\n{done.stdout[-2000:]}{done.stderr[-2000:]}")
    return done.stdout


def middle(values: list[float]) -> float:
    return statistics.median(values)


def spread(values: list[float], unit: str, digits: int) -> str:
    return f"{middle(values):.{digits}f} {unit} ({min(values):.{digits}f} to {max(values):.{digits}f})"


def versus(ours: float, theirs: float) -> str:
    if ours == theirs or min(ours, theirs) <= 0:
        return "same" if ours == theirs else "too small to compare"
    return f"{theirs / ours:.2f}x less" if ours < theirs else f"**{ours / theirs:.2f}x more**"


def build(bench: Bench, programs: list[Program]) -> None:
    BUILD.mkdir(parents=True, exist_ok=True)
    scriptc = bench.upstream / "node_modules" / ".bin" / "scriptc"
    blood = shutil.which("blood") or str(Path.home() / ".blood/bin/blood")
    node = shutil.which("node") or sys.exit("needs node")
    for program in programs:
        ours, theirs = BUILD / program.name, BUILD / f"{program.name}-scriptc"
        run([blood, "build", f"{program.blood}.main", "-o", str(ours)], ROOT)
        run([str(scriptc), "build", program.upstream, "--strip", "-o", str(theirs)], bench.upstream)
        bench.commands["btui", program.name] = [str(ours)]
        bench.commands["scriptc", program.name] = [str(theirs)]
        bench.commands["node", program.name] = [node, program.upstream]


def first_frame(bench: Bench) -> None:
    rows = {p.name: bench.compare(p, bench.runs, lambda c: float(bench.pty("first", c)["first_frame_ms"])) for p in APPS}
    bench.table("Time to the first frame, 120x40", rows, "ms", 2)


def start_to_exit(bench: Bench) -> None:
    env = {"TUI_SDK_FIRST_FRAME": "1", "BTUI_FIRST_FRAME": "1", "COLUMNS": "200", "LINES": "60"}
    found = bench.compare(HELLO, bench.runs, lambda c: float(bench.pty("exit", c, env, cols="200", rows="60")["exit_ms"]))
    bench.table("Start to exit after one frame, 200x60", {"hello": found}, "ms", 2)


def sampled(bench: Bench, program: Program, warm: str) -> tuple[dict[str, list[float]], dict[str, list[float]]]:
    rss: dict[str, list[float]] = {side: [] for side in SIDES}
    cpu: dict[str, list[float]] = {side: [] for side in SIDES}
    for turn in range(bench.samples):
        first = turn % len(SIDES)
        for side in SIDES[first:] + SIDES[:first]:
            seen = bench.pty("sample", bench.commands[side, program.name], warm=warm)
            rss[side].append(float(seen["rss_kb"]) / 1024)
            cpu[side].append(float(seen["cpu_percent"]))
    return rss, cpu


def memory(bench: Bench) -> None:
    seen = {p.name: sampled(bench, p, WARM_S) for p in APPS}
    bench.table("Memory while idle", {name: rss for name, (rss, _) in seen.items()}, "MB", 1)
    bench.table("CPU while idle, over 2 s", {name: cpu for name, (_, cpu) in seen.items()}, "%", 1)


def busy(bench: Bench) -> None:
    seen = {p.name: sampled(bench, p, WORKLOAD_WARM_S) for p in WORKLOADS}
    bench.table("CPU while drawing at 60 frames a second, over 2 s", {name: cpu for name, (_, cpu) in seen.items()}, "%", 1)
    bench.table("Memory while drawing", {name: rss for name, (rss, _) in seen.items()}, "MB", 1)


def frames(bench: Bench) -> None:
    percentiles: dict[str, dict[str, list[float]]] = {name: {side: [] for side in SIDES} for name in ("p50", "p95")}
    for side in list(SIDES) * bench.samples:
        seen = json.loads(str(bench.pty("run", bench.commands[side, SCROLL.name])["stdout"]))
        for name, found in percentiles.items():
            found[side].append(float(seen[name]) * 1000)
    bench.table("One frame of 10,000 rows scrolling, 120x40, drawn and compared", percentiles, "us", 1)


def render(bench: Bench) -> None:
    rows: dict[str, dict[str, list[float]]] = {}
    for side in list(SIDES) * bench.samples:
        for line in run(bench.commands[side, RENDER.name], bench.upstream).splitlines():
            found = re.match(r"(.+?)\s+([\d.]+) (?:us|µs)/frame", line)
            if found:
                rows.setdefault(found[1], {name: [] for name in SIDES})[side].append(float(found[2]))
    bench.table("One frame of a chat, 200x60, drawn and compared", rows, "us", 1)


def folder_bytes(folder: Path) -> int:
    skip = {"node_modules", "dist"}
    return sum(p.stat().st_size for p in folder.rglob("*") if p.is_file() and not skip & set(p.relative_to(folder).parts))


def sizes(bench: Bench) -> None:
    node = Path(os.path.realpath(bench.commands["node", HELLO.name][0])).stat().st_size + folder_bytes(bench.upstream / "packages" / "tui")
    rows = {}
    for program in APPS:
        files = [Path(bench.commands[side, program.name][0]).stat().st_size for side in ("btui", "scriptc")]
        rows[program.name] = {side: [size / 1e6] for side, size in zip(SIDES, [*files, node])}
    bench.say("## Size on disk\n")
    bench.say("| | btui | upstream, scriptc, stripped | Node and upstream's source | btui against scriptc |")
    bench.say("|---|---:|---:|---:|---|")
    for name, found in rows.items():
        bench.say(f"| {name} | {' | '.join(f'{found[side][0]:.2f} MB' for side in SIDES)} | {versus(found['btui'][0], found['scriptc'][0])} |")
    bench.say()


PARTS: dict[str, tuple[Callable[[Bench], None], tuple[Program, ...]]] = {
    "first": (first_frame, APPS),
    "exit": (start_to_exit, (HELLO,)),
    "memory": (memory, APPS),
    "busy": (busy, WORKLOADS),
    "frames": (frames, (SCROLL,)),
    "render": (render, (RENDER,)),
    "sizes": (sizes, APPS),
}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--upstream", type=Path, required=True, help="a copy of upstream with its dependencies installed")
    parser.add_argument("--quick", action="store_true", help="fewer runs, for trying it out")
    parser.add_argument("--only", default=",".join(PARTS), help=f"some of {', '.join(PARTS)}")
    parser.add_argument("--write", action="store_true", help="write bench/RESULTS.md")
    options = parser.parse_args()
    wanted = options.only.split(",")
    bench = Bench(options.upstream.resolve(), *((3, 2) if options.quick else (30, 5)))
    build(bench, list({program: None for name in wanted for program in PARTS[name][1]}))
    bench.say("# Measured\n")
    version = run(["node", "--version"], ROOT).strip()
    load = os.getloadavg()[0]
    bench.say(f"{platform.platform(terse=True)}, {platform.machine()}, Node {version}. {bench.runs} runs for starts, "
              f"{bench.samples} for the rest: the median, then the least and the most. Load when it began: {load:.1f}.\n")
    for name in wanted:
        PARTS[name][0](bench)
    if options.write:
        (ROOT / "bench" / "RESULTS.md").write_text("\n".join(bench.lines).rstrip() + "\n")


if __name__ == "__main__":
    main()
