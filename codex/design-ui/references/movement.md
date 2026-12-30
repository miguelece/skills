# Movement that carries the idea

How to design the large movement of a page: the picked idea moving, or the page
passing from one idea to the next. Do it once a direction is picked and before
the layout is fixed, because the layout has to change to suit it.

**Gist:** design a few finished pictures and the passages between them. Let the
person's scrolling choose the picture, and let the passage play by itself to
its end. Wherever they stop, they are soon looking at a picture somebody
composed.

**Which pages.** One whose idea moves, or one that passes between several ideas.
On the second kind, choose which passages are worth designing. Most joins stay
quiet, or still, and belong to *Join the parts* in `finish.md`; only a chosen
passage gets the steps below. On any page that argues or explains, look for a
movement in the idea, and where there is none say so in the specification. A
tool seldom needs this file: its changes are in `finish.md`. Where the settings
ask for `still`, follow them.

## Work in this order

1. **Say the movement in a sentence with one verb,** taken from the page's idea:
   marks are *drawn*, a night *passes*. Think of at least three and say why the
   kept one wins. If taking it away loses only liveliness, it is not an idea
   yet.
2. **Draw the rests.** A rest is a moment the page may stop at, drawn as a whole
   screen with its words in place. A long passage has three to five. Each has to
   be worth keeping as a still: framed, with one thing to look at and room for
   the words. **Change the layout to make them so.**
3. **Design the passages** between rests, one row each: what the eye follows
   from one picture into the next, what moves and what holds still, what starts
   it, how long it takes, and what it looks like at its middle. Two pictures
   with nothing in common need something that is in both, such as a shape, a
   light or a line. A cross-fade alone is not a passage.
4. **Plan the rhythm of the whole page.** Put the passages on one line from top
   to bottom. One is the page's large moment. The rest are quiet, and somewhere
   nothing moves at all. Five equal moments are none.
5. **Make a rough version first,** in plain shapes or raw pictures, only for the
   timing. Play it and change it before building it properly.
6. **Stop everywhere,** as *Check it* describes: on the rough version now, and
   on the finished mock-up in *Critique*.

Write the result under *Movement* in the specification.

## What starts it

| Kind | Use it for | Rule |
| --- | --- | --- |
| **Plays to a rest** | Any change from one picture to another | Crossing a point starts it. It runs on its own clock and always arrives |
| **Follows the scroll** | What looks right at every point, such as a line of progress | Only where each in-between would pass as a still: no cross-fade, nothing half hidden |
| **Plays once** | A mark drawn as the page loads, or as its section comes into view | It never plays again on the way back |
| **Answers the person** | A press or a choice | At once |

**For one that plays to a rest:**

- **While the person scrolls, the page moves as the browser moves it.** Never
  hold, slow or speed it up.
- **Once they let go, the page settles on a rest that is near:** the next one
  the way they were going, when it is within about a third of a screen. It gets
  there in 0.2 to 0.4 seconds, slowing to a stop. From further away the page
  stays where they left it.
- **Set the rests about a third of a screen apart** while the picture is held,
  so one turn of the wheel or one swipe brings the next. Nobody should scroll
  through an empty hold.
- **Settling never fights the person.** Any new input stops it, and turning back
  goes back. It waits while a finger is down. A link, find in page, the
  keyboard's focus, the scrollbar or selected text never sets it off. With
  reduced motion it is off.
- **Only a sequence settles:** never an article, a form or a list.
- **Build it with a small script** that sets the position frame by frame. The
  browser's own snapping can pull a small scroll back, and its smooth scrolling
  can ignore a person who turns back.
- **It can be turned round part-way.** Going back up plays it back from where it
  is, and a second crossing sends it on from there. Nothing queues, jumps or
  restarts. CSS transitions behave this way and keyframes do not. A long zoom
  through nested pictures needs one shared value and a small script.
- **Someone who scrolls fast past two points** goes straight to the last rest.
- **About 0.6 to 1.2 seconds** for a passage that fills the screen. It starts
  gently and arrives slowly, with no bounce. A page check that counts long
  transitions will count it: report it with its reason, and do not shorten the
  passage to pass.
- **Words stay readable.** Those that belong to a rest change with it, quickly,
  and wait only until a moving edge has cleared their place.
- **With reduced motion,** each rest is there as a still, in order, with its
  words.

## How it is put together

- Change few things at once, and move together what belongs together. Split a
  hard change into two simple stages, never into many.
- The eye should be able to guess where a thing is going from its first moments.
- Every in-between keeps a true picture: an object stays itself, at a believable
  size, with nothing showing through it that should not.
- Growing and travelling are easier to follow than turning.
- Move and fade only (`transform` and `opacity`). Prepare large pictures before
  their passage, cut to the size they are shown at.

## Check it

**Stop in many places, down the page and back up, and look at each stop three
times:** at once, after 0.4 seconds and after 1.5 seconds. Every picture in the
last set is composed, and none in the middle set looks broken. Then look at the
middle of each passage at full size, taken on purpose, since the stops miss
most of them.

**Where the page settles,** go through one turn of the wheel at a time, in and
out at both ends. Let go just short of each rest, and turn back while the page
settles.

Pictures an even distance apart, taken once the page is still, do not show this.
They pass a page that stops in awkward places.

Where the `ui-build-reference` skill is installed, `photograph_page.py` in its
`scripts/` directory takes both sets: `stops` for the first, `change --scroll
<from> <to>` for a passage. Without it, do the same by hand with a browser tool.
Do it at a wide window, then with about half the stops at a short laptop window
and on a phone.

**For one picture of the whole page,** take it with reduced motion on, so that
the rests of a held stage stand one under another. Say beside it that the page
plays them on one spot.

## What it rests on

| Point | Source | Standing |
| --- | --- | --- |
| Movement between states raised readers' engagement. Whether the scroll drove it or only started it made no difference that could be shown | McKenna and others, *Visual Narrative Flow*, 2017 | Measured, 240 people |
| A few simple stages were preferred, about a second each, and many small ones did worse | Heer and Robertson, *Animated Transitions in Statistical Data Graphics*, 2007 | Measured with charts, 24 people |
| Taking over the scrolling disorients people | [NN/g, 2023][nng] | Seen in tests, no counts given |
| Letting the page settle near a rest once the scroll is let go | None found that compares it with free scrolling | Judgement, from trying it on one page |
| Settle on an end point that means something, and allow interruption | Apple, *Designing Fluid Interfaces*, 2018 | Practitioners |
| Rests drawn first, one large moment, the check by stopping | None found | Judgement from use |

None of it shows that this method makes a better page.

[nng]: https://www.nngroup.com/articles/scrolljacking-101/
