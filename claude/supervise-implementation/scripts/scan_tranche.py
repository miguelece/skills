#!/usr/bin/env python3
"""List what a tranche's commits left behind, for the tranche gate to judge.

The gate runs this once over the whole tranche, base to tip, and reads one
JSON report. Every list is a set of candidates, not of defects: the gate
verifies each against the code before it acts on it.

    scripts/scan_tranche.py --repo . --base <tranche-base> --tip <tranche-tip> \\
        [--record <board>/<tranche-record>.md] [--board <board>] \\
        [--shipped-prose <dir> ...] [--skip <path> ...] [--checklist <path> ...]

    scripts/scan_tranche.py --repo . --base <tranche-base> --tip <head> --size \\
        [--board <board>]

- **units**: who changed what. With `--record`, each task is the ranges
  `<sha>^1..<sha>` of the `merged <sha>` verdicts under the record's
  `## Integrator verdicts`: a verdict is a bullet with its indented
  continuation lines, and its sha may be backticked. `record.attributed`
  counts the tasks so found. Without a record, or for a first-parent commit
  no task owns, each first-parent commit of base..tip is a unit of its own.
  A verdict reading `merged <sha> in <repository>`, the name optionally
  backticked, belongs to that repository; one naming none belongs to the
  repository holding the record, or to the scanned one when the record sits
  in none. A repository is named by the directory holding its common git
  directory, so a linked worktree reads as its main checkout. A verdict
  belonging to the scanned repository resolves strictly; one belonging to
  another is not resolved, since that repository is checked out somewhere
  this one cannot see, and is listed under `record.elsewhere` as
  `<task> merged <sha> in <repository>`, counted in neither `attributed` nor
  `ignored`.
- **record.log_rows**: how many rows of the record's `## Allocation log` hold a
  `Date` this could read (`YYYY-MM-DD HH:MM`, with an offset or in the zone
  of the row's commit), and under `ahead` each one dated after the commit
  `git blame` gives for its line. A row's time is read from the clock before
  its commit, so one ahead of it was estimated. The record is read from disk,
  so an uncommitted row is compared with the clock, and a row corrected since
  is not listed. One estimated ahead but committed later still is missed.
  `null` when the record has no such section or git does not track it. A row
  listed never changes the exit code.
- **churn** (D1): files two or more units changed, and lines one commit added
  and a later one removed inside the tranche, followed across renames.
- **clones** (D3): Python functions and methods whose syntax trees are equal
  once docstrings are dropped and names are renamed in order of appearance;
  and, in every other text file, runs of 5 or more meaningful lines repeated
  elsewhere (blank lines and Markdown frontmatter are not meaningful). A group
  is listed only when at least one copy has a line the tranche added.
- **dead_code** (D4): functions, classes, methods, module-level names and
  Python modules the tranche added or changed, whose name occurs as a token
  in no tracked text file outside its own definition. pytest's test functions
  and classes, its `pytest_` hooks in `conftest.py`, and dunder names are not
  candidates. A `_` name is tagged `private`; any other is tagged
  `check published use`, because undocumented is not private.
- **leftovers** (D9): files the tranche added whose name no other tracked text
  file mentions (Python modules are reported under dead_code instead, and test
  files, `conftest.py`, `__init__.py` and dot-files are found by convention);
  and `print` calls on added lines outside `main` and the `__main__` block.
- **markers** (D10): `TODO` and `FIXME` in comments on lines the tranche
  added: a Python file's comment tokens, or the whole line when it does not
  tokenize or decode; in Markdown, after a `<!--` on the line once its inline
  code spans are dropped, so a marker on a later line of a multi-line comment
  is missed; in any other file, after a `#`, `//` or `<!--` on the line.
- **task_refs** (D13): task-board references on lines the tranche added. A
  `kind: id` is a whole-word match of a board id (the `id:` of each task file
  under `--board`) in anything but a doc. A doc is a prose file, `.md`,
  `.rst`, `.txt` or `.adoc`, outside the shipped prose the repository
  declares with `--shipped-prose`: those are the formats a reader follows a
  task id from, while code, configuration and data run or ship with the id
  in them. A `.txt` that is really configuration, such as a requirements
  file, is read as a doc too. A `kind: label` is an opaque label, one or two
  capitals and one or two digits, in any file, unless the same file defines
  it by opening a table row or list item with it; heading levels H1 to H6
  and lint codes such as MD024 are not labels. The ids of each `--checklist`
  table, read at the tip, count as defined in every file under the directory
  holding the shipped prose directory the checklist sits in, or in every
  file when it sits in none, since a checklist's own files, scripts and
  tests cite its ids by design. Python is read in its comments and
  docstrings only, YAML and TOML in their comments, from the first `#` after
  a space that is not inside a single- or double-quoted value on the same
  line, JSON not at all; nothing under `--board`, under a `fixtures/`
  directory or under a `--skip` path is read. A declared directory with no
  `/` inside it names a directory of that name at any depth, any other a
  path from the repository's root. `task_refs_not_checked` names each half
  that did not run, and why: no task id is checked without `--board`, and
  none in prose without `--shipped-prose`.
- **size**: changed lines, as `git diff --shortstat` counts them, raw and
  without generated regions, and `outside_board`: the second count less
  every file patch whose sides, old and new, all lie under `--board`, so a
  file moved out of the board counts. `--board` resolves against the working
  directory and is matched relative to the repository's root, so only that
  directory is left out, never a `tasks/` elsewhere; without it,
  `outside_board` is `null`. `--size` prints only `outside_board`, or the
  second count without a board; the supervisor closes a tranche on it.

A generated region runs from a line holding only a `BEGIN GENERATED` or
`BEGIN SLICES` HTML comment to the next line holding only the matching `END`
comment, markers included, in any file. Its lines are left out of size,
churn, text clones and markers: a removed line is judged by the regions of
the file it was removed from, an added line by those of the file it was added
to. A marker that never closes marks nothing. A new file holding a region is
not reported as unreferenced. Generated lines are still searched for
references, and `excluded` lists each region base..tip changed a line in.

Standard library and `git` only, deterministic. Exits 0 with a report, 2 when
the repository, a commit or the record cannot be read, or the board does not
resolve inside the repository. A verdict bullet that
names `merged` but yields no task and sha is a record that cannot be read: it
exits 2, naming the bullet. A record with no merged verdict exits 0.
"""

