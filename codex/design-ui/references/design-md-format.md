# The DESIGN.md format, as this skill reads it

A project's `DESIGN.md` holds the owner's design settings: the concrete
choices as tokens, the purpose and the corrections as prose, and the dials
that are not tokens in one section this skill adds. This note says what the
skill takes from each part, what it adds, and what it does with a file it
cannot fully read.

## The version this note is pinned to

**Pinned to:** the DESIGN.md specification, `docs/spec.md` of
<https://github.com/google-labs-code/design.md>, at commit `a99ad14`.
Every file written to it declares `version: alpha`, or no `version` at all,
which the format allows.

The format is in alpha and changes between commits. Its latest release when
this note was pinned, 0.4.0, predates parts of the text read here: the
`motion` group, fenced token blocks and the Motion and Voice sections among
them. A file this note accepts may therefore draw warnings from the
format's released tools; the warning is not a reason to change the file.

## Where the tokens are

Tokens are YAML, in two places that may be used together:

- **Front matter**: a block at the top of the file, opened and closed by a
  line holding exactly `---`.
- **Fenced blocks**: a fenced code block marked `yaml`, placed inside the
  `##` section it belongs to, such as `colors:` under `## Colors`.

All the blocks merge into one tree. Each top-level key may appear once in
the whole file, so `colors` in front matter and again in a fenced block is
an error, and so is a `##` heading that appears twice. A file with either
error is not read: say so, and do not guess which copy wins.

## The token groups

Read each value as written. A value in curly braces, such as
`{colors.primary}`, is a reference to another token by its path: resolve it
before using it.

| Group | Holds | Take from it |
| --- | --- | --- |
| `colors` | CSS colour strings, hex preferred | The palette. `primary` is required; `light` and `dark` sub-groups hold the mode-dependent surfaces and text, with mode-agnostic roles at the top level. |
| `typography` | per level: `fontFamily`, `fontSize`, `fontWeight`, `lineHeight`, `letterSpacing`, `fontFeature`, `fontVariation` | The type scale and the typefaces. Sub-groups such as `sm` and `lg` are breakpoints. |
| `rounded` | a scale of lengths | The corner radius at each level. |
| `spacing` | a scale of lengths or plain numbers | The spacing scale, gutters, margins and column counts, with breakpoint sub-groups. |
| `motion` | per purpose: `duration`, `delay`, `timingFunction` | Timing and easing for named purposes, such as `state-change` or `surface-enter`. |
| `components` | per component: properties as values or references | Component styling, with variants as separate keys such as `button-primary-hover`. |

Lengths take `px`, `em` or `rem`, and durations `ms`. Group names other
than the six above, such as `light`, `dark`, `sm` and `lg`, are
organisational: a token's path runs through them, as in
`colors.light.surface`.

Also at the top level: `name`, `description`, and `omitted`, a list of
groups or sections left out on purpose, each a name or a `section` with a
`reason`. Treat an omitted part as decided, not as missing.

## The sections

Sections are `##` headings, in this order where present; any may be left
out. A heading in parentheses is an alias the format accepts.

| Section | Take from it |
| --- | --- |
| Overview (Brand & Style) | The purpose and the audience, and the response the interface should draw. This is the intent the work is judged against. |
| Colors | Each palette's role, and the `colors` tokens. |
| Typography | Each level's role, and the `typography` tokens. |
| Layout (Layout & Spacing) | The grid or layout model, and the `spacing` tokens. |
| Elevation & Depth (Elevation) | How hierarchy is shown: shadows, tonal layers or borders. Prose only. |
| Shapes | The shape language, and the `rounded` tokens. |
| Motion & Micro-interaction (Motion) | What moves and how, and the `motion` tokens. |
| Voice & Content Strategy | Tone, capitalisation, terminology, action labels, empty and error states, and number and date formats. Prose only. |
| Components | Component guidance and the `components` tokens. An inline code span such as `@components/button.html` points to a file beside `DESIGN.md`: read it when the component is built. |
| Do's and Don'ts | Guardrails and corrections. |

A section the format does not define, such as `## Iconography`, is kept and
read as guidance on its subject. The `## Dials` section below is one.

## Corrections

A correction is a rule the owner gave by correcting a result. It is kept as
a bullet under the section of the foundation it concerns, such as
`## Colors`, or under `## Do's and Don'ts` when it spans foundations. Each
carries its reason, and a comment holding the date and the owner's own
words:

```markdown
- Don't put an accent colour on more than one action per screen: the owner
  reads every accent as a call to act.
  <!-- 2025-01-15: "two orange buttons, which one do I press?" -->
```

Write a correction only on the owner's yes, in their words and with their
reason; never infer one from a single edit they made.

## Which setting wins

1. **A correction** wins over everything else on its subject.
2. **A token value or a dial** the file sets wins over a module pattern's
   default.
3. **A pattern's default** applies where the file sets nothing. A pattern
   whose evidence is `directional` is a lead, never a rule.

