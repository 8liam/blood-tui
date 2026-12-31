#!/usr/bin/env python3
"""Says what of upstream is ported, from upstream's own sources and this repository's test runs.

usage: tools/parity.py upstream       read upstream's tests, exports, parts, examples and commands
       tools/parity.py write [--run]  write parity/*.md
       tools/parity.py check [--run]  fail when parity/*.md or a claim in a notes file is out of date

Without --run it uses the results of the last run, kept in .cache/tests.json and .cache/pty.json.

An upstream test counts as done only when a Blood test with the same title, in the file of the same
name, passed. An example needs the test that compares its cells with upstream's. Everything else is
matched by name, which says that it exists and not that it behaves the same, or by a line in
parity/*notes.tsv:

    kind <tab> key <tab> status <tab> where <tab> reason

`where` names the Blood symbol, test title or file that proves a `done` or `partial`, and is looked
up. `file#name` names a symbol in a Blood file, or a case of tools/pty_check.py that passed. `na` (not applicable) and `partial` need a reason.
"""

import argparse
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ElementTree
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
UPSTREAM = ROOT / ".upstream"
PACKAGE = UPSTREAM / "packages" / "tui"
LISTS = ROOT / "parity" / "upstream"
NOTES = ROOT / "parity"
RESULTS = ROOT / ".cache" / "tests.json"
PTY_CHECK = "tools/pty_check.py"
PTY_RESULTS = ROOT / ".cache" / "pty.json"
STATUSES = ("done", "partial", "missing", "na")
WORDS = {"done": "done", "partial": "partial", "missing": "missing", "na": "not applicable"}
KINDS = {
    "test": "Test cases",
    "export": "Exports",
    "part": "Component parts and methods",
    "prop": "Options and props",
    "example": "Examples",
    "command": "Commands",
}
TESTED = ("btui", "examples", "launcher")
TEST_TIMEOUT_S = 600
# These build whole apps, or time a big input, next to the other packages' tests.
SLOW_TEST_S = 180
SLOW_TESTS = (
    "launcher.init, check, build, and run work end to end",
    "launcher.the generated app builds with npx scriptc build",
    "btui.megabytes of markers, unclosed fences and broken HTML take linear time",
)


def snake(name: str) -> str:
    if name.isupper():
        return name
    return re.sub(r"(?<=[a-z0-9])(?=[A-Z])", "_", name).lower()


# Reading upstream


def run_upstream_tests() -> list[tuple[str, str]]:
    """Titles are often built in loops, so the list comes from a run and not from the text."""
    command = ["node", "--test", "--test-concurrency=4", "--test-timeout=60000", "--test-reporter=junit"]
    files = sorted(str(path) for path in (PACKAGE / "test").glob("*.test.ts"))
    done = subprocess.run(command + files, cwd=PACKAGE, capture_output=True, text=True, timeout=TEST_TIMEOUT_S)
    cases = ElementTree.fromstring(done.stdout).iter("testcase")
    return [(Path(case.get("file", "")).name.removesuffix(".test.ts"), case.get("name", "")) for case in cases]


def exported(path: Path) -> list[str]:
    names = []
    for block in re.findall(r"^export \{(.*?)\}", path.read_text(), re.S | re.M):
        block = re.sub(r"//.*", "", block)
        names += [re.sub(r"^type\s+", "", name.strip()).split(" as ")[-1] for name in block.split(",") if name.strip()]
    return names


def sources() -> str:
    return "\n".join(path.read_text() for path in sorted((PACKAGE / "src").rglob("*.ts")) if "cli" not in path.parts)


def interface_members(text: str, name: str) -> list[str]:
    found = re.search(rf"^(?:export )?interface {name}(?:<[^{{]*>)?(?: extends [^{{]*?)? ?\{{\n(.*?)^\}}", text, re.S | re.M)
    if not found:
        return []
    member = r"^  (?:readonly )?(\w+)\??(?:<[^>]*>)?[:(][^\n]*$"
    # What upstream marks internal isn't part of its API.
    body = re.sub(rf"  /\*\*(?:(?!\*/).)*?@internal.*?\*/\n{member[1:]}", "", found.group(1), flags=re.S | re.M)
    body = re.sub(r"/\*.*?\*/", "", body, flags=re.S)
    return re.findall(member, body, re.M)


