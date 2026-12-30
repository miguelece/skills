#!/usr/bin/env python3
"""Score a rendered page against a design language's script checks and the
base-rate tells, and write the results.

    scripts/check_page.py rules  [--language <DESIGN.md>]
    scripts/check_page.py run    [--language <DESIGN.md>] --page <file or URL> \\
        [--width 1440] [--height 900] [--dark] [--raw-out <raw.json>] \\
        [--waive <id> ...] [--out <results.json>]
    scripts/check_page.py serve  [--language <DESIGN.md>] --raw-out <raw.json> \\
        [--port 0] [--wait 300]
    scripts/check_page.py score  [--language <DESIGN.md>] --raw <raw.json> \\
        [--waive <id> ...] [--out <results.json>]
    scripts/check_page.py script [--language <DESIGN.md>] > page.js

**The language** is a file in the `DESIGN.md` form whose `## Checks` section
holds one fenced `checks:` block. Each rule there names `fails` (`alone` or
`counted`), `check` (`script`, `critic`, or both as a list) and, for a script
check, the `probe` that measures it and the probe's `params`. The probes are
in `page_checks.js` beside this script; which rules a page is held to, and
at what values, is the language's to say. Without `--language` only the
tells are checked.

**Two routes to the page:**

- **Python Playwright, where it is installed.** `run` renders the page
  itself, evaluates the script, and renders it once more with reduced motion
  emulated for the `reduced-motion` probe, which otherwise falls back to
  reading the style sheets.
- **Any browser tool that can evaluate JavaScript.** The page script is too
  long to paste, so `serve` offers it on 127.0.0.1 under a random path and
  prints one short expression. Evaluate that in the rendered page, at the
  width the language's checks assume: it runs the checks and posts the raw
  result back, which `serve` writes to `--raw-out` before it exits. `score`
  turns that into the results file. A page whose content security policy
  blocks the fetch or the evaluation cannot be checked this way. `script`
  prints the whole expression, for a tool that takes a file.

**`--waive <id>`** leaves a counted rule or a tell out, where the project's
own settings, or colour that stands for data, ask for what it counts against;
it is listed under `waived`. A rule that fails alone is never waived.

**`--page <file>#<name>`** opens a view that the page shows by its address. A
file whose own name holds the `#` is opened as that file.

**The results file** holds a `checks` list, one entry for each script rule
that applies and each of the nine tells, all tells counted; and, for the
report, the rules that did not apply, the probes that raised an error, and
each check's detail. A rule
whose probe errored is left out of `checks` and named under `errors`.
**`unmeasured`** counts, under each rule, what its probe met and could not
measure, such as text over a picture or a drawing. The rule's entry in
`checks` speaks only for the rest, and a rule with nothing else to measure
has no entry there.

`rules` prints the language's rules by kind, so the agent knows which ones
are judged by eye.

**The tells** are nine detectors from design-bench, copied unmodified under
`tells/`, with their notices. Their verdicts count toward the cluster like
any counted rule. Two are checked again before they count: text over a picture
is no sign of a dark page, and questions whose answers all stand open are no
accordion.

The language's checks block is read by a small reader for the YAML subset
it uses: block mappings and sequences, flow lists of scalars, folded and
literal blocks, and plain or quoted scalars. Standard library only; `run`
also needs the `playwright` package and its Chromium.

Exit codes: 0 done; 2 bad input, an unreadable language, `run` without
Playwright or its Chromium, or `serve` with no result inside its wait.
"""

from __future__ import annotations

import argparse
import json
import re
import secrets
import sys
import time
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from typing import Any, Iterator


HERE = Path(__file__).resolve().parent
PAGE_CHECKS = HERE / "page_checks.js"
TELLS = HERE / "tells"
TELL_HELPERS = ("color.js", "visibility.js", "emoji.js", "slop-fonts.js")
REDUCED_PROBES = {"reduced-motion"}


class InputError(Exception):
    """Input the script cannot act on; reported with exit code 2."""


