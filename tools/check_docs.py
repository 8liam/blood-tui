#!/usr/bin/env python3
"""Compiles the Blood code in the documentation against this repository's btui, runs its tests, and
checks the links between pages. It needs `blood` on the PATH, and writes only to .cache/docs.

usage: tools/check_docs.py [page.md ...]     without pages: README.md, docs/ and skills/

A ```blood block with no info string is a whole file, a list of declarations, or a `package.blood`.
A `namespace` line is optional. For a piece of code, a word after `blood` says what goes around it:

  ```blood view     the body of a view: `app` is an `App`, `f` is a `btui.Frame`
  ```blood main     the body of a program that may ask, print and read the environment
  ```blood test     the body of a test, which is run
  ```blood more     goes on from the block before it: declarations. `view more`, `main more` and
                    `test more` do the same with a body
  ```blood ignore   isn't checked. Say why on the page

Declarations a piece needs but a reader doesn't go in a comment right before the block:

  <!-- blood
  struct App { count: i64 = 0 }
  -->

A `view` without an `App` gets an empty one. Tests in whole files are run too.

A link to a page that isn't written yet is allowed while the page it's on says so in a comment,
`<!-- planned: ../reference/app.md ../reference/text.md -->`.
"""

import argparse
import os
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / ".cache" / "docs"
TOOLCHAIN = re.search(r'toolchain: "([^"]+)"', (ROOT / "workspace.blood").read_text())[1]
TIMEOUT_S = 300

# Notes for whoever works on btui. Their blocks show code the compiler refuses, or one half of a
# comparison. Their links are checked.
NOTES = {"docs/COMPILER.md", "docs/DECISIONS.md"}

BODIES = {
    "view": "fn doc_view_{n}(mut app: App, mut f: btui.Frame) {{",
    "main": "fn doc_main_{n}() needs {{ btui.Live, std.sys.Stdio, std.sys.Env }} "
    "fails {{ btui.TerminalError, std.sys.IoError }} {{",
    "test": 'test "block {n}" {{',
}
INFO_WORDS = {*BODIES, "more", "ignore"}

MANIFEST = """Package {
    name: "pages"
    version: "0.1.0"
    ffi: Ffi {}
    deps: [Dep { name: "btui", source: .Path { path: "../btui" }, allow_ffi: true, caps: [.Env, .Process] }]
}
"""

FENCE = re.compile(r"^( *)(`{3,}|~{3,})\s*(.*?)\s*$")
DECLARATION = re.compile(r"^(namespace|pub|priv|fn|struct|enum|trait|const|test|layer|service)\b|^@")
MANIFEST_START = re.compile(r"^(Package|Workspace)\s*\{", re.M)
LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)\)")
PLACE = re.compile(r"pages/(b\d+)\.blood:(\d+)")


@dataclass
class Page:
    path: Path
    name: str
    text: list[str] = field(default_factory=list)
    """The lines outside code and comments, with "" for the others: what links are read from."""
    planned: set[str] = field(default_factory=set)


@dataclass
class Block:
    page: Page
    line: int
    """The line of its first line of code, from 1."""
    words: list[str]
    code: list[str]
    hidden: list[tuple[int, str]]


@dataclass
class Unit:
    """A file for the compiler. Each line keeps the page and line it came from."""

    name: str
    lines: list[tuple[str, str]]


def read_page(path: Path) -> tuple[Page, list[Block]]:
    page = Page(path, path.relative_to(ROOT).as_posix())
    blocks: list[Block] = []
    lines = path.read_text().split("\n")
    hidden: list[tuple[int, str]] = []
    at = 0
    while at < len(lines):
        line = lines[at]
        fence = FENCE.match(line)
        if fence:
            indent, mark, info = fence.groups()
            start = at + 1
            at = start
            while at < len(lines) and not re.match(rf" *{re.escape(mark)}+\s*$", lines[at]):
                at += 1
            words = info.split()
            if words and words[0] == "blood":
                code = [text.removeprefix(indent) for text in lines[start:at]]
                blocks.append(Block(page, start + 1, words[1:], code, hidden))
            hidden = []
            page.text += [""] * (at + 1 - start + 1)
            at += 1
            continue
        if line.startswith("<!--"):
            start = at
            while at < len(lines) and "-->" not in lines[at]:
                at += 1
            inside = lines[start : at + 1]
            if line.strip() == "<!-- blood":
                hidden += [(start + 2 + i, text) for i, text in enumerate(inside[1:-1])]
            elif line.startswith("<!-- planned:"):
                page.planned |= set(" ".join(inside)[len("<!-- planned:") :].replace("-->", "").split())
            page.text += [""] * len(inside)
            at += 1
            continue
        if line.strip():
            hidden = []
        page.text.append(line)
        at += 1
    return page, blocks


