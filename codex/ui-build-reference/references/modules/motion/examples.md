# Examples: motion

A worked bad and good example for each pattern, in the patterns' order.
Every example is invented.

## motion/budget-motion-by-how-often-it-is-seen

**Bad.** A project tracker bounces every row on hover, slides its sidebar
in on each page load, and its landing page fades the hero headline in from
zero opacity over a second, with a parallax background that keeps moving
under reduced motion.

**Good.** The tracker's rows change colour on hover with no movement, and
the sidebar is simply there. Completing a project, which happens rarely,
plays a short celebration. The landing page shows its headline at once, and
its showcase animates only transform and opacity, inside a
`prefers-reduced-motion: no-preference` query, with the same still images
under `reduce`.

## motion/transition-between-views-as-an-enhancement

**Bad.** A recipe site slides each new page in from the right over one
second, built with a script that blocks the link until the slide ends, and
plays it for everyone.

**Good.** Each page carries this, and the recipe's photo shares one
`view-transition-name` across the list and the recipe page:

```css
@media (prefers-reduced-motion: no-preference) {
  @view-transition { navigation: auto; }
}
```

Supporting browsers cross-fade the pages and move the photo into place in
about 300 ms; other browsers, and people who reduce motion, just navigate.

## motion/time-and-ease-motion-by-its-path

**Bad.**

```css
.menu, .dialog, .toast { transition: transform 500ms linear; }
```

**Good.**

```css
.menu   { transition: transform 100ms ease-out, opacity 100ms ease-out; }
.dialog { transition: transform 250ms ease-out, opacity 250ms ease-out; }
.dialog[data-closing] { transition-duration: 200ms; transition-timing-function: ease-in; }
```

Each is a CSS transition, so pressing the close button while the dialog
opens reverses it from where it is.

## motion/keep-springs-to-a-few-presets

**Bad.** Every component tunes its own spring by stiffness and mass, and
the button's background colour, on a bouncy spring, flashes past its
pressed colour and back.

**Good.** The app defines `fast`, `default` and `slow` springs by pace and
bounce. The switch's thumb moves on `fast` with a slight overshoot, the
bottom sheet on `default`, and every colour and opacity change uses a
critically damped spring with no bounce.

## motion/answer-input-at-once

**Bad.** Arrowing through a command menu slides the highlight from row to
row over 200 ms, so it trails each key press, and the focus ring grows in
on every Tab.

**Good.** The highlight and the focus ring jump to the next control at
once. The command menu opens ready to read and type into, and only its
shadow fades in, over 80 ms. A toggle's thumb moves in about 100 ms, eased
out, and a second tooltip opens with no delay once the first is open.