The Overview's purpose decides between two settings that pull apart. Where
it does not, ask.

## An owner's design language

An owner may keep one more file in this form: the dos and don'ts they hold
every interface to, whatever the project. It sets no tokens. Its rules are
bullets under *Do's and Don'ts*, each opening with an ID, and a `## Checks`
section holds one fenced `checks:` block that gives each ID its check:

```yaml
checks:
  taste-threshold: null
  rules:
    C1:
      fails: counted
      check: script
      probe: accent-hues
      params:
        min_chroma: 0.1
      measure: The colours in real use form one hue family.
```

- **`fails`**: `alone` for a rule that fails a page on one breach, `counted`
  for one that only adds to a count.
- **`check`**: `script`, `critic`, or both as a list. A `script` check names
  the `probe` that measures it and the probe's `params`.
- **`measure`**: what passes, in words.
- **`taste-threshold`**: the count of hits at which a page fails, or `null`
  where none is set.

A rule that fails alone outranks every project setting. A project's
correction, token or dial outranks a counted rule, since it is the more
particular choice; a counted rule outranks a pattern's default.

## Dials

The dials are the owner's settings that are not tokens. They sit in one
`## Dials` section, placed after Do's and Don'ts, as one fenced `yaml`
block under a top-level `dials:` key:

```yaml
dials:
  colourfulness: restrained
  novelty: distinctive
  density: comfortable
  imagery: none
  motion-character: productive
```

Every dial is optional. One left out is not set, and the patterns'
defaults stand for it. A value not defined below is treated as not set:
name it to the owner rather than guess what was meant. The first three dials
are amounts with three levels each; the last two are kinds, with one choice
each.

### `colourfulness`

How much saturated colour carries the interface.

- **`restrained`**: neutrals carry the surfaces and the text; one accent,
  used sparingly, marks the primary action and little else. Colour that stands
  for data may add to it.
- **`balanced`**: neutral surfaces, with one or two saturated colours for
  actions, emphasis and status.
- **`vivid`**: saturated colour carries surfaces and whole sections, across
  several hues.

### `novelty`

How far the design departs from what people expect of the kind of screen.

- **`conventional`**: the layout and controls people expect for this kind
  of screen; the tokens alone give it character.
- **`distinctive`**: a conventional structure and controls, with one or two
  signature moves, such as a typeface, a composition or a shape.
- **`experimental`**: an unconventional composition or navigation where the
  brief invites it. Interaction conventions and visible labels still hold.

### `density`

How much is shown at once.

- **`spacious`**: few items per view and generous space, for reading,
  landing pages and first use.
- **`comfortable`**: the default for applications: moderate space, with the
  content scannable at a glance.
- **`compact`**: many items per view and tight spacing, for data-heavy work
  by frequent users. Targets keep their minimum size.

### `imagery`

The kind of imagery that carries the interface beside its type and colour.

- **`none`**: type, colour, layout and icons only.
- **`photography`**: photographs of people, places or things.
- **`illustration`**: drawn or rendered illustration in one consistent
  style.
- **`graphic`**: abstract shapes, patterns, textures, gradients or geometry.
- **`product`**: screenshots or renders of the product itself.

### `motion-character`

The kind of motion the interface uses, whatever the `motion` tokens' timings.

- **`still`**: feedback on state changes only, near-instant; nothing enters,
  loops or moves for its own sake.
- **`productive`**: quick, functional motion that confirms actions and
  shows where things went.
- **`expressive`**: larger, characterful motion for moments that matter,
  such as first use or a completed task, over a productive base.

Every choice honours the platform's reduced-motion setting.

## A starting DESIGN.md from a picked direction

When the owner picks one of the directions offered, and says yes to saving
it, write a starting file with only what the pick decided: the front
matter, the Overview, each section whose tokens the pick set, and the
dials it implied. Leave out every section the pick did not decide, rather
than filling it with defaults; a later correction or pick adds it.

````markdown
---
version: alpha
name: <the project or product name>
description: <one line: what the interface is for>
---

## Overview

<The purpose, the audience and the response the interface should draw, as
stated when the work began.>

## Colors

```yaml
colors:
  primary: "#..."
  neutral: "#..."
```

## Typography

```yaml
typography:
  headline-lg:
    fontFamily: <typeface>
    fontSize: 32px
    fontWeight: 600
    lineHeight: 1.15
  body-md:
    fontFamily: <typeface>
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
```

## Shapes

```yaml
rounded:
  md: 8px
```

## Dials

```yaml
dials:
  density: comfortable
```
````

## A file written to another version

The `version` field says which text a file follows. Where it is absent or
`alpha`, read the file by this note. Where it names anything else:

- read the parts this note describes, and keep everything else as written;
- tell the owner the file follows a newer text of the format than this
  skill reads, and name each part you could not read;
- never rewrite the file to fit this note.

A key or value this note does not describe is kept and reported the same
way, never dropped.
