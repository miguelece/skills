#!/usr/bin/env python3
"""Photograph a page in motion: wherever a person stops scrolling, and part-way
through a change.

    scripts/photograph_page.py stops  --page <file or URL> --out <folder> \\
        [--width 1440] [--height 900] [--stops 16]
    scripts/photograph_page.py change --page <file or URL> --out <folder> \\
        [--width 1440] [--height 900] \\
        [--press <selector> ...] [--fill <selector> <value>] \\
        [--scroll <from> <to>] [--quiet 600]

**`stops`** scrolls the whole page down as a wheel does, stops at uneven
distances, then goes part of the way back up. It shows each stop at once, after
0.4 seconds and after 1.5 seconds. Pictures an even distance apart, taken once
the page is still, miss what a person sees when they pause.

**`change`** pictures the screen before a change, half-way through it, and
after it, and measures how long it took. `--press` takes one CSS selector or
more, and may be repeated. Each names one control, pressed on a page opened
afresh. `--fill` types a value into a field, or chooses it in a native list,
whose open options are not part of the page. `--scroll` starts at one height and
goes to another in one step, for a passage that crossing a point starts. Give
each of those two once. The half-way picture is a second run, with the page's
transitions, timers and frame callbacks held still, so it is not blurred by the
time a picture takes.

`--quiet` is how many milliseconds of stillness end a change. Raise it where
something starts late, such as a message that appears a second after the press.
It has to be longer than the longest pause. What the page does by itself in that
time counts as part of the change.

**`--page <file>#<name>`** opens a view that the page shows by its address.

**What is written** to `--out`, which is made if it is missing: contact sheets,
`stops-1.png` or `changes-1.png` onwards, each short enough to read; and for
`change`, every picture at full size, `<number>-before.png`,
`<number>-part-way.png` and `<number>-after.png`. The report on standard output
names the sheets. For each change it gives:

- `began_ms`, from the person's action to the first movement, or null when
  nothing was seen to move;
- `took_ms`, from the person's action to the last movement;
- `changed`, whether the pictures before and after differ, which they always do
  after a scroll;
- `settled`, false when the page had not come to rest after 5 seconds, and twice
  what `--quiet` adds on top. Then there is no half-way picture, since nobody
  can say where half-way is.

**What it cannot see:** movement drawn in a canvas, a video or another frame,
and one that starts later than `--quiet` after the last ended. A page with a
clock or a feed that writes to it all the time never settles. A change that
ends within 50 ms has no half-way picture. A CSS animation that never ends is
left out of the times.

It needs the `playwright` package and its Chromium, and nothing else beyond the
standard library.

Exit codes: 0 done; 2 bad input, no Playwright or Chromium, a page that cannot
be opened or does not scroll, or a control that cannot be used or leaves the
page.
"""

from __future__ import annotations

import argparse
import base64
import json
import random
import sys
import time
from pathlib import Path
from typing import Any, Callable

from check_page import InputError, chromium, page_url


Row = list[tuple[str, "bytes | None"]]

STOP_WAITS = (0, 400, 1500)
WHEEL_STEP, WHEEL_PAUSE = 110, 28
PRESS_WAIT = 5000
# How long to wait for the page to rest: once loaded, before a change, after it.
LOAD_WAIT, READY_WAIT, CHANGE_WAIT = 4000, 2000, 5000
# How long the page is still before it counts as at rest.
QUIET = 600
# Below this a change is over in about three frames, too few to be part-way.
SHORTEST = 50
SHEET_HEIGHT = 1600
CAPTION_HEIGHT = 24