from __future__ import annotations

import argparse
import ast
import copy
import io
import json
import re
import subprocess
import sys
import tokenize
from collections import Counter, defaultdict
from collections.abc import Callable
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path


WINDOW = 5
TOKEN = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")
MARKER = re.compile(r"\b(TODO|FIXME)\b")
COMMENT_OPENERS = ("#", "//", "<!--")
CODE_SPAN = re.compile(r"(?<!`)(`+)(?!`).*?(?<!`)\1(?!`)")
TEST_FILE = re.compile(r"(^|/)(test_[^/]*|[^/]*_test)\.py$")
CONVENTION_FILES = {"conftest.py", "__init__.py"}
REGION_OPEN = re.compile(r"^\s*<!--\s*BEGIN (GENERATED|SLICES)\b.*-->\s*$")
REGION_CLOSE = re.compile(r"^\s*<!--\s*END (GENERATED|SLICES)\b.*-->\s*$")


# --- git ------------------------------------------------------------------------


class GitError(Exception):
    pass


GIT_CONFIG = ("-c", "core.quotepath=false", "-c", "diff.noprefix=false",
              "-c", "diff.mnemonicprefix=false", "-c", "log.showsignature=false")


def git(repo: Path, *args: str, stdin: bytes | None = None) -> bytes:
    result = subprocess.run(
        ["git", *GIT_CONFIG, "-C", str(repo), *args], input=stdin, capture_output=True,
    )
    if result.returncode != 0:
        raise GitError(result.stderr.decode("utf-8", "replace").strip() or f"git {args[0]} failed")
    return result.stdout


def git_ok(repo: Path, *args: str) -> bool:
    return subprocess.run(["git", *GIT_CONFIG, "-C", str(repo), *args], capture_output=True).returncode == 0


def resolve(repo: Path, rev: str) -> str:
    try:
        return git(repo, "rev-parse", "--verify", "--quiet", f"{rev}^{{commit}}").decode().strip()
    except GitError:
        raise GitError(f"not a commit: {rev}") from None


def numstat(repo: Path, old: str, new: str) -> list[tuple[int, int, str]]:
    """(added, deleted, path) per file, as `git diff --shortstat` counts them."""
    fields = git(repo, "diff", "--numstat", "-z", "-M", old, new).decode("utf-8", "replace").split("\0")
    rows = []
    i = 0
    while i < len(fields):
        if not fields[i]:
            i += 1
            continue
        added, deleted, path = fields[i].split("\t", 2)
        if path == "":  # a rename: the two paths follow
            path = fields[i + 2]
            i += 3
        else:
            i += 1
        rows.append((int(added) if added != "-" else 0, int(deleted) if deleted != "-" else 0, path))
    return rows


# --- patches --------------------------------------------------------------------------

