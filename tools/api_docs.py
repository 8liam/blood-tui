#!/usr/bin/env python3
"""Keeps docs/reference in step with the public declarations of btui/.

`check` fails when a public item is named nowhere in docs/reference, when a public struct or enum
has no table there, or when a generated part differs from the source. `write` refreshes those parts.

A generated part sits between two comments, and is made of declarations and their doc comments:

    <!-- fields: ButtonOptions -->        a struct's fields: name, type, default, meaning
    <!-- end -->
    <!-- cases: Surface -->               an enum's cases
    <!-- functions: Clock, Frame.text --> functions, and every method of a type
    <!-- consts: BOLD, DIM -->            constants, with their types and values
    <!-- values: Theme = default_theme --> a struct's fields as these functions fill them in

A component's options leave out those of `RootProps` that mean the same there, and name the ones the
component doesn't take.
"""

import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "btui"
PAGES = ROOT / "docs" / "reference"
# Directories that aren't documented here: tests, and the agent server, which has its own page.
SKIPPED = ("tests", "agent")

# Public only because another file of btui needs it, with its methods. No app has a use for it.
INTERNAL = {
    "LookSet": "the frame's store of each component's look; `Look` is what an app sets",
    "PrivateRect": "the frame's record of what to hide from agents; no public function takes one",
    "TerminalCore": "the half of `Terminal` that does no system call, apart so its bytes can be tested",
    "TerminalModes": "what `Terminal.open` hands `TerminalCore`; `TerminalOptions` is the public one",
    "WakeSys": "the FFI service behind `Waker.wake`, which `Live` provides",
}
# Public structs whose fields need no table, and why.
UNTABLED = {
    "GlyphChanges": "the fields of `Glyphs`, each an `Option`",
    "SpacingChanges": "the fields of `Spacing`, each an `Option`",
}
# A component's handle holds these two, which components.md explains once.
HANDLE = {"root", "props"}
SHARED = "RootProps"

DECLARATION = re.compile(r"^pub (?:shareable )?(?:extern )?(fn|struct|enum|trait|const|layer|service) ([\w.]+)")
FIELD = re.compile(r"^pub (\w+): (.*)$", re.S)
CASE = re.compile(r"^(\w+)(.*)$", re.S)
MARKER = re.compile(r"<!-- (\w+): ([^>\n]+?) -->\n(.*?)<!-- end -->", re.S)
PRIVATE = re.compile(r"^(?:priv )?const (\w+): [^=\n]+ = (.+)$", re.M)
CONSTANT = re.compile(r"(?<== )[A-Z][A-Z_]+\b")
OPENING = re.compile(r"^<!-- \w+: .*-->$", re.M)
CODE = re.compile(r"```.*?```", re.S)


@dataclass
class Member:
    name: str
    type: str
    default: str | None
    doc: str


@dataclass
class Item:
    kind: str
    name: str
    doc: str
    signature: str
    path: str
    line: int
    members: list[Member] = field(default_factory=list)
    body: str = ""

    @property
    def owner(self) -> str:
        return self.name.rpartition(".")[0]


def closing(text: str, start: int) -> int:
    """The index just after the bracket that closes the one at `start`."""
    depth = 0
    at = start
    while at < len(text):
        char = text[at]
        if char == '"':
            at = string_end(text, at)
            continue
        if text.startswith("//", at):
            at = line_end(text, at)
            continue
        if char in "([{":
            depth += 1
        elif char in ")]}":
            depth -= 1
            if depth == 0:
                return at + 1
        at += 1
    raise ValueError(f"nothing closes the bracket in {text[start:start + 60]!r}")


def line_end(text: str, at: int) -> int:
    end = text.find("\n", at)
    return len(text) if end < 0 else end


def string_end(text: str, at: int) -> int:
    at += 1
    while text[at] != '"':
        at += 2 if text[at] == "\\" else 1
    return at + 1


def one_line(text: str) -> str:
    text = re.sub(r"\s+", " ", text).strip()
    return re.sub(r",? ([)\]])", r"\1", re.sub(r"([(\[]) ", r"\1", text))


def signature_end(text: str, start: int) -> int:
    """Where a function's body starts: braces after `needs`, `fails` and `from` are its type's."""
    at = start
    while at < len(text):
        char = text[at]
        if char in "([":
            at = closing(text, at)
        elif char == "{":
            if not re.search(r"\b(needs|fails|from) $", text[start:at]):
                return at
            at = closing(text, at)
        elif char == "=" and text[at - 1] == " " and text[at + 1] == " ":
            return at
        else:
            at += 1
    return at


def split_default(text: str) -> tuple[str, str | None]:
    depth = 0
    for at, char in enumerate(text):
        if char in "([{<":
            depth += 1
        elif char in ")]}" or (char == ">" and text[at - 1] != "-"):
            depth -= 1
        elif char == "=" and depth == 0:
            return one_line(text[:at]), one_line(text[at + 1 :])
    return one_line(text), None