# ---- the YAML subset the checks block uses ---------------------------------


def _scalar(text: str) -> Any:
    text = text.strip()
    if text in ("", "~", "null", "Null", "NULL"):
        return None
    if text in ("true", "True", "TRUE"):
        return True
    if text in ("false", "False", "FALSE"):
        return False
    if len(text) >= 2 and text[0] == text[-1] == '"':
        return json.loads(text)
    if len(text) >= 2 and text[0] == text[-1] == "'":
        return text[1:-1].replace("''", "'")
    if re.fullmatch(r"[-+]?\d+", text):
        return int(text)
    if re.fullmatch(r"[-+]?(\d+\.\d*|\.\d+|\d+)([eE][-+]?\d+)?", text):
        return float(text)
    return text


def _flow_list(text: str) -> list[Any]:
    inner = text.strip()[1:-1]
    items, current, quote = [], "", ""
    for char in inner:
        if quote:
            current += char
            if char == quote:
                quote = ""
        elif char in "\"'":
            quote = char
            current += char
        elif char == ",":
            items.append(current)
            current = ""
        else:
            current += char
    if current.strip():
        items.append(current)
    return [_scalar(item) for item in items]


def _value(text: str) -> Any:
    text = text.strip()
    if text.startswith("[") and text.endswith("]"):
        return _flow_list(text)
    if text.startswith("{") or text.startswith("&") or text.startswith("*"):
        raise InputError(f"the checks block's reader does not take {text!r}")
    return _scalar(text)


def _lines(text: str) -> list[tuple[int, str]]:
    out = []
    for raw in text.splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            out.append((-1, ""))
            continue
        out.append((len(raw) - len(raw.lstrip(" ")), raw.strip()))
    return out


def _block_scalar(lines: list[tuple[int, str]], start: int, indent: int,
                  style: str, raw: list[str]) -> tuple[str, int]:
    """Read a `>`/`|` block whose lines are indented deeper than `indent`."""
    body, index = [], start
    while index < len(lines):
        depth, _ = lines[index]
        if depth != -1 and depth <= indent:
            break
        body.append(raw[index])
        index += 1
    while body and not body[-1].strip():
        body.pop()
    margin = min((len(b) - len(b.lstrip(" ")) for b in body if b.strip()), default=0)
    stripped = [b[margin:] if b.strip() else "" for b in body]
    if style.startswith("|"):
        text = "\n".join(stripped)
    else:
        paragraphs, run = [], []
        for line in stripped:
            if line:
                run.append(line)
            else:
                paragraphs.append(" ".join(run))
                run = []
        paragraphs.append(" ".join(run))
        text = "\n".join(paragraphs)
    if not style.endswith("-"):
        text += "\n"
    return text, index


def _parse(lines: list[tuple[int, str]], raw: list[str], index: int,
           indent: int) -> tuple[Any, int]:
    while index < len(lines) and lines[index][0] == -1:
        index += 1
    if index >= len(lines) or lines[index][0] < indent:
        return None, index
    depth, content = lines[index]
    if content.startswith("- ") or content == "-":
        items = []
        while index < len(lines):
            while index < len(lines) and lines[index][0] == -1:
                index += 1
            if index >= len(lines):
                break
            depth_now, content = lines[index]
            if depth_now != depth or not (content.startswith("- ") or content == "-"):
                break
            rest = content[1:].strip()
            if not rest:
                item, index = _parse(lines, raw, index + 1, depth + 1)
            elif re.match(r"^[^\s\"'\[][^:]*:(\s|$)", rest):
                # A mapping that starts on the dash's line: re-read it with
                # the dash replaced by spaces, so its keys line up.
                lines[index] = (depth + 2, rest)
                item, index = _parse(lines, raw, index, depth + 2)
            else:
                item, index = _value(rest), index + 1
            items.append(item)
        return items, index
    mapping: dict[str, Any] = {}
    while index < len(lines):
        while index < len(lines) and lines[index][0] == -1:
            index += 1
        if index >= len(lines):
            break
        depth_now, content = lines[index]
        if depth_now < depth:
            break
        if depth_now > depth:
            raise InputError(f"unexpected indent at {content!r}")
        match = re.match(r"^([^:]+?):(?:\s+(.*))?$", content)
        if not match:
            raise InputError(f"expected `key: value` at {content!r}")
        key, rest = match.group(1).strip(), (match.group(2) or "").strip()
        if key in mapping:
            raise InputError(f"the key {key!r} appears twice")
        if rest in (">", ">-", "|", "|-"):
            mapping[key], index = _block_scalar(lines, index + 1, depth, rest, raw)
        elif rest:
            mapping[key], index = _value(rest), index + 1
        else:
            mapping[key], index = _parse(lines, raw, index + 1, depth + 1)
    return mapping, index


