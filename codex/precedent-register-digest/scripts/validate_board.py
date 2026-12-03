#!/usr/bin/env python3
"""Validate a file-based task board against the frontmatter contract.

Checks every task document on the board for schema conformance, agreement
between its frontmatter and the folder it sits in, the gate/status rule, the
required body sections, and cross-reference resolution.

    scripts/validate_board.py --board .scratch/task_board
    scripts/validate_board.py --board .scratch/task_board --json
    scripts/validate_board.py --board .scratch/task_board --closed <task-id>

Exits 0 when the board is clean, 1 when any finding is reported, and 2 when the
board itself cannot be read. Reports findings; never edits or moves a file --
moving is the caller's job, so it can use `git mv` and keep history.

A file moves only when its task closes: every unfinished task sits at the
board root, whatever its gate or `blocked-by`. So closing a blocker changes no
folder, and `--closed <task-id>` is how a close learns what it unblocked: it
lists each unfinished task whose last open blocker was that task.

Standard library only, so the script runs in any repository without installing
anything. The frontmatter dialect is deliberately small (flat scalars plus one
list form); anything richer belongs in the body, not the header.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

STATUSES = ("draft", "scoped", "in-progress", "done", "superseded")
GATES = ("none", "manual", "owner")
PRIORITIES = ("high", "medium", "low")
KINDS = ("ticket", "spec", "digest")
DEFAULT_KIND = "ticket"
UNFINISHED = ("draft", "scoped", "in-progress")

# Every field the frontmatter contract, `task.schema.yaml`, declares under
# `fields:`. Restated here rather than read at runtime, because the standard
# library has no YAML parser and the contract does not always sit at the same
# path relative to this script. A test in the authoring repository pins the two.
#
# Seven of these are legitimately optional, which is the whole reason the check
# below has to exist: absence carries no signal, so a misspelling of one of them
# leaves nothing anywhere to disagree with.
KNOWN_KEYS = frozenset(
    {
        "id",
        "title",
        "kind",
        "status",
        "gate",
        "priority",
        "category",
        "created",
        "updated",
        "parent",
        "part-of",
        "blocked-by",
        "supersedes",
        "superseded-by",
        "revisit",
        "outcome",
    }
)

# Composition depth is a policy nudge, not a mechanism limit: the model allows
# any depth, the validator warns past this to steer toward flat trees.
MAX_PART_OF_LEVELS = 3

ID_PATTERN = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
DATE_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}$")
# A question is a *top-level* item: no leading whitespace. Allowing any would
# make every nested bullet its own question.
TOP_LEVEL_ITEM = re.compile(r"^(?:[-*]|\d+[.)])\s+\S")
FENCE = re.compile(r"^\s*(?:```|~~~)")
HEADING = re.compile(r"^#{2,}\s+(.+?)\s*$")

# A Markdown link target. The class is `[^)\s]+` and deliberately not `[^)#]+`:
# the latter stops at '#', which silently skips every citation carrying a line
# range -- often a large share of a board's links. The fragment is split off after
# the match rather than excluded during it. Stopping at whitespace also ends the
# target before an optional "title".
LINK_TARGET = re.compile(r"\]\(\s*([^)\s]+)")

# The whole link, text and target. `body_links` is the single traversal both the
# link-target rule and the citation rule read from: the fragment the first
# discards is exactly the second's input, so this is one pass over the body
# rather than two that could disagree about what counts as prose.
LINK_FULL = re.compile(r"\[([^\]]*)\]\(\s*([^)\s]+)")

# A citation names what it points at, written `filename.ext:name`. The name may
# carry spaces (a Markdown heading) or dots (a key path). Link text without this
# shape is an ordinary link -- a task title, a prose phrase -- and is not a
# citation, which is what keeps this rule off the board's own cross-references.
CITATION_TEXT = re.compile(r"^([\w.\-]+\.[A-Za-z0-9]+):(.+)$")

# The historical form: the name as it was, plus the commit it was true at. It is
# recognised and skipped, never resolved -- this script starts no other process,
# so it cannot ask git what a file held at a commit. The value is an exemption
# that is written down and greppable rather than a citation that quietly stops
# meaning anything.
COMMIT_PIN = re.compile(r"^(.+)@([0-9a-f]{7,40})$")

# What a citation may not be. A range is in bounds and wrong in the same moment.
LINE_RANGE = re.compile(r"^L\d+(?:-L\d+)?$")

# A scheme (`https:`, `mailto:`) or a protocol-relative `//` means the target is
# not a path on this filesystem and there is nothing to resolve.
EXTERNAL_TARGET = re.compile(r"^(?:[a-z][a-z0-9+.\-]*:|//)", re.IGNORECASE)

# Inline code spans. Link syntax quoted inside backticks is documentation
# *about* a link, not a link -- and a task document about link checking
# carries exactly that.
CODE_SPAN = re.compile(r"`+[^`]*`+")

# A line range written as a bare code span, with no link around it. The two
# citation rules cannot reach this form for two independent reasons: the span is
# stripped before they run, and a span is not a link in the first place. Digits
# after the colon are what identify it, which is exactly what the name and
# commit-pinned forms do not have there -- so the prescribed forms cannot trip it.
CODE_SPAN_RANGE = re.compile(r"`([\w.\-/]+\.[A-Za-z0-9]+:\d+(?:-\d+)?)`")

# A citation in the prescribed *name* form, written as a bare code span. The
# rule above is deliberately blind to it -- digits after the colon are what keep
# that rule off all four permitted forms -- and `citation-name-missing` is blind
# to it because `body_links` strips code spans before extracting links. So a
# citation whose name is false is checked when someone wrapped it in link syntax
# and unchecked when they did not, with nothing about the citation itself
# differing. Two colons is the pytest node-id form: matching it here rather than
# skipping it is what stops a naive split manufacturing a phantom on a name that
# resolves perfectly well.
CODE_SPAN_NAME = re.compile(r"`([\w.\-/]+\.[A-Za-z0-9]+):{1,2}([^`]+)`")

# What separates this rule from `citation-code-span-range`: the two partition the
# code-span population rather than overlapping it. A name that is only digits is
# a line range and belongs to that rule alone, or one defect would be reported
# twice and the severity partition would stop being readable.
BARE_RANGE_NAME = re.compile(r"^\d+(?:-\d+)?$")

# A line reference written as ordinary prose. This is the form the three rules
# above cannot reach for three independent reasons: it is not a link target, not
# link text, and not a code span. It rots exactly as a range does -- an edit
# above it moves the target while the path, the prose and the link all stay
# valid, so nothing reports it.
PROSE_LINE_REF = re.compile(r"\blines?\s+\*{0,2}(\d+)", re.IGNORECASE)

# What separates a rotted citation from a sentence *about* one, and it is
# syntactic rather than semantic. A citation points at a single line; a mention
# describing how a range rotted carries two numbers by its nature -- a span, a
# before-and-after, or a pair. Requiring the second number to be absent drops
# every mention with no allowlist to maintain and nothing written down about
# them anywhere. A word-joined before-and-after is the one form this misses, and
# the safe harbour for it is a code span.
PROSE_LINE_SPAN = re.compile(r"^\*{0,2}\s*(?:to|and|[-–—]|->|→)\s*\d", re.IGNORECASE)

# A line reference written as a bare path, a colon and digits: no link, no code
# span and no "line" word, so the four rules above cannot reach it, and a
# document citing lines this way would pass every check. The last segment
# must be `name.ext`, which is what keeps times, ports and versions out by
# construction. One shape after the digits is a permitted form, not rot: `@` is
# a commit pin. A numbered list item's name has the shape a sentence ending on a
# bare line number has, so it is written in a code span, which this rule reads
# around. The `(?!\d)` stops a backtrack from shortening the digits until a
# lookahead passes.
BARE_LINE_REF = re.compile(
    r"(?<![\w.\-/])((?:[\w.\-]+/)*[\w.\-]*\w\.[A-Za-z0-9]+:\d+(?:-\d+)?)(?!\d|@|-\d)"
)

# What a bare line reference is read *around*: a whole link (its text is the
# link rules' input, its target a path) and a URL, whose host and port have the
# same shape as a file and a line.
BARE_LINE_LINK = re.compile(r"!?\[[^\]]*\]\([^)]*\)")
BARE_LINE_URL = re.compile(r"\b[a-z][a-z0-9+.\-]*://\S+", re.IGNORECASE)

# A run of backticks: an inline code span opens and closes with runs of equal
# length.
BACKTICK_RUN = re.compile(r"`+")

# Generated regions inside a hand-written file: the generator owns what sits
# between the markers and nothing outside. Matched by shape rather than by
# importing one generator's constants, so a region any generator emits is
# covered -- including the slice rollup a spec carries.
REGION_BEGIN = re.compile(r"^\s*<!--\s*BEGIN\b")
REGION_END = re.compile(r"^\s*<!--\s*END\b")

# Folded scalars (`>`) join to a single line, which every consumer of `outcome`
# requires; literal ones (`|`) keep newlines and are refused. The chomping
# indicator is irrelevant here because the value is stripped either way.
BLOCK_SCALAR = re.compile(r"^([>|])([-+]?)$")

# Folders the board owns. Anything else at depth 1 is reported as unknown.
DERIVED_FOLDERS = (
    "superseded",
    "revisit",
    "completed",
)

# What an unfinished task can wait on, as `derive_group` names it for the index:
# a person's action, a person's decision, or another task. All of these sit at
# the board root.
WAITING_GROUPS = (
    "manual-blocked",
    "owner-deferred",
    "task-blocked",
)

# An earlier layout filed each waiting group in a folder of its name. A task
# found in one is misfiled rather than in an unknown folder, so the finding can
# name its fix: a move to the board root.
RETIRED_FOLDERS = WAITING_GROUPS

REQUIRED_SECTIONS = ("why this exists", "plan", "open questions", "owner")

# Directories the code-span resolution index never descends into. A code span
# carries a basename with no path, so resolving one means searching the tree the
# board sits in -- and a tree routinely holds generated copies of the very files
# a citation means. Resolving against a copy is a correctness bug: indexing
# generated output makes a citation of a bundled script ambiguous between its
# source and every installed or built copy of it, which excluding that output
# removes.
# Version-control and cache directories are skipped for cost rather than
# correctness -- descending .git dominates the run and can resolve nothing.
RESOLUTION_SKIP_DIRS = frozenset(
    {
        ".git",
        ".hg",
        ".svn",
        ".claude",
        ".codex",
        "build",
        "dist",
        "node_modules",
        "__pycache__",
        ".pytest_cache",
        ".mypy_cache",
        ".ruff_cache",
        ".tox",
        ".venv",
        "venv",
    }
)

# The generated indexes. Named here rather than in generate_index.py so the
# script that writes one and the skip-set that must ignore it cannot disagree:
# the generator imports these back. An index the generator writes and the
# skip-set does not name would be reported on every run as a task with no
# frontmatter.
README_NAME = "README.md"
ARCHIVE_NAME = "ARCHIVE.md"
TREE_NAME = "TREE.md"
GENERATED_INDEXES = (README_NAME, ARCHIVE_NAME, TREE_NAME)

# The blank task document task-board-init step 4 copies onto the board. Deliberately
# not in GENERATED_INDEXES, which holds only files the generator writes: no script
# writes this one, an instruction does. Its placeholder frontmatter is not valid task
# frontmatter and is not meant to be; the file is a form to fill in, not work to do.
# Read as a task, it would leave a board reporting errors on a file its own init
# skill had just created.
TEMPLATE_NAME = "_template.md"

# The board's precedent register: the owner's rulings, kept beside the board so
# every agent that reads the board reads them too. board-model.md defines it. It
# is hand-written prose with no frontmatter, a record of rules rather than work
# to do, so reading it as a task would report it on every run.
PRECEDENTS_NAME = "precedents.md"

# Files on the board that are not task documents: every generated index, the init
# skill's template, the precedent register, plus index.md for a board that carries
# a hand-written one under that name. Matched case-insensitively, so TREE.md and
# tree.md both skip.
NON_TASK = {name.lower() for name in GENERATED_INDEXES} | {
    TEMPLATE_NAME.lower(),
    PRECEDENTS_NAME.lower(),
    "index.md",
}

# An outcome shorter than this is a label, not a summary: "done", "shipped".
MIN_OUTCOME = 15

# A title shorter than this is not readable out of context, which is the one job
# a title has in a generated index. Named rather than inlined so the frontmatter
# contract can be checked against it -- a bare literal would be declared in two
# places with nothing checking that they agree.
MIN_TITLE = 8


class Finding:
    """A validation result.

    severity 'error' fails the run (exit 1); 'warning' is a policy nudge that
    prints but does not fail (exit 0). Warnings are how the board stays
    permissive at the mechanism level while steering at the policy level.
    """

    __slots__ = ("path", "rule", "message", "severity")

    def __init__(self, path: str, rule: str, message: str, severity: str = "error") -> None:
        self.path = path
        self.rule = rule
        self.message = message
        self.severity = severity

    def as_dict(self) -> dict:
        return {
            "path": self.path,
            "rule": self.rule,
            "message": self.message,
            "severity": self.severity,
        }

    def __str__(self) -> str:
        tag = "" if self.severity == "error" else "warning: "
        return f"{self.path}: [{self.rule}] {tag}{self.message}"


# ---------------------------------------------------------------------------
# Parsing
# ---------------------------------------------------------------------------


def _scalar(raw: str) -> object:
    """Coerce one frontmatter scalar. Dates stay strings on purpose."""
    text = raw.strip()
    if not text or text in {"null", "~"}:
        return None
    if text[0] in "\"'" and text[-1] == text[0] and len(text) >= 2:
        return text[1:-1]
    lowered = text.lower()
    if lowered == "true":
        return True
    if lowered == "false":
        return False
    return text


def _inline_list(raw: str) -> list:
    inner = raw.strip()[1:-1].strip()
    if not inner:
        return []
    return [_scalar(part) for part in inner.split(",")]


def _indent(line: str) -> int:
    return len(line) - len(line.lstrip())


def _consume_block(header: list[str], index: int, key_indent: int) -> tuple[list[str], int, bool]:
    """Collect the continuation lines of a block scalar opened at key_indent.

    A continuation is indented *strictly more* than its key; the block ends at
    the first line indented at or below it. Also reports whether the block held
    a blank line -- YAML folds one to a newline, so a folded value containing
    one cannot survive as the single line every consumer requires.
    """
    parts: list[str] = []
    saw_blank = False
    while index < len(header):
        line = header[index]
        if not line.strip():
            ahead = index + 1
            while ahead < len(header) and not header[ahead].strip():
                ahead += 1
            # A blank line belongs to the block only if the block resumes after it.
            if ahead < len(header) and _indent(header[ahead]) > key_indent:
                saw_blank = True
                index = ahead
                continue
            break
        if _indent(line) <= key_indent:
            break
        parts.append(line.strip())
        index += 1
    return parts, index, saw_blank


def parse_frontmatter(text: str) -> tuple[dict | None, str]:
    """Split a task document into (frontmatter, body).

    Returns (None, text) when the document has no frontmatter block.

    Block scalars are handled by halves, deliberately. `>`/`>-`/`>+` fold their
    continuation lines into one space-joined value, which is what `outcome`'s
    consumers require. `|`/`|-`/`|+` keep newlines and are refused, as is a
    blank line inside a folded block. Refusals are recorded under the reserved
    `_errors` key -- the parser has no reporter, and changing its return
    signature would break both other callers.

    Consuming these blocks explicitly is what stops a continuation line from
    reaching the `key: value` branch below, where prose containing a colon would
    be promoted to a real frontmatter key, silently, and could overwrite a
    genuine field such as `status`.
    """
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, text

    for index in range(1, len(lines)):
        if lines[index].strip() == "---":
            header, body = lines[1:index], "\n".join(lines[index + 1 :])
            break
    else:
        return None, text

    data: dict = {}
    errors: list[tuple[str, str]] = []
    pending_key: str | None = None
    cursor = 0
    while cursor < len(header):
        line = header[cursor]
        cursor += 1
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if pending_key and line.startswith((" ", "\t")) and line.lstrip().startswith("- "):
            data.setdefault(pending_key, [])
            if isinstance(data[pending_key], list):
                data[pending_key].append(_scalar(line.lstrip()[2:]))
            continue
        if ":" not in line:
            continue
        key, _, raw = line.partition(":")
        key = key.strip()
        raw = raw.strip()
        pending_key = None
        marker = BLOCK_SCALAR.match(raw)
        if marker:
            folded, cursor, saw_blank = _consume_block(header, cursor, _indent(line))
            data[key] = " ".join(folded).strip()
            if marker.group(1) == "|":
                errors.append((key, "literal"))
            elif saw_blank:
                errors.append((key, "blank"))
        elif not raw:
            data[key] = []
            pending_key = key
        elif raw.startswith("[") and raw.endswith("]"):
            data[key] = _inline_list(raw)
        else:
            data[key] = _scalar(raw)
    if errors:
        data["_errors"] = errors
    return data, body


def sections(body: str) -> dict[str, list[str]]:
    """Map normalized heading text -> the lines beneath it."""
    found: dict[str, list[str]] = {}
    current: str | None = None
    for line in body.splitlines():
        match = HEADING.match(line)
        if match:
            current = match.group(1).strip().rstrip(":.").lower()
            found.setdefault(current, [])
            continue
        if current is not None:
            found[current].append(line)
    return found


def body_links(body: str) -> list[tuple[str, str]]:
    """(link text, raw target) for every relative link in body prose, in order.

    Three kinds of text are not prose and are skipped, because each would be a
    source of false positives: fenced blocks, inline code spans, and generated
    regions. The code-span case is the one that bites -- writing link syntax
    literally to document it mints a phantom broken link, which is how a
    checker's own documentation degrades the ratio it exists to protect.

    The fenced-block skip carries a second load for the citation rules: a
    document illustrating what a citation must *not* look like writes the
    refused form inside a fence on purpose, and a pass that read it would force
    the illustration to be rewritten.

    The target is returned raw, fragment included, because the two rules that
    read this need different halves of it.
    """
    links: list[tuple[str, str]] = []
    in_fence = False
    in_region = False
    for line in body.splitlines():
        if FENCE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if REGION_BEGIN.match(line):
            in_region = True
            continue
        if REGION_END.match(line):
            in_region = False
            continue
        if in_region:
            continue
        for match in LINK_FULL.finditer(CODE_SPAN.sub("", line)):
            text, target = match.group(1), match.group(2)
            if EXTERNAL_TARGET.match(target):
                continue
            links.append((text, target))
    return links


def body_link_targets(body: str) -> list[str]:
    """Relative link targets in body prose, in order, with fragments stripped.

    The path half of `body_links`. Kept as its own name because the link-target
    rule wants only paths, and because a bare '#anchor' points inside this
    document and has no path to resolve.
    """
    targets: list[str] = []
    for _, target in body_links(body):
        path_part = target.split("#", 1)[0]
        if path_part:
            targets.append(path_part)
    return targets


def code_span_line_ranges(body: str) -> list[str]:
    """Bare code spans in body prose holding a `file.ext:123` line range.

    Deliberately its own traversal rather than a relaxation of `body_links`.
    That function strips code spans before extracting links, because quoting
    link syntax in prose would otherwise mint a phantom broken link -- a strip
    a board needs and that has to stay. Reading the same pass for both
    purposes would mean one contract answering two questions about what counts
    as prose, which is the drift its docstring says it exists to prevent.

    Fences and generated regions are skipped for the reasons they always are: a
    document illustrating the refused form writes it inside a fence on purpose,
    and a generated region is repaired by regeneration rather than by hand.
    """
    found: list[str] = []
    in_fence = False
    in_region = False
    for line in body.splitlines():
        if FENCE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if REGION_BEGIN.match(line):
            in_region = True
            continue
        if REGION_END.match(line):
            in_region = False
            continue
        if in_region:
            continue
        found.extend(match.group(1) for match in CODE_SPAN_RANGE.finditer(line))
    return found


def code_span_name_citations(body: str) -> list[tuple[str, str, str]]:
    """(whole span, file part, name) for name-form citations in bare code spans.

    Its own traversal for the reason its two siblings are: `body_links` strips
    code spans before extracting links and has to keep doing so, and one pass
    answering two questions about what counts as prose is the drift that
    function's docstring exists to prevent.

    A name that is only digits is dropped rather than returned. That form is a
    line range and belongs to `citation-code-span-range` alone -- the two rules
    partition the code-span population, and reporting one span under both would
    double-count a single defect.

    Fences and generated regions are skipped as everywhere else: a document
    illustrating a citation that no longer resolves writes it inside a fence on
    purpose, and without the exemption no task could describe this rule by
    example.
    """
    found: list[tuple[str, str, str]] = []
    in_fence = False
    in_region = False
    for line in body.splitlines():
        if FENCE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if REGION_BEGIN.match(line):
            in_region = True
            continue
        if REGION_END.match(line):
            in_region = False
            continue
        if in_region:
            continue
        for match in CODE_SPAN_NAME.finditer(line):
            name = match.group(2).strip()
            if not name or BARE_RANGE_NAME.match(name):
                continue
            found.append((match.group(0), match.group(1), name))
    return found


def name_appears(name: str, source: str) -> bool:
    """Whether a cited name occurs in a file as a whole word.

    Shared by the link-form rule and the code-span rule rather than written
    twice, because the whole premise of the second is that the same citation is
    checked the same way whichever syntax it was written in. Two copies of this
    test could drift into disagreeing, which would make the pair of rules answer
    differently on identical text.

    The guards are non-word lookarounds rather than `\\b`, so a name ending in a
    non-word character -- a key path, a heading, a phrase -- still anchors.
    """
    return bool(re.search(rf"(?<!\w){re.escape(name)}(?!\w)", source))


def basename_index(root: Path) -> dict[str, list[Path]]:
    """Every file under `root` grouped by basename, pruned of generated output.

    A code span carries a basename and no path, so resolving one needs a search
    of the tree the board sits in. Directories are pruned on the way down rather
    than filtered afterwards: `rglob` would descend the whole of `.git` to throw
    every result away, which dominates the run on any mature repository.
    """
    index: dict[str, list[Path]] = {}

    def walk(directory: Path) -> None:
        try:
            entries = sorted(directory.iterdir())
        except OSError:
            return
        for entry in entries:
            if entry.name in RESOLUTION_SKIP_DIRS:
                continue
            if entry.is_dir():
                walk(entry)
            elif entry.is_file():
                index.setdefault(entry.name, []).append(entry)

    walk(root)
    return index


class NameResolver:
    """Resolves a code-span citation permissively: any file of that basename.

    Permissive rather than strict, because strict resolution -- check only a
    basename unique in the tree -- leaves every repeated basename unchecked, and
    some kinds of file repeat theirs across a repository by convention, such as
    a test configuration or a package manifest.

    The weakening is bounded and visible: where a basename repeats, a name from
    the wrong copy can satisfy a citation aimed at another. That is accepted
    because checking no repeated basename at all is worse, and because requiring
    a path does not fix it -- such files often sit at the same path inside each
    package, so only a path from the repository's root disambiguates.

    Contents are cached because one file is a candidate for many citations, and
    a board cites the same handful of scripts repeatedly.
    """

    __slots__ = ("_index", "_cache")

    def __init__(self, root: Path) -> None:
        self._index = basename_index(root)
        self._cache: dict[Path, str] = {}

    def candidates(self, file_part: str) -> list[Path]:
        """Files whose basename matches the citation's, ignoring any path."""
        return self._index.get(file_part.rsplit("/", 1)[-1], [])

    def resolves(self, file_part: str, name: str) -> bool:
        return any(name_appears(name, self._read(path)) for path in self.candidates(file_part))

    def _read(self, path: Path) -> str:
        if path not in self._cache:
            try:
                self._cache[path] = path.read_text(encoding="utf-8")
            except (OSError, UnicodeDecodeError):
                self._cache[path] = ""
        return self._cache[path]