def component_parts() -> list[str]:
    """Each component is an object with its parts as members, so upstream itself says what they are."""
    script = f"""
        const all = await import({json.dumps(str(PACKAGE / "src/index.ts"))})
        for (const [name, value] of Object.entries(all)) {{
            if (/^[A-Z]/.test(name) && typeof value === "object") {{
                for (const part of Object.keys(value)) console.log(`${{name}}.${{part}}`)
            }}
        }}"""
    command = ["node", "--input-type=module", "-e", script]
    return subprocess.run(command, capture_output=True, text=True, check=True).stdout.splitlines()


def read_upstream() -> None:
    LISTS.mkdir(parents=True, exist_ok=True)
    text = sources()
    exports = {
        "btui": exported(PACKAGE / "src/index.ts"),
        "btui.agent": exported(PACKAGE / "src/agent/index.ts"),
        "btui.prompt": exported(PACKAGE / "src/prompt/prompt.ts"),
    }
    every = [name for names in exports.values() for name in names]
    save("test", [f"{file}\t{title}" for file, title in run_upstream_tests()])
    save("export", [f"{space}\t{name}" for space, names in exports.items() for name in names])
    save("part", component_parts())
    save("prop", [f"{name}.{member}" for name in every for member in interface_members(text, name)])
    save("example", sorted(path.stem for path in (UPSTREAM / "examples").glob("*.ts")))
    help_text = re.search(r"const HELP = `(.*?)`", (PACKAGE / "src/cli/main.ts").read_text(), re.S)
    assert help_text
    save("command", [line.split("   ")[0].strip() for line in re.findall(r"^  npx (tui.*)$", help_text.group(1), re.M)])


def save(kind: str, keys: list[str]) -> None:
    (LISTS / f"{kind}.tsv").write_text("".join(f"{key}\n" for key in dict.fromkeys(keys)))


# Reading this repository


def run_tests() -> None:
    """Runs each package's tests at the same time: they don't depend on each other."""
    RESULTS.parent.mkdir(exist_ok=True)
    with ThreadPoolExecutor(len(TESTED)) as pool:
        RESULTS.write_text(json.dumps([case for cases in pool.map(run_package, TESTED) for case in cases]))
    # Alone, because its cases time what a terminal sees.
    done = subprocess.run([sys.executable, PTY_CHECK], cwd=ROOT, capture_output=True, text=True, timeout=TEST_TIMEOUT_S)
    if done.returncode:
        sys.exit(f"{PTY_CHECK} failed:\n{done.stdout[-4000:]}{done.stderr[-2000:]}")


def run_package(package: str) -> list[dict[str, Any]]:
    limits = [f"--timeout={name}={SLOW_TEST_S}" for name in SLOW_TESTS if name.startswith(f"{package}.")]
    done = subprocess.run(["blood", "test", package, "--json", *limits], cwd=ROOT, capture_output=True, text=True, timeout=TEST_TIMEOUT_S)
    lines = done.stdout.strip().splitlines()
    if not lines or not (cases := json.loads(lines[-1]).get("choices")):
        sys.exit(f"blood test {package} ran nothing:\n{done.stdout[-2000:]}{done.stderr[-2000:]}")
    for case in cases:
        if not passes(case):
            print(f"{package}: {case['name']} didn't pass", file=sys.stderr)
    return cases


def passes(case: dict[str, Any]) -> bool:
    return not case["refusal"] and (case.get("cached") or (case.get("observation") or {}).get("stop") == "Complete")


def passed_tests() -> set[tuple[str, str]]:
    if not RESULTS.exists():
        sys.exit("no test results: run this with --run")
    passed = set()
    for case in json.loads(RESULTS.read_text()):
        if passes(case):
            file = Path(case["path"]).name.removesuffix("_tests.blood").replace("_", "-")
            passed.add((file, title_of(case["name"])))
    return passed


def passed_in_terminal() -> set[str]:
    if not PTY_RESULTS.exists():
        sys.exit(f"no results of {PTY_CHECK}: run this with --run")
    return set(json.loads(PTY_RESULTS.read_text()))


def title_of(name: str) -> str:
    """The test's title without its namespace, which has no spaces."""
    return re.sub(r"^(?:[a-z_][\w]*\.)+", "", name)


