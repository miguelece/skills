#!/usr/bin/env python3
"""Regenerate a research base's index inside README.md's delimited block.

    scripts/index.py --base <base>
    scripts/index.py --base <base> --check
    scripts/index.py --base <base> --undigested
    scripts/index.py --base <base> --outflow
    scripts/index.py --base <base> --graph <layer>/<file> [--depth N]

Derives the index tables from each record's frontmatter, so the one place a
record's status and confidence are recorded is the record itself. Everything
between the BEGIN/END markers is owned by this script; everything outside them —
the pipeline description, the privacy split, the conventions — is hand-written
and never touched.

**The glossary is a second region, written only where its own markers are**,
`<!-- BEGIN GENERATED GLOSSARY -->` and `<!-- END GENERATED GLOSSARY -->`: the
entries under *Terms* in `references/research-base-glossary.md`, which ships
one directory up from this script. A README without those markers gets no
glossary and is not refused for it.

`--check` rewrites nothing and exits 1 if either region is stale, the glossary's
included when the glossary has changed, for use as a pre-commit or review gate.

**The index lists every record in every tracked layer the base's `base.json`
declares** — exactly the population `validate_base.py` checks, read through its
`read_layers` and its `NON_RECORDS`, so the two cannot disagree about what a
record is. A layer keeps the name the base gives it, and each row links
`<layer>/<file>`. **Each tracked layer gets its own table**, under a level-3
heading of its directory name, an empty layer included, so records of different
kinds, such as findings and the proposals that cite them, are never ranked in
one list; place the markers under a level-2 heading. **A base without
`base.json` is refused, not guessed at**: exit 2 with the validator's rule id,
never a fallback to a `findings/` directory that happens to exist. **So is a
declared tracked layer missing from disk, but not an untracked one**, which
every fresh clone lacks and the index never reads. **So is a base holding a
record that is not UTF-8**: exit 2, naming every such record with
`record-not-utf8`, with or without `--check`, so `--check`'s exit 1 still means
*stale* and nothing else.

**`--undigested` is the only mode that reads the untracked layer**, and it
reads names, never contents. It prints, one per line and sorted, the
layer-relative name of every file under each untracked layer that no tracked
record's `sources` names, less every one the base's `declined-captures.txt`
names, and writes nothing. A name matches an entry given as the layer-relative
path, as that path without `.md`, or as a directory prefix ending `/`; a decline
line matches the same way. Undigested is therefore derived, never stored. The
decline list is hand-written and tracked at the base root, one line per declined
capture: its name, the date it was declined (`YYYY-MM-DD`) and the reason,
which is the rest of the line, separated by spaces; a line with no reason is
still valid, and blank lines are skipped. An absent list is an empty one. A
line that does not parse is reported with `decline-line-malformed`, naming the
line, and the mode exits 2 and lists nothing rather than guess what was meant.

**`--outflow` lists, for each tracked record, the tracked records in other
layers whose `sources` name it**, one line per record, `<record> <- <citers>`,
or `<record> <- nothing` where none does, and writes nothing. A record is named
by its base-relative path, `<layer>/<file>`, with or without `.md`, or by a
directory prefix ending `/`. A citation from the record's own layer is not
counted. The reverse view is therefore derived, never stored: no record carries
the list of what cites it. A record that does not decode is refused with exit 2,
as the index refuses it.

**`--graph RECORD [--depth N]` draws one record's citation neighbourhood** as
bare Mermaid `flowchart` source on stdout, without a Markdown fence, and writes
nothing. `RECORD` is named as `--outflow` names a record; one naming no tracked
record is refused with exit 2, and so is a record that does not decode. Nodes
are tracked records, labelled `<layer>/<file>`, and the `sources` entries that
name no tracked record, labelled by their entry text, read from frontmatter
alone: the untracked layer is never opened, not even for names. An entry
naming a URL or another repository (`<repo>:<path>`, `<repo>@<sha>`) is left
out. An edge runs from a record to each entry its `sources` names, less a
citation from its own layer, as `--outflow` drops it; `informs` is not read.
The neighbourhood is `RECORD` and every node within `--depth` steps of it, the
edges followed both ways; `--depth` defaults to 2, which reaches an idea's
findings and their captures, and is refused without `--graph`. Node ids are
generated and labels quoted, so no file name can break the syntax.

**The base is an argument, not a location.** This script is bundled into a skill
payload, where no base exists at any depth, so deriving one from `__file__`
would find nothing. `validate_base.py --base` takes the directory it operates on
for the same reason.

Standard library only. Frontmatter is read through `validate_base.py`, the base's
one parser, which sits beside this script in every bundle that carries it.
"""

