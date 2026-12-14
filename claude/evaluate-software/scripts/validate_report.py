"""Validate an evaluation report against `references/report.schema.yaml`.

    python scripts/validate_report.py <report.json>

Prints one problem per line, each naming the field path and the value found,
and exits 0 when the report is valid, 1 when it has problems, and 2 when the
file cannot be read or is not JSON.

The schema is YAML documentation, and this script imports only the standard
library, so it has no YAML parser. It therefore holds the schema's validating
keys -- `type`, `required`, `enum`, `values`, `fields`, `items` -- and its
`enums:` as constants below, and implements each rule of the schema's `rules:`
list in the schema's order. The skill's authoring repository pins these
constants and rule ids against the schema, so the two cannot drift apart.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, Callable


# --------------------------------------------------------------------------
# The schema's constants: `enums:` and the `report:` tree, without the keys
# that only explain a field to a reader.
# --------------------------------------------------------------------------

ENUMS: dict[str, list[str]] = {
    "input-kind": ["diff", "repository", "design-from-code", "design-document"],
    "phase": ["static", "dynamic"],
    "severity": ["critical", "high", "medium", "low", "info"],
    "confidence": ["high", "medium", "low"],
    "churn-window": ["release-tag", "twelve-months"],
    "isolation": ["none", "container", "virtual-machine"],
}


def _string(required: bool, **extra: Any) -> dict:
    return {"type": "string", "required": required, **extra}


_PHASE_LIST = {"type": "list", "required": True, "items": {"type": "string", "enum": "phase"}}

_MODULE_ENTRY = {
    "type": "mapping",
    "fields": {"id": _string(True), "reason": _string(True)},
}

_LOCATION_FIELDS = {
    "file": _string(False),
    "symbol": _string(False),
    "line": {"type": "integer", "required": False},
    "section": _string(False),
    "churn": {
        "type": "mapping",
        "required": False,
        "fields": {
            "churned": {"type": "integer", "required": True},
            "lines": {"type": "integer", "required": True},
            "window": _string(True, enum="churn-window"),
            "since": _string(True),
        },
    },
}

REPORT: dict = {
    "type": "mapping",
    "fields": {
        "schema-version": {"type": "integer", "required": True, "values": [2, 3, 4, 5, 6]},
        "input": {
            "type": "mapping",
            "required": True,
            "fields": {
                "kind": _string(True, enum="input-kind"),
                "scope": _string(True),
                "excluded": {
                    "type": "list",
                    "required": False,
                    "items": {"type": "string"},
                },
            },
        },
        "phases": {
            "type": "mapping",
            "required": True,
            "fields": {
                "requested": _PHASE_LIST,
                "run": _PHASE_LIST,
                "not-run": {
                    "type": "list",
                    "required": True,
                    "items": {
                        "type": "mapping",
                        "fields": {
                            "phase": _string(True, enum="phase"),
                            "reason": _string(True),
                        },
                    },
                },
            },
        },
        "modules": {
            "type": "mapping",
            "required": True,
            "fields": {
                "loaded": {"type": "list", "required": True, "items": _MODULE_ENTRY},
                "skipped": {"type": "list", "required": True, "items": _MODULE_ENTRY},
            },
        },
        "dynamic": {
            "type": "mapping",
            "required": True,
            "fields": {
                "isolation": _string(False, enum="isolation"),
                "started": {
                    "type": "list",
                    "required": True,
                    "items": {
                        "type": "mapping",
                        "fields": {
                            "target": _string(True),
                            "command": _string(True),
                            "directory": _string(False),
                            "shell": _string(False),
                            "ready": _string(False),
                        },
                    },
                },
            },
        },
        "findings": {
            "type": "list",
            "required": True,
            "items": {
                "type": "mapping",
                "fields": {
                    "module": _string(True),
                    "check": _string(True),
                    "phase": _string(True, enum="phase"),
                    "location": {
                        "type": "mapping",
                        "required": True,
                        "fields": _LOCATION_FIELDS,
                    },
                    "evidence": _string(True),
                    "severity": _string(True, enum="severity"),
                    "confidence": _string(True, enum="confidence"),
                    "dynamic": {
                        "type": "mapping",
                        "required": False,
                        "fields": {
                            "command": _string(True),
                            "observed": _string(True),
                            "expected": _string(True),
                        },
                    },
                    "suggested-owner": {
                        "type": "list",
                        "required": False,
                        "items": {
                            "type": "mapping",
                            "fields": {
                                "file": _string(True),
                                "author": _string(True),
                                "commit": _string(True),
                            },
                        },
                    },
                },
            },
        },
        "unresolved": {
            "type": "list",
            "required": True,
            "items": {
                "type": "mapping",
                "fields": {
                    "module": _string(True),
                    "check": _string(True),
                    "phase": _string(True, enum="phase"),
                    "reason": _string(True),
                    "location": {
                        "type": "mapping",
                        "required": False,
                        "fields": _LOCATION_FIELDS,
                    },
                },
            },
        },
        "coverage": {
            "type": "list",
            "required": False,
            "items": {
                "type": "mapping",
                "fields": {
                    "module": _string(True),
                    "check": _string(True),
                    "phase": _string(True, enum="phase"),
                    "examined": {
                        "type": "list",
                        "required": True,
                        "items": {"type": "string"},
                    },
                    "searched": {
                        "type": "list",
                        "required": False,
                        "items": {
                            "type": "mapping",
                            "fields": {
                                "glob": _string(True),
                                "looked-for": _string(True),
                            },
                        },
                    },
                },
            },
        },
        "inventory": {
            "type": "list",
            "required": False,
            "items": {
                "type": "mapping",
                "fields": {
                    "module": _string(True),
                    "check": _string(True),
                    "phase": _string(True, enum="phase"),
                    "location": {
                        "type": "mapping",
                        "required": True,
                        "fields": _LOCATION_FIELDS,
                    },
                    "evidence": _string(True),
                },
            },
        },
    },
}


# --------------------------------------------------------------------------
# The structural pass, driven by the tree above
# --------------------------------------------------------------------------

TYPES: dict[str, Callable[[Any], bool]] = {
    "mapping": lambda value: isinstance(value, dict),
    "list": lambda value: isinstance(value, list),
    "string": lambda value: isinstance(value, str),
    "integer": lambda value: isinstance(value, int) and not isinstance(value, bool),
}

JSON_NAMES = {
    dict: "object",
    list: "array",
    str: "string",
    int: "integer",
    float: "number",
    bool: "boolean",
    type(None): "null",
}


def _shown(value: Any) -> str:
    """A value as the report holds it, short enough for one line."""
    text = json.dumps(value, ensure_ascii=False)
    return text if len(text) <= 60 else text[:57] + "..."


def structural_problems(
    value: Any, spec: dict = REPORT, where: str = "report"
) -> list[str]:
    kind = spec["type"]
    if not TYPES[kind](value):
        found = JSON_NAMES.get(type(value), type(value).__name__)
        return [f"{where}: expected {kind}, found {found} {_shown(value)}"]
    problems: list[str] = []
    if "enum" in spec and value not in ENUMS[spec["enum"]]:
        problems.append(
            f"{where}: {value!r} is not one of {spec['enum']} {ENUMS[spec['enum']]}"
        )
    if "values" in spec and value not in spec["values"]:
        problems.append(f"{where}: {value!r} is not one of {spec['values']}")
    if kind == "mapping" and "fields" in spec:
        for name in sorted(set(value) - set(spec["fields"])):
            problems.append(
                f"{where}.{name}: the schema defines no such field, found {_shown(value[name])}"
            )
        for name, field in spec["fields"].items():
            child = f"{where}.{name}"
            if name not in value or value[name] is None:
                if field.get("required"):
                    found = "null" if name in value else "nothing"
                    problems.append(f"{child}: required, found {found}")
                continue
            problems += structural_problems(value[name], field, child)
    if kind == "list" and "items" in spec:
        for number, item in enumerate(value):
            problems += structural_problems(item, spec["items"], f"{where}[{number}]")
    return problems


# --------------------------------------------------------------------------
# The cross-field rules, one per entry of the schema's `rules:` list
# --------------------------------------------------------------------------


def _mapping(value: Any) -> dict:
    return value if isinstance(value, dict) else {}


def _list(value: Any) -> list:
    return value if isinstance(value, list) else []


def _entries(report: dict, key: str) -> list[tuple[int, dict]]:
    """The numbered mappings of a top-level list, such as `findings`."""
    return [
        (number, entry)
        for number, entry in enumerate(_list(report.get(key)))
        if isinstance(entry, dict)
    ]


def _findings(report: dict) -> list[tuple[int, dict]]:
    return _entries(report, "findings")


# The top-level lists whose entries carry a location.
_LOCATED = ("findings", "unresolved", "inventory")


def _phases_run(report: dict) -> list:
    return _list(_mapping(report.get("phases")).get("run"))


def run_within_requested(report: dict) -> list[str]:
    phases = _mapping(report.get("phases"))
    requested = _list(phases.get("requested"))
    return [
        f"report.phases.run[{number}]: {phase!r} was run but not in phases.requested"
        for number, phase in enumerate(_list(phases.get("run")))
        if phase not in requested
    ]


def not_run_is_requested_minus_run(report: dict) -> list[str]:
    phases = _mapping(report.get("phases"))
    run = _list(phases.get("run"))
    unrun = [phase for phase in _list(phases.get("requested")) if phase not in run]
    listed = [
        entry.get("phase")
        for entry in _list(phases.get("not-run"))
        if isinstance(entry, dict) and "phase" in entry
    ]
    problems = [
        f"report.phases.not-run: {phase!r} was requested and not run, but is not "
        "in phases.not-run"
        for phase in unrun
        if phase not in listed
    ]
    seen: set = set()
    for number, phase in enumerate(listed):
        if phase not in unrun:
            problems.append(
                f"report.phases.not-run[{number}].phase: {phase!r} is not a requested "
                "phase that did not run"
            )
        elif phase in seen:
            problems.append(
                f"report.phases.not-run[{number}].phase: {phase!r} is listed more than once"
            )
        seen.add(phase)
    return problems


def module_accounted_once(report: dict) -> list[str]:
    modules = _mapping(report.get("modules"))
    seen: set = set()
    problems = []
    for group in ("loaded", "skipped"):
        for number, entry in enumerate(_list(modules.get(group))):
            if not isinstance(entry, dict):
                continue
            module = entry.get("id")
            if module in seen:
                problems.append(
                    f"report.modules.{group}[{number}].id: {module!r} is listed more than once"
                )
            seen.add(module)
    return problems


# A finding and an `unresolved`, a `coverage` or an `inventory` entry are all
# records at check grain, so each of these three rules holds for any of the
# lists, named by `key`.


def _phase_was_run(report: dict, key: str) -> list[str]:
    run = _phases_run(report)
    return [
        f"report.{key}[{number}].phase: {entry.get('phase')!r} is not in phases.run {run}"
        for number, entry in _entries(report, key)
        if entry.get("phase") not in run
    ]


def _module_was_loaded(report: dict, key: str) -> list[str]:
    loaded = {
        entry.get("id")
        for entry in _list(_mapping(report.get("modules")).get("loaded"))
        if isinstance(entry, dict)
    }
    return [
        f"report.{key}[{number}].module: {entry.get('module')!r} is not in modules.loaded"
        for number, entry in _entries(report, key)
        if entry.get("module") not in loaded
    ]


def _check_belongs_to_its_module(report: dict, key: str) -> list[str]:
    return [
        f"report.{key}[{number}].check: {entry.get('check')!r} does not start with "
        f"{str(entry.get('module')) + '/'!r}"
        for number, entry in _entries(report, key)
        if not str(entry.get("check", "")).startswith(f"{entry.get('module')}/")
    ]


def finding_phase_was_run(report: dict) -> list[str]:
    return _phase_was_run(report, "findings")


def finding_module_was_loaded(report: dict) -> list[str]:
    return _module_was_loaded(report, "findings")


def finding_check_belongs_to_its_module(report: dict) -> list[str]:
    return _check_belongs_to_its_module(report, "findings")


def unresolved_module_was_loaded(report: dict) -> list[str]:
    return _module_was_loaded(report, "unresolved")


def unresolved_check_belongs_to_its_module(report: dict) -> list[str]:
    return _check_belongs_to_its_module(report, "unresolved")


def unresolved_phase_was_run(report: dict) -> list[str]:
    return _phase_was_run(report, "unresolved")


def unresolved_whole_check_has_no_finding(report: dict) -> list[str]:
    reported = {
        entry.get("check")
        for key in ("findings", "inventory")
        for _, entry in _entries(report, key)
    }
    return [
        f"report.unresolved[{number}].check: {entry.get('check')!r} has no location, "
        "so no finding may report it and no inventory entry list it"
        for number, entry in _entries(report, "unresolved")
        if entry.get("location") is None and entry.get("check") in reported
    ]


def location_names_a_file_or_a_section(report: dict) -> list[str]:
    problems = []
    for key in _LOCATED:
        for number, entry in _entries(report, key):
            location = entry.get("location")
            if not isinstance(location, dict):
                continue
            has_file = bool(location.get("file"))
            has_section = bool(location.get("section"))
            if has_file == has_section:
                problems.append(
                    f"report.{key}[{number}].location: {_shown(location)} must name a "
                    "file or a section, not both"
                )
    return problems


def dynamic_fields_empty_in_a_static_run(report: dict) -> list[str]:
    if "dynamic" in _phases_run(report):
        return []
    problems = []
    for name, value in _mapping(report.get("dynamic")).items():
        if value not in (None, [], "", {}):
            problems.append(
                f"report.dynamic.{name}: {_shown(value)} must be empty when "
                "dynamic is not in phases.run"
            )
    for number, finding in _findings(report):
        if finding.get("dynamic") not in (None, {}):
            problems.append(
                f"report.findings[{number}].dynamic: {_shown(finding['dynamic'])} must "
                "be empty when dynamic is not in phases.run"
            )
    return problems


def _from_version(report: dict, version: int) -> bool:
    """Whether the report is at `version` or later, so a rule binds it."""
    found = report.get("schema-version")
    return type(found) is int and found >= version


def isolation_recorded_at_version_3(report: dict) -> list[str]:
    if not _from_version(report, 3) or "dynamic" not in _phases_run(report):
        return []
    if _mapping(report.get("dynamic")).get("isolation") is not None:
        return []
    return [
        "report.dynamic.isolation: required at schema-version 3 when dynamic is "
        "in phases.run, found nothing"
    ]


def launch_recorded_at_version_4(report: dict) -> list[str]:
    if not _from_version(report, 4):
        return []
    started = _list(_mapping(report.get("dynamic")).get("started"))
    return [
        f"report.dynamic.started[{number}].{field}: required at schema-version 4, "
        "found nothing"
        for number, item in enumerate(started)
        if isinstance(item, dict)
        for field in ("directory", "shell")
        if item.get(field) is None
    ]


def coverage_module_was_loaded(report: dict) -> list[str]:
    return _module_was_loaded(report, "coverage")


def coverage_check_belongs_to_its_module(report: dict) -> list[str]:
    return _check_belongs_to_its_module(report, "coverage")


def coverage_phase_was_run(report: dict) -> list[str]:
    return _phase_was_run(report, "coverage")


def coverage_required_at_version_3(report: dict) -> list[str]:
    if not _from_version(report, 3) or report.get("coverage") is not None:
        return []
    return ["report.coverage: required at schema-version 3, found nothing"]


def coverage_examined_not_empty_at_version_3(report: dict) -> list[str]:
    if not _from_version(report, 3):
        return []
    if not _from_version(report, 5):
        return [
            f"report.coverage[{number}].examined: empty at schema-version 3; a "
            "check that examined nothing is an unresolved entry"
            for number, entry in _entries(report, "coverage")
            if entry.get("examined") == []
        ]
    return [
        f"report.coverage[{number}]: examined and searched both empty at "
        "schema-version 5; a check that examined nothing is an unresolved entry"
        for number, entry in _entries(report, "coverage")
        if entry.get("examined") == [] and entry.get("searched") in (None, [])
    ]


def coverage_examined_names_no_wildcard_at_version_5(report: dict) -> list[str]:
    kind = _mapping(report.get("input")).get("kind")
    if not _from_version(report, 5) or kind == "design-document":
        return []
    return [
        f"report.coverage[{number}].examined[{index}]: {path!r} holds a wildcard "
        "at schema-version 5; a glob searched goes in searched"
        for number, entry in _entries(report, "coverage")
        for index, path in enumerate(_list(entry.get("examined")))
        if isinstance(path, str) and ("*" in path or "?" in path)
    ]


def _churns(report: dict) -> list[tuple[str, dict, dict]]:
    """Each location carrying `churn`, of a finding or of an `unresolved` or
    an `inventory` entry, with the path that names it, the location and its
    churn."""
    churns = []
    for key in _LOCATED:
        for number, entry in _entries(report, key):
            location = entry.get("location")
            if isinstance(location, dict) and isinstance(location.get("churn"), dict):
                where = f"report.{key}[{number}].location.churn"
                churns.append((where, location, location["churn"]))
    return churns


def churn_on_a_code_file(report: dict) -> list[str]:
    kind = _mapping(report.get("input")).get("kind")
    return [
        f"{where}: churn is recorded only on a file of a diff or a repository, "
        f"found input.kind {kind!r} and location "
        f"{_shown({k: v for k, v in location.items() if k != 'churn'})}"
        for where, location, _ in _churns(report)
        if kind not in ("diff", "repository") or not location.get("file")
    ]


def churn_counts_a_file_that_has_lines(report: dict) -> list[str]:
    problems = []
    for where, _, churn in _churns(report):
        for name, least in (("lines", 1), ("churned", 0)):
            value = churn.get(name)
            if isinstance(value, int) and value < least:
                problems.append(f"{where}.{name}: {value} is not at least {least}")
    return problems


def churn_window_is_one_per_run(report: dict) -> list[str]:
    churns = _churns(report)
    if not churns:
        return []
    first_where, _, first = churns[0]
    window = (first.get("window"), first.get("since"))
    return [
        f"{where}: window {churn.get('window')!r} since {churn.get('since')!r} "
        f"differs from {first_where}'s {window[0]!r} since {window[1]!r}"
        for where, _, churn in churns[1:]
        if (churn.get("window"), churn.get("since")) != window
    ]


def inventory_module_was_loaded(report: dict) -> list[str]:
    return _module_was_loaded(report, "inventory")


def inventory_check_belongs_to_its_module(report: dict) -> list[str]:
    return _check_belongs_to_its_module(report, "inventory")


def inventory_phase_was_run(report: dict) -> list[str]:
    return _phase_was_run(report, "inventory")


def inventory_check_has_no_finding(report: dict) -> list[str]:
    reported = {finding.get("check") for _, finding in _findings(report)}
    return [
        f"report.inventory[{number}].check: {entry.get('check')!r} is also a "
        "finding's check; a check states a defect or lists what is not one"
        for number, entry in _entries(report, "inventory")
        if entry.get("check") in reported
    ]


def inventory_required_at_version_6(report: dict) -> list[str]:
    if not _from_version(report, 6) or report.get("inventory") is not None:
        return []
    return ["report.inventory: required at schema-version 6, found nothing"]


CROSS_FIELD_RULES: dict[str, Callable[[dict], list[str]]] = {
    "run-within-requested": run_within_requested,
    "not-run-is-requested-minus-run": not_run_is_requested_minus_run,
    "module-accounted-once": module_accounted_once,
    "finding-phase-was-run": finding_phase_was_run,
    "finding-module-was-loaded": finding_module_was_loaded,
    "finding-check-belongs-to-its-module": finding_check_belongs_to_its_module,
    "unresolved-module-was-loaded": unresolved_module_was_loaded,
    "unresolved-check-belongs-to-its-module": unresolved_check_belongs_to_its_module,
    "unresolved-phase-was-run": unresolved_phase_was_run,
    "unresolved-whole-check-has-no-finding": unresolved_whole_check_has_no_finding,
    "location-names-a-file-or-a-section": location_names_a_file_or_a_section,
    "dynamic-fields-empty-in-a-static-run": dynamic_fields_empty_in_a_static_run,
    "isolation-recorded-at-version-3": isolation_recorded_at_version_3,
    "launch-recorded-at-version-4": launch_recorded_at_version_4,
    "coverage-module-was-loaded": coverage_module_was_loaded,
    "coverage-check-belongs-to-its-module": coverage_check_belongs_to_its_module,
    "coverage-phase-was-run": coverage_phase_was_run,
    "coverage-required-at-version-3": coverage_required_at_version_3,
    "coverage-examined-not-empty-at-version-3": coverage_examined_not_empty_at_version_3,
    "coverage-examined-names-no-wildcard-at-version-5": (
        coverage_examined_names_no_wildcard_at_version_5
    ),
    "churn-on-a-code-file": churn_on_a_code_file,
    "churn-counts-a-file-that-has-lines": churn_counts_a_file_that_has_lines,
    "churn-window-is-one-per-run": churn_window_is_one_per_run,
    "inventory-module-was-loaded": inventory_module_was_loaded,
    "inventory-check-belongs-to-its-module": inventory_check_belongs_to_its_module,
    "inventory-phase-was-run": inventory_phase_was_run,
    "inventory-check-has-no-finding": inventory_check_has_no_finding,
    "inventory-required-at-version-6": inventory_required_at_version_6,
}


def report_problems(report: Any) -> list[str]:
    """Every problem with a parsed report: the structural pass, then each rule."""
    problems = structural_problems(report)
    if isinstance(report, dict):
        for rule in CROSS_FIELD_RULES.values():
            problems += rule(report)
    return problems


# --------------------------------------------------------------------------
# The command line
# --------------------------------------------------------------------------


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print("usage: python scripts/validate_report.py <report.json>", file=sys.stderr)
        return 2
    path = Path(argv[0])
    try:
        report = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError) as error:
        print(f"{path}: cannot be read: {error}", file=sys.stderr)
        return 2
    except json.JSONDecodeError as error:
        print(f"{path}: is not JSON: {error}", file=sys.stderr)
        return 2
    problems = report_problems(report)
    for problem in problems:
        print(problem)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