def blood_symbols() -> dict[str, set[str]]:
    """Public names, and for each struct its public fields and methods."""
    symbols: dict[str, set[str]] = defaultdict(set)
    for path in ROOT.glob("btui/**/*.blood"):
        if "tests" in path.parts:
            continue
        text = path.read_text()
        for owner, name in re.findall(r"^pub fn (?:(\w+)\.)?(\w+)", text, re.M):
            symbols[f"{owner}.{name}" if owner else name].add(name)
            if owner:
                symbols[owner].add(name)
        for kind, name in re.findall(r"^pub (?:linear )?(struct|enum|const|trait|layer) (\w+)", text, re.M):
            symbols[name].add("")
            body = re.search(rf"^pub (?:linear )?{kind} {name}\b.*?\{{\n(.*?)^\}}", text, re.S | re.M)
            if body:
                symbols[name] |= set(re.findall(r"^    (?:pub |fn )?(\w+)", re.sub(r"///.*", "", body.group(1)), re.M))
    return symbols


def notes() -> dict[tuple[str, str], tuple[str, str, str]]:
    found = {}
    lines = [(f"parity/{path.name}:{number}", line) for path in sorted(NOTES.glob("*notes.tsv"))
             for number, line in enumerate(path.read_text().splitlines(), 1)]
    for at, line in lines:
        if not line or line.startswith("#"):
            continue
        fields = line.split("\t")
        # A test's key has a tab of its own, between its file and title.
        kind, key, rest = (fields[0], f"{fields[1]}\t{fields[2]}", fields[3:]) if fields[0] in ("test", "export") \
            else (fields[0], fields[1], fields[2:])
        rest += [""] * (3 - len(rest))
        status, where, reason = rest[:3]
        if kind not in KINDS or status not in STATUSES:
            sys.exit(f"{at}: unknown kind or status")
        if status in ("na", "partial") and not reason:
            sys.exit(f"{at}: `{status}` needs a reason")
        found[kind, key] = (status, where, reason)
    return found


# Matching

# Upstream's names that Blood keeps for itself.
KEYWORDS = {"loop": "loops", "type": "kind", "match": "found"}
# The fields a component returns in place of the callbacks it takes upstream.
CALLBACKS = {
    "onValueChange": ("changed",), "onValuesChange": ("changed",), "onCheckedChange": ("changed",), "onOffsetChange": ("changed",),
    "onOpenChange": ("open_changed",), "onExpandedChange": ("expanded_changed",), "onSelectedValuesChange": ("selected_changed",),
    "onHighlight": ("highlighted",), "onSubmit": ("submitted",), "onCancel": ("canceled",), "onPress": ("pressed",),
    "onValueCommit": ("committed",), "onKey": ("key",),
}
EVENTS_OF = {"TextareaProps": "Input"}