def read_block(text: str) -> Any:
    """Parse the checks block's YAML subset."""
    lines = _lines(text)
    value, index = _parse(lines, text.splitlines(), 0, 0)
    rest = [content for depth, content in lines[index:] if depth != -1]
    if rest:
        raise InputError(f"unread text at {rest[0]!r}")
    return value


# ---- the language -----------------------------------------------------------


def load_language(path: Path | None) -> dict[str, Any]:
    """The `checks:` block of a language file, with its rules checked; with
    no file, no rules."""
    if path is None:
        return {"rules": {}}
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as error:
        raise InputError(f"cannot read the language: {error}") from error
    blocks = re.findall(r"^```ya?ml\n(checks:\n.*?)^```", text, re.S | re.M)
    if len(blocks) != 1:
        raise InputError(f"{path} needs exactly one fenced `checks:` block")
    checks = (read_block(blocks[0]) or {}).get("checks") or {}
    rules = checks.get("rules")
    if not isinstance(rules, dict) or not rules:
        raise InputError("the checks block has no `rules`")
    for rule_id, rule in rules.items():
        kinds = rule.get("check")
        kinds = kinds if isinstance(kinds, list) else [kinds]
        if rule.get("fails") not in ("alone", "counted"):
            raise InputError(f"rule {rule_id}: `fails` is `alone` or `counted`")
        if not set(kinds) <= {"script", "critic"}:
            raise InputError(f"rule {rule_id}: `check` is script, critic or both")
        if "script" in kinds and not rule.get("probe"):
            raise InputError(f"rule {rule_id} is a script check with no `probe`")
        rule["kinds"] = kinds
    return checks


def script_rules(checks: dict[str, Any]) -> list[dict[str, Any]]:
    return [{"id": rule_id, "probe": rule["probe"], "params": rule.get("params") or {}}
            for rule_id, rule in checks["rules"].items() if "script" in rule["kinds"]]


# ---- the page script --------------------------------------------------------


def _strip_exports(source: str) -> str:
    return re.sub(r"^export\s+", "", source, flags=re.M)


def _pattern_literal(source: str) -> str:
    index = source.find("export default")
    if index < 0:
        raise InputError("a tell has no `export default`")
    prelude = _strip_exports(source[:index])
    body = source[index + len("export default"):].strip()
    if body.endswith(";"):
        body = body[:-1].rstrip()
    return "(() => {\n" + prelude + "\nreturn " + body + ";\n})()"


