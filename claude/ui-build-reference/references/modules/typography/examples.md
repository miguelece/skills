# Examples: typography

A worked bad and good example for each pattern, in the patterns' order.
Every example is invented, and every face is written as the record's token
or a generic family, never by name.

## typography/judge-a-face-by-its-job

**Bad.** With no direction in the record, an agent sets a clinic's booking
app in the face it reaches for on every build, in its light weight for body
text. At 14 pixels the light strokes fade, the face has no Greek for the
clinic's second language, and its digits are proportional in the
appointment table.

**Good.** The agent lists its usual faces first and rules them out, then
offers three directions whose faces it judged against the job: each has a
large x-height at 14 pixels, a regular and a medium weight, tabular lining
figures, Greek coverage and a licence for an app. The record then holds
`{typography.body-md.fontFamily}`, and the build uses only that token.

## typography/pair-faces-by-role

**Bad.** A dashboard uses one face for headings, a second for body text, a
third for buttons and a fourth for numbers, and the heading face changes
mid-sentence to stress a word.

**Good.** The dashboard uses one family for everything, with headings in
its semibold weight, and a monospaced face only for the code samples in its
help panel. Each face keeps that role on every screen.

## typography/build-a-small-scale-of-named-roles

**Bad.**

```css
.page-title { font-size: 31px; line-height: 1.5; }
.card-title { font-size: 19px; }
.card-title-alt { font-size: 18px; }
.meta { font-size: 11px; }
.hero { font-size: 72px; line-height: 1.5; }
```

**Good.**

```yaml
typography:
  headline-lg: { fontSize: 2rem,     fontWeight: 600, lineHeight: 1.25 }
  title-md:    { fontSize: 1.25rem,  fontWeight: 600, lineHeight: 1.3 }
  body-md:     { fontSize: 1rem,     fontWeight: 400, lineHeight: 1.5 }
  body-sm:     { fontSize: 0.875rem, fontWeight: 400, lineHeight: 1.45 }
  label-md:    { fontSize: 0.875rem, fontWeight: 500, lineHeight: 1.3 }
  sm:
    headline-lg: { fontSize: 1.5rem, lineHeight: 1.25 }
```

Five styles in `rem`, so they follow the reader's text size, with the
headline stepped down on narrow windows and body text unchanged.

## typography/set-running-text-for-reading

**Bad.** A help article runs the full width of a desktop window, about 160
characters a line, justified, at a line height of 1.15, inside a card with a
fixed height that clips the last paragraph when a reader raises the line
spacing.

**Good.**

```css
.article { max-width: 68ch; }
.article p { line-height: 1.5; text-align: start; }
.article-card { min-height: 12rem; } /* grows with its content */
```

## typography/mark-headings-with-space-and-weight

**Bad.** A settings page has five heading levels, each in a different size,
the top two in underlined capitals and the third centred, so the fourth and
fifth cannot be told apart from bold body text.

**Good.** The page has two levels under its title. Each heading has space
above and below, the semibold weight and one size step over the body text,
in sentence case and aligned with the text it heads.

## typography/use-tabular-figures-where-numbers-align

**Bad.** An invoice table sets its amounts in the body face's proportional
figures, so 1,111.11 sits narrower than 8,808.08 and the decimal points do
not line up down the column.

**Good.**

```css
td.amount, .timer { font-variant-numeric: tabular-nums; }
```

The amounts line up digit under digit, and the timer above the table keeps
its width as it counts.

## typography/track-capitals-and-keep-them-short

**Bad.** A warning paragraph of three sentences is set in capitals at the
body face's own spacing, and the product's lowercase section names carry
0.1 em of letter spacing to look refined.

**Good.** The warning is a sentence-case paragraph under a short heading.
Capitals appear only in the two-word overline above each section, with
0.08 em of letter spacing, and the section names keep the face's own
spacing and kerning.