HUNK = re.compile(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@")


@dataclass
class FilePatch:
    old: str | None = None
    new: str | None = None
    renamed: bool = False
    removed: list[tuple[int, str]] = field(default_factory=list)
    added: list[tuple[int, str]] = field(default_factory=list)

    @property
    def path(self) -> str:
        return self.new or self.old or ""


def _patch_path(raw: str, prefix: str) -> str | None:
    raw = raw.rstrip("\t")
    if raw.startswith('"') and raw.endswith('"'):
        raw = raw[1:-1].encode("latin-1", "backslashreplace").decode("unicode_escape").encode("latin-1").decode("utf-8")
    if raw == "/dev/null":
        return None
    return raw[len(prefix):] if raw.startswith(prefix) else raw


def parse_patch(text: str) -> list[FilePatch]:
    patches: list[FilePatch] = []
    current: FilePatch | None = None
    in_hunk = False
    old_ln = new_ln = 0
    for line in text.split("\n"):
        if line.startswith("diff --git "):
            current = FilePatch()
            patches.append(current)
            in_hunk = False
            continue
        if current is None:
            continue
        hunk = HUNK.match(line)
        if hunk:
            in_hunk = True
            old_ln, new_ln = int(hunk.group(1)), int(hunk.group(3))
            continue
        if not in_hunk:
            if line.startswith("rename from "):
                current.old, current.renamed = _patch_path(line[12:], ""), True
            elif line.startswith("rename to "):
                current.new, current.renamed = _patch_path(line[10:], ""), True
            elif line.startswith("--- "):
                current.old = _patch_path(line[4:], "a/")
            elif line.startswith("+++ "):
                current.new = _patch_path(line[4:], "b/")
            elif line.startswith("new file mode"):
                current.old = None
            continue
        if line.startswith("-"):
            current.removed.append((old_ln, line[1:]))
            old_ln += 1
        elif line.startswith("+"):
            current.added.append((new_ln, line[1:]))
            new_ln += 1
        elif line.startswith(" "):
            old_ln += 1
            new_ln += 1
    return patches


def diff_patches(repo: Path, old: str, new: str) -> list[FilePatch]:
    out = git(repo, "diff", "-U0", "-M", "--no-color", "--no-ext-diff", old, new)
    return parse_patch(out.decode("utf-8", "replace"))


# --- generated regions -----------------------------------------------------------------


def regions(text: str) -> list[tuple[int, int]]:
    """(first, last) line of each closed generated region, markers included."""
    found = []
    start, kind = None, None
    for n, line in enumerate(text.splitlines(), 1):
        if start is None:
            opened = REGION_OPEN.match(line)
            if opened:
                start, kind = n, opened.group(1)
        else:
            closed = REGION_CLOSE.match(line)
            if closed and closed.group(1) == kind:
                found.append((start, n))
                start = None
    return found


def region_of(spans: list[tuple[int, int]], line: int) -> tuple[int, int] | None:
    return next((span for span in spans if span[0] <= line <= span[1]), None)


class Regions:
    """The generated regions of files at commits, read from git and cached."""

    def __init__(self, repo: Path) -> None:
        self.repo = repo
        self.cache: dict[str, list[tuple[int, int]]] = {}

    def load(self, specs: set[str]) -> None:
        wanted = sorted(spec for spec in specs if spec not in self.cache)
        if not wanted:
            return
        out = git(self.repo, "cat-file", "--batch", stdin="\n".join(wanted).encode() + b"\n")
        pos = 0
        for spec in wanted:
            header_end = out.index(b"\n", pos)
            header = out[pos:header_end].split()
            if header[-1] == b"missing":
                self.cache[spec] = []
                pos = header_end + 1
                continue
            size = int(header[2])
            data = out[header_end + 1 : header_end + 1 + size]
            pos = header_end + 1 + size + 1
            self.cache[spec] = regions(data.decode("utf-8", "replace"))

    def at(self, rev: str, path: str | None) -> list[tuple[int, int]]:
        if path is None:
            return []
        spec = f"{rev}:{path}"
        self.load({spec})
        return self.cache[spec]


def specs_of(patches: list[FilePatch], old: str, new: str) -> set[str]:
    specs = set()
    for fp in patches:
        if fp.removed and fp.old:
            specs.add(f"{old}:{fp.old}")
        if fp.added and fp.new:
            specs.add(f"{new}:{fp.new}")
    return specs


def authored(fp: FilePatch, gen: Regions, old: str, new: str, hit: set | None = None) -> FilePatch:
    """The patch without its generated lines; `hit` collects the regions that held any."""
    kept = FilePatch(fp.old, fp.new, fp.renamed)
    for side, rev, path, lines, out in (("base", old, fp.old, fp.removed, kept.removed),
                                        ("tip", new, fp.new, fp.added, kept.added)):
        spans = gen.at(rev, path) if lines else []
        for line_no, text in lines:
            span = region_of(spans, line_no)
            if span is None:
                out.append((line_no, text))
            elif hit is not None:
                hit.add((path, side, span))
    return kept


def authored_diff(repo: Path, gen: Regions, old: str, new: str,
                  hit: set | None = None) -> list[tuple[FilePatch, FilePatch]]:
    """(raw, authored) patch per file of old..new."""
    patches = diff_patches(repo, old, new)
    gen.load(specs_of(patches, old, new))
    return [(fp, authored(fp, gen, old, new, hit)) for fp in patches]


# --- the tip's tree ---------------------------------------------------------------------


def read_tree(repo: Path, tip: str) -> dict[str, str]:
    """Every tracked text file at the tip, by path."""
    entries = []
    for row in git(repo, "ls-tree", "-r", "-z", "--full-tree", tip).decode("utf-8", "replace").split("\0"):
        if not row:
            continue
        meta, path = row.split("\t", 1)
        mode, kind, sha = meta.split()
        if kind == "blob" and mode in ("100644", "100755"):
            entries.append((path, sha))
    if not entries:
        return {}
    out = git(repo, "cat-file", "--batch", stdin="\n".join(sha for _, sha in entries).encode() + b"\n")
    files: dict[str, str] = {}
    pos = 0
    for path, _ in entries:
        header_end = out.index(b"\n", pos)
        size = int(out[pos:header_end].split()[2])
        data = out[header_end + 1 : header_end + 1 + size]
        pos = header_end + 1 + size + 1
        if b"\0" in data[:8000]:
            continue
        try:
            files[path] = data.decode("utf-8")
        except UnicodeDecodeError:
            continue
    return files


# --- units ---------------------------------------------------------------------------------

VERDICT = re.compile(
    r"^-\s+.*?,\s*(?P<task>[A-Za-z0-9][\w.-]*)\s+attempt\s+(?P<attempt>\d+)\s*(?:\([^)]*\)\s*)?:"
    r".*?(?<![A-Za-z])merged\s+`?(?P<sha>[0-9a-f]{7,40})\b"
)
IN_REPOSITORY = re.compile(r"`?\s+in\s+`?(?P<repository>\.?[\w-]+(?:\.[\w-]+)*)")
NAMES_MERGED = re.compile(r"(?<![A-Za-z])merged\b")
UNMERGED = re.compile(r"(?<![A-Za-z])unmerged:")


def verdict_bullets(text: str) -> list[str]:
    """Each bullet under `## Integrator verdicts`, its continuation lines joined."""
    bullets: list[str] = []
    in_section = False
    for line in text.splitlines():
        if line.startswith("## "):
            in_section = line.strip() == "## Integrator verdicts"
            continue
        if not in_section:
            continue
        if line.startswith("- "):
            bullets.append(line.strip())
        elif bullets and line[:1].isspace() and line.strip():
            bullets[-1] += " " + line.strip()
    return bullets


def merged_verdicts(text: str) -> list[tuple[str, int, str, str | None]]:
    """(task, attempt, sha, repository) for each `merged <sha>` verdict, in the record's order.

    A bullet runs over its indented continuation lines, and the sha may be
    backticked. The repository is the name a `merged <sha> in <repository>`
    verdict gives, optionally backticked, or None when it gives none. An
    `unmerged:` verdict is no merge, whatever its reason names. A bullet
    that names `merged` but yields no task and sha is a record that cannot
    be read: ValueError, naming the bullet.
    """
    merges = []
    for bullet in verdict_bullets(text):
        if UNMERGED.search(bullet):
            continue
        match = VERDICT.match(bullet)
        if match:
            named = IN_REPOSITORY.match(bullet, match.end())
            merges.append((
                match.group("task"), int(match.group("attempt")), match.group("sha"),
                named.group("repository") if named else None,
            ))
        elif NAMES_MERGED.search(bullet):
            raise ValueError(f"an integrator verdict names merged but yields no task and sha: {bullet}")
    return merges


def repository_name(path: Path) -> str | None:
    """The name of the repository holding `path`, or None when none holds it.

    A repository is named by the directory holding its common git directory,
    so a linked worktree reads as its main checkout.
    """
    try:
        common = git(path, "rev-parse", "--path-format=absolute", "--git-common-dir")
    except (GitError, OSError):
        return None
    return Path(common.decode().strip()).parent.name


def scanned_merges(repo: Path, record: Path) -> tuple[list[tuple[str, int, str]], list[str]]:
    """The record's merged attempts that belong to `repo`, and the rest as lines.

    A verdict with no repository belongs to the repository holding the
    record, or to `repo` when the record sits in none. A merge elsewhere is
    not resolved, because its repository is checked out somewhere this one
    cannot see; it is listed as `<task> merged <sha> in <repository>`.
    """
    merges = merged_verdicts(record.read_text(encoding="utf-8"))
    scanned = repository_name(repo)
    home = repository_name(record.resolve().parent) or scanned
    here: list[tuple[str, int, str]] = []
    elsewhere: list[str] = []
    for task, attempt, sha, named in merges:
        owner = named or home
        if owner == scanned:
            here.append((task, attempt, sha))
        else:
            elsewhere.append(f"{task} merged {sha} in {owner}")
    return here, elsewhere


LOG_DATE = re.compile(r"^\|\s*(\d{4}-\d{2}-\d{2} \d{2}:\d{2})(?:\s*([+-]\d{2}):?(\d{2}))?\s*\|")


def log_rows(record: Path) -> dict | None:
    """The allocation log's dated rows, and those dated after their own commit."""
    try:
        blame = git(record.resolve().parent, "blame", "--line-porcelain", "--", record.name)
    except (GitError, OSError):
        return None
    read, ahead, in_section, found = 0, [], False, False
    entry: dict[str, str] = {}
    number = 0
    for raw in blame.decode("utf-8", "replace").split("\n"):
        if not raw.startswith("\t"):
            key, _, value = raw.partition(" ")
            entry["commit" if len(key) in (40, 64) else key] = key if len(key) in (40, 64) else value
            continue
        number, line = number + 1, raw[1:]
        if line.startswith("## "):
            in_section = line.strip() == "## Allocation log"
            found = found or in_section
        match = LOG_DATE.match(line) if in_section else None
        if match is None:
            continue
        zone = entry["committer-tz"]
        offset = f"{match[2]}{match[3]}" if match[2] else zone
        try:
            dated = datetime.strptime(f"{match[1]} {offset}", "%Y-%m-%d %H:%M %z")
        except ValueError:
            continue
        read += 1
        committed = datetime.fromtimestamp(
            int(entry["committer-time"]), datetime.strptime(zone, "%z").tzinfo)
        if dated > committed:
            ahead.append({
                "line": number,
                "date": line.split("|")[1].strip(),
                "commit": entry["commit"] if entry["commit"].strip("0") else "uncommitted",
                "committed": f"{committed:%Y-%m-%d %H:%M} {zone[:3]}:{zone[3:]}",
            })
    return {"read": read, "ahead": ahead} if found else None


@dataclass
class Unit:
    id: str
    kind: str
    ranges: list[tuple[str, str]] = field(default_factory=list)
    commits: set[str] = field(default_factory=set)


def build_units(
    repo: Path, base: str, tip: str, merges: list[tuple[str, str]] | None
) -> tuple[list[Unit], list[str], int]:
    first_parent = git(repo, "rev-list", "--first-parent", "--reverse", f"{base}..{tip}").decode().split()

    def commits_of(old: str, new: str) -> set[str]:
        return set(git(repo, "rev-list", f"{old}..{new}").decode().split())

    tasks: dict[str, Unit] = {}
    ignored: list[str] = []
    for task, short in merges or []:
        try:
            sha = resolve(repo, short)
        except GitError:
            raise GitError(f"the record names a commit this repository does not have: {short}") from None
        if not git_ok(repo, "merge-base", "--is-ancestor", sha, tip) or git_ok(repo, "merge-base", "--is-ancestor", sha, base):
            ignored.append(f"{task} merged {short}: outside base..tip")
            continue
        unit = tasks.setdefault(task, Unit(task, "task"))
        if (f"{sha}^1", sha) not in unit.ranges:
            unit.ranges.append((f"{sha}^1", sha))
            unit.commits |= commits_of(f"{sha}^1", sha)

    units: list[Unit] = []
    emitted: set[str] = set()
    for commit in first_parent:
        owner = next((t for t in tasks.values() if commit in t.commits), None)
        if owner is not None:
            if owner.id not in emitted:
                emitted.add(owner.id)
                units.append(owner)
            continue
        units.append(Unit(commit, "commit", [(f"{commit}^1", commit)], commits_of(f"{commit}^1", commit)))
    units += [t for t in tasks.values() if t.id not in emitted]
    return units, ignored, len(tasks)


# --- D1, churn -----------------------------------------------------------------------------


def churn_files(per_unit: list[tuple[Unit, dict[str, list[int]]]]) -> list[dict]:
    by_path: dict[str, list[dict]] = defaultdict(list)
    for unit, files in per_unit:
        for path, (added, deleted) in files.items():
            by_path[path].append({"unit": unit.id, "added": added, "deleted": deleted})
    return [{"path": p, "units": rows} for p, rows in sorted(by_path.items()) if len(rows) > 1]


def rewritten_lines(repo: Path, base: str, tip: str, unit_of: dict[str, str], gen: Regions) -> list[dict]:
    out = git(repo, "log", "--reverse", "--topo-order", "--no-merges", "-M", "-U0", "-p",
              "--no-color", "--no-ext-diff", "--format=%x01%H", f"{base}..{tip}").decode("utf-8", "replace")
    order: dict[str, int] = {}
    live: dict[tuple[str, str], list[str]] = defaultdict(list)
    pairs: Counter = Counter()
    commits = []
    for chunk in out.split("\x01")[1:]:
        commit, _, patch = chunk.partition("\n")
        commits.append((commit.strip(), parse_patch(patch)))
    gen.load(set().union(*(specs_of(patches, f"{c}^1", c) for c, patches in commits)))
    for commit, patches in commits:
        order[commit] = len(order)
        for raw in patches:
            if raw.renamed and raw.old and raw.new:
                for key in [k for k in live if k[0] == raw.old]:
                    live[(raw.new, key[1])] += live.pop(key)
            fp = authored(raw, gen, f"{commit}^1", commit)
            path = fp.path
            removed = Counter(t.rstrip() for _, t in fp.removed if t.strip())
            added = Counter(t.rstrip() for _, t in fp.added if t.strip())
            moved = removed & added
            for text, count in (removed - moved).items():
                stack = live.get((path, text), [])
                for _ in range(min(count, len(stack))):
                    pairs[(path, stack.pop(0), commit)] += 1
            for text, count in (added - moved).items():
                live[(path, text)] += [commit] * count
    rows = [
        {"path": path, "lines": n, "added_by": a, "removed_by": r,
         "cross_unit": unit_of.get(a, a) != unit_of.get(r, r)}
        for (path, a, r), n in pairs.items()
    ]
    return sorted(rows, key=lambda row: (row["path"], order[row["added_by"]], order[row["removed_by"]]))


# --- Python structure ----------------------------------------------------------------------

DEFS = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)


