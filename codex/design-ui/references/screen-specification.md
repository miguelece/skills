# The screen specification

One file a screen, `screen-spec.md`, that lets someone who saw none of the
work build the design. Write what was decided and why, in plain words. Values
live in `DESIGN.md`: name the token here, and never copy its value.

Keep these headings, in this order. Leave out a heading only where the screen
has nothing for it, and say so in one line.

```markdown
# <Screen>: specification

Mock-up: <path>. Settings: <path to DESIGN.md>. Status: proposed | chosen.

## Frame

- **Whose page it is, and what they are for:** <the whole organisation or
  product, not only this page>
- **What the page has to communicate:**
- **Who opens this, and when:**
- **How they arrive, and where they can go from here:**
- **Why it matters to them, and whether the page stands alone or is part of
  something larger:**
- **What they need to know or do:**
- **What they do next:**
- **What varies from one visit to the next:** <or nothing>
- **What is left out, and why:**
- **Taken from:** <each file or answer>. **Assumed:** <each guess>.

## The idea

<One sentence. Then why it fits this subject and no other.>

| Element | What it draws on | Kind | What that tells the person | What else it could say, and what beside it settles that |
| --- | --- | --- | --- | --- |

## The outline

| Name | The one point | Its heading and the line that carries it | How it is shown, and its job on a home page | Way on |
| --- | --- | --- | --- | --- |

- **The thread:** <what ties the sections together, and what it does each time
  it returns; or none>
- **What goes out of date:** <each section that changes, who keeps it, the date
  it shows, and what it shows when nothing is on>

## Kept from the sketch

| Picked: the picture, arrangement, colours, words | Kept, or changed on the person's word |
| --- | --- |

## What each level says at a glance

| Level | After a glance, the person knows | What makes it so |
| --- | --- | --- |
| The whole page | | |
| <each section, one row> | | |
| <each repeated block, one row> | | |

## Arrangement

<Order and weight on a wide window, then what moves, joins or goes on a
phone. Name where each width changes.>

## Movement

<The movement in one sentence with one verb, or "None, because ...".>

| Rest | What is on the screen, and where its words stand |
| --- | --- |

| Passage | What the eye follows | What moves, and what holds still | What starts it | How long | Its middle | With reduced motion |
| --- | --- | --- | --- | --- | --- | --- |

- **Rhythm:** <the one large moment, and where nothing moves>
- **Settling:** <where the page comes to rest once a scroll is let go, and
  from how near; or "Off, because ...">

## Pictures

| Section | Picture, or none | The work it does | Title, maker, address | Licence and credit |
| --- | --- | --- | --- | --- |

## Content

<The real words: headings, labels, buttons, messages. Mark each fact nobody
has confirmed with "confirm:", and each new line that makes a promise or speaks
for the owner with "approve:".>

## Controls

| Control | What it does | How it looks and answers | By keyboard |
| --- | --- | --- | --- |

## States

| State | What causes it | What the person sees and can do |
| --- | --- | --- |
| Empty | | |
| Loading | | |
| Wrong | | |
| Long or many | | |
| Done | | |
| Done, with every optional part left blank | | |

## Changes on the screen

| Change | What causes it | Degree, and why | What moves, and how long | With reduced motion |
| --- | --- | --- | --- | --- |

## Finish

- **Smaller motions:** <each mark that draws itself: what starts it, how long,
  and what is left with reduced motion>
- **Effect under the pointer:** <how it spreads, rests and clears; its edge
  close up; what it never covers; what a phone and a keyboard get>
- **Joins:** <each place two sections meet, and what carries the eye across>
- **Shape and depth:** <the corners and layers, and the reason for them>
- **Only here:** <the one or two details this subject alone would have>

## For the builder

- **Fixed:** <what must survive the build for the idea to hold>
- **Free:** <what the builder may settle>
- **Not decided:** <each open question, and who can answer it; then every
  "confirm:" and "approve:" line as one list>
```

**Kind** is *practice*, *connotation* or *experience*, as
`design-concepts.md` defines them. The last column of that table is its third
idea, which also says what the main parts are. Give each one a row.

**The outline is for a page composed of several sections,** as
`composing-a-page.md` describes; a tool or a one-idea page leaves it out, and
keeps only *What goes out of date* where something on it does.
***Movement*** holds what `movement.md` settles, and ***Changes on the
screen*** the degrees in `finish.md`. Every way from one state to another that
the person can see has a row there.

**One specification may cover several kinds of one thing,** such as three sorts
of notice. Say in *The idea* what they share. Then give *Arrangement*, *Content*
and *States* one part for each kind, holding only what differs.

**It is finished when** a builder would have nothing to guess that changes
what the person sees. A question the design leaves open goes under *Not
decided*, never into a silent choice.