# Runs before the page's own scripts, so that it can hold them still.
RECORDER = """
(() => {
  const frame = window.requestAnimationFrame.bind(window);
  let frozen = false;
  const held = f => typeof f === 'function'
    ? function (...a) { if (!frozen) f.apply(this, a); } : f;
  window.requestAnimationFrame = f => frame(held(f));
  for (const name of ['setTimeout', 'setInterval']) {
    const real = window[name].bind(window);
    window[name] = (f, ...rest) => real(held(f), ...rest);
  }
  const running = () => document.getAnimations().filter(a =>
    a.playState === 'running' && a.timeline === document.timeline && a.effect);
  const ends = a => a.effect.getComputedTiming().endTime !== Infinity;
  const onStart = act => {
    let started = false;
    for (const type of ['pointerdown', 'wheel', 'input'])
      addEventListener(type, () => { if (!started) { started = true; act(performance.now()); } },
                       {capture: true, passive: true});
  };
  window.__photograph = {
    // When the page began and stopped moving, counted from the person's action,
    // or from now. It is at rest once nothing has moved for longer than `quiet`.
    watch(fromNow, longest, quiet) {
      return new Promise(done => {
        const armed = performance.now();
        let start = fromNow ? armed : null, first = null, last = null;
        let wrote = false, at = scrollY;
        new MutationObserver(() => { wrote = true; }).observe(document,
          {subtree: true, childList: true, attributes: true, characterData: true});
        if (!fromNow) onStart(now => { start = now; wrote = false; at = scrollY; });
        const look = () => {
          const now = performance.now();
          if (start !== null) {
            if (wrote || at !== scrollY || running().some(ends)) {
              if (first === null) first = now;
              last = now;
            }
            wrote = false; at = scrollY;
            const late = now - start > longest;
            if (late || now - (last ?? start) > quiet) {
              done({began: first === null ? null : Math.round(first - start),
                    took: last === null ? 0 : Math.round(last - start), settled: !late});
              return;
            }
          } else if (now - armed > longest) {
            done({began: null, took: 0, settled: true});
            return;
          }
          frame(look);
        };
        frame(look);
      });
    },
    // Stop everything this long after the person's action.
    hold(after) {
      return new Promise(done => onStart(start => {
        const look = () => {
          if (performance.now() - start < after) { frame(look); return; }
          frozen = true;
          running().forEach(a => a.pause());
          done(true);
        };
        frame(look);
      }));
    },
  };
})();
"""


def _reason(error: Exception) -> str:
    return str(error).strip().splitlines()[0]


def open_tab(browser: Any, url: str, width: int, height: int) -> Any:
    """The page in a tab of its own, once what it plays on loading has ended."""
    context = browser.new_context(viewport={"width": width, "height": height},
                                  device_scale_factor=1)
    tab = context.new_page()
    tab.add_init_script(RECORDER)
    try:
        tab.goto(url, wait_until="load")
    except Exception as error:  # Playwright's own errors, whatever the cause
        raise InputError(f"could not open {url}: {_reason(error)}") from error
    tab.evaluate("document.fonts ? document.fonts.ready.then(() => true) : true")
    tab.evaluate(f"window.__photograph.watch(true, {LOAD_WAIT}, {QUIET})")
    return tab


def _during(tab: Any, recording: str, act: Callable[[], None]) -> Any:
    """Start a recording in the page, act, and give what it recorded."""
    tab.evaluate(f"() => {{ window.__recorded = window.__photograph.{recording}; }}")
    act()
    try:
        result = tab.evaluate("window.__recorded")
    except Exception as error:  # the page went while it was being watched
        raise InputError("the control left the page, so there is no change to "
                         "picture") from error
    if result is None:
        raise InputError("the control left the page, so there is no change to picture")
    return result


def hold(tab: Any, act: Callable[[], None], after_ms: float) -> None:
    """Act, and hold the page still this long afterwards."""
    _during(tab, f"hold({after_ms})", act)


