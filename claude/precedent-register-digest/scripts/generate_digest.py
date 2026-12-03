#!/usr/bin/env python3
"""Generate the digest that loads a board's standing rulings into every session.

    scripts/generate_digest.py --board tasks --carrier claude --carrier codex
    scripts/generate_digest.py --board tasks
    scripts/generate_digest.py --board tasks --check

A carrier is a file an agent tool reads at the start of every session. Naming
one with `--carrier` installs the digest in it; without the option, the carriers
that already hold a digest are regenerated and no file is added.

The digest lives between its markers. Everything outside them is hand-written
and kept byte for byte, line endings included.

It holds the id, *When* and *Ruling* of each `standing` entry of the board's
`precedents.md`. Past the size bound it falls back to the id and *When*, and
past the bound again it writes nothing and exits 2, because a digest cut short
would drop the last rulings without notice.

`--check` writes nothing and exits 1 if a carrier is stale. Standard library
only.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

from generate_index import MD013_DISABLE, MD013_ENABLE, splice, write_lf
from validate_board import PRECEDENTS_NAME, repository_root

BEGIN = "<!-- BEGIN GENERATED RULINGS -->"
END = "<!-- END GENERATED RULINGS -->"

# Where each agent tool reads standing text from, relative to the repository's
# root. A rules file with no `paths` frontmatter loads in every session.
CARRIERS = {
    "claude": ".claude/rules/standing-rulings.md",
    "codex": "AGENTS.md",
}

# The opening of a carrier that does not exist yet.
SCAFFOLD = "# Standing rulings\n"

# The strictest limit among the ways an agent tool loads text at session start,
# so moving the digest to another carrier never changes what loads.
MAX_CHARACTERS = 10_000

REGISTER_FIELD = re.compile(r"^- \*\*([A-Za-z]+):\*\*[ \t]*(.*)$")


def register_entries(text: str) -> dict[str, dict[str, str]]:
    """Each level-two entry of a register, its fields joined across wrapped lines.

    The text before the first entry is the register's own statement of its
    format and is not an entry. Every line after a field, up to the next one,
    belongs to it, so a line wrapped without its indent is not lost.
    """
    entries: dict[str, dict[str, str]] = {}
    for chunk in text.split("\n## ")[1:]:
        heading, _, body = chunk.partition("\n")
        entry_id = heading.strip()
        if entry_id in entries:
            raise ValueError(f"duplicate register id {entry_id!r}")
        fields: dict[str, str] = {}
        current = None
        for line in body.splitlines():
            match = REGISTER_FIELD.match(line)
            if match:
                current = match.group(1)
                fields[current] = match.group(2).strip()
            elif current and line.strip():
                fields[current] = f"{fields[current]} {line.strip()}".strip()
        entries[entry_id] = fields
    return entries


def standing_entries(text: str) -> dict[str, dict[str, str]]:
    """The entries in force. One that cannot be read is an error, not a gap."""
    standing = {}
    for entry_id, fields in register_entries(text).items():
        status = re.match(r"(standing|retired)\b", fields.get("Status", ""))
        if not status:
            raise ValueError(f"{entry_id}: *Status* is neither standing nor retired")
        if status.group(1) == "retired":
            continue
        if not (fields.get("When") and fields.get("Ruling")):
            raise ValueError(f"{entry_id}: *When* or *Ruling* is missing or empty")
        standing[entry_id] = fields
    return standing


def render(entries: dict[str, dict[str, str]], register: str, *, index: bool) -> str:
    apply = (
        "read its *Ruling* in the register and apply it"
        if index
        else "apply its *Ruling*"
    )
    lines = [
        BEGIN,
        MD013_DISABLE,
        "",
        "This repository's owner has already ruled on the questions below: when "
        f"one fits a *When* in full, {apply} instead of asking, append the use "
        f"to the entry's *Applied* in `{register}`, and list it in your report "
        "with the entry's id, for the owner to overturn; on a partial fit, ask.",
        "",
    ]
    for entry_id, fields in entries.items():
        line = f"- `{entry_id}` **When:** {fields['When']}"
        if not index:
            line += f" **Ruling:** {fields['Ruling']}"
        # A relative link resolves from the register, not from a carrier.
        line = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", line)
        # A comment could end the region early, or hide text from a reader.
        if "<!--" in line:
            raise ValueError(f"{entry_id}: an HTML comment in *When* or *Ruling*")
        lines.append(line)
    if not entries:
        lines.append("No ruling is standing.")
    lines += ["", MD013_ENABLE, END]
    return "\n".join(lines)


def read_exact(path: Path) -> str:
    """The file's text with its own line endings, or nothing if it is absent."""
    if not path.is_file():
        return ""
    with path.open(encoding="utf-8", newline="") as handle:
        return handle.read()


def install(current: str, block: str, where: str) -> str:
    """`current` with the digest in its region, which is appended if missing."""
    text = current or SCAFFOLD
    eol = "\r\n" if "\r\n" in text else "\n"
    if BEGIN not in text and END not in text:
        gap = eol if text.endswith("\n") else eol * 2
        text += f"{gap}{BEGIN}{eol}{END}{eol}"
    return splice(text, block.replace("\n", eol), where, BEGIN, END)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--board", type=Path, required=True, help="board root directory")
    parser.add_argument(
        "--carrier",
        action="append",
        choices=sorted(CARRIERS),
        help="install the digest for this tool; repeatable. Default: those installed",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="report staleness without writing; exit 1 if a carrier would change",
    )
    args = parser.parse_args()

    register = args.board.resolve() / PRECEDENTS_NAME
    if not register.is_file():
        print(f"no precedent register: {register}", file=sys.stderr)
        return 2
    root = repository_root(args.board)

    carriers = {name: root / target for name, target in CARRIERS.items()}
    current = {name: read_exact(path) for name, path in carriers.items()}
    chosen = args.carrier or [name for name in CARRIERS if BEGIN in current[name]]
    if not chosen:
        print("no digest is installed; name a --carrier to install one", file=sys.stderr)
        return 2
    for name in chosen:
        if carriers[name].resolve().name == "CLAUDE.md":
            print(f"{carriers[name]} is a link to a CLAUDE.md", file=sys.stderr)
            return 2

    where = register.relative_to(root).as_posix()
    try:
        entries = standing_entries(register.read_text(encoding="utf-8"))
        block = render(entries, where, index=False)
    except ValueError as error:
        print(f"{register}: {error}", file=sys.stderr)
        return 2

    if len(block) > MAX_CHARACTERS:
        block = render(entries, where, index=True)
        if len(block) > MAX_CHARACTERS:
            print(
                f"the index form is {len(block)} characters, past the bound of "
                f"{MAX_CHARACTERS}: nothing was written. Retire or shorten entries.",
                file=sys.stderr,
            )
            return 2
        print(
            f"The rulings pass {MAX_CHARACTERS} characters: the digest takes the "
            "index form, id and *When* only."
        )

    updated = {
        name: install(current[name], block, CARRIERS[name])
        for name in dict.fromkeys(chosen)
    }
    stale = [name for name in updated if updated[name] != current[name]]
    for name in stale:
        if args.check:
            print(f"STALE: {CARRIERS[name]} does not match the register")
            continue
        carriers[name].parent.mkdir(parents=True, exist_ok=True)
        write_lf(carriers[name], updated[name])
        print(f"Wrote {CARRIERS[name]}")
    if not stale:
        print(f"OK: {len(updated)} carrier(s) match the register")
    return 1 if stale and args.check else 0


if __name__ == "__main__":
    sys.exit(main())