def prose_line_references(body: str) -> list[str]:
    """Line references written as ordinary prose, carrying a single number.

    Its own traversal for the same reason `code_span_line_ranges` is one:
    `body_links` strips code spans before extracting links and has to keep doing
    so, and one pass answering two questions about what counts as prose is the
    drift that function's docstring exists to prevent.

    Code spans are stripped rather than read, which is what makes a code span the
    safe harbour for the one sentence that legitimately carries this shape --
    `CODE_SPAN_RANGE` needs a colon before its digits and a prose reference has
    none, so a form moved in there is invisible to both rules.

    A reference followed by a second number is a *mention* -- a span, or the
    before-and-after of a description of how a range rotted -- and is skipped.
    Nothing has to understand that such a sentence is *about* a rotted range; it
    only has to count numbers.

    Fences and generated regions are skipped as everywhere else: a document
    illustrating the form writes it inside a fence on purpose, and a generated
    region is repaired by regeneration rather than by hand.
    """
    found: list[str] = []
    in_fence = False
    in_region = False
    for line in body.splitlines():
        if FENCE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if REGION_BEGIN.match(line):
            in_region = True
            continue
        if REGION_END.match(line):
            in_region = False
            continue
        if in_region:
            continue
        prose = CODE_SPAN.sub(" ", line)
        for match in PROSE_LINE_REF.finditer(prose):
            if PROSE_LINE_SPAN.match(prose[match.end() :]):
                continue
            found.append(match.group(0).strip())
    return found