@dataclass
class Definition:
    name: str      # the token searched for
    qualname: str
    kind: str      # function | method | class | variable
    node: ast.AST
    start: int
    end: int


def definitions(tree: ast.Module) -> list[Definition]:
    found: list[Definition] = []

    def walk(body: list[ast.stmt], prefix: str, in_class: bool) -> None:
        for node in body:
            if isinstance(node, DEFS):
                qual = f"{prefix}{node.name}"
                start = min([node.lineno] + [d.lineno for d in node.decorator_list])
                if isinstance(node, ast.ClassDef):
                    kind = "class"
                else:
                    kind = "method" if in_class else "function"
                found.append(Definition(node.name, qual, kind, node, start, node.end_lineno or node.lineno))
                walk(node.body, qual + ".", isinstance(node, ast.ClassDef))
            elif not prefix and isinstance(node, (ast.Assign, ast.AnnAssign)):
                targets = node.targets if isinstance(node, ast.Assign) else [node.target]
                for target in targets:
                    for name in ast.walk(target):
                        if isinstance(name, ast.Name):
                            found.append(Definition(name.id, name.id, "variable", node, node.lineno,
                                                    node.end_lineno or node.lineno))

    walk(tree.body, "", False)
    return found


def shape(node: ast.AST) -> str:
    """The function's syntax tree with its docstring dropped and names renamed in order."""
    node = copy.deepcopy(node)
    body = node.body
    if body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant) \
            and isinstance(body[0].value.value, str):
        node.body = body[1:] or [ast.Pass()]
    names: dict[str, str] = {}

    def alias(name: str) -> str:
        return names.setdefault(name, f"_{len(names)}")

    node.name = "_"
    for sub in ast.walk(node):
        if isinstance(sub, ast.Name):
            sub.id = alias(sub.id)
        elif isinstance(sub, ast.arg):
            sub.arg = alias(sub.arg)
        elif isinstance(sub, DEFS) and sub is not node:
            sub.name = alias(sub.name)
        elif isinstance(sub, (ast.Global, ast.Nonlocal)):
            sub.names = [alias(n) for n in sub.names]
    return ast.dump(node, include_attributes=False)