from __future__ import annotations

import argparse
import re
import sys
from datetime import date
from pathlib import Path

import validate_base

BEGIN = "<!-- BEGIN GENERATED INDEX -->"
END = "<!-- END GENERATED INDEX -->"

# The glossary sits in references/, a sibling of this script's scripts/
# directory, in a source tree and in a bundle alike.
GLOSSARY = Path(__file__).resolve().parent.parent / "references" / "research-base-glossary.md"
GLOSSARY_BEGIN = "<!-- BEGIN GENERATED GLOSSARY -->"
GLOSSARY_END = "<!-- END GENERATED GLOSSARY -->"
TERMS = "## Terms"

# Open work first, settled last, so what can still be acted on is read first.
# A layer that declares its own `statuses` ranks them in its declaration order
# instead. Anything unrecognized sorts after the known ones, and so does a
# frozen record, which renders its regime in the status column.
STATUS_RANK = {"exploring": 0, "supported": 1, "promoted": 2}


def read_frontmatter(text: str) -> dict[str, str]:
    """Return the top-level scalar fields of a leading `--- ... ---` block.

    A view over `validate_base.read_frontmatter`, the base's one parser: list
    values are irrelevant to the index and are dropped here, so this function
    returns scalars alone while nothing is parsed twice.
    """
    return {
        key: value
        for key, value in validate_base.read_frontmatter(text).items()
        if isinstance(value, str)
    }


def tracked_records(
    base: Path, layers: dict[str, dict]
) -> tuple[list[tuple[str, str, Path, str]], list[validate_base.Finding]]:
    """Every record in every tracked layer, as (layer, `<layer>/<file>`, path, text).

    Returned with the refusals for every record that does not decode, read
    through `validate_base.read_record`; any refusal means the records are not
    to be used.
    """
    records: list[tuple[str, str, Path, str]] = []
    refusals: list[validate_base.Finding] = []
    for directory in sorted(layers):
        if not layers[directory]["tracked"]:
            continue
        for path in sorted((base / directory).glob("*.md")):
            if path.name.lower() in validate_base.NON_RECORDS:
                continue
            text, unreadable = validate_base.read_record(base, path)
            if text is None:
                refusals.extend(unreadable)
                continue
            linked = f"{Path(directory).as_posix()}/{path.name}"
            records.append((directory, linked, path, text))
    return records, refusals


def load_records(
    base: Path, layers: dict[str, dict]
) -> tuple[list[dict[str, str]], list[validate_base.Finding]]:
    """Every record in every tracked layer, each linked `<layer>/<file>`."""
    records, refusals = tracked_records(base, layers)
    rows: list[dict[str, str]] = []
    for directory, linked, path, text in records:
        front = read_frontmatter(text)
        front["_path"] = linked
        front["_layer"] = directory
        front.setdefault("title", path.stem)
        rows.append(front)
    return rows, refusals


def status_rank(row: dict[str, str], layers: dict[str, dict]) -> int:
    """Where a row's status sorts: its layer's declared order, else the default."""
    declared = layers.get(row.get("_layer", ""), {}).get("statuses")
    ranks = {name: i for i, name in enumerate(declared)} if declared else STATUS_RANK
    return ranks.get(row.get("status", ""), 99)


def layer_of(row: dict[str, str]) -> str:
    """The layer a row belongs to: its tag, else the directory of its link."""
    return row.get("_layer") or row["_path"].rsplit("/", 1)[0]