class Matcher:
    def __init__(self) -> None:
        self.passed = passed_tests()
        self.titles = {title for _, title in self.passed}
        self.shared = Counter(line.split("\t")[1] for line in (LISTS / "test.tsv").read_text().splitlines())
        self.terminal = passed_in_terminal()
        self.symbols = blood_symbols()
        self.notes = notes()
        self.used: set[tuple[str, str]] = set()

    def proven(self, where: str) -> bool:
        where = where.removeprefix("btui.")
        file, _, name = where.partition("#")
        if name:
            return name in self.terminal if file == PTY_CHECK else (ROOT / file).is_file() and name in self.symbols
        return where in self.symbols or where in self.titles or (ROOT / where).is_file() or (
            "." in where and where.split(".")[-1] in self.symbols.get(where.split(".")[-2], set())
        )

    def match(self, kind: str, key: str) -> tuple[str, str, str]:
        noted = self.notes.get((kind, key))
        if noted:
            self.used.add((kind, key))
            status, where, _ = noted
            if status in ("done", "partial") and not (where and self.proven(where)):
                return ("missing", where, "the note's proof wasn't found")
            return noted
        where = getattr(self, f"match_{kind}")(key)
        return ("done", where, "") if where else ("missing", "", "")

    def match_test(self, key: str) -> str:
        file, title = key.split("\t")
        if (file, title) in self.passed:
            return f"btui/tests/{file.replace('-', '_')}_tests.blood"
        # A big test file is split here, so a title only one of upstream's files has counts anywhere.
        moved = sorted(here for here, passed in self.passed if passed == title) if self.shared[title] == 1 else []
        return f"btui/tests/{moved[0].replace('-', '_')}_tests.blood" if moved else ""

    def match_export(self, key: str) -> str:
        space, name = key.split("\t")
        for wanted in (name, snake(name)):
            if wanted in self.symbols:
                return f"{space}.{wanted}"
        made = name.removeprefix("create")
        return f"{space}.{made}.new" if made != name and f"{made}.new" in self.symbols else ""

    def match_part(self, key: str) -> str:
        owner, name = key.split(".")
        return f"btui.{owner}.{snake(name)}" if snake(name) in self.symbols.get(owner, set()) else ""

    def match_prop(self, key: str) -> str:
        owner, name = key.split(".")
        members = self.symbols.get(owner, set())
        for wanted in (snake(name), KEYWORDS.get(name, snake(name))):
            if wanted in members:
                return f"btui.{owner}.{wanted}"
        # A callback prop is a field of what the component returns.
        events = f"{EVENTS_OF.get(owner, owner.removesuffix('Props'))}Events"
        for wanted in CALLBACKS.get(name, ()):
            if wanted in self.symbols.get(events, set()):
                return f"btui.{events}.{wanted}"
        return ""

    def match_example(self, key: str) -> str:
        name = key.replace("-", "_")
        return f"examples/{name}.blood" if f"{key} draws what upstream's does" in self.titles else ""

    def match_command(self, _key: str) -> str:
        return ""


# Writing


def cell(text: str) -> str:
    return text.replace("|", "\\|").replace("\t", ": ")


def render() -> tuple[dict[str, str], dict[str, Counter[str]]]:
    matcher = Matcher()
    pages = {}
    totals = {}
    for kind, title in KINDS.items():
        keys = (LISTS / f"{kind}.tsv").read_text().splitlines()
        rows = [(key, *matcher.match(kind, key)) for key in keys]
        totals[kind] = Counter(status for _, status, _, _ in rows)
        lines = [f"# {title}", "", "Written by `tools/parity.py`. Don't edit it.", "",
                 "| Upstream | Status | Here | Why |", "|---|---|---|---|"]
        lines += [f"| {cell(key)} | {WORDS[status]} | {f'`{cell(where)}`' if where else ''} | {cell(reason)} |"
                  for key, status, where, reason in rows]
        pages[f"{kind}s.md"] = "\n".join(lines) + "\n"
    unused = set(matcher.notes) - matcher.used
    if unused:
        sys.exit(f"parity/*notes.tsv names what upstream doesn't have: {sorted(unused)[:5]}")
    pages["README.md"] = summary(totals)
    return pages, totals


def summary(totals: dict[str, Counter[str]]) -> str:
    lines = ["# Parity with upstream", "",
             "Against `vercel-labs/tui` 0.5.3 at `908ff8e08622523a56d7da4afe9beafde61723d7`.",
             "Written by `tools/parity.py` from upstream's sources and this repository's test results.",
             "Don't edit it: the `notes.tsv` files hold what the script can't match by name.", "",
             "| | Upstream has | Done | Partial | Missing | Not applicable |", "|---|---:|---:|---:|---:|---:|"]
    for kind, title in KINDS.items():
        count = totals[kind]
        numbers = " | ".join(str(count[status]) for status in STATUSES)
        lines.append(f"| [{title}]({kind}s.md) | {sum(count.values())} | {numbers} |")
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("action", choices=("upstream", "write", "check"))
    parser.add_argument("--run", action="store_true", help="run `blood test` and tools/pty_check.py first")
    options = parser.parse_args()
    if options.action == "upstream":
        read_upstream()
        return
    if options.run:
        run_tests()
    pages, totals = render()
    folder = ROOT / "parity"
    if options.action == "write":
        for name, text in pages.items():
            (folder / name).write_text(text)
    else:
        stale = [name for name, text in pages.items() if not (folder / name).is_file() or (folder / name).read_text() != text]
        if stale:
            sys.exit(f"out of date, run tools/parity.py write: {', '.join(stale)}")
    for kind, count in totals.items():
        print(f"{kind:8}", " ".join(f"{status}={count[status]}" for status in STATUSES))


if __name__ == "__main__":
    main()