def assemble(blocks: list[Block], problems: list[str]) -> tuple[list[Unit], list[Unit], int]:
    """The files and manifests to check, and how many blocks are ignored."""
    units: list[Unit] = []
    manifests: list[Unit] = []
    ignored = 0
    before: Block | None = None
    for number, block in enumerate(blocks, 1):
        where = f"{block.page.name}:{block.line}"
        unknown = [word for word in block.words if word not in INFO_WORDS]
        kinds = [word for word in block.words if word in BODIES]
        if unknown or len(kinds) > 1:
            problems.append(f"{where}: `blood {' '.join(block.words)}` isn't an info string this script knows")
            continue
        if "ignore" in block.words:
            ignored += 1
            continue
        numbered = [(f"{block.page.name}:{block.line + i}", text) for i, text in enumerate(block.code)]
        if not kinds and MANIFEST_START.search("\n".join(block.code)):
            manifests.append(Unit(f"m{number}", numbered))
            continue
        first = next((text for text in block.code if text.strip() and not text.startswith("//")), "")
        if not kinds and not DECLARATION.match(first):
            problems.append(f"{where}: not a whole file. Say `blood view`, `main`, `test` or `ignore`")
            continue
        if "more" in block.words:
            if before is None or before.page is not block.page:
                problems.append(f"{where}: `more` has no block before it on this page")
                continue
            unit = units[-1]
        else:
            unit = Unit(f"b{number}", [("", f"namespace pages.b{number}")])
            units.append(unit)
        unit.lines += [(f"{block.page.name}:{line}", text) for line, text in block.hidden]
        if kinds:
            unit.lines.append((where, BODIES[kinds[0]].format(n=number)))
            unit.lines += [*numbered, (where, "}")]
        else:
            unit.lines += [(place, "" if text.startswith("namespace ") else text) for place, text in numbered]
        if kinds == ["view"] and not any(re.match(r"(pub |priv )?struct App\b", text) for _, text in unit.lines):
            unit.lines.append((where, "struct App {}"))
        before = block
    return units, manifests, ignored


def own_manifest(unit: Unit) -> str:
    """A page's `package.blood` as a member here, on this repository's btui instead of a fetched one."""
    text = "\n".join(line for _, line in unit.lines)
    text = re.sub(r"source: \.Git \{[^}]*\}", 'source: .Path { path: "../btui" }', text)
    text = re.sub(r"^\s*toolchain:.*\n", "", text, flags=re.M)
    return re.sub(r'name: "[^"]*"', f'name: "{unit.name}"', text, count=1)


def write_workspace(units: list[Unit], manifests: list[Unit], problems: list[str]) -> None:
    WORK.mkdir(parents=True, exist_ok=True)
    for old in WORK.iterdir():
        # The compiler's own folder stays: what it knows makes the next run quick.
        if old.is_dir() and old.name != ".blood":
            shutil.rmtree(old)
    shutil.copytree(ROOT / "btui", WORK / "btui", ignore=shutil.ignore_patterns("tests", ".blood"))
    members = ["btui", "pages"]
    pages = WORK / "pages"
    pages.mkdir()
    (pages / "package.blood").write_text(MANIFEST)
    for unit in units:
        (pages / f"{unit.name}.blood").write_text("\n".join(text for _, text in unit.lines) + "\n")
    for unit in manifests:
        text = own_manifest(unit)
        if text.lstrip().startswith("Workspace") or re.search(r"^Workspace\s*\{", text, re.M):
            pin = re.search(r'toolchain: "([^"]+)"', "\n".join(line for _, line in unit.lines))
            if pin and pin[1] != TOOLCHAIN:
                problems.append(f"{unit.lines[0][0]}: pins Blood {pin[1]}, and btui is on {TOOLCHAIN}")
            continue
        folder = WORK / unit.name
        folder.mkdir()
        (folder / "package.blood").write_text(text + "\n")
        # The compiler refuses a package without code.
        (folder / "docs.blood").write_text(f"namespace {unit.name}.docs\n\nfn docs() {{}}\n")
        members.append(unit.name)
    listed = ", ".join(f'"{name}"' for name in members)
    (WORK / "workspace.blood").write_text(f'Workspace {{\n    toolchain: "{TOOLCHAIN}"\n    members: [{listed}]\n}}\n')