def render(rows: list[dict[str, str]], layers: dict[str, dict] | None = None) -> str:
    """One table per tracked layer, under its directory name, open work first.

    Every tracked layer `layers` declares gets its table, an empty one too, so
    a layer with no records yet is seen to exist rather than missed.
    """
    layers = layers or {}
    names = {layer_of(row) for row in rows}
    names |= {name for name, layer in layers.items() if layer.get("tracked")}
    lines = [
        BEGIN,
        "",
        f"*{len(rows)} record(s). Generated by `scripts/index.py` — do not edit by hand.*",
    ]
    for name in sorted(names):
        lines += [
            "",
            f"### {Path(name).as_posix()}",
            "",
            "| Record | Status | Confidence | Updated |",
            "| --- | --- | --- | --- |",
        ]
        lines += render_rows(
            sorted(
                (row for row in rows if layer_of(row) == name),
                key=lambda r: (status_rank(r, layers), r["title"].lower()),
            )
        )
    lines += ["", END]
    return "\n".join(lines)


def render_rows(ordered: list[dict[str, str]]) -> list[str]:
    """One table row per record, in the order given."""
    lines: list[str] = []
    for row in ordered:
        title = row.get("title", row["_path"])
        if row.get("regime") == "frozen":
            # A frozen record carries neither field by contract; `?` would read
            # as a defect in it rather than as its regime.
            status, confidence = "frozen", "—"
        else:
            status = row.get("status", "?")
            confidence = row.get("confidence", "?")
        updated = row.get("updated", "?")
        lines.append(
            f"| [{title}]({row['_path']}) | {status} | {confidence} | {updated} |"
        )
    return lines


DECLINE_FILE = "declined-captures.txt"
DECLINE_DATE = re.compile(r"\d{4}-\d{2}-\d{2}")


def names_entry(entry: str, name: str) -> bool:
    """Whether a `sources` or decline entry names this layer-relative file."""
    if entry.endswith("/"):
        return name.startswith(entry)
    return name == entry or (name.endswith(".md") and name[: -len(".md")] == entry)


def cited_entries(
    base: Path, layers: dict[str, dict]
) -> tuple[list[str], list[validate_base.Finding]]:
    """Every `sources` entry of every record in every tracked layer."""
    records, refusals = tracked_records(base, layers)
    entries = [entry for *_, text in records for entry in sources_of(text)]
    return entries, refusals


def sources_of(text: str) -> list[str]:
    """A record's `sources`, as a list whether written as a scalar or a list."""
    sources = validate_base.read_frontmatter(text).get("sources", [])
    return [sources] if isinstance(sources, str) else sources


def outflow(
    base: Path, layers: dict[str, dict]
) -> tuple[list[tuple[str, list[str]]], list[validate_base.Finding]]:
    """Each tracked record, with the records in other layers whose `sources` name it.

    A record is named by its base-relative path, `<layer>/<file>`, with or
    without `.md`, or by a directory prefix ending `/`. A citation from the
    record's own layer is not counted: the view is of where evidence flows out
    of its layer. An empty list means nothing names the record.
    """
    records, refusals = tracked_records(base, layers)
    if refusals:
        return [], refusals
    edges = citations(records)
    return [
        (linked, list(dict.fromkeys(
            citer for citer, cited, tracked in edges if tracked and cited == linked
        )))
        for _, linked, _, _ in records
    ], []


# A `sources` entry naming a URL (`https://...`) or another repository
# (`<repo>:<path>`, `<repo>@<sha>`), told apart by its form alone.
ELSEWHERE = re.compile(r"^[^/\s:@]+(?::|@[0-9a-fA-F]{7,40}$)")


def citations(
    records: list[tuple[str, str, Path, str]],
) -> list[tuple[str, str, bool]]:
    """Every `sources` edge, as (citer, cited, whether cited is a tracked record).

    A tracked record is cited as `outflow` names it, less a citation from the
    citer's own layer. An entry naming no tracked record is cited by its own
    text, read from frontmatter alone, unless it names a URL or another
    repository, which is left out.
    """
    edges: list[tuple[str, str, bool]] = []
    for directory, citer, _, text in records:
        for entry in sources_of(text):
            named = [
                (other, linked) for other, linked, _, _ in records
                if names_entry(entry, linked)
            ]
            edges += [
                (citer, linked, True) for other, linked in named if other != directory
            ]
            if not named and not ELSEWHERE.match(entry):
                edges.append((citer, entry, False))
    return edges