def photograph_change(browser: Any, url: str, width: int, height: int,
                      press: str | None = None,
                      fill: tuple[str, str] | None = None,
                      scroll: tuple[int, int] | None = None,
                      quiet: int = QUIET) -> dict[str, Any]:
    """One change before, half-way and after, and how long it took."""

    def ready() -> tuple[Any, Callable[[], None]]:
        """The page as it is just before the change, and the act that starts it."""
        tab = open_tab(browser, url, width, height)
        if scroll is not None:
            tab.evaluate("y => window.scrollTo({top: y, behavior: 'instant'})", scroll[0])
            tab.mouse.move(width / 2, height / 2)
            act = lambda: tab.mouse.wheel(0, scroll[1] - scroll[0])
        elif fill is not None:
            field = tab.locator(fill[0])
            used("fill", fill[0], lambda: field.focus(timeout=PRESS_WAIT))
            native = field.evaluate("e => e.matches('select')")
            enter = field.select_option if native else field.fill
            act = lambda: used("fill", fill[0], lambda: enter(fill[1], timeout=PRESS_WAIT))
        else:
            control = tab.locator(press)
            used("press", press, lambda: control.hover(timeout=PRESS_WAIT))
            act = lambda: used("press", press, lambda: control.click(timeout=PRESS_WAIT))
        tab.evaluate(f"window.__photograph.watch(true, {READY_WAIT}, {QUIET})")
        return tab, act

    def used(verb: str, selector: str, act: Callable[[], Any]) -> None:
        try:
            act()
        except Exception as error:  # Playwright's own errors, whatever the cause
            raise InputError(f"could not {verb} {selector}: {_reason(error)}") from error

    tab, act = ready()
    pictures = {"before": tab.screenshot()}
    # A longer quiet leaves room for a later start, and is then waited out too.
    longest = CHANGE_WAIT + 2 * max(0, quiet - QUIET)
    seen = _during(tab, f"watch(false, {longest}, {quiet})", act)
    after = tab.screenshot()
    tab.context.close()
    if seen["settled"] and seen["took"] >= SHORTEST:
        tab, act = ready()
        hold(tab, act, (seen["began"] + seen["took"]) / 2)
        pictures["part-way"] = tab.screenshot()
        tab.context.close()
    pictures["after"] = after
    return {"began_ms": seen["began"], "took_ms": seen["took"],
            "settled": seen["settled"], "changed": pictures["before"] != after,
            "pictures": pictures}