def _outside_code_spans(line: str, open_run: int) -> tuple[str, int]:
    """The line's text outside inline code spans, and the span left open at its end.

    `open_run` is the length of a backtick run opened on an earlier line and not
    yet closed (0 for none). Span text becomes a space, so tokens either side of
    a span never join.
    """
    prose: list[str] = []
    pos = 0
    while pos <= len(line):
        if open_run:
            closer = next(
                (m for m in BACKTICK_RUN.finditer(line, pos) if len(m.group(0)) == open_run),
                None,
            )
            if closer is None:
                return " ".join(prose), open_run
            prose.append(" ")
            pos = closer.end()
            open_run = 0
            continue
        opener = BACKTICK_RUN.search(line, pos)
        if opener is None:
            prose.append(line[pos:])
            break
        prose.append(line[pos : opener.start()])
        pos = opener.end()
        open_run = len(opener.group(0))
    return " ".join(prose), open_run


def bare_line_references(body: str) -> list[str]:
    """Line references written as a bare path, colon and number, in order.

    Its own traversal, and the only one that tracks a code span wrapped onto the
    next line: read per line, as every other traversal here is, the span's
    second half looks like prose, and that is the shape a false hit takes. The
    tracking is this rule's alone, so no other rule's behaviour depends on it. A
    span does not cross a blank line, which is also where an unclosed run stops
    hiding prose.

    Fences and generated regions are skipped as everywhere else; links and URLs
    are read around (see `BARE_LINE_LINK`).
    """
    found: list[str] = []
    in_fence = False
    in_region = False
    open_run = 0
    for line in body.splitlines():
        if FENCE.match(line):
            in_fence = not in_fence
            open_run = 0
            continue
        if in_fence:
            continue
        if REGION_BEGIN.match(line):
            in_region = True
            continue
        if REGION_END.match(line):
            in_region = False
            continue
        if in_region:
            continue
        if not line.strip():
            open_run = 0
            continue
        prose, open_run = _outside_code_spans(line, open_run)
        prose = BARE_LINE_URL.sub(" ", BARE_LINE_LINK.sub(" ", prose))
        found.extend(match.group(1) for match in BARE_LINE_REF.finditer(prose))
    return found


