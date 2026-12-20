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

- **Who opens this, and when:**
- **What they need to know or do:**
- **What they do next:**
- **What is left out, and why:**
- **Taken from:** <each file or answer>. **Assumed:** <each guess>.

## The idea

<One sentence. Then why it fits this subject and no other.>

| Element | What it draws on | Kind | What that tells the person | What else it could say, and what beside it settles that |
| --- | --- | --- | --- | --- |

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

## Finish

| What moves | What starts it | How long | With reduced motion |
| --- | --- | --- | --- |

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

**It is finished when** a builder would have nothing to guess that changes
what the person sees. A question the design leaves open goes under *Not
decided*, never into a silent choice.
