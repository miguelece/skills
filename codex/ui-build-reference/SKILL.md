---
name: ui-build-reference
description: 'Reference for building a user interface whose design is already decided: researched patterns for layout and hierarchy, colour, typography, shape and motion, a floor every interface meets (contrast, target size, visible labels, focus, reduced motion), a craft list to check a screen by eye, and scripts that check the rendered page against an owner''s design language and the signs of generated work. Use while implementing a screen, page or component, when you need a type scale, a colour ramp, a dark palette, a breakpoint, easing and duration values or accessible sizes, or when asked to "check this page", "run the page checks" or build from a DESIGN.md or a screen specification. To decide what a screen should be, use design-ui.'
---

# UI build reference

What to know while building an interface whose design is already decided. Load
it beside whatever implements the code, and open only the part the work needs.

**It decides nothing about the design.** Where no one has settled what the
screen should be, say so, and use the `design-ui` skill first where it is
installed.

## Build from the decisions

1. **Read the screen's `screen-spec.md`** and its mock-up, where they exist.
   What the specification calls fixed stays fixed. The mock-up shows the
   result; do not copy its code.
2. **Read the project's `DESIGN.md`** as `references/design-md-format.md`
   says, pinned to the specification at commit `a99ad14`, whose files declare
   `version: alpha`. Use its tokens by name.
3. **Find the owner's design language** only at the path the repository's or
   the user's instructions name. Where they name none, go on without it.
4. **Meet `references/floor.md`**, whatever the settings say.
5. **Build a component before adopting a library for it.** Engineer it, or
   learn from a library's implementation, before adding the dependency.

Where a setting, the specification and a pattern disagree, the floor wins,
then the project's corrections, then the specification, then its tokens and
dials, then the language's other rules, then the pattern.

## Open the module the work needs

`references/modules/index.yaml` lists the modules, and each one's
`module.yaml` holds its patterns, largest scale first. Read `examples.md` where
a pattern leaves a case unclear, and `research.md` only to see what backs it.

| Working on | Module |
| --- | --- |
| Regions, grid, grouping, window sizes, tables, navigation | `layout-and-hierarchy` |
| Viewport units, load time and other web layout matters | `layout-and-hierarchy-web` |
| A palette, ramps, accents, dark surfaces | `colour` |
| A type scale, measure, line height, figures, pairing | `typography` |
| Radii, nested corners, circles and pills | `shape` |
| Durations, easing, springs, transitions between views | `motion` |

A pattern whose evidence is `directional` is a lead, never a rule.
`references/module-contract.md` says what each field means.

## Check the built page

1. **Run the page checks** once the screen works. Where Python Playwright is
   installed:

   ```text
   check_page.py run --language <language> --page <file or URL> \
     --raw-out raw.json --out checks.json
   ```

   Leave `--language` out where there is none; the nine base-rate tells of
   generated pages still run. Add `--width 390 --height 844` for an interface
   made only for phones. The script is in this skill's `scripts/` directory;
   run it by its full path, and write its output to a temporary directory.
   - **With only a browser tool,** run `check_page.py serve` in the background
     with the same `--language` and `--raw-out`, and evaluate the line it
     prints in the rendered page at 1440 by 900. Then score the result:

     ```text
     check_page.py score --language <language> --raw raw.json \
       --out checks.json
     ```

   - **With neither,** ask before installing anything. The default to propose
     is Python Playwright pinned to an exact version, vetted under the
     repository's or the user's own rules for installs.
2. **Look at what moves,** where the page moves as it scrolls or its content
   changes. The first command stops in many places down the page and back; the
   second pictures one change before, part-way and after, and times it:

   ```text
   photograph_page.py stops --page <file or URL> --out <folder>
   ```

   ```text
   photograph_page.py change --page <file or URL> --out <folder> \
     --press <selector>
   ```

   In place of `--press`, give `--fill <selector> <value>` for a field or a
   list, or `--scroll <from> <to>` for a passage that scrolling starts. Name
   several controls after `--press` to picture each on a page opened afresh.
   Every last picture of a stop is a composed screen, and each change takes
   about the time its row in the specification gives.

   Where something starts more than 0.6 seconds after the last movement ends,
   such as a message that follows a save, run the change once more with
   `--quiet <ms>`, longer than that pause, or it is missed. Where both runs saw
   movement, take the time and the part-way picture from the first, since the
   second counts the pause too.
3. **Repair what fails alone.** A counted rule is a signal: repair it, or say
   which setting, or which colour that stands for data, asks for it and pass
   `--waive <id>`. A check under `errors`, and what is counted under
   `unmeasured`, such as text over a picture, was not measured, so test it by
   hand and never report it as passed.
4. **Judge by eye what no script measures:** `references/craft-list.md`, and
   the `critic` list that `check_page.py rules --language <language>` prints.
5. **Hold the screen to `references/production-bar.md`.** Its last item is
   yours to perform: go through the whole path, with the keyboard too, and meet
   each state.
6. **Report** what failed, what was repaired, what was waived and why, and where
   the build departs from the specification.

Passing the checks does not show that a design is good. They find faults.

## Guardrails

- **Do not redesign while building.** A fault in the specification goes back to
  whoever decided it, with what you found.
- **Do not load every module.** Each is long, and most work needs one.
- **Do not turn the checks into a loop.** Run them, repair, and run them once
  more on what was repaired.
