# Examples: layout and hierarchy

A worked bad and good example for each pattern, in the patterns' order.
Every example is invented.

## layout-and-hierarchy/place-regions-where-people-expect-them

**Bad.** A project-tracking app puts its section links in a strip along the
bottom of a desktop window, the project list in the centre and the selected
project's details in a floating panel at the top left, to look different
from other trackers.

**Good.** The same app is laid out as list-detail: a header across the top,
navigation at the leading side, the project list beside it and the selected
project filling the rest. Its character comes from its typeface and one
illustrated empty state, not from moved regions.

## layout-and-hierarchy/spend-complexity-on-the-task

**Bad.** A booking screen shows a hero photograph, a promotional banner,
three cards of offers, a newsletter box, a map, reviews and the date picker
the person came to use, in seven differently aligned blocks.

**Good.** The screen shows the date picker, the room's name and price and
one photograph, on one grid. Offers and reviews sit one tap away, under a
link beside the price.

## layout-and-hierarchy/adapt-to-the-window-size-class

**Bad.** An email client checks whether the device is a tablet. In a split
screen on that tablet it still shows the list and the message side by side,
each a few words wide; on a phone it hides the folder actions altogether.

**Good.** The client reads the window's width class. Compact shows the list,
then the message on its own screen, with back returning to the list; medium
splits the two evenly; expanded gives the message two thirds. Every action
is available in each.

## layout-and-hierarchy/rank-the-view-by-size-contrast-and-position

**Bad.** A product page sets the name, the price, the rating, the delivery
date and the Add to basket button all in the same bold 20-unit type, in five
colours, centred in a column.

**Good.** The name leads at the top in the largest size, the price follows
in the second size, and the button is the one high-contrast fill. The
rating and the delivery date share the body size under a small heading, and
the blurred screen still shows name, price and button as the three marks.

## layout-and-hierarchy/align-to-one-column-grid

**Bad.**

```css
.summary { margin-left: 22px; width: 610px; }
.chart   { margin-left: 37px; width: 575px; }
.notes   { margin-left: 18px; width: 340px; }
```

**Good.**

```css
.page    { display: grid; grid-template-columns: repeat(12, 1fr);
           column-gap: 24px; padding-inline: 24px; }
.summary { grid-column: 1 / 9; }
.chart   { grid-column: 1 / 9; }
.notes   { grid-column: 9 / 13; }
```

## layout-and-hierarchy/fit-a-dashboard-to-one-glance

**Bad.** A sales dashboard scrolls through eighteen equal tiles: pie charts,
radial gauges and a colour-scaled map, with this month's revenue in tile
eleven.

**Good.** Revenue, orders and the gap to target lead in large figures along
the top, each with a small trend line. Below them sit four bar and line
charts on the grid, and the regional breakdown opens in a detail view.

## layout-and-hierarchy/place-navigation-by-window-width

**Bad.** A fitness app shows the same top tab strip of seven sections at
every width, with a Start workout button as its eighth tab.

**Good.** On a phone a bottom bar holds four sections; at medium width they
move to a rail on the leading side. Start workout is a button in the
content of the Today section, not a tab.

## layout-and-hierarchy/keep-primary-navigation-partly-visible

**Bad.** A shop's desktop site hides all five of its departments behind a
small unlabelled three-line icon beside the logo.

**Good.** The five departments are links across the header. On a phone the
two most visited stay visible and the rest sit behind a button labelled
Menu at the top leading corner, with search shown beside it.

## layout-and-hierarchy/show-frequent-actions-and-overflow-the-rest

**Bad.** Each row of an invoices table carries eight icon buttons, View,
Edit, Send, Duplicate, Download, Archive, Share and Delete, with their
names only in hover tooltips.

**Good.** Each row shows View and Send as labelled buttons. Duplicate,
Download, Archive, Share and Delete sit in one menu at the row's end,
labelled Invoice actions, with Delete last after a divider.

## layout-and-hierarchy/set-consequential-actions-apart

**Bad.** An account dialog ends with Save, Delete account and Cancel side
by side, three identical grey buttons.

**Good.** Save and Cancel sit at the trailing end of the dialog's footer.
Delete account sits alone at the leading end, in the destructive style with
a warning icon.

## layout-and-hierarchy/lay-out-tables-for-scanning-and-comparison

**Bad.** A stock list on a phone shrinks all twelve columns to fit the
screen, the ticker scrolls out of view, and each row ends in its own Export
and Delete buttons.

**Good.** The ticker column and the header stay frozen while the price and
change columns scroll sideways under a visible edge cue, and a Columns
control picks which others to show. Rows carry checkboxes, and Export and
Delete appear in a bar above the table once one is ticked.

## layout-and-hierarchy/group-with-space-before-borders

**Bad.** A sign-up form spaces all its ten fields 16 units apart and wraps
each in its own bordered box, so the address fields look no more related
than the password.

**Good.** Labels sit 8 units above their fields and fields 16 apart, while
the three groups, account, address and preferences, are 32 apart under
their headings. No field has a box.

## layout-and-hierarchy/space-from-one-scale

**Bad.**

```css
.card   { padding: 15px; gap: 13px; }
.form   { gap: 18px; }
.section + .section { margin-top: 37px; }
```

**Good.**

```css
.card   { padding: 16px; gap: 12px; }
.form   { gap: 16px; }
.section + .section { margin-top: 48px; }
```

## layout-and-hierarchy/give-each-kind-of-gap-its-own-step

**Bad.** A settings page at the comfortable density takes every gap from
the scale but puts a label 12 units from its switch, the switches 16
apart, and the groups 16 apart too, so the groups run together.

**Good.** The same page puts each label 8 units from its switch, the
switches 16 apart, the groups 32 apart under their headings, and the two
sections 48 apart; at compact the four gaps become 4, 12, 24 and 40.

## layout-and-hierarchy/make-actionable-elements-look-actionable

**Bad.** A flat settings screen sets Change password in the same grey body
text as the explanation beside it, with no shape, colour or underline.

**Good.** Change password is an outlined button in the one action style the
product uses, placed at the end of its group where the other settings put
their actions.