def photograph_stops(browser: Any, url: str, width: int, height: int,
                     count: int) -> tuple[list[dict[str, Any]], int]:
    """What a person sees at each stop, down the page and part of the way back."""
    tab = open_tab(browser, url, width, height)
    scrolls = tab.evaluate("document.documentElement.scrollHeight - innerHeight")
    if scrolls <= 0:
        raise InputError(f"the page does not scroll in a window of {width} by {height}, "
                         "so it has no stops; a part that scrolls inside the page "
                         "is not followed")
    tab.mouse.move(width / 2, height / 2)
    uneven = random.Random(7)  # the same stops each time, so two runs compare
    parts = [uneven.uniform(.75, 1.25) for _ in range(count)]
    down = [round(scrolls * sum(parts[:n]) / sum(parts)) for n in range(1, count + 1)]
    up, y = [], scrolls
    for _ in range(max(1, count // 3)):
        y = max(0, y - round(scrolls / count * uneven.uniform(1.2, 3)))
        up.append(y)
    stops = []
    for target in down + up:
        move = target - round(tab.evaluate("scrollY"))
        way = 1 if move > 0 else -1
        left = abs(move)
        while left > 0:
            tab.mouse.wheel(0, way * min(left, WHEEL_STEP))
            left -= WHEEL_STEP
            tab.wait_for_timeout(WHEEL_PAUSE)
        stopped, pictures = time.monotonic(), []
        for wait in STOP_WAITS:
            tab.wait_for_timeout(max(0, wait - (time.monotonic() - stopped) * 1000))
            pictures.append(tab.screenshot())
        stops.append({"way": "down" if len(stops) < count else "up",
                      "y": round(tab.evaluate("scrollY")), "pictures": pictures})
    tab.context.close()
    return stops, scrolls


def sheets(browser: Any, rows: list[Row], width: int, height: int) -> list[bytes]:
    """The rows as contact sheets, each short enough to be read whole."""
    column = 300 if width < 700 else 480
    tall = round(height * column / width) + CAPTION_HEIGHT + 8
    each = max(1, SHEET_HEIGHT // tall)
    made = []
    for start in range(0, len(rows), each):
        cells = ""
        for row in rows[start:start + each]:
            for caption, picture in row:
                shown = ("" if picture is None else
                         "<img src='data:image/png;base64,"
                         f"{base64.b64encode(picture).decode()}'>")
                cells += f"<div><p>{caption}</p>{shown}</div>"
        tab = browser.new_page(viewport={"width": 3 * column + 16, "height": 200})
        tab.set_content(
            "<style>body{margin:0;background:#777;font:13px system-ui}"
            f"main{{display:grid;grid-template-columns:repeat(3,{column}px);gap:8px}}"
            f"div{{background:#fff}}p{{margin:0;height:{CAPTION_HEIGHT}px;"
            f"line-height:{CAPTION_HEIGHT}px;padding:0 6px;overflow:hidden}}"
            f"img{{display:block;width:{column}px}}</style><main>{cells}</main>")
        made.append(tab.screenshot(full_page=True))
        tab.close()
    return made


# ---- the command line -------------------------------------------------------


def stops_report(browser: Any, args: argparse.Namespace) -> tuple[dict[str, Any], list[Row]]:
    if args.stops < 1:
        raise InputError("--stops needs at least one")
    stops, scrolls = photograph_stops(browser, page_url(args.page), args.width,
                                      args.height, args.stops)
    rows = [[(f"{stop['way']} to {stop['y']}, {label}", picture)
             for label, picture in zip(("at once", "0.4 s", "1.5 s"), stop["pictures"])]
            for stop in stops]
    return {"page_scrolls": scrolls,
            "stops": [f"{stop['way']} to {stop['y']}" for stop in stops]}, rows


def change_report(browser: Any, args: argparse.Namespace) -> tuple[dict[str, Any], list[Row]]:
    actions: list[dict[str, Any]] = [{"press": selector} for selector in args.press]
    if args.fill:
        actions.append({"fill": tuple(args.fill)})
    if args.scroll:
        actions.append({"scroll": tuple(args.scroll)})
    if not actions:
        raise InputError("name what starts the change, with --press, --fill or --scroll")
    if args.quiet < 1:
        raise InputError("--quiet needs at least one millisecond")
    changes, rows = [], []
    for number, action in enumerate(actions, 1):
        seen = photograph_change(browser, page_url(args.page), args.width, args.height,
                                 quiet=args.quiet, **action)
        pictures = seen.pop("pictures")
        for name, picture in pictures.items():
            (args.out / f"{number}-{name}.png").write_bytes(picture)
        part_way = ("part-way" if "part-way" in pictures else
                    "nothing seen to move by itself" if seen["began_ms"] is None else
                    "over too soon to picture part-way" if seen["settled"] else
                    "never came to rest, so not pictured part-way")
        rows.append([(f"{number} before", pictures["before"]),
                     (f"{number} {part_way}", pictures.get("part-way")),
                     (f"{number} after, {seen['took_ms']} ms", pictures["after"])])
        changes.append({"number": number, **action, **seen})
    return {"changes": changes}, rows


def parser() -> argparse.ArgumentParser:
    top = argparse.ArgumentParser(description=" ".join(__doc__.split("\n\n")[0].split()))
    commands = top.add_subparsers(dest="command", required=True)
    for name in ("stops", "change"):
        sub = commands.add_parser(name)
        sub.add_argument("--page", required=True)
        sub.add_argument("--out", type=Path, required=True)
        sub.add_argument("--width", type=int, default=1440)
        sub.add_argument("--height", type=int, default=900)
        if name == "stops":
            sub.add_argument("--stops", type=int, default=16)
        else:
            sub.add_argument("--press", nargs="+", action="extend", default=[])
            sub.add_argument("--fill", nargs=2, metavar=("SELECTOR", "VALUE"))
            sub.add_argument("--scroll", nargs=2, type=int, metavar=("FROM", "TO"))
            sub.add_argument("--quiet", type=int, default=QUIET, metavar="MS")
    return top


def main(argv: list[str] | None = None) -> int:
    args = parser().parse_args(argv)
    make = stops_report if args.command == "stops" else change_report
    try:
        with chromium(args.command, "take the pictures with a browser tool instead") as browser:
            args.out.mkdir(parents=True, exist_ok=True)
            report, rows = make(browser, args)
            report["sheets"] = []
            named = "stops" if args.command == "stops" else "changes"
            for number, sheet in enumerate(sheets(browser, rows, args.width, args.height), 1):
                (args.out / f"{named}-{number}.png").write_bytes(sheet)
                report["sheets"].append(f"{named}-{number}.png")
    except InputError as error:
        print(json.dumps({"error": str(error)}), file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