# A script path in a scratch directory or a session scratchpad. Both sit outside
# every repository the board lives in, so nothing versions them, nothing backs
# them up and no test reads them. They are the only anchors built in, because
# they are where the board skills themselves put scratch work; a repository's
# private material is named by that repository, in its `.gitignore`, and
# `instrument_pattern` adds it.
#
# The lookbehind is load-bearing rather than defensive. This pattern opens with a
# run of path characters, so an anchor is reached THROUGH it: an anchor `cache/`
# would be reached by the run swallowing `page`, and `pagecache/build.py` would
# match. Requiring each anchor to begin a path segment is what separates an
# ignored directory from an ordinary word ending in its name.
#
# The extension list is wide because nothing in
# this rule's reasoning distinguishes a Python instrument from a JavaScript one;
# what makes a recorded figure irreproducible is that the file is unheld.
#
# What this still CANNOT see is an instrument cited by basename alone, carrying
# no directory to anchor on. By text that is indistinguishable from a citation of
# a committed file, so the gap is accepted rather than overlooked, and a test in
# the authoring repository pins it deliberately. `board-model.md` says why
# resolving the name against the filesystem does not close it.
SCRATCH_ANCHORS = (r"\.scratch", "scratchpad")


def _script_under(anchors: list[str]) -> re.Pattern[str]:
    return re.compile(
        r"[\w./\\-]*(?<![\w-])(?:" + "|".join(anchors) + ")"
        r"[\w./\\-]*\.(?:py|sh|ps1|js|mjs|cjs|ts|rb|pl|lua|bat|cmd|psm1|awk|zsh|fish)\b"
    )


UNVERSIONED_SCRIPT = _script_under(list(SCRATCH_ANCHORS))

GITIGNORE_GLOB = re.compile(r"[*?\[\\]")


def ignored_directories(root: Path) -> list[str]:
    """The directory entries of the `.gitignore` at the repository root.

    The rule reports gitignored private material, so the repository's own
    ignore file is the authority it reads, and no caller has to remember to
    pass the roots. Git itself cannot be asked: this script starts no other
    process. So this approximates gitignore semantics, and the
    approximation is the contract: a directory entry is a line ending in `/`
    with no negation and no glob character, read from the root `.gitignore`
    alone -- no nested `.gitignore`, no `.git/info/exclude`, no global
    excludes. A private root declared only in one of those is not seen. And
    every ignored directory counts, a build directory included, so a built
    copy of a committed script is reported too; citing its source clears it.
    """
    try:
        text = (root / ".gitignore").read_text(encoding="utf-8", errors="replace")
    except OSError:
        return []
    found: list[str] = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line.endswith("/") or line.startswith(("#", "!")):
            continue
        if GITIGNORE_GLOB.search(line):
            continue
        entry = line.lstrip("/")
        if entry.strip("/"):
            found.append(entry)
    return sorted(set(found))