def run_blood(args: list[str]) -> tuple[bool, str]:
    blood = shutil.which("blood") or str(Path.home() / ".blood" / "bin" / "blood")
    env = {**os.environ, "BLOOD_TOOLCHAIN": TOOLCHAIN, "NO_COLOR": "1"}
    done = subprocess.run([blood, *args], cwd=WORK, env=env, capture_output=True, text=True, timeout=TIMEOUT_S)
    return done.returncode == 0, done.stdout + done.stderr


def on_pages(output: str, units: list[Unit], manifests: list[Unit]) -> str:
    """The compiler's words, with the page and line in place of the file it saw."""
    by_name = {unit.name: unit for unit in units}

    def place(found: re.Match[str]) -> str:
        lines = by_name[found[1]].lines
        at = min(int(found[2]), len(lines)) - 1
        return lines[at][0] or lines[min(1, len(lines) - 1)][0]

    output = PLACE.sub(place, output)
    # The number beside the quoted line is the one in the compiler's file.
    output = re.sub(r"^\d+ \| ", "  | ", output, flags=re.M)
    for unit in manifests:
        output = re.sub(rf"\S*\b{unit.name}/package\.blood", unit.lines[0][0], output)
    return output


def check_code(units: list[Unit], manifests: list[Unit], problems: list[str]) -> int:
    """Checks every file in one run of the compiler and every test in another. Gives the tests run."""
    write_workspace(units, manifests, problems)
    good, output = run_blood(["check", "--all-errors"])
    if not good:
        problems.append(on_pages(output, units, manifests).strip())
        return 0
    if not any(text.startswith("test ") for unit in units for _, text in unit.lines):
        return 0
    good, output = run_blood(["test", "pages"])
    if not good:
        problems.append(on_pages(output, units, manifests).strip())
    passed = re.search(r"\bpassed=(\d+)", output)
    return int(passed[1]) if passed else 0


def anchors(path: Path) -> set[str]:
    """The names GitHub gives a page's headings."""
    seen: dict[str, int] = {}
    names = set()
    page, _ = read_page(path)
    for line in page.text:
        heading = re.match(r"#{1,6}\s+(.*?)\s*#*$", line)
        if not heading:
            continue
        words = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading[1]).lower()
        name = re.sub(r"[^\w\- ]", "", words).replace(" ", "-")
        again = seen.get(name, 0)
        seen[name] = again + 1
        names.add(f"{name}-{again}" if again else name)
    return names


def check_links(pages: list[Page], problems: list[str]) -> int:
    """Checks every relative link. Gives how many lead to a page that is planned and not there."""
    planned = 0
    for page in pages:
        for number, line in enumerate(page.text, 1):
            for target in LINK.findall(re.sub(r"`[^`]*`", "", line)):
                if re.match(r"[a-z][a-z+.-]*:", target):
                    continue
                file, _, anchor = target.partition("#")
                path = (page.path.parent / file).resolve() if file else page.path
                if not path.exists():
                    if file in page.planned:
                        planned += 1
                    else:
                        problems.append(f"{page.name}:{number}: the link to {target} leads nowhere")
                elif anchor and path.suffix == ".md" and anchor not in anchors(path):
                    problems.append(f"{page.name}:{number}: {file or 'this page'} has no heading #{anchor}")
    return planned


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("pages", nargs="*", type=Path)
    given = parser.parse_args().pages
    paths = [path.resolve() for path in given] or [
        *(path for path in [ROOT / "README.md"] if path.exists()),
        *sorted(ROOT.glob("docs/**/*.md")),
        *sorted(ROOT.glob("skills/**/*.md")),
    ]
    problems: list[str] = []
    pages: list[Page] = []
    blocks: list[Block] = []
    in_notes = 0
    for path in paths:
        page, found = read_page(path)
        pages.append(page)
        if page.name in NOTES:
            in_notes += len(found)
        else:
            blocks += found
    units, manifests, ignored = assemble(blocks, problems)
    tests = check_code(units, manifests, problems) if units or manifests else 0
    planned = check_links(pages, problems)
    for problem in problems:
        print(problem, file=sys.stderr)
    print(
        f"{len(pages)} pages, {len(blocks) - ignored} blocks checked, {tests} tests in them passed, {ignored} blocks ignored"
        + (f", {in_notes} blocks in compiler and decision notes left out" if in_notes else "")
        + (f", {planned} links to planned pages" if planned else "")
    )
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