def touches(start: int, end: int, lines: set[int]) -> bool:
    return any(start <= n <= end for n in lines)


# --- D3, clones ------------------------------------------------------------------------------


def python_clones(parsed: dict[str, ast.Module], added: dict[str, set[int]]) -> list[dict]:
    groups: dict[str, list[dict]] = defaultdict(list)
    for path, tree in parsed.items():
        for d in definitions(tree):
            if d.kind in ("function", "method"):
                groups[shape(d.node)].append({
                    "path": path, "name": d.qualname, "lines": [d.node.lineno, d.end],
                    "new": touches(d.node.lineno, d.end, added.get(path, set())),
                })
    found = []
    for members in groups.values():
        if len(members) > 1 and any(m["new"] for m in members):
            found.append({"members": sorted(members, key=lambda m: (m["path"], m["lines"][0]))})
    return sorted(found, key=lambda g: (g["members"][0]["path"], g["members"][0]["lines"][0]))


def meaningful_lines(path: str, text: str) -> list[tuple[int, str]]:
    lines = text.splitlines()
    start = 0
    if path.endswith(".md") and lines and lines[0].strip() == "---":
        close = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
        if close is not None:
            start = close + 1
    return [(i + 1, " ".join(lines[i].split())) for i in range(start, len(lines)) if lines[i].strip()]


def text_clones(files: dict[str, str], added: dict[str, set[int]]) -> list[dict]:
    meaningful: dict[str, list[tuple[int, str]]] = {}
    windows: dict[str, list[tuple[str, int]]] = defaultdict(list)
    for path, text in files.items():
        if path.endswith(".py"):
            continue
        spans = regions(text)
        lines = [(n, t) for n, t in meaningful_lines(path, text) if region_of(spans, n) is None]
        meaningful[path] = lines
        for i in range(len(lines) - WINDOW + 1):
            windows["\n".join(t for _, t in lines[i : i + WINDOW])].append((path, i))
    groups = {tuple(sorted(locs)) for locs in windows.values() if len(locs) > 1}

    def shifted(sig: tuple, by: int) -> tuple:
        return tuple((p, i + by) for p, i in sig)

    found = []
    for sig in groups:
        if shifted(sig, -1) in groups:
            continue  # the continuation of a run that starts earlier
        length = 1
        while shifted(sig, length) in groups:
            length += 1
        locations = []
        for path, i in sig:
            span = meaningful[path][i : i + length + WINDOW - 1]
            first, last = span[0][0], span[-1][0]
            new = any(n in added.get(path, set()) for n, _ in span)
            locations.append({"path": path, "lines": [first, last], "new": new})
        if any(loc["new"] for loc in locations):
            found.append({"locations": locations, "windows": length})
    return sorted(found, key=lambda g: (g["locations"][0]["path"], g["locations"][0]["lines"][0]))


# --- D4, dead-code candidates -----------------------------------------------------------------


def is_test_file(path: str) -> bool:
    return bool(TEST_FILE.search(path)) or path.rsplit("/", 1)[-1] == "conftest.py"


def exempt(d: Definition, path: str) -> bool:
    if d.name.startswith("__") and d.name.endswith("__"):
        return True
    if is_test_file(path):
        if d.kind in ("function", "method") and d.name.startswith("test"):
            return True
        if d.kind == "class" and d.name.startswith("Test"):
            return True
        if path.rsplit("/", 1)[-1] == "conftest.py" and d.name.startswith("pytest_"):
            return True
    return False