def graph(
    base: Path, layers: dict[str, dict], record: str, depth: int
) -> tuple[list[str], list[validate_base.Finding]]:
    """One record's citation neighbourhood, as Mermaid `flowchart` source lines.

    The neighbourhood is the record and every node within `depth` steps of it
    through `citations`, followed both ways. Node ids are generated and labels
    quoted, so no name can break the syntax.
    """
    records, refusals = tracked_records(base, layers)
    if refusals:
        return [], refusals
    matches = [
        linked for _, linked, _, _ in records
        if not record.endswith("/") and names_entry(record, linked)
    ]
    if not matches:
        return [], [(record, "record-unknown", "names no tracked record")]
    edges = {(citer, cited) for citer, cited, _ in citations(records)}
    reached, frontier = {matches[0]}, {matches[0]}
    for _ in range(depth):
        frontier = {
            far for near_a, near_b in edges
            for near, far in ((near_a, near_b), (near_b, near_a))
            if near in frontier and far not in reached
        }
        reached |= frontier
    ids = {label: f"n{i}" for i, label in enumerate(sorted(reached))}
    lines = ["flowchart LR"]
    lines += [f'    {ids[label]}["{label.replace(chr(34), "#quot;")}"]' for label in ids]
    lines += [
        f"    {ids[citer]} --> {ids[cited]}"
        for citer, cited in sorted(edges) if citer in reached and cited in reached
    ]
    return lines, []


def declined_entries(base: Path) -> tuple[list[str], list[validate_base.Finding]]:
    """The names the decline list holds; an absent list is an empty one."""
    path = base / DECLINE_FILE
    if not path.is_file():
        return [], []
    entries: list[str] = []
    refusals: list[validate_base.Finding] = []
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        fields = line.split()
        valid = len(fields) >= 2 and DECLINE_DATE.fullmatch(fields[1]) is not None
        if valid:
            try:
                date.fromisoformat(fields[1])
            except ValueError:
                valid = False
        if not valid:
            refusals.append((
                f"{DECLINE_FILE}:{number}", "decline-line-malformed",
                f"expected '<name> <YYYY-MM-DD> [<reason>]', got {line.strip()!r}",
            ))
            continue
        entries.append(fields[0])
    return entries, refusals


def undigested(
    base: Path, layers: dict[str, dict]
) -> tuple[list[str], list[validate_base.Finding]]:
    """The untracked layers' file names no record cites and no line declines.

    Reads each untracked file's name only, never its contents.
    """
    cited, refusals = cited_entries(base, layers)
    declined, malformed = declined_entries(base)
    refusals += malformed
    if refusals:
        return [], refusals
    entries = cited + declined
    names: list[str] = []
    for directory in sorted(layers):
        root = base / directory
        if layers[directory]["tracked"] or not root.is_dir():
            continue
        for path in root.rglob("*"):
            if path.is_file():
                name = path.relative_to(root).as_posix()
                if not any(names_entry(entry, name) for entry in entries):
                    names.append(name)
    return sorted(names), []


def render_glossary(glossary: str) -> str:
    """The glossary's entries, everything under its *Terms* heading, delimited."""
    entries = glossary.split(f"\n{TERMS}\n", 1)[1].strip()
    return "\n".join([
        GLOSSARY_BEGIN,
        "",
        f"*Generated by `scripts/index.py` from `references/{GLOSSARY.name}` — "
        "do not edit by hand.*",
        "",
        entries,
        "",
        GLOSSARY_END,
    ])