TELLS_BODY = """
const colors = createColorHelpers();
const visHelpers = createVisibilityHelpers(colors.parseColor);
const all = Array.from(document.querySelectorAll('*'));
const visible = all.filter(visHelpers.isVisible);
const bodyBg = visHelpers.effectiveBg(document.body);
const bodyLuminance = colors.relativeLuminance(bodyBg);
const isDarkMode = bodyLuminance < 0.2;
const h1 = document.querySelector('h1');
const fontCharCounts = new Map();
const headingFontChars = new Map();
let totalTextChars = 0;
for (const el of visible) {
  const own = Array.from(el.childNodes).filter(n => n.nodeType === 3);
  const txt = own.map(n => n.textContent).join('').trim();
  if (!txt) continue;
  const fam = (getComputedStyle(el).fontFamily || '').split(',')[0].trim()
    .replace(/^['"]|['"]$/g, '');
  if (!fam) continue;
  fontCharCounts.set(fam, (fontCharCounts.get(fam) || 0) + txt.length);
  totalTextChars += txt.length;
  if (/^H[1-3]$/.test(el.tagName)) {
    headingFontChars.set(fam, (headingFontChars.get(fam) || 0) + txt.length);
  }
}
const pct = (chars) => totalTextChars ? +(100 * chars / totalTextChars).toFixed(1) : 0;
const sortedFonts = [...fontCharCounts.entries()].sort((a, b) => b[1] - a[1]);
const topFonts = sortedFonts.slice(0, 6).map(([name, chars]) => ({ name, chars, pct: pct(chars) }));
const slopFontsDetected = sortedFonts.filter(([name]) => isSlopFont(name))
  .map(([name, chars]) => ({ name, chars, pct: pct(chars) }));
const headingFont = ([...headingFontChars.entries()].sort((a, b) => b[1] - a[1])[0] || [null])[0];
const ctxBase = {
  parseColor: colors.parseColor, rgbToHsl: colors.rgbToHsl,
  relativeLuminance: colors.relativeLuminance, contrastRatio: colors.contrastRatio,
  isPurple: colors.isPurple, isVisible: visHelpers.isVisible,
  effectiveBg: visHelpers.effectiveBg, countEmoji, visible, bodyBg, bodyLuminance,
  isDarkMode, h1, fonts: { topFonts, slopFontsDetected, headingFont, totalTextChars }
};
const judge = (p, shown) => {
  const T = p.thresholds || {};
  const signal = p.extract({ ...ctxBase, visible: shown, thresholds: T });
  return (signal == null ? null : p.score(signal, T, ctxBase.fonts)) || { triggered: false };
};
// Whether anything in the list whose first questions a detector sampled opens
// or closes: a control, a pointer to press, or text that is folded away. A
// list that cannot be found again is taken to fold, so the verdict stands.
const CONTROLS = 'details, summary, button, input, [role="button"], [role="tab"], '
  + '[aria-expanded], [aria-controls]';
const folds = (samples) => {
  const lists = all.filter((el) => samples.every((sample) => Array.from(el.children)
    .some((item) => (item.textContent || '').trim().slice(0, 80) === sample.text)));
  return !lists.length || lists.some((list) => Array.from(list.querySelectorAll('*')).some((el) => {
    if (el.closest('svg, script, style, template')) return false;
    const cs = getComputedStyle(el);
    return el.matches(CONTROLS) || (cs.cursor === 'pointer' && !el.closest('a[href]'))
      || ((el.textContent || '').trim() !== '' && (!el.checkVisibility()
        || el.getBoundingClientRect().height < 2 || parseFloat(cs.opacity) < 0.05));
  }));
};
// Whether a part looks like a card: it has a fill, a picture, a shadow or an
// edge. One side is not an edge, since that side can be the stripe itself.
const isBoxed = (el) => {
  const cs = getComputedStyle(el);
  const shows = (colour) => (colors.parseColor(colour) || { a: 0 }).a > 0.05;
  const sides = ['Top', 'Right', 'Bottom', 'Left'].filter((side) =>
    parseFloat(cs[`border${side}Width`]) > 0 && shows(cs[`border${side}Color`]));
  return shows(cs.backgroundColor) || cs.backgroundImage !== 'none'
    || cs.boxShadow !== 'none' || sides.length > 1;
};
// A line down a wrapper that fills a card is on the card as well.
const isOnCard = (el) => {
  const own = el.getBoundingClientRect();
  for (let node = el; node && node !== document.body; node = node.parentElement) {
    const box = node.getBoundingClientRect();
    if (['left', 'top', 'right', 'bottom'].some((side) => Math.abs(box[side] - own[side]) > 8)) {
      return false;
    }
    if (isBoxed(node)) return true;
  }
  return false;
};
return PATTERNS.map((p) => {
  try {
    let v = judge(p, visible);
    let unmeasured = null;
    if (v.triggered && p.id === 'perma_dark_mode') {
      // The detector reads the colour behind a picture, not the picture.
      const over = shared.overPictures();
      const lifted = visible.filter((el) => over.get(el) === 'all');
      v = judge(p, visible.filter((el) => over.get(el) !== 'all'));
      if (!v.triggered) unmeasured = shared.unmeasuredList(lifted);
    }
    if (v.triggered && p.id === 'faq_accordion' && v.evidence.mode === 'accordion'
      && !folds(v.evidence.samples)) {
      v = { triggered: false, evidence: { ...v.evidence, mode: 'open questions' } };
    }
    if (v.triggered && p.id === 'accent_stripe') {
      // A line beside open text, such as a trail or a margin, is no card's.
      v = judge(p, visible.filter(isOnCard));
    }
    return { id: p.id, triggered: !!v.triggered, evidence: v.evidence || null, unmeasured };
  } catch (e) {
    return { id: p.id, triggered: false, error: String(e) };
  }
});
"""