def dead_code(files: dict[str, str], parsed: dict[str, ast.Module], added: dict[str, set[int]], tip: str) -> list[dict]:
    counts = {path: Counter(TOKEN.findall(text)) for path, text in files.items()}
    total: Counter = Counter()
    for c in counts.values():
        total.update(c)
    searched = f"every token in {len(files)} tracked text files at {tip[:12]}, outside the definition"

    def tag(name: str) -> str:
        return "private" if name.startswith("_") else "check published use"

    found = []
    for path, tree in parsed.items():
        lines = added.get(path, set())
        if not lines:
            continue
        source = files[path].splitlines()
        for d in definitions(tree):
            if exempt(d, path) or not touches(d.start, d.end, lines):
                continue
            own = Counter(TOKEN.findall("\n".join(source[d.start - 1 : d.end])))
            if total[d.name] - own[d.name] <= 0:
                found.append({"name": d.qualname, "kind": d.kind, "path": path, "line": d.start,
                              "tag": tag(d.name), "searched": searched})
        base_name = path.rsplit("/", 1)[-1]
        stem = base_name[:-3]
        if base_name in CONVENTION_FILES or is_test_file(path) or not TOKEN.fullmatch(stem):
            continue
        if total[stem] - counts[path][stem] <= 0:
            found.append({"name": base_name, "kind": "script", "path": path, "line": 1,
                          "tag": tag(stem), "searched": searched})
    return sorted(found, key=lambda c: (c["path"], c["line"], c["name"]))


# --- D9, leftovers -----------------------------------------------------------------------------


def unreferenced_files(files: dict[str, str], new_files: list[str]) -> list[str]:
    found = []
    for path in new_files:
        base_name = path.rsplit("/", 1)[-1]
        if path.endswith(".py") or base_name.startswith(".") or path not in files or regions(files[path]):
            continue
        if not any(base_name in text for other, text in files.items() if other != path):
            found.append(path)
    return sorted(found)


def _is_main_guard(node: ast.stmt) -> bool:
    if not isinstance(node, ast.If) or not isinstance(node.test, ast.Compare):
        return False
    sides = [node.test.left, *node.test.comparators]
    names = {s.id for s in sides if isinstance(s, ast.Name)}
    values = {s.value for s in sides if isinstance(s, ast.Constant)}
    return names == {"__name__"} and values == {"__main__"}


def print_calls(parsed: dict[str, ast.Module], added: dict[str, set[int]]) -> list[dict]:
    found = []

    def visit(node: ast.AST, path: str, lines: set[int], function: str | None, outer: str | None) -> None:
        for child in ast.iter_child_nodes(node):
            if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
                qual = f"{function}.{child.name}" if function else child.name
                visit(child, path, lines, qual, outer or child.name)
                continue
            if isinstance(child, ast.ClassDef):
                qual = f"{function}.{child.name}" if function else child.name
                visit(child, path, lines, qual, outer)
                continue
            if function is None and _is_main_guard(child):
                continue
            if isinstance(child, ast.Call) and isinstance(child.func, ast.Name) and child.func.id == "print" \
                    and child.lineno in lines and outer != "main":
                found.append({"path": path, "line": child.lineno, "function": function})
            visit(child, path, lines, function, outer)

    for path, tree in parsed.items():
        lines = added.get(path, set())
        if lines:
            visit(tree, path, lines, None, None)
    return sorted(found, key=lambda p: (p["path"], p["line"]))


# --- D10, markers ------------------------------------------------------------------------------


def python_comments(text: str) -> dict[int, str] | None:
    """Each comment's text by line, or None when the file does not tokenize."""
    comments: dict[int, str] = {}
    try:
        for tok in tokenize.generate_tokens(io.StringIO(text).readline):
            if tok.type == tokenize.COMMENT:
                comments[tok.start[0]] = tok.string
    except (tokenize.TokenError, SyntaxError):
        return None
    return comments


def after_comment_opener(text: str) -> re.Match | None:
    """The first marker after the line's first `#`, `//` or `<!--`."""
    starts = [pos for pos in (text.find(opener) for opener in COMMENT_OPENERS) if pos >= 0]
    return MARKER.search(text, min(starts)) if starts else None


def after_markdown_comment_opener(text: str) -> re.Match | None:
    """The first marker after a `<!--` outside the line's inline code spans.

    A heading's `#` and a `//` open nothing in Markdown, and a code span
    quoting a comment is prose about one. Each span is blanked, not removed,
    so the match still indexes the line.
    """
    text = CODE_SPAN.sub(lambda m: " " * len(m.group(0)), text)
    start = text.find("<!--")
    return MARKER.search(text, start) if start >= 0 else None


def markers(patches: list[FilePatch], files: dict[str, str]) -> list[dict]:
    """Over authored patches, so lines in generated regions are already gone.

    A marker counts only inside a comment, so prose, strings and code that
    name one are not reported. A Python file's comments are its `COMMENT`
    tokens at the tip; one that does not tokenize, or is missing from the
    tip's decoded files, falls back to the whole line.
    """
    found = []
    for fp in patches:
        if fp.new is None:
            continue
        is_python = fp.new.endswith(".py")
        comments = python_comments(files[fp.new]) if is_python and fp.new in files else None
        for line_no, text in fp.added:
            if comments is not None:
                match = MARKER.search(comments.get(line_no, ""))
            elif is_python:
                match = MARKER.search(text)
            elif fp.new.endswith(".md"):
                match = after_markdown_comment_opener(text)
            else:
                match = after_comment_opener(text)
            if match:
                found.append({"path": fp.new, "line": line_no, "marker": match.group(1), "text": text.strip()})
    return sorted(found, key=lambda m: (m["path"], m["line"]))


# --- D13, task references ----------------------------------------------------------------------


LABEL = re.compile(r"(?<![\w-])[A-Z]{1,2}[0-9]{1,2}(?![\w-])")
NOT_A_LABEL = re.compile(r"H[1-6]|MD[0-9]+")
DEFINES_LABEL = re.compile(
    r"^\s*(?:\||[-*+]\s|[0-9]+[.)]\s)\s*(?:\*\*|`)?([A-Z]{1,2}[0-9]{1,2})(?![\w-])",
    re.MULTILINE,
)
TASK_ID = re.compile(r"^id:\s*(\S+)\s*$", re.MULTILINE)
QUOTE_OPENS_AFTER = " \t:[{,="
DOC_SUFFIXES = (".md", ".rst", ".txt", ".adoc")
CHECKLIST_ROW = re.compile(r"^\|\s*([A-Z]{1,2}[0-9]{1,2})\s*\|", re.MULTILINE)
DATA_SUFFIXES = (".json",)
COMMENTED_SUFFIXES = (".yaml", ".yml", ".toml")
NOT_SCANNED = {"fixtures"}