def instrument_pattern(root: Path) -> re.Pattern[str]:
    """The scratch anchors plus the directories the repository ignores."""
    ignored = [re.escape(entry) for entry in ignored_directories(root)]
    return _script_under([*SCRATCH_ANCHORS, *ignored]) if ignored else UNVERSIONED_SCRIPT


def repository_root(board: Path) -> Path:
    """The nearest directory, from the board up, holding a `.git` entry.

    `.git` is a directory in a main checkout and a file in a linked worktree,
    so either counts. Where none exists the board's parent stands in, which
    is the repository root wherever a board sits one level down.
    """
    board = board.resolve()
    for candidate in (board, *board.parents):
        if (candidate / ".git").exists():
            return candidate
    return board.parent


def unversioned_scripts(
    body: str, pattern: re.Pattern[str] = UNVERSIONED_SCRIPT
) -> list[str]:
    """Script paths a task names that sit outside version control.

    A task that records a scan, a probe or a measurement is recording a number
    somebody may need to reproduce, and it can only be reproduced through the
    instrument that produced it. An instrument in a scratch directory or in a
    directory `pattern` names as ignored is not recoverable: once the original is lost,
    two implementations of one recorded anchor can disagree by a figure with
    nothing left to say which reading was intended.

    Code spans are read rather than stripped, unlike `prose_line_references`.
    The path form this looks for is almost always written as a code span, so
    stripping them would make the rule blind to nearly every instance.

    Fences and generated regions are skipped as everywhere else in this file.
    The accepted cost is that a command block invoking an uncommitted script is
    not reported; the consistency is worth more than the extra reach, and the
    prose reference beside such a block is what this catches.
    """
    found: list[str] = []
    in_fence = False
    in_region = False
    for line in body.splitlines():
        if FENCE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if REGION_BEGIN.match(line):
            in_region = True
            continue
        if REGION_END.match(line):
            in_region = False
            continue
        if in_region:
            continue
        for match in pattern.finditer(line):
            found.append(match.group(0))
    return found


def question_counts(lines: list[str]) -> tuple[int, int]:
    """Return (total, unresolved) questions in an Open questions section.

    A question is one *top-level* list item together with every line beneath it,
    up to the next top-level item; the literal marker RESOLVED anywhere in that
    block resolves it -- a deliberate token, not incidental prose.

    The unit is the block rather than the line because a decision that records
    why the alternatives lost is naturally written as a paragraph under its
    question. Counting per line would report those as unresolved and force
    authors to flatten real reasoning onto one line, and would count each nested
    bullet as an extra unresolved question. Lines inside a fenced code block are
    skipped so that a sample containing a bullet cannot register as a question.
    """
    blocks: list[list[str]] = []
    in_fence = False
    for line in lines:
        if FENCE.match(line):
            in_fence = not in_fence
        elif not in_fence and TOP_LEVEL_ITEM.match(line):
            blocks.append([])
        if blocks:
            blocks[-1].append(line)
    unresolved = sum(1 for block in blocks if not any("RESOLVED" in line for line in block))
    return len(blocks), unresolved


# ---------------------------------------------------------------------------
# Dependencies
# ---------------------------------------------------------------------------


def blocker_ids(front: dict) -> list[str]:
    """Task ids this task is waiting on. Tolerates the single-string form."""
    raw = front.get("blocked-by") or []
    if isinstance(raw, str):
        raw = [raw]
    return [str(item) for item in raw if item]


def unresolved_blockers(front: dict, resolved_ids: frozenset[str]) -> list[str]:
    """Blockers that have not reached done. Unknown ids count as unresolved."""
    return [task_id for task_id in blocker_ids(front) if task_id not in resolved_ids]


def part_of_id(front: dict) -> str | None:
    """The single task this one composes into, or None. Composition, not lineage."""
    value = front.get("part-of")
    return str(value) if value else None


def task_kind(front: dict) -> str:
    """Role of the task; absent means the default (ticket)."""
    return str(front.get("kind") or DEFAULT_KIND)


def find_cycles(graph: dict[str, list[str]]) -> list[list[str]]:
    """Every dependency cycle in the blocked-by graph.

    A cycle is permanently stuck: no task in it can ever become actionable, and
    nothing else on the board would surface that.
    """
    cycles: list[list[str]] = []
    seen: set[frozenset[str]] = set()
    color: dict[str, int] = {node: 0 for node in graph}  # 0 white, 1 gray, 2 black
    stack: list[str] = []

    def visit(node: str) -> None:
        color[node] = 1
        stack.append(node)
        for nxt in graph.get(node, []):
            if nxt not in color:
                continue
            if color[nxt] == 1:
                cycle = stack[stack.index(nxt) :]
                key = frozenset(cycle)
                if key not in seen:
                    seen.add(key)
                    cycles.append(list(cycle))
            elif color[nxt] == 0:
                visit(nxt)
        stack.pop()
        color[node] = 2

    for node in sorted(graph):
        if color[node] == 0:
            visit(node)
    return cycles


# ---------------------------------------------------------------------------
# The derived folder
# ---------------------------------------------------------------------------


def derive_folder(front: dict) -> str:
    """The one place the folder mapping is written down. First match wins.

    Only a close moves a file. A gate or a `blocked-by` is state an unfinished
    task carries in its frontmatter, and the generated index groups the root by
    it, so neither moves the file.
    """
    if front.get("status") == "superseded":
        return "superseded"
    if front.get("status") == "done":
        return "revisit" if front.get("revisit") is True else "completed"
    return ""


def derive_group(front: dict, resolved_ids: frozenset[str] = frozenset()) -> str:
    """What an unfinished task waits on, for the index to group the root by.

    Human gates outrank `blocked-by`: a task waiting on both a sibling and a
    person is still un-startable once the sibling closes, so it groups by the
    person. A task that has closed groups by its folder.
    """
    folder = derive_folder(front)
    if folder:
        return folder
    if front.get("gate") == "manual":
        return "manual-blocked"
    if front.get("gate") == "owner":
        return "owner-deferred"
    if unresolved_blockers(front, resolved_ids):
        return "task-blocked"
    return ""


def unblocked_by(
    closed_id: str, tasks: list[dict], resolved_ids: frozenset[str]
) -> list[dict]:
    """Unfinished tasks whose last open blocker was `closed_id`.

    A task that named `closed_id` and has no blocker left open is unblocked by
    that close. One still waiting on another task, and one already finished,
    are not.
    """
    return [
        task
        for task in tasks
        if closed_id in blocker_ids(task)
        and task.get("status") not in ("done", "superseded")
        and not unresolved_blockers(task, resolved_ids)
    ]


# ---------------------------------------------------------------------------
# Validation
# ---------------------------------------------------------------------------


def collect_tasks(board: Path) -> list[Path]:
    paths: list[Path] = []
    for path in sorted(board.rglob("*.md")):
        if path.name.lower() in NON_TASK:
            continue
        paths.append(path)
    return paths