def tells_source() -> str:
    """The nine tells as one in-page expression returning their verdicts."""
    helpers = "\n".join(_strip_exports((TELLS / "lib" / name).read_text(encoding="utf-8"))
                        for name in TELL_HELPERS)
    patterns = ",\n".join(_pattern_literal(path.read_text(encoding="utf-8"))
                          for path in sorted((TELLS / "patterns").glob("*.js")))
    return ("(() => {\n" + helpers + "\nconst PATTERNS = [\n" + patterns
            + "\n];\n" + TELLS_BODY + "\n})()")


def page_script(rules: list[dict[str, Any]], tells: bool) -> str:
    """One expression to evaluate in the page; it resolves to the raw JSON."""
    config = json.dumps({"rules": rules}, ensure_ascii=False)
    checks = PAGE_CHECKS.read_text(encoding="utf-8")
    tell_part = tells_source() if tells else "null"
    return ("(async () => {\nconst shared = {};\nconst language = await (" + checks + ")("
            + config + ", shared);\nconst tells = " + tell_part + ";\nreturn { ...language, tells };\n})()")


# ---- scoring ----------------------------------------------------------------


def score(checks: dict[str, Any], raw: Any,
          waived: list[str] | None = None) -> dict[str, Any]:
    """Turn the page's raw result into the results file."""
    if not isinstance(raw, dict) or not isinstance(raw.get("results"), dict):
        raise InputError("the raw result has no `results` object")
    waived = sorted(set(waived or []))
    waivable = {rule_id for rule_id, rule in checks["rules"].items()
                if rule["fails"] == "counted"}
    waivable |= {tell["id"] for tell in raw.get("tells") or []}
    if set(waived) - waivable:
        raise InputError("only a counted rule or a tell can be waived, not "
                         + ", ".join(sorted(set(waived) - waivable)))
    out: dict[str, Any] = {"checks": [], "waived": waived, "not_applicable": [],
                           "errors": {}, "unmeasured": {}, "details": {}}
    for rule_id, rule in checks["rules"].items():
        if "script" not in rule["kinds"] or rule_id in waived:
            continue
        result = raw["results"].get(rule_id)
        if result is None:
            out["errors"][rule_id] = "no result for this rule"
        elif "error" in result:
            out["errors"][rule_id] = result["error"]
        elif not result.get("applies", True):
            if not result.get("unmeasured"):
                out["not_applicable"].append(rule_id)
        else:
            out["checks"].append({"id": rule_id, "fails": rule["fails"],
                                  "passed": bool(result["passed"])})
            out["details"][rule_id] = result.get("detail")
        if result and result.get("unmeasured"):
            out["unmeasured"][rule_id] = result["unmeasured"]
    for tell in raw.get("tells") or []:
        if tell["id"] in waived:
            continue
        if tell.get("error"):
            out["errors"][tell["id"]] = tell["error"]
            continue
        out["checks"].append({"id": tell["id"], "fails": "counted",
                              "passed": not tell["triggered"], "source": "tell"})
        if tell.get("evidence"):
            out["details"][tell["id"]] = tell["evidence"]
        if tell.get("unmeasured"):
            out["unmeasured"][tell["id"]] = tell["unmeasured"]
    failed = [c for c in out["checks"] if not c["passed"]]
    out["summary"] = {
        "failed_alone": [c["id"] for c in failed if c["fails"] == "alone"],
        "failed_counted": [c["id"] for c in failed if c["fails"] == "counted"],
        "unmeasured": sorted(out["unmeasured"]),
        "taste_threshold": checks.get("taste-threshold"),
    }
    return out


