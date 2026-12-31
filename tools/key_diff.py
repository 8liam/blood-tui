#!/usr/bin/env python3
"""Compares every key btui's reader gives with upstream's, over seeded byte streams cut at random.

usage: tools/key_diff.py [--streams N] [--seed N] [--upstream PATH]
"""

import argparse
import subprocess
import sys
from pathlib import Path

import harness

SCRIPT = harness.ROOT / "tools" / "key_diff.mjs"
RUN_TIMEOUT_S = 120


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--streams", type=int, default=5000)
    parser.add_argument("--seed", type=int, default=494)
    parser.add_argument("--upstream", type=Path, default=harness.ROOT / ".upstream")
    args = parser.parse_args()

    def node(mode: str) -> str:
        command = ["node", str(SCRIPT), mode, str(args.seed), str(args.streams), str(args.upstream.resolve())]
        return subprocess.run(command, check=True, stdout=subprocess.PIPE, text=True, timeout=RUN_TIMEOUT_S).stdout

    ops = node("ops").splitlines()
    want = node("keys").splitlines()
    with harness.workspace() as folder:
        program = harness.build(Path(folder), ["harness.key_dump"])["harness.key_dump"]
        got = subprocess.run(
            [str(program)], input="\n".join(ops) + "\n", check=True, stdout=subprocess.PIPE, text=True, timeout=RUN_TIMEOUT_S
        ).stdout.splitlines()

    op = -1
    for index in range(max(len(want), len(got))):
        expected = want[index] if index < len(want) else "(nothing)"
        actual = got[index] if index < len(got) else "(nothing)"
        if expected != actual:
            start = max(i for i in range(op + 2) if ops[i].startswith("o "))
            print("\n".join(line[:200] for line in ops[start : op + 2]))
            print(f"upstream: {expected[:300]}\nport:     {actual[:300]}")
            return 1
        op += expected.startswith("= ")
    keys = sum(not line.startswith("= ") for line in want)
    print(f"ok: {args.streams} streams, {len(ops)} operations, {keys} keys the same (seed {args.seed})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