def validate_one(
    path: Path,
    board: Path,
    known_ids: set[str],
    statuses: dict[str, str],
    resolved_ids: frozenset[str],
    resolver: NameResolver,
    unheld: re.Pattern[str] = UNVERSIONED_SCRIPT,
) -> list[Finding]:
    rel = path.relative_to(board).as_posix()
    findings: list[Finding] = []

    def report(rule: str, message: str, severity: str = "error") -> None:
        findings.append(Finding(rel, rule, message, severity))

    text = path.read_text(encoding="utf-8")
    front, body = parse_frontmatter(text)
    if front is None:
        report("frontmatter-missing", "no YAML frontmatter block")
        return findings

    # Parser refusals come back out-of-band; report them before the field rules
    # so the finding names the real cause instead of the downstream symptom (a
    # refused `outcome` would otherwise surface as outcome-too-thin).
    for key, reason in front.pop("_errors", []):
        if reason == "literal":
            report(
                "frontmatter-multiline",
                f"{key} uses a literal block scalar; multi-line values are not "
                f"supported because the generated index emits {key} as one line "
                "-- write it on one line, or fold it with '>-'",
            )
        else:
            report(
                "frontmatter-multiline",
                f"{key} has a blank line inside a folded block, which YAML folds "
                "to a newline; a frontmatter value must stay on one line",
            )

    # Deliberately after the `_errors` pop above and not before it. `_errors` is
    # the parser's own out-of-band channel, so a check placed higher would report
    # it as an unknown field on exactly the documents that already have a real
    # problem, naming the wrong cause. The exclusion costs nothing but is
    # load-bearing on statement order, so a test in the authoring repository
    # pins the ordering.
    #
    # `error`, not `warning`, unlike link-target-missing: that rule is a warning
    # because there is a legitimate window between a `git mv` and repairing the
    # links. A typo has no legitimate window, and a warning exits 0 -- which on
    # the blocked-by case would name the defect while still letting the task be
    # scheduled as actionable.
    unknown = sorted(set(front) - KNOWN_KEYS)
    if unknown:
        report(
            "frontmatter-unknown-key",
            f"unknown frontmatter key(s) {unknown}; a misspelled field name is "
            f"silently a new field nobody reads, while the field intended stays "
            f"unset at its default -- declared fields are {sorted(KNOWN_KEYS)}",
        )

    stem = path.stem
    task_id = front.get("id")

    # --- scalar field contracts -------------------------------------------
    if not task_id:
        report("id-missing", "frontmatter has no id")
    else:
        if not ID_PATTERN.match(str(task_id)):
            report("id-format", f"id {task_id!r} is not kebab-case")
        if task_id != stem:
            report("id-matches-filename", f"id {task_id!r} != filename stem {stem!r}")

    title = front.get("title")
    if not title or len(str(title).strip()) < MIN_TITLE:
        report(
            "title-missing",
            f"title is absent or shorter than {MIN_TITLE} characters",
        )

    if front.get("kind") is not None and front.get("kind") not in KINDS:
        report("kind-invalid", f"kind {front.get('kind')!r} not one of {list(KINDS)}")

    status = front.get("status")
    if status not in STATUSES:
        report("status-invalid", f"status {status!r} not one of {list(STATUSES)}")

    gate = front.get("gate")
    if gate not in GATES:
        report("gate-invalid", f"gate {gate!r} not one of {list(GATES)}")

    if front.get("priority") not in PRIORITIES:
        report(
            "priority-invalid",
            f"priority {front.get('priority')!r} not one of {list(PRIORITIES)}",
        )

    if not front.get("category"):
        report("category-missing", "category is required")

    created, updated = front.get("created"), front.get("updated")
    for name, value in (("created", created), ("updated", updated)):
        if not value or not DATE_PATTERN.match(str(value)):
            report(f"{name}-invalid", f"{name} {value!r} is not YYYY-MM-DD")
    if (
        isinstance(created, str)
        and isinstance(updated, str)
        and DATE_PATTERN.match(created)
        and DATE_PATTERN.match(updated)
        and updated < created
    ):
        report("updated-before-created", f"updated {updated} precedes created {created}")

    revisit = front.get("revisit", False)
    if revisit not in (True, False, None):
        report("revisit-invalid", f"revisit {revisit!r} is not a boolean")

    # The generated archive index is built from this, so a finished task without
    # one forces its summary back into hand-maintained prose somewhere else.
    outcome = front.get("outcome")
    if status == "done":
        if not outcome:
            report(
                "outcome-required",
                "status done requires a one-line outcome; the archive index is "
                "generated from it",
            )
        elif len(str(outcome).strip()) < MIN_OUTCOME:
            report(
                "outcome-too-thin",
                f"outcome {outcome!r} is a label, not a summary; say what "
                "changed and how it was confirmed",
            )

    # --- cross-field rules -------------------------------------------------
    if gate in ("manual", "owner") and status not in UNFINISHED:
        report(
            "gate-implies-unfinished",
            f"gate {gate!r} requires status in {list(UNFINISHED)}, got {status!r}; "
            "a gated task is not finished",
        )

    if revisit is True and status != "done":
        report(
            "revisit-implies-done",
            f"revisit: true requires status done, got {status!r}",
        )

    # --- folder mapping ----------------------------------------------------
    actual_folder = path.parent.relative_to(board).as_posix()
    actual_folder = "" if actual_folder == "." else actual_folder
    if actual_folder in RETIRED_FOLDERS:
        report(
            "folder-matches-frontmatter",
            f"{actual_folder!r} is a retired folder; every unfinished task sits "
            "at the board root, so move it to the board root and repair its links"
            if not derive_folder(front)
            else f"{actual_folder!r} is a retired folder; frontmatter derives "
            f"{derive_folder(front)!r}",
        )
    elif actual_folder and actual_folder not in DERIVED_FOLDERS:
        report(
            "folder-unknown",
            f"{actual_folder!r} is not a board folder; expected one of "
            f"{list(DERIVED_FOLDERS)} or the board root",
        )
    elif status in STATUSES and gate in GATES:
        expected = derive_folder(front)
        if actual_folder != expected:
            where = expected or "the board root"
            report(
                "folder-matches-frontmatter",
                f"frontmatter derives {where!r} but the file is in "
                f"{actual_folder or 'the board root'!r}",
            )

    # --- required sections -------------------------------------------------
    present = sections(body)
    for name in REQUIRED_SECTIONS:
        if name not in present:
            report("section-missing", f"required section '## {name}' is absent")

    if revisit is True and "upgrade paths" not in present:
        report(
            "section-missing",
            "revisit: true requires an '## Upgrade paths' section recording each "
            "declined option and the condition that would justify revisiting it",
        )
    if status == "done" and "execution log" not in present:
        report(
            "section-missing",
            "status done requires an '## Execution log' section",
        )

    # --- open questions vs status -----------------------------------------
    if "open questions" in present:
        _, unresolved = question_counts(present["open questions"])
        if status == "draft" and unresolved == 0:
            report(
                "draft-has-open-questions",
                "status draft but no unresolved open questions remain; "
                "promote it to scoped",
            )
        if status in ("scoped", "in-progress", "done") and unresolved:
            report(
                "scoped-has-no-unresolved",
                f"status {status!r} but {unresolved} open question(s) are still "
                "unresolved; resolve them in place or move back to draft",
            )

    # --- cross-reference resolution ---------------------------------------
    parent = front.get("parent")
    if parent and str(parent) not in known_ids:
        report("references-resolve", f"parent {parent!r} is not a task on this board")

    # part-of is composition, not lineage. Cycles and depth are cross-task and
    # handled in validate_board; self and resolution are local.
    part_of = part_of_id(front)
    if part_of == task_id:
        report("part-of-self", "part-of names this task itself")
    elif part_of and part_of not in known_ids:
        report("references-resolve", f"part-of {part_of!r} is not a task on this board")

    supersedes = front.get("supersedes") or []
    if isinstance(supersedes, str):
        supersedes = [supersedes]
    for other in supersedes:
        if other and str(other) not in known_ids:
            report(
                "references-resolve", f"supersedes {other!r} is not a task on this board"
            )

    successor = front.get("superseded-by")
    if status == "superseded" and not successor:
        report(
            "superseded-has-successor",
            "status superseded requires superseded-by",
        )
    if successor and str(successor) not in known_ids:
        report(
            "references-resolve",
            f"superseded-by {successor!r} is not a task on this board",
        )

    # --- blocked-by --------------------------------------------------------
    for blocker in blocker_ids(front):
        if blocker == task_id:
            report("blocked-by-self", "blocked-by names this task itself")
            continue
        if blocker not in known_ids:
            report(
                "references-resolve",
                f"blocked-by {blocker!r} is not a task on this board",
            )
            continue
        if statuses.get(blocker) == "superseded":
            report(
                "blocker-superseded",
                f"blocker {blocker!r} was superseded; repoint blocked-by at its "
                "successor rather than waiting on a replaced spec",
            )

    # --- link targets ------------------------------------------------------
    # Every rule above resolves an *id*. This one resolves a *path*, which is
    # the half that breaks when a status change derives a file into a new
    # folder: the moved file is under attention, the files citing it are not.
    #
    # A warning rather than an error, because the window between `git mv` and
    # repairing the links is ordinary and nobody mid-close wants a red board.
    # The cost is stated rather than argued away -- a warning nobody must act
    # on lets a set of broken links go unnoticed for a whole session. What
    # makes it acceptable is that the alternative is silence.
    #
    # TRANSIENT, in the two-category sense of references/board-model.md, and the
    # only rule in that category: unlike the two advisory warnings, this one
    # reports a real defect. It warns because the two-pass close the board model
    # prescribes produces it and repairs it in the same session, so failing the
    # run would make a prescribed practice illegal. That is a category test
    # anyone can apply, rather than an appeal to not wanting a red board -- and
    # it is why one still standing next session is a miss, not a decision.
    #
    # The route to promoting this to `error` is not a severity change: resolving
    # a target against the pre-move path would remove the transient window
    # entirely, and this script does not do that.
    for target in body_link_targets(body):
        if not (path.parent / target).exists():
            report(
                "link-target-missing",
                f"link target {target!r} does not exist",
                severity="warning",
            )

    # --- citations ----------------------------------------------------------
    # A citation names a thing and asserts it still exists in the file cited.
    # This is `error` where the rule above is `warning`, and the asymmetry is
    # deliberate rather than an inconsistency: a moved file leaves a legitimate
    # window between the `git mv` and the repair, while a citation naming
    # something that does not exist has none -- a rename and its citations are
    # edited in one pass by one person, and where they are not, the citation is
    # a false statement in the record for as long as nobody looks.
    #
    # A name is also simpler to check than a range: no bounds arithmetic, no
    # fragment parsing, no range splitting. The convention, with all four
    # written forms, is in references/board-model.md.
    for text, target in body_links(body):
        path_part, _, fragment = target.partition("#")
        if LINE_RANGE.match(fragment):
            report(
                "citation-line-range",
                f"citation {text!r} points at a line range; name the thing "
                "instead -- a range goes wrong when anything above it is edited, "
                "while the path stays valid and nothing reports it",
            )
            continue
        match = CITATION_TEXT.match(text.strip())
        if not match:
            continue
        name = match.group(2).strip()
        if COMMIT_PIN.match(name):
            # Recognised, never resolved. See board-model.md.
            continue
        cited = path.parent / path_part
        if not path_part or not cited.is_file():
            continue  # a missing path is link-target-missing's finding, not this
        try:
            source = cited.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        if not name_appears(name, source):
            report(
                "citation-name-missing",
                f"citation {text!r} names {name!r}, which does not appear in "
                f"{path_part} -- repair it to the current name, or pin it to the "
                "commit it was true at if the document deliberately describes "
                "code that has since been superseded",
            )

    # --- line ranges the two rules above cannot reach ------------------------
    # Both rules above read links. This one reads the form that is not a link,
    # and is therefore invisible to them by construction rather than by
    # oversight -- without it, the convention in references/board-model.md would
    # promise more than anything enforces.
    #
    # `error`, matching the two rules above rather than link-target-missing.
    # Under the two-category principle a warning is for a rule that is advisory
    # or transient, and this is neither. No workflow produces a code-span line
    # range, so there is no window to tolerate.
    for span in code_span_line_ranges(body):
        report(
            "citation-code-span-range",
            f"`{span}` is a line range inside a code span; name the thing "
            "instead -- a range goes wrong when anything above it is edited, "
            "and this form is invisible to the citation rules because a code "
            "span is not a link",
        )

    # --- the permitted form the link rule cannot reach -----------------------
    # The companion to `citation-name-missing`, not a relaxation of it. That
    # rule reads link text; this one reads the same citation written as a bare
    # code span, which is the ordinary way to mention one in prose. Nothing
    # about the citation differs between the two -- only whether someone wrapped
    # it in link syntax -- so the gap is invisible to a reader by construction,
    # and an instance passes an audit in which every check passes.
    #
    # A basename that exists in no file at all is skipped rather than reported,
    # mirroring the link rule's decision that a missing path is
    # link-target-missing's finding. Reporting it here would make this rule
    # answer two questions where its counterpart answers one, and the premise of
    # the pair is that the same citation is checked the same way either way.
    #
    # `error`, like every rule in this family. Under the two-category principle
    # in references/board-model.md a warning is for a rule that is advisory or
    # transient, and this is neither: no prescribed workflow produces a citation
    # naming something that does not exist, so there is no window to tolerate.
    for span, file_part, name in code_span_name_citations(body):
        if COMMIT_PIN.match(name):
            # Recognised, never resolved. See board-model.md.
            continue
        if not resolver.candidates(file_part):
            continue  # a basename nothing matches is not this rule's finding
        if resolver.resolves(file_part, name):
            continue
        report(
            "citation-code-span-name-missing",
            f"{span} names {name!r}, which appears in no file called "
            f"{file_part.rsplit('/', 1)[-1]!r} -- repair it to the current name, "
            "or pin it to the commit it was true at if the document deliberately "
            "describes code that has since been superseded",
        )

    # --- the form that is not a link, a name, or a span ----------------------
    # The three rules above read link targets, link text and code spans. A
    # sentence claiming a symbol sits at a numbered line is none of those, so it
    # is invisible to all three by construction, and a hand sweep misses it as
    # easily as they do.
    #
    # `error`, the only classification the two-category principle permits: a
    # rotted line reference is neither advisory nor transient, because no
    # prescribed workflow produces one.
    for reference in prose_line_references(body):
        report(
            "citation-prose-line-reference",
            f"{reference!r} is a line reference in prose; name the thing "
            "instead -- a number goes wrong when anything above it is edited, "
            "and this form is invisible to the other citation rules because it "
            "is neither a link nor a code span",
        )

    # --- a path, a colon and a line number, outside any span or link --------
    # The fifth form, and the one the rule above misses because it carries no
    # "line" word, so a table cell citing lines this way validates clean
    # without it. `error` for the same reason as the rule above: a rotted line
    # number is neither advisory nor transient.
    for reference in bare_line_references(body):
        report(
            "citation-bare-line-reference",
            f"{reference!r} is a bare path-and-line reference; name the thing "
            "instead (file.ext:name), or pin it with @<commit> if the name no "
            "longer exists -- a number goes wrong when anything above it is "
            "edited, and this form is invisible to the other citation rules",
        )

    # --- an instrument the board depends on must be recoverable -------------
    # A recorded measurement is reproducible only through the instrument that
    # produced it. When an anchored scan is resolved by running a probe, the
    # anchor is written down in prose and the probe is not kept, a later
    # re-implementation of the same recorded anchor can return a different
    # count, and with the original gone nothing can say which reading was
    # intended.
    #
    # `error`, not `warning`, and the classification is forced rather than
    # chosen. Under the two-category principle in references/board-model.md a
    # warning is advisory or transient. This is not advisory -- the board is not
    # valid in this state, because a figure it records cannot be reproduced. It
    # is not transient either: the repair is committing a file, which is not
    # something a prescribed workflow does and undoes within one session. A rule
    # fitting neither category is an error, and instances are cleared rather
    # than tolerated behind a warning.
    #
    # THE REACH IS PARTIAL AND THE MESSAGE SAYS SO. This validator reads the
    # board it is given and nothing else, so a scan recorded outside the board
    # is invisible to it. A check that swept the board and reported nothing
    # would be reporting a compliance it never measured, which is the exact
    # failure this rule exists to catch.
    for script in unversioned_scripts(body, unheld):
        report(
            "instrument-outside-the-repository",
            f"{script!r} names a script no repository holds, so a figure this "
            "task records cannot be reproduced once the file is gone -- commit "
            "the instrument and cite the committed path. This rule reads the "
            "board only; a scan recorded outside the board is outside its "
            "reach and is not covered by it passing, and neither is an "
            "instrument cited by basename alone, which carries no directory "
            "this rule can anchor on",
        )

    return findings