def read_json(path: str) -> Any:
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise InputError(f"cannot read {path}: {error}") from error


def page_url(page: str) -> str:
    """The address of a page given as a URL, or as a file with an optional
    `#name` that opens one of its views."""
    if re.match(r"^[a-z]+://", page):
        return page
    path, name = Path(page), ""
    if not path.is_file():
        file, _, name = page.partition("#")
        path = Path(file)
    if not path.is_file():
        raise InputError(f"no page at {page}")
    return path.resolve().as_uri() + (f"#{name}" if name else "")


@contextmanager
def chromium(command: str, instead: str) -> Iterator[Any]:
    """A Chromium from Python Playwright, or an error that says what is
    missing for `command` and what to do `instead`."""
    try:
        from playwright.sync_api import Error as PlaywrightError
        from playwright.sync_api import sync_playwright
    except ImportError as error:
        raise InputError(f"`{command}` needs the playwright package; "
                         f"{instead}") from error
    with sync_playwright() as driver:
        try:
            browser = driver.chromium.launch()
        except PlaywrightError as error:
            reason = str(error).strip().splitlines()[0]
            raise InputError(f"`{command}` found the playwright package but could "
                             f"not start its Chromium ({reason}); install the browser "
                             f"that package expects, or {instead}") from error
        try:
            yield browser
        finally:
            browser.close()


def render(page: str, rules: list[dict[str, Any]], width: int, height: int,
           dark: bool) -> dict[str, Any]:
    """Render the page with Python Playwright and evaluate the script."""
    main = [rule for rule in rules if rule["probe"] not in REDUCED_PROBES]
    reduced = [rule for rule in rules if rule["probe"] in REDUCED_PROBES]
    with chromium("run", "use `serve` with a browser tool instead") as browser:
        url = page_url(page)

        def evaluate(subset: list[dict[str, Any]], with_tells: bool,
                     motion: str) -> dict[str, Any]:
            context = browser.new_context(
                viewport={"width": width, "height": height}, device_scale_factor=1,
                color_scheme="dark" if dark else "light", reduced_motion=motion)
            tab = context.new_page()
            tab.set_default_timeout(30000)
            tab.goto(url, wait_until="domcontentloaded")
            try:
                tab.wait_for_load_state("networkidle", timeout=3000)
            except Exception:  # a page that keeps a connection open
                pass
            tab.evaluate("document.fonts ? document.fonts.ready.then(() => true) : true")
            tab.wait_for_timeout(500)
            result = tab.evaluate(page_script(subset, with_tells))
            context.close()
            return result

        raw = evaluate(main, True, "no-preference")
        if reduced:
            raw["results"].update(evaluate(reduced, False, "reduce")["results"])
    return raw