def splice(text: str, block: str, begin: str = BEGIN, end: str = END) -> str:
    """Replace what lies between `begin` and `end`, the markers included."""
    start, stop = text.find(begin), text.find(end)
    if start == -1 or stop == -1 or stop < start:
        name = "index" if begin == BEGIN else "glossary"
        raise SystemExit(
            f"README.md has no generated-{name} block. Add these markers where "
            f"the {name} belongs:\n\n{begin}\n{end}"
        )
    return text[:start] + block + text[stop + len(end) :]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--base",
        type=Path,
        required=True,
        help="research base holding base.json and README.md",
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--check",
        action="store_true",
        help="report staleness without writing; exit 1 if the index would change",
    )
    mode.add_argument(
        "--undigested",
        action="store_true",
        help="list the untracked layer's files no record cites and none declined",
    )
    mode.add_argument(
        "--outflow",
        action="store_true",
        help="list each tracked record with the records in other layers citing it",
    )
    mode.add_argument(
        "--graph",
        metavar="RECORD",
        help="print RECORD's citation neighbourhood as Mermaid flowchart source",
    )
    parser.add_argument(
        "--depth",
        type=int,
        help="with --graph, the steps from RECORD to draw, both ways (default 2)",
    )
    args = parser.parse_args()
    if args.depth is not None and args.graph is None:
        parser.error("--depth is valid only with --graph")
    if args.depth is not None and args.depth < 0:
        parser.error("--depth must not be negative")

    base = args.base
    if not base.is_dir():
        print(f"not a directory: {base}", file=sys.stderr)
        return 2

    # Refused with the validator's own rule ids, so a reader meets one
    # vocabulary for one failure whichever script reported it. An untracked
    # layer is exempt, as it is there: it is absent on every fresh clone, and
    # the index never reads it.
    layers, refusals = validate_base.read_layers(base)
    if layers is not None:
        refusals = [
            (directory, "layer-directory-missing",
             f"declared in {validate_base.BASE_FILE} but not on disk")
            for directory in sorted(layers)
            if layers[directory]["tracked"] and not (base / directory).is_dir()
        ]
    if refusals:
        for name, rule, message in refusals:
            print(f"{name}: [{rule}] {message}", file=sys.stderr)
        return 2

    if args.undigested:
        names, refusals = undigested(base, layers)
        for name, rule, message in refusals:
            print(f"{name}: [{rule}] {message}", file=sys.stderr)
        if refusals:
            return 2
        for name in names:
            print(name)
        return 0

    if args.outflow:
        listing, refusals = outflow(base, layers)
        for name, rule, message in refusals:
            print(f"{name}: [{rule}] {message}", file=sys.stderr)
        if refusals:
            return 2
        for record, citers in listing:
            print(f"{record} <- {', '.join(citers) or 'nothing'}")
        return 0

    if args.graph is not None:
        depth = 2 if args.depth is None else args.depth
        lines, refusals = graph(base, layers, args.graph, depth)
        for name, rule, message in refusals:
            print(f"{name}: [{rule}] {message}", file=sys.stderr)
        if refusals:
            return 2
        print("\n".join(lines))
        return 0

    readme = base / "README.md"
    if not readme.is_file():
        print(f"no README.md at {readme}", file=sys.stderr)
        return 2

    # Refused rather than indexed without them: an index silently missing a
    # record would pass `--check` while disagreeing with the validator.
    rows, refusals = load_records(base, layers)
    if refusals:
        for name, rule, message in refusals:
            print(f"{name}: [{rule}] {message}", file=sys.stderr)
        return 2

    current = readme.read_text(encoding="utf-8")
    updated = splice(current, render(rows, layers))
    # The glossary region is opt-in: a README without its markers is left
    # without one, never refused.
    if GLOSSARY_BEGIN in updated:
        if not GLOSSARY.is_file():
            print(f"no glossary at {GLOSSARY}", file=sys.stderr)
            return 2
        glossary = render_glossary(GLOSSARY.read_text(encoding="utf-8"))
        updated = splice(updated, glossary, GLOSSARY_BEGIN, GLOSSARY_END)

    if args.check:
        if current != updated:
            print(f"STALE: {readme} generated regions do not match the base's "
                  "records and the glossary")
            print(f"Run `index.py --base {base}` to regenerate.")
            return 1
        print("OK: index matches")
        return 0

    if current == updated:
        print("OK: index already matches")
        return 0
    with readme.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(updated)
    print(f"Regenerated the index in {readme}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