def entries(body: str) -> list[tuple[str, str]]:
    """The members of a struct or an enum, each with its doc."""
    found: list[tuple[str, str]] = []
    doc: list[str] = []
    at = 0
    while at < len(body):
        if body[at] in " \n,":
            at += 1
        elif body.startswith("///", at):
            end = line_end(body, at)
            doc.append(body[at + 3 : end].strip())
            at = end
        elif body.startswith("//", at) or body[at] == "@":
            at = line_end(body, at)
        else:
            start = at
            while at < len(body) and body[at] not in "\n,":
                if body.startswith("//", at):
                    break
                if body[at] == '"':
                    at = string_end(body, at)
                elif body[at] in "([{":
                    at = closing(body, at)
                elif body[at] == "<" and (end := body.find(">", at)) > 0:
                    at = end
                else:
                    at += 1
            found.append((body[start:at].strip(), " ".join(doc)))
            doc = []
    return found


def members(kind: str, body: str) -> list[Member]:
    found = []
    for text, doc in entries(body):
        if kind == "struct" and (match := FIELD.match(text)):
            type_, default = split_default(match[2])
            found.append(Member(match[1], type_, default, doc))
        elif kind == "enum" and (match := CASE.match(text)):
            found.append(Member(match[1], one_line(match[2]), None, doc))
    return found


def parse(path: Path) -> list[Item]:
    text = path.read_text()
    space = re.search(r"^namespace ([\w.]+)", text, re.M)
    prefix = space[1].removeprefix("btui").removeprefix(".") if space else ""
    items = []
    doc: list[str] = []
    at = 0
    while at < len(text):
        end = line_end(text, at)
        line = text[at:end]
        if line.startswith("///"):
            doc.append(line[3:].removeprefix(" ").rstrip())
        elif match := DECLARATION.match(line):
            kind, name = match[1], match[2]
            item = Item(kind, f"{prefix}.{name}" if prefix else name, "\n".join(doc), "", str(path.relative_to(ROOT)), text.count("\n", 0, at) + 1)
            if kind == "fn":
                start = signature_end(text, at)
                item.signature = one_line(text[at:start]).removeprefix("pub fn ")
                if prefix:
                    item.signature = f"{prefix}.{item.signature}"
                if text[start : start + 1] == "{":
                    item.body = text[start + 1 : closing(text, start) - 1]
            elif kind == "const":
                item.signature = line.removeprefix("pub const ")
            elif kind not in ("layer", "service"):
                start = text.index("{", at)
                stop = closing(text, start)
                item.signature = one_line(text[at:start])
                item.members = members(kind, text[start + 1 : stop - 1])
                end = line_end(text, stop)
            items.append(item)
            doc = []
        elif not line.startswith("@"):
            doc = []
        at = end + 1
    return items


def with_values(text: str, private: dict[str, str]) -> str:
    """A reader can't look up a private constant, so a default that names one shows its value."""
    return CONSTANT.sub(lambda match: private.get(match[0], match[0]), text)


def public_items() -> dict[str, Item]:
    found: dict[str, Item] = {}
    private: dict[str, str] = {}
    for path in sorted(SOURCE.rglob("*.blood")):
        if path.relative_to(SOURCE).parts[0] in SKIPPED:
            continue
        for item in parse(path):
            found.setdefault(item.name, item)
        private.update(PRIVATE.findall(path.read_text()))
    for item in found.values():
        item.signature = with_values(item.signature, private)
        for member in item.members:
            member.default = member.default and private.get(member.default, member.default)
    return found