def validate_board(board: Path) -> list[Finding]:
    paths = collect_tasks(board)

    known_ids: set[str] = set()
    statuses: dict[str, str] = {}
    kinds: dict[str, str] = {}
    graph: dict[str, list[str]] = {}
    part_graph: dict[str, list[str]] = {}
    children: dict[str, list[str]] = {}
    id_to_path: dict[str, str] = {}
    structural: list[Finding] = []

    for path in paths:
        front, _ = parse_frontmatter(path.read_text(encoding="utf-8"))
        task_id = (front or {}).get("id")
        if not task_id:
            continue
        task_id = str(task_id)
        rel = path.relative_to(board).as_posix()
        if task_id in known_ids:
            structural.append(
                Finding(
                    rel,
                    "id-duplicate",
                    f"id {task_id!r} is already used by another task",
                )
            )
        known_ids.add(task_id)
        statuses[task_id] = str((front or {}).get("status"))
        kinds[task_id] = task_kind(front or {})
        graph[task_id] = blocker_ids(front or {})
        id_to_path.setdefault(task_id, rel)
        # Exclude self-edges from the composition graph so a part-of-self shows
        # only as part-of-self, not also as a one-node cycle.
        parent = part_of_id(front or {})
        part_graph[task_id] = [parent] if parent and parent != task_id else []
        if parent and parent != task_id:
            children.setdefault(parent, []).append(task_id)

    resolved_ids = frozenset(
        task_id for task_id, status in statuses.items() if status == "done"
    )

    for cycle in find_cycles(graph):
        chain = " -> ".join(cycle + [cycle[0]])
        for task_id in cycle:
            structural.append(
                Finding(
                    id_to_path.get(task_id, task_id),
                    "blocked-by-cycle",
                    f"dependency cycle: {chain}. No task in a cycle can ever "
                    "become actionable; break it by removing one blocked-by.",
                )
            )

    for cycle in find_cycles(part_graph):
        chain = " -> ".join(cycle + [cycle[0]])
        for task_id in cycle:
            structural.append(
                Finding(
                    id_to_path.get(task_id, task_id),
                    "part-of-cycle",
                    f"composition cycle: {chain}. A task cannot be a part of "
                    "itself; break it by removing one part-of.",
                )
            )

    # Depth is a policy nudge (warning), not a mechanism limit. Guard the walk
    # against cycles (already reported above) with a visited set.
    #
    # ADVISORY, in the two-category sense of references/board-model.md: the
    # finding indicates no defect. A board with a deep chain is valid, and a
    # reader may legitimately look at this and decide to do nothing.
    for task_id in sorted(part_graph):
        levels, node, seen = 1, task_id, {task_id}
        while part_graph.get(node):
            node = part_graph[node][0]
            if node in seen:
                break
            seen.add(node)
            levels += 1
        if levels > MAX_PART_OF_LEVELS:
            structural.append(
                Finding(
                    id_to_path.get(task_id, task_id),
                    "part-of-too-deep",
                    f"composition is {levels} levels deep (> {MAX_PART_OF_LEVELS}); "
                    "prefer siblings over nesting unless this is a real handoff unit",
                    severity="warning",
                )
            )

    # A done spec may legitimately keep open ticket descendants (deferred or
    # revisit work), so this is a triage note, never a failure.
    #
    # ADVISORY, in the two-category sense of references/board-model.md: the
    # finding indicates no defect. Spec completion is more than "all tickets
    # done", which is exactly why this cannot be promoted to an error.
    for spec_id, status in statuses.items():
        if kinds.get(spec_id) != "spec" or status != "done":
            continue
        stack, open_descendants = list(children.get(spec_id, [])), []
        seen = set(stack)
        while stack:
            child = stack.pop()
            if statuses.get(child) not in ("done", "superseded"):
                open_descendants.append(child)
            for grandchild in children.get(child, []):
                if grandchild not in seen:
                    seen.add(grandchild)
                    stack.append(grandchild)
        if open_descendants:
            structural.append(
                Finding(
                    id_to_path.get(spec_id, spec_id),
                    "spec-done-open-tickets",
                    f"spec is done but has open ticket descendant(s) "
                    f"{sorted(open_descendants)}; intended if this is deferred or "
                    "revisit work",
                    severity="warning",
                )
            )

    # Built once and shared, not per task. A board cites the same handful of
    # files from dozens of documents, so a per-task index would walk the tree
    # once per task and re-read every candidate.
    #
    # Rooted at the repository, because every file a board cites sits outside
    # the board, and not necessarily beside it: a board under a scratch
    # directory rooted at its parent would index only that directory, resolve
    # nothing and report every code-span citation as unchecked, which reads
    # identically to the rule being broken.
    root = repository_root(board)
    resolver = NameResolver(root)
    unheld = instrument_pattern(root)

    findings: list[Finding] = []
    for path in paths:
        findings.extend(
            validate_one(
                path, board, known_ids, statuses, resolved_ids, resolver, unheld
            )
        )
    return findings + structural


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--board", type=Path, required=True, help="board root directory")
    output = parser.add_mutually_exclusive_group()
    output.add_argument("--json", action="store_true", help="emit findings as JSON")
    output.add_argument(
        "--closed",
        metavar="TASK_ID",
        help="also list the unfinished tasks closing this done task unblocked",
    )
    args = parser.parse_args()

    board = args.board
    if not board.is_dir():
        print(f"not a directory: {board}", file=sys.stderr)
        return 2

    unblocked: list[dict] = []
    if args.closed:
        tasks = []
        for path in collect_tasks(board):
            front, _ = parse_frontmatter(path.read_text(encoding="utf-8"))
            if front:
                tasks.append({**front, "_path": path.relative_to(board).as_posix()})
        statuses = {str(t.get("id")): t.get("status") for t in tasks}
        if statuses.get(args.closed) != "done":
            print(
                f"--closed {args.closed}: that task is not done on {board}",
                file=sys.stderr,
            )
            return 2
        resolved = frozenset(i for i, status in statuses.items() if status == "done")
        unblocked = unblocked_by(args.closed, tasks, resolved)

    findings = validate_board(board)
    errors = [f for f in findings if f.severity == "error"]
    warnings = [f for f in findings if f.severity == "warning"]

    if args.json:
        print(json.dumps([f.as_dict() for f in findings], indent=2))
    elif findings:
        summary = f"{len(errors)} error(s), {len(warnings)} warning(s)"
        print(f"{summary} on {board}:\n")
        for finding in findings:
            print(f"  {finding}")
        if errors:
            print("\nFrontmatter is the source of truth. Move files to the folder it")
            print("derives (use `git mv`), or correct the frontmatter -- not both.")
    else:
        task_count = len(collect_tasks(board))
        print(f"OK: {task_count} task(s) on {board}, no findings")

    if args.closed:
        print(f"\n{len(unblocked)} task(s) unblocked by closing {args.closed}:")
        for task in sorted(unblocked, key=lambda t: t["_path"]):
            print(f"  {task['_path']}")

    # Warnings are policy nudges; only errors fail the run.
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