def declared_dir(path: str, declared: str) -> str | None:
    """The directory of `path` a declared directory names, or None.

    A declaration holding no `/` but a trailing one names a directory of that
    name at any depth; any other is a path from the repository's root.
    """
    declared = declared.strip("/")
    if "/" in declared:
        return declared if under(path, declared) else None
    parts = path.split("/")[:-1]
    return "/".join(parts[:parts.index(declared) + 1]) if declared in parts else None


def board_ids(files: dict[str, str], board: str) -> list[str]:
    """The `id:` of every task file under the board, from its frontmatter."""
    ids = set()
    for path, text in files.items():
        if under(path, board) and path.endswith(".md") and text.startswith("---\n"):
            front = text[4:].split("\n---", 1)[0]
            ids.update(TASK_ID.findall(front))
    return sorted(ids, key=lambda i: (-len(i), i))


def checklist_ids(files: dict[str, str], checklists: list[str], shipped: list[str]) -> dict[str, set[str]]:
    """Each checklist's scope, as a path prefix, with the ids of its table.

    A checklist under a shipped prose directory scopes to the directory that
    holds it, the tree its skill, scripts and tests share; any other to the
    whole repository.
    """
    scoped: dict[str, set[str]] = {}
    for path in checklists:
        holder = next(filter(None, (declared_dir(path, d) for d in shipped)), None)
        scope = "" if holder is None or "/" not in holder else holder.rsplit("/", 1)[0] + "/"
        scoped.setdefault(scope, set()).update(CHECKLIST_ROW.findall(files.get(path, "")))
    return scoped


def hash_comment(line: str) -> str:
    """A YAML or TOML line's comment: from the first `#` at its start or after a space, outside quotes.

    A quote opens a value only at the start of a token, so an apostrophe in a
    plain value does not; a backslash escapes inside double quotes and `''` inside
    single ones. A value quoted across lines is not followed.
    """
    quote, i = None, 0
    while i < len(line):
        c = line[i]
        if quote == '"':
            if c == "\\":
                i += 1
            elif c == '"':
                quote = None
        elif quote == "'":
            if c == "'" and line[i + 1:i + 2] == "'":
                i += 1
            elif c == "'":
                quote = None
        elif c in "\"'" and (i == 0 or line[i - 1] in QUOTE_OPENS_AFTER):
            quote = c
        elif c == "#" and (i == 0 or line[i - 1].isspace()):
            return line[i:]
        i += 1
    return ""


def docstring_lines(text: str) -> set[int] | None:
    """Every line a module, class or function docstring spans, or None when it does not parse."""
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return None
    spans: set[int] = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, *DEFS)) and node.body:
            first = node.body[0]
            if isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant) and isinstance(first.value.value, str):
                spans.update(range(first.lineno, first.end_lineno + 1))
    return spans


def scanned_text(path: str, files: dict[str, str], skipped: list[str] = ()) -> Callable[[int, str], str] | None:
    """How to read an added line of `path` for references, or None when the file is not scanned.

    Python is read in its comments and docstrings only, so string literals a
    test parses stay out; YAML and TOML in their comments; JSON not at all, as
    data; anything else whole. A `fixtures/` directory is data at any depth;
    each skipped path is matched as a declared directory.
    """
    if (NOT_SCANNED & set(path.split("/")[:-1]) or path.endswith(DATA_SUFFIXES)
            or any(declared_dir(path, d) for d in skipped)):
        return None
    if path.endswith(".py"):
        text = files.get(path, "")
        comments, docs = python_comments(text), docstring_lines(text)
        if comments is None or docs is None:
            return lambda _, line: line
        return lambda n, line: " ".join(filter(None, (comments.get(n), line if n in docs else None)))
    if path.endswith(COMMENTED_SUFFIXES):
        return lambda _, line: hash_comment(line)
    return lambda _, line: line


def ids_barred(path: str, shipped: list[str] = ()) -> bool:
    """A task id is allowed only in a doc: a prose file outside the shipped prose the repository declares."""
    return not path.endswith(DOC_SUFFIXES) or any(declared_dir(path, d) for d in shipped)


def task_refs_not_checked(board: str | None, shipped: list[str]) -> list[str]:
    """Each half of the task-id check that did not run, and why."""
    if board is None:
        return ["task ids: no board"]
    return [] if shipped else ["task ids in prose: no shipped prose declared"]


def task_refs(patches: list[FilePatch], files: dict[str, str], board: str | None = None,
              shipped: list[str] = (), skipped: list[str] = (), checklists: list[str] = ()) -> list[dict]:
    """Over authored patches: task ids where they are barred, and labels a file does not define."""
    ids = board_ids(files, board) if board is not None else []
    id_pattern = re.compile(r"(?<![\w-])(?:" + "|".join(map(re.escape, ids)) + r")(?![\w-])") if ids else None
    scoped = checklist_ids(files, list(checklists), list(shipped))
    found = []
    for fp in patches:
        if (fp.new is None or (board is not None and under(fp.new, board))
                or (read := scanned_text(fp.new, files, skipped)) is None):
            continue
        defined = set(DEFINES_LABEL.findall(files.get(fp.new, "")))
        defined.update(*(ids for scope, ids in scoped.items() if fp.new.startswith(scope)))
        with_ids = id_pattern is not None and ids_barred(fp.new, shipped)
        for line_no, text in fp.added:
            scanned = read(line_no, text)
            hits = {("id", m.group(0)) for m in id_pattern.finditer(scanned)} if with_ids else set()
            hits |= {("label", m.group(0)) for m in LABEL.finditer(scanned)
                     if not NOT_A_LABEL.fullmatch(m.group(0)) and m.group(0) not in defined}
            found += [{"path": fp.new, "line": line_no, "kind": kind, "token": token, "text": text.strip()}
                      for kind, token in hits]
    return sorted(found, key=lambda r: (r["path"], r["line"], r["kind"], r["token"]))


# --- the report ---------------------------------------------------------------------------------