def serve(source: str, raw_out: Path, port: int, wait: float) -> None:
    """Offer the page script on 127.0.0.1 and write the one result posted back.

    The path is random, so only a page given the printed expression reads the
    script or posts a result.
    """
    token = secrets.token_urlsafe(16)
    received: list[Any] = []

    class Handler(BaseHTTPRequestHandler):
        def reply(self, status: int, body: str = "") -> None:
            self.send_response(status)
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write(body.encode("utf-8"))

        def do_GET(self) -> None:
            found = self.path == f"/{token}/page.js"
            self.reply(200 if found else 404, source if found else "")

        def do_POST(self) -> None:
            if self.path != f"/{token}/raw":
                self.reply(404)
                return
            body = self.rfile.read(int(self.headers.get("Content-Length") or 0))
            try:
                result = json.loads(body)
            except ValueError:
                self.reply(400, "not JSON")
                return
            self.reply(200, "saved")
            received.append(result)

        def log_message(self, *_: Any) -> None:
            """Keep the output to the expression."""

    with HTTPServer(("127.0.0.1", port), Handler) as server:
        base = f"http://127.0.0.1:{server.server_address[1]}/{token}"
        print(f"fetch('{base}/page.js').then(r => r.text()).then(s => (0, eval)(s))"
              f".then(r => fetch('{base}/raw', {{method: 'POST', "
              f"body: JSON.stringify(r)}})).then(r => r.text())", flush=True)
        deadline = time.monotonic() + wait
        while not received and time.monotonic() < deadline:
            server.timeout = max(0.1, deadline - time.monotonic())
            server.handle_request()
    if not received:
        raise InputError(f"no page posted a result in {wait:g} seconds")
    raw_out.write_text(json.dumps(received[0], indent=2) + "\n",
                       encoding="utf-8", newline="\n")


# ---- the command line -------------------------------------------------------


def write(result: Any, out: str | None) -> None:
    text = json.dumps(result, indent=2, ensure_ascii=False) + "\n"
    if out:
        Path(out).write_text(text, encoding="utf-8", newline="\n")
        print(json.dumps(result.get("summary", {}), indent=2))
    else:
        sys.stdout.write(text)


def parser() -> argparse.ArgumentParser:
    top = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    commands = top.add_subparsers(dest="command", required=True)
    for name in ("rules", "script", "serve", "score", "run"):
        sub = commands.add_parser(name)
        sub.add_argument("--language", type=Path)
        if name == "serve":
            sub.add_argument("--raw-out", type=Path, required=True)
            sub.add_argument("--port", type=int, default=0)
            sub.add_argument("--wait", type=float, default=300)
        if name in ("score", "run"):
            sub.add_argument("--waive", nargs="+", action="extend", default=[])
            sub.add_argument("--out")
        if name == "score":
            sub.add_argument("--raw", required=True)
        if name == "run":
            sub.add_argument("--page", required=True)
            sub.add_argument("--width", type=int, default=1440)
            sub.add_argument("--height", type=int, default=900)
            sub.add_argument("--dark", action="store_true")
            sub.add_argument("--raw-out")
    return top


def main(argv: list[str] | None = None) -> int:
    args = parser().parse_args(argv)
    try:
        checks = load_language(args.language)
        rules = script_rules(checks)
        if args.command == "rules":
            by_kind = {"script": [], "critic": []}
            for rule_id, rule in checks["rules"].items():
                for kind in rule["kinds"]:
                    by_kind[kind].append({"id": rule_id, "fails": rule["fails"],
                                          "measure": rule.get("measure")})
            write({"taste_threshold": checks.get("taste-threshold"), **by_kind}, None)
        elif args.command == "script":
            sys.stdout.write(page_script(rules, True) + "\n")
        elif args.command == "serve":
            serve(page_script(rules, True), args.raw_out, args.port, args.wait)
        elif args.command == "score":
            write(score(checks, read_json(args.raw), args.waive), args.out)
        else:
            raw = render(args.page, rules, args.width, args.height, args.dark)
            if args.raw_out:
                Path(args.raw_out).write_text(json.dumps(raw, indent=2) + "\n",
                                              encoding="utf-8", newline="\n")
            write(score(checks, raw, args.waive), args.out)
    except InputError as error:
        print(json.dumps({"error": str(error)}), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
