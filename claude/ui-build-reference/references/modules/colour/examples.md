# Examples: colour

A worked bad and good example for each pattern, in the patterns' order.
Every example is invented.

## colour/set-the-amount-of-colour-by-the-dial

**Bad.** A record sets colourfulness to restrained, but the settings screen
gives each section its own saturated header colour, teal, orange, purple
and red, and the save button is a fifth hue.

**Good.** The same screen has white and light-grey surfaces, dark-grey text
and one blue for the save button. A record set to vivid instead gives each
section a full-width band in neighbouring hues, blue to teal to green.

## colour/build-ramps-in-oklch

**Bad.**

```css
--blue-60: hsl(220 90% 50%);
--yellow-60: hsl(55 90% 50%);   /* same "lightness", far lighter to the eye */
.hero { background: linear-gradient(to right, var(--blue-60), var(--yellow-60)); }
```

**Good.**

```css
--blue-60: oklch(0.55 0.18 255);
--yellow-60: oklch(0.55 0.12 95);   /* same step, same perceived weight */
.hero { background: linear-gradient(in oklch to right, var(--blue-60), var(--yellow-60)); }
```

## colour/give-dark-mode-its-own-token-set

**Bad.** The dark mode is produced by inverting the light neutrals and
keeping the rest: the page turns pure black, cards stay the page's colour
with an invisible shadow, and the links and accent text keep the light
mode's dark blue, `#3b5bdb`, about 3.7 to 1 on the black and short of the
4.5 to 1 text needs.

**Good.**

```yaml
colors:
  primary: "#3b5bdb"
  dark:
    surface: "#121316"            # the base, darkest
    surface-container: "#1d1f23"  # one step lighter
    surface-raised: "#272a30"     # lighter again
    primary: "#a9b8ff"            # a lighter step of the same ramp
```

## colour/choose-the-dark-base-and-filled-control

**Bad.** The dark set takes Material's lighter primary, `#a9b8ff`, for the
filled save button but keeps Carbon's white label on it, about 1.9 to 1,
short of the 4.5 to 1 the label's text needs.

**Good.** The base is near-black, and the filled button follows one system
through: the lighter fill under a dark label, about 7.8 to 1.

```yaml
colors:
  dark:
    surface: "#121316"   # near-black, not pure black
    primary: "#a9b8ff"   # the lighter fill
    on-primary: "#14215c"  # a dark label on it
```

## colour/reserve-one-accent-for-the-primary-action

**Bad.** The brand orange colours the logo, every heading, the icons, the
card borders and the "Book now" button, which is lost among them; its white
label sits at 2.5 to 1 on the orange.

**Good.** Headings and icons are dark grey, borders light grey, and only
"Book now" is orange, a darker orange whose fill reaches 3 to 1 against the
page and whose white label reaches 4.5 to 1 against the fill.

## colour/carry-meaning-beyond-colour

**Bad.** An order list marks late orders with a red row background and
on-time ones with a green one, and nothing else.

**Good.** The rows keep their tints, and each carries a status pill reading
"Late" with a clock icon or "On time" with a check.

## colour/check-every-pair-by-contrast-ratio

**Bad.** Secondary text is `#a0a0a0` on white, 2.6 to 1, chosen because it
looked calm on the designer's display; in the dark mode the same grey sits
on `#2a2a2a` and was never checked.

**Good.** Secondary text is `#6b6b6b` on white, about 5.3 to 1, and smaller
than the body text to rank below it. The dark mode's secondary grey is
chosen and checked on its own surface.

## colour/pair-neighbouring-areas-by-hue

**Bad.** A pricing page sets a saturated purple sidebar beside a saturated
yellow content area, and puts its "New" badges in pale purple on the
purple sidebar.

**Good.** The sidebar is a deep blue and the content area a pale blue tint
of the same hue, separated by lightness; the "New" badge is a small orange
pill on the blue.

## colour/adjust-a-colour-by-lightness-and-chroma

**Bad.** A green success message fails at 2.5 to 1 on white, so the
designer swaps it for teal, which still fails and no longer reads as
success.

**Good.** The green keeps its hue and drops in OKLCH lightness from 0.70 to
0.52, which brings it past 4.5 to 1 on white; its chroma is then lowered a
little so it sits with the neighbouring greys.
