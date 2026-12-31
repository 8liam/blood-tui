"""Builds the programs in tools/harness and the examples, in a workspace where they depend on btui as an app would."""

import os
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOLCHAIN = "0.0.28"
BUILD_TIMEOUT_S = 300


def blood() -> str:
    found = shutil.which("blood")
    return found or str(Path.home() / ".blood" / "bin" / "blood")


def build(folder: Path, names: list[str]) -> dict[str, Path]:
    """Builds each program, named like `harness.live`, into `folder`, and says where it is."""
    for member in ("btui", "tools/harness", "examples"):
        target = folder / Path(member).name
        shutil.copytree(ROOT / member, target, ignore=shutil.ignore_patterns("tests", ".blood"))
    (folder / "workspace.blood").write_text(
        f'Workspace {{\n    toolchain: "{TOOLCHAIN}"\n    members: ["btui", "harness", "examples"]\n}}\n'
    )
    env = {**os.environ, "BLOOD_TOOLCHAIN": TOOLCHAIN}
    built = {}
    for name in names:
        built[name] = folder / name.split(".")[-1]
        done = subprocess.run(
            [blood(), "build", f"{name}.main", "-o", str(built[name])],
            cwd=folder, env=env, capture_output=True, text=True, timeout=BUILD_TIMEOUT_S,
        )
        if done.returncode != 0:
            raise SystemExit(f"building {name} failed:\n{done.stdout}{done.stderr}")
    return built


def workspace() -> tempfile.TemporaryDirectory:
    return tempfile.TemporaryDirectory(prefix="btui-harness-")