def cell(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip().replace("|", "\\|")


def code(text: str | None) -> str:
    return f"`{cell(text)}`" if text else ""


def table(head: list[str], rows: list[list[str]]) -> str:
    used = [at for at in range(len(head)) if any(row[at] for row in rows)]
    lines = [[head[at] for at in used], ["---"] * len(used), *([row[at] for at in used] for row in rows)]
    return "".join(f"| {' | '.join(line)} |\n" for line in lines)


def find(items: dict[str, Item], name: str, kind: str) -> Item:
    item = items.get(name)
    if item is None or item.kind != kind:
        raise LookupError(f"no public {kind} `{name}` in btui")
    return item


def fields_part(items: dict[str, Item], name: str) -> str:
    item = find(items, name, "struct")
    shared = {member.name: member for member in items[SHARED].members}
    is_options = name.endswith("Props") and name != SHARED
    rows = []
    for member in item.members:
        same = shared.get(member.name)
        if is_options and not member.doc and same and same.type == member.type and same.default == member.default:
            continue
        rows.append([code(member.name), code(member.type), code(member.default), cell(member.doc)])
    out = table(["Field", "Type", "Default", "Meaning"], rows)
    missing = [code(name) for name in shared if name not in {member.name for member in item.members}]
    if is_options and missing:
        out += f"\nIt doesn't take the shared {', '.join(missing)}.\n"
    return out


def cases_part(items: dict[str, Item], name: str) -> str:
    members = find(items, name, "enum").members
    if not any(member.doc for member in members):
        return ", ".join(code(f".{member.name}{member.type}") for member in members) + "\n"
    return table(["Case", "Meaning"], [[code(f".{member.name}{member.type}"), cell(member.doc)] for member in members])


def functions_part(items: dict[str, Item], names: str) -> str:
    out = []
    for name in names.split(", "):
        found = [item for item in items.values() if item.kind == "fn" and name in (item.name, item.owner)]
        if not found:
            raise LookupError(f"no public function or method of `{name}` in btui")
        out += [f"- `{item.signature}`<br>{cell(CODE.sub('', item.doc))}\n" for item in found]
    return "".join(out)


def consts_part(items: dict[str, Item], names: str) -> str:
    rows = []
    for name in names.split(", "):
        type_, value = split_default(find(items, name, "const").signature.partition(": ")[2])
        rows.append([code(name), code(type_), code(value), cell(items[name].doc)])
    return table(["Constant", "Type", "Value", "Meaning"], rows)


def values_part(items: dict[str, Item], spec: str) -> str:
    name, _, makers = spec.partition(" = ")
    columns = []
    for maker in makers.split(", "):
        lines = re.findall(r"^\s+(\w+): (.+)$", find(items, maker, "fn").body, re.M)
        columns.append({key: value.strip('"') for key, value in lines})
    rows = [
        [code(member.name), *(code(column.get(member.name)) for column in columns), cell(member.doc)]
        for member in find(items, name, "struct").members
    ]
    return table(["Field", *(code(maker) for maker in makers.split(", ")), "Meaning"], rows)


PARTS = {
    "fields": fields_part,
    "cases": cases_part,
    "functions": functions_part,
    "consts": consts_part,
    "values": values_part,
}


def refresh(items: dict[str, Item], page: str) -> str:
    def part(match: re.Match[str]) -> str:
        if match[1] not in PARTS:
            raise LookupError(f"no kind of table `{match[1]}`")
        return f"<!-- {match[1]}: {match[2]} -->\n{PARTS[match[1]](items, match[2])}<!-- end -->"

    if len(OPENING.findall(page)) != len(MARKER.findall(page)):
        raise LookupError("a generated part has no `<!-- end -->`")
    return MARKER.sub(part, page)


def problems(items: dict[str, Item], pages: dict[Path, str]) -> list[str]:
    found = []
    text = "\n".join(pages.values())
    tabled = {(kind, name.split(" = ")[0]) for kind, name, _ in MARKER.findall(text)}
    for item in items.values():
        if item.name in INTERNAL or item.owner in INTERNAL:
            continue
        where = f"{item.path}:{item.line}"
        if not re.search(rf"(?<![\w.]){re.escape(item.name)}(?!\w)", re.sub(r"\bbtui\.", "", text)):
            found.append(f"{where}: `{item.name}` is in no page")
        if not item.doc.strip():
            found.append(f"{where}: `{item.name}` has no doc comment")
        names = {member.name for member in item.members}
        if not names or item.name in UNTABLED or names == HANDLE:
            continue
        if item.kind == "struct" and not {("fields", item.name), ("values", item.name)} & tabled:
            found.append(f"{where}: `{item.name}` has no table of its fields")
        if item.kind == "enum" and ("cases", item.name) not in tabled:
            found.append(f"{where}: `{item.name}` has no table of its cases")
    for name in (*INTERNAL, *UNTABLED):
        if name not in items:
            found.append(f"tools/api_docs.py: `{name}` is excused, and isn't in btui")
    return found


def main() -> int:
    if len(sys.argv) != 2 or sys.argv[1] not in ("check", "write"):
        print("usage: python3 tools/api_docs.py check|write", file=sys.stderr)
        return 2
    items = public_items()
    pages = {path: path.read_text() for path in sorted(PAGES.glob("*.md"))}
    failed = []
    for path, page in pages.items():
        name = path.relative_to(ROOT)
        try:
            fresh = refresh(items, page)
        except LookupError as error:
            failed.append(f"{name}: {error}")
            continue
        if fresh == page:
            continue
        if sys.argv[1] == "write":
            path.write_text(fresh)
            pages[path] = fresh
            print(f"wrote {name}")
        else:
            failed.append(f"{name}: a generated part is out of date: run `python3 tools/api_docs.py write`")
    failed += problems(items, pages)
    for problem in failed:
        print(problem)
    print(f"{len(items)} public items, {len(INTERNAL)} internal, {len(pages)} pages, {len(failed)} problems")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
