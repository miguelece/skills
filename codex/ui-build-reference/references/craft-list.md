# Craft list

What to check by eye on a finished screen, a mock-up or the built page, that
neither the floor nor the production bar covers: whether its colour, type,
spacing and shape are carried out well. Judge each item against the project's
settings and not against a taste of your own: a dense screen is right for a
record set to `compact`, and a bold one for a record set to `experimental`.

- **Look at every width and in every appearance** the product offers. An item
  holds only if it holds in each one it applies to.
- **Answer yes or no, with the place on the screen.** There is no score, and a
  long run of yes does not make a design good.
- **Repair from the top down.** The order puts an item before those its repair
  would move.
- **Where a pattern backs an item,** it is in the `ui-build-reference` skill,
  in the module of the foundation its `Source:` line names. Where that skill is
  not installed, go by the item's own words, and say which you could not judge.

## Criteria

### Colour follows the colourfulness dial

Source: the foundation `colour`.

Target: the record's `colors` tokens and `colourfulness` dial, `balanced`
where it is not set.

Fails when: the screen carries more saturated colour than the dial's
level, at `restrained` more than one accent, not counting colour that
stands for data, and at `balanced` saturated colour on surfaces, or less,
at `vivid` neutral surfaces throughout; large neighbouring areas sit in
contrasting hues; or a small figure, a badge or a chart mark, shares its
ground's hue and disappears.

### Faces and sizes fit their roles

Source: the foundation `typography`.

Target: the record's `typography` tokens and `density` dial.

Fails when: the screen uses three or more faces, two faces too alike to
tell apart, or a change of face inside a paragraph; two text styles sit so
close in size and weight that they cannot be told apart; body text is
smaller than the typography module's body sizes for the record's density,
or set in a light or thin weight; headings keep their wide-window size on
the narrow screenshot and break into many short lines; or the digits of a
column of numbers do not line up under each other. It does not fail on
text shrunk to fit a narrow screen, which *The screen adapts at every
width* owns.

### The screen adapts at every width

Source: the foundation `layout-and-hierarchy`.

Target: the layout of each window size class, with every function present
at every width.

Fails when: the narrow screenshot crams panes side by side or shrinks text
to fit; the wide one stretches a single column across the window; a
function visible at one width is missing at another; navigation sits in
the wrong place for the width, such as a bottom bar on a wide window, or,
in an application with several top-level sections, every section hidden
behind a menu button there; or a full-height section's bottom, often its
call to action, is cut off on the narrow screenshot.

### Running text is set for reading

Source: the foundation `typography`.

Target: the record's `typography` tokens' `lineHeight`, and the typography
module's measure of 45 to 80 characters a line.

Fails when: a block of running text runs past 80 characters a line at any
width, or under 45 on a wide window where the column has room; the lines
of a paragraph sit so close they nearly touch, or so far apart they read
as separate lines; running text is justified or centred; or text is
clipped or overlaps where its container did not grow with it.

### Content sits on one grid

Source: the foundation `layout-and-hierarchy`.

Target: one column grid per region, with margins and gutters from the
record's `spacing` tokens.

Fails when: edges that should line up do not; elements span part of a
column; or margins differ between regions with no reason the screen
shows.

### Grouping shows in the spacing

Source: the foundation `layout-and-hierarchy`.

Target: the record's `spacing` scale and `density` dial.

Fails when: a label sits as close to the next field as to its own; a
heading sits closer to what precedes it than to its content; gaps that
should differ look nearly equal; or groups are boxed where space alone
would separate them.

### Dark surfaces lighten as they rise

Source: the foundation `colour`.

Target: the record's `colors.dark` group, judged on the dark screenshots
only.

Fails when: a raised surface, a card, a menu or a dialog, is no lighter
than what lies beneath it, so the layers part only by a shadow or not at
all. It does not fail on pure black against near-black, on which design
systems split, nor on an accent's step, whose readability the floor
owns.

### Headings and capitals are marked sparingly

Source: the foundation `typography`.

Target: the record's `typography` tokens.

Fails when: content below the view's title uses more than three heading
levels; one heading stacks size, weight, capitals, underline and colour,
or is underlined, or centred in content aligned to its leading edge; a
sentence, a paragraph or a heading longer than a few words is set in
capitals; capitals sit at the face's lowercase spacing and look cramped;
or lowercase text at text sizes is spaced apart. It does not fail on how
close a heading sits to its content, which *Grouping shows in the spacing*
owns.

### Actions look actionable

Source: the foundation `layout-and-hierarchy`.

Target: one signifier per kind of action across the screen, in the
record's `colors` tokens.

Fails when: a button or link looks like static text or decoration; the
same kind of action is styled two ways; static text carries a link's
style; or a destructive action sits right beside a routine one with
nothing but its label to tell them apart.

### The accent marks the primary action

Source: the foundation `colour`.

Target: the record's `colors` tokens and `colourfulness` dial.

Fails when: the accent also colours headings, icons, borders or
decoration; the primary action differs from its surroundings in hue
alone, not in lightness; or, at `vivid`, a large surface uses the action's
hue.

### Corners follow one shape language

Source: the foundation `shape`.

Target: the record's `rounded` tokens and its *Shapes* section; where the
record sets no `rounded` scale, one short scale, from square to full, whose
radius grows with the element.

Fails when: a circle marks anything but a person, or a pill anything but a
tag, a chip or the track of a slider or switch; the same kind of element
takes two radii, or two radii differ too little to read as different steps;
a small element takes a larger radius than the element that holds it; a
nested corner's gap is wider at the corner than along the sides, so the two
curves do not run parallel; or a corner is rounded where an element meets
the screen's edge or where two parts of one control join. It does not fail
on a language sharper or rounder than usual, which the shape foundation
holds as a lead only, nor on a radius's exact length.

## What a screenshot cannot show

Check these in the code:

- Reduced motion, as the floor asks.
- The colour foundation's ramps defined in OKLCH and each gradient naming
  its interpolation space.
- The motion foundation's timing: each duration and easing taken from the
  record's `motion` tokens, or from the module's ranges where it sets
  none; an element entering eased out and one leaving eased in; motion
  that can be interrupted and reversed from where it is; springs drawn
  from a few named presets, with no bounce on colour or opacity; and
  navigation that works without its transition between views.
- The typography foundation's reader settings: type sized in units that
  follow the reader's text size; text containers that grow so the reader's
  own line, paragraph, letter and word spacing lose nothing; tabular
  figures on a value that updates in place; and the face's kerning left
  on.
- The shape foundation's smoother corners, drawn only as an enhancement
  over a circular radius from the scale wherever the platform may not draw
  them.
