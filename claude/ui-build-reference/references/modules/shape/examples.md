# Examples: shape

A worked bad and good example for each pattern, in the patterns' order.
Every example is invented.

## shape/lean-towards-rounded-corners

**Bad.** A budgeting app for first-time savers has square corners on its
cards and buttons because the template had them, and a pill-round login
screen designed separately, so the language changes between screens.

**Good.** The same app takes modest corners from its scale on every card,
button and field, on every screen. A sister product for auditors keeps
square corners, because its brief asks for a serious, hard-edged character.

## shape/give-each-form-one-meaning

**Bad.** A team directory shows avatars as rounded squares, filter tags as
rectangles, the Save button as a pill and the navigation bar, which spans
the window, with rounded top corners that leave a sliver of background at
each edge.

**Good.** Avatars are circles, filter tags and the slider's track are
pills, buttons and cards are rectangles with the scale's radius, and the
navigation bar is square where it meets the window's edges. The split
Save button rounds only its two outer ends.

## shape/take-radii-from-one-scale

**Bad.**

```css
.badge  { border-radius: 7px; }
.button { border-radius: 5px; }
.card   { border-radius: 6px; }
.dialog { border-radius: 10px; }
```

**Good.**

```css
:root {
  --radius-none: 0; --radius-xs: 2px; --radius-sm: 4px;
  --radius-md: 8px; --radius-lg: 12px; --radius-xl: 16px;
  --radius-full: 9999px;
}
.badge  { border-radius: var(--radius-xs); }
.button { border-radius: var(--radius-sm); }
.card   { border-radius: var(--radius-md); }
.dialog { border-radius: var(--radius-lg); }
.tag    { border-radius: var(--radius-full); }
```

## shape/nest-corners-concentrically

**Bad.**

```css
.card       { border-radius: 16px; padding: 8px; }
.card img   { border-radius: 16px; }
```

**Good.**

```css
.card {
  --card-radius: 16px; --card-padding: 8px;
  border-radius: var(--card-radius); padding: var(--card-padding);
}
.card img {
  border-radius: max(0px, calc(var(--card-radius) - var(--card-padding)));
}
```

A focus ring drawn as its own element 2px outside a 4px button takes a 6px
radius, the same rule applied outward.

## shape/smooth-corners-only-as-an-enhancement

**Bad.**

```css
.tile { corner-shape: squircle; border-radius: 24px; }
/* designed only in a browser that draws squircles; elsewhere the 24px
   arcs look far rounder than the mock-up */
```

**Good.**

```css
.tile { border-radius: 16px; }
@supports (corner-shape: squircle) {
  .tile { border-radius: 24px; corner-shape: squircle; }
}
```