def board_path(repo: Path, board: Path) -> str:
    """The board as a path relative to the repository's root, `""` for the root itself."""
    root = Path(git(repo, "rev-parse", "--show-toplevel").decode().strip()).resolve()
    try:
        relative = board.resolve().relative_to(root)
    except ValueError:
        raise GitError(f"the board is not inside the repository: {board}") from None
    return "" if relative == Path(".") else relative.as_posix()


def under(path: str, board: str) -> bool:
    return board == "" or path == board or path.startswith(board + "/")


def size_of(repo: Path, base: str, tip: str, diff: list[tuple[FilePatch, FilePatch]],
            board: str | None = None) -> dict:
    """Changed lines: raw, without generated regions, and that less the board's patches."""
    def count(patches: list[FilePatch]) -> int:
        return sum(len(fp.added) + len(fp.removed) for fp in patches)

    patches = [fp for _, fp in diff]
    outside = None
    if board is not None:
        outside = count([fp for fp in patches
                         if not all(under(side, board) for side in (fp.old, fp.new) if side is not None)])
    return {
        "raw": sum(a + d for a, d, _ in numstat(repo, base, tip)),
        "excluding_generated": count(patches),
        "outside_board": outside,
    }


def unit_files(diffs: list[list[tuple[FilePatch, FilePatch]]]) -> dict[str, list[int]]:
    """[added, deleted] per path, without generated lines.

    A file whose every changed line was generated drops out; one with no
    changed lines at all, such as a binary, stays as git counts it.
    """
    files: dict[str, list[int]] = {}
    for diff in diffs:
        for raw, fp in diff:
            if not (fp.added or fp.removed) and (raw.added or raw.removed):
                continue
            row = files.setdefault(fp.path, [0, 0])
            row[0] += len(fp.added)
            row[1] += len(fp.removed)
    return files


def report(repo: Path, base: str, tip: str, record: Path | None, board: str | None = None,
           shipped: list[str] = (), skipped: list[str] = (), checklists: list[str] = ()) -> dict:
    gen = Regions(repo)
    merges, elsewhere = scanned_merges(repo, record) if record is not None else (None, [])
    units, ignored, attributed = build_units(repo, base, tip, merges and [(task, sha) for task, _, sha in merges])

    unit_of: dict[str, str] = {}
    per_unit: list[tuple[Unit, dict[str, list[int]]]] = []
    unit_rows = []
    for unit in units:
        for commit in unit.commits:
            unit_of.setdefault(commit, unit.id)
        files = unit_files([authored_diff(repo, gen, old, new) for old, new in unit.ranges])
        per_unit.append((unit, files))
        unit_rows.append({
            "id": unit.id, "kind": unit.kind,
            "ranges": [f"{old}..{new}" for old, new in unit.ranges],
            "commits": sorted(unit.commits),
            "files": sorted(files),
            "added": sum(r[0] for r in files.values()),
            "deleted": sum(r[1] for r in files.values()),
        })

    hit: set[tuple[str, str, tuple[int, int]]] = set()
    diff = authored_diff(repo, gen, base, tip, hit)
    patches = [raw for raw, _ in diff]
    added: dict[str, set[int]] = {}
    new_files = []
    for fp in patches:
        if fp.new is not None:
            added[fp.new] = {n for n, _ in fp.added}
            if fp.old is None:
                new_files.append(fp.new)

    files = read_tree(repo, tip)
    parsed: dict[str, ast.Module] = {}
    unparsed = []
    for path, text in files.items():
        if path.endswith(".py"):
            try:
                parsed[path] = ast.parse(text)
            except SyntaxError:
                if added.get(path):
                    unparsed.append(path)

    return {
        "base": base,
        "tip": tip,
        "attribution": "record" if record is not None else "first-parent",
        "record": None if record is None else {
            "path": record.as_posix(), "ignored": ignored, "attributed": attributed, "elsewhere": elsewhere,
            "log_rows": log_rows(record),
        },
        "excluded": [{"path": path, "side": side, "lines": list(span)} for path, side, span in sorted(hit)],
        "size": size_of(repo, base, tip, diff, board),
        "units": unit_rows,
        "churn": {
            "files": churn_files(per_unit),
            "rewritten": rewritten_lines(repo, base, tip, unit_of, gen),
        },
        "clones": {
            "python": python_clones(parsed, added),
            "text": text_clones(files, added),
        },
        "dead_code": {"candidates": dead_code(files, parsed, added, tip)},
        "leftovers": {
            "unreferenced_files": unreferenced_files(files, new_files),
            "print_calls": print_calls(parsed, added),
        },
        "markers": markers([fp for _, fp in diff], files),
        "task_refs": task_refs([fp for _, fp in diff], files, board, shipped, skipped, checklists),
        "task_refs_not_checked": task_refs_not_checked(board, shipped),
        "unparsed": sorted(unparsed),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n", 1)[0])
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--base", required=True, help="the tranche's base commit")
    parser.add_argument("--tip", required=True, help="the tranche's tip commit")
    parser.add_argument("--record", type=Path, default=None, help="the tranche record, to attribute commits to tasks")
    parser.add_argument("--size", action="store_true", help="print only the changed-line count, generated regions left out")
    parser.add_argument("--board", type=Path, default=None,
                        help="the board directory: the task ids it holds, and the files the size outside the board leaves out")
    parser.add_argument("--shipped-prose", action="append", default=[], metavar="DIR",
                        help="a directory whose prose ships, so a task id there is barred; repeatable")
    parser.add_argument("--skip", action="append", default=[], metavar="PATH",
                        help="a directory the task-reference check does not read; repeatable")
    parser.add_argument("--checklist", action="append", default=[], metavar="PATH",
                        help="a repository file whose table's labels count as defined; repeatable")
    args = parser.parse_args(argv)

    try:
        base = resolve(args.repo, args.base)
        tip = resolve(args.repo, args.tip)
        board = board_path(args.repo, args.board) if args.board is not None else None
        if args.size:
            diff = authored_diff(args.repo, Regions(args.repo), base, tip)
            counted = size_of(args.repo, base, tip, diff, board)
            sys.stdout.write(f"{counted['excluding_generated' if board is None else 'outside_board']}\n")
            return 0
        result = report(args.repo, base, tip, args.record, board, args.shipped_prose, args.skip, args.checklist)
    except (GitError, OSError, UnicodeDecodeError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    sys.stdout.write(json.dumps(result, indent=2, sort_keys=True) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
