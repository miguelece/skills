---
name: design-ui
description: Design, redesign or critique a user interface -- a page, a screen, an app or a dashboard -- by deciding what it should be before anyone builds it. Frames who it is for and what they do next, explores three directions that differ in idea, has the owner pick one, specifies it at every level from the whole page to the label, and has a separate critic judge it against a production bar. Hands over the project's DESIGN.md, a specification for each screen and one reference mock-up, and never writes the project's code. Use when asked to "design this page", "redesign this screen", "what should this look like", "make it look better", "make it not look AI-generated", "give me some directions", "critique this design", or to set up or read a DESIGN.md, and before building a screen whose design nobody has decided.
---

# Design UI

Decide what an interface should be, before anyone builds it. The work ends in
a design that someone else can build: the project's `DESIGN.md`, one
specification a screen, and one reference mock-up.

**It does not write the project's code.** The mock-up shows the decision and
is thrown away after. Building belongs to whatever implements code in the
project, which can load the `ui-build-reference` skill where it is installed.

Good depends on what the interface is for and whom it serves, so this skill
ships no house look and no menu of styles.

## Before starting

1. **Read the settings.** `references/design-md-format.md` says how to read a
   project's `DESIGN.md`, pinned to the specification at commit `a99ad14`,
   whose files declare `version: alpha`. No file means nothing is settled yet.
2. **Find the owner's design language**, the dos and don'ts they hold for
   every project. Read it only from the path the repository's or the user's
   instructions name. Where they name none, say so once and go on.
3. **Read `references/design-concepts.md`.** Its three ideas are what every step
   below uses: ease at every level, building on what people already know, and
   reading the parts in relation to each other.
4. **Rank what you read**, highest first: the floor in `references/floor.md`
   and the language's rules that fail a page alone; the project's
   corrections; its tokens and dials; the language's other rules.
5. **Pick a folder for the work.** Use the one the instructions name, or
   `design/<screen>/` in the project. Screenshots and other working files go in
   a temporary directory.

## The steps

Take one screen, or one set that a person sees together, at a time.

### 1. Frame

Write the *Frame* section of `references/screen-specification.md`: who opens
this, what they need, what they do next, and what to leave out. It also asks
what the page has to communicate, whose page it is and what that organisation
or product is for, how people arrive, why the page matters to them, and what
varies from one visit to the next.

- Take it from the project's own files first: its documents, data, existing
  copy and the interface as it stands.
- Ask only what the files do not answer and the design turns on. Ask it all
  at once, in one short set. Where no one can answer, write the assumption down.
- Decide from the kind of screen how much ease and how much surprise it needs.
  The project's `novelty` dial overrides that.

### 2. Explore

Make three directions that differ in idea, not only in colour or typeface.

1. **Write down the page you would make with no brief:** your usual typeface,
   accent, opening section and cards. None of the three may be that page, and
   none may lean on a piece of it the settings did not ask for.
2. **Look outside interfaces for ideas.** List things from the world of the
   subject and the people who will use it: objects, documents, places, ways
   they already sort or mark things. Write at least six one-sentence ideas.
   Drop any that would suit another product just as well.
3. **Settle how much to sketch.** A page that argues or explains, and has more
   than about two screenfuls of points, is composed out of several ideas: read
   `references/composing-a-page.md`, write its outline, and sketch the whole
   page. A tool or a short page is sketched as its opening screen. For the page
   that is the way into a site, whatever its length, read
   `references/home-pages.md` first.
4. **Keep the three furthest apart.** For each, say what it draws on, what
   that tells the person, and what it gives up. Say too what its main parts
   suggest side by side, and change any that suggest what the subject is not.
5. **Sketch each one cheaply,** still, with real words and the true arrangement:
   an opening screen at the one width the person is likeliest to use, or a
   whole page at one wide width. No polish; the other width is designed in
   *Specify*.
   - **Leave out states, except in a tool or a puzzle,** whose idea may show
     only in use. There, draw the state that carries the idea, and the view just
     after the action.
   - **Where the screen has two views,** sketch the one that carries the idea.
   - **Where a picture leads the sketch,** find one real picture now, from a
     source in section 2 of `references/images.md`, with its licence read. Crop
     it and give it the page's colour. The wider search and the rest of
     section 3 wait for the pick.
   - **Where an effect or a movement leads it,** show it working, however
     roughly.
   - **Draw the site's menu** only as far as this page needs it, and mark any
     entry the project has not settled.
   - **Look at it in narrower windows before showing it,** about 1280, 1100 and
     1024 wide: the person's may be smaller than yours, and a sketch that is cut
     off is judged on that.

   Stop when the idea can be judged.

### 3. Choose

Show the three sketches together, each with its sentence and its cost, and say
which you recommend and why. The person picks, mixes or rejects. Tell them
here how a mix is settled: the sketch they name first leads, and sets the
typeface, the headline and whatever else only one can set, unless they say
otherwise. For whole pages, show the outline beside them, and say that sections
can be mixed by name.

- **Keep what was picked.** List it under *Kept from the sketch* in the
  specification: everything the picked sketch shows, its picture, arrangement,
  colours and words, less what the person asked to change. Ask before
  replacing any of it, and say why. With no answer, keep it and put the
  objection under *Not decided*. A change counts if the person would notice it
  with the sketch beside the mock-up; lining things up does not. Repairing a
  fault the sketch had is allowed while what they picked stays recognisable,
  and is listed.
- **Sketch a joined pick once more.** When the answer joins two sketches, or
  adds a part to one, draw the result as one sketch, as cheaply as the others,
  by `references/joining-sketches.md`. Go on only with the person's yes to that
  sketch.
- **A sketch picked for its look, not for what it says,** is a mix: keep its
  type, colour and arrangement, take the content from the outline or the
  *Frame*, and draw it once more.
- **A set the person wants whole,** with every sketch kept as one kind of a
  thing, needs the frame rewritten: say what all the kinds share, what each may
  change, and when each is used.
- **Rewrite the frame** where a sketch or the answer shows it was wrong.
- **If all three are rejected,** ask what is missing and explore once more from
  that answer. Ask too whether the sketches were too small to judge: a page that
  argues may need whole pages where it was shown openings. If the second three
  are rejected, go back to the *Frame* with the person before drawing more.
- **When no one can answer,** start the critic of step 6 early, on the three
  sketches, the frame and the bar's *Purpose* and *Composition* items. Take
  its pick, and report that no person chose.

### 4. Specify

1. **Design the large movement first,** where the idea moves or the page passes
   between several ideas, by `references/movement.md`. Let it change the layout.
   Look for a movement on any page that argues or explains, and where there is
   none, say so under *Movement*.
2. **Settle the values the idea needs:** type, colour, spacing, shape and
   motion. Where one needs evidence behind it, such as a type scale or a dark
   palette, read that one module in `ui-build-reference` if it is installed.
   For a typeface linked from a font service, read its licence and name a
   fallback of about the same width. See that the typeface itself has loaded
   before taking a picture.
3. **Design each level,** from the whole page down to the label, using the
   table in `references/design-concepts.md`.
4. **Decide the pictures,** section by section, with `references/images.md`:
   a picture that informs, atmosphere, a pattern, or nothing. Find the real
   ones now, so the layout is made for them.
5. **Draw the one mock-up**, `mockup.html` or the platform's nearest
   equivalent: the chosen screen with its final words, at phone and wide
   widths. Show every state that looks different as its own view, reached by
   its name after `#`.
6. **Write `screen-spec.md`** in the form
   `references/screen-specification.md` gives.

### 5. Finish

Correct is not finished. Work through `references/finish.md` on the mock-up:
the idea in motion, how much each change on the screen moves, the answer each
part gives, how sections meet, shape and depth, the details only this subject
would have, and a reading as the stranger it is for. The motion, the changes and
the responses work in the mock-up, since a note about them cannot be judged.
Write what you settled under *Changes on the screen* and *Finish* in the
specification.

### 6. Critique

1. **Render and look.** Screenshot the mock-up at 375 and 1440 CSS pixels wide
   in every state, each motion at its start, middle and end, and one control of
   each kind in every look *Finish* gave it. Look too at a short laptop window,
   about 1280 by 640, and at the view just after each action: faults are easily
   missed in both. Check a large movement by stopping in many places, as
   `references/movement.md` describes. At any other width the design language
   asks for, look at the resting view only, and picture it only where the layout
   changes or breaks. Show an effect under the pointer as it spreads, at rest
   and as it clears, with its edge once at twice the size. Then look at one
   level at a time: shrink or blur the page, crop a section, crop a block.
   Repair what does not say what the specification claims. Without a way to
   render, say so and claim no critique.
2. **Check the floor** yourself. Where `ui-build-reference` is installed, run
   its page checks at each width, and picture each main change with its
   `photograph_page.py change`, given `--press` or `--fill`. Without it, take
   the pictures and times by hand. A counted rule broken by a designed passage,
   or by colour that stands for data, is reported with its reason, not repaired.
3. **Hand it to one separate critic**: a new agent that does not carry this
   conversation. Give it only these:
   - **About twenty pictures,** fewer for a small screen: each view at 375 and
     1440, one for each other width where the layout changes, then the states
     that look different. Join related moments on one picture only while their
     words stay readable. Where it can drive a browser, give it the mock-up
     too, to settle what a picture cannot show.
   - **For a page that moves,** the sheets of its stops at one width, and any
     stop that looked wrong at another. **For any page,** each main change
     before, part-way and after, on one sheet. These are beyond the twenty.
   - **What you measured,** as facts and without your opinion: how long each
     change and each motion takes, whether it stutters, what the keyboard
     reaches. A picture cannot show whether a change feels instant.
   - The picked sketch, the specification, `DESIGN.md`, the design language and
     `references/production-bar.md`.

   Ask it first to write what the page suggests, from the pictures alone,
   before it opens the specification. Then ask for the bar's answer on each
   item, with the place on the screen for each no, and for anything listed as
   kept that is gone.
4. **Act on the answer:**
   - **A no in *Purpose* or *Composition*:** decide whether the idea caused it.
     If it did, go back to *Explore* with what was learned. If not, repair it.
   - **A no in *Working*:** repair it.
   - ***Owner*:** do not repair it. Put the question under *Not decided*.
5. **Check the repairs before asking again.** Run the floor and the page
   checks, and compare every view a repair touched with its picture from
   before. Where a repair adds or lengthens words, look at that view at 320
   pixels wide too, and at about 800 by 360, a phone held sideways: room runs
   out there first. Put right once what a repair broke; if that fails, undo the
   repair and report the first fault.
6. **Ask the same critic once more,** about the failed items and the views the
   repairs touched. An item passes when the faults named in it are gone and no
   repair has broken it. A fault a repair caused fails its item. One that was
   there before and is named only now is reported as found late.
7. **Stop there.** One return to *Explore* and one round of repair is the
   limit.
   - **After a return to *Explore*,** a new critic judges the new design on
     every item. The round of repair follows if it has not been used.
   - **After the critic's last answer,** repair only a fault a repair caused or
     one the floor or a page check measured. Try each once, undo it if it
     breaks anything, and list it as changed since the critic looked.

   Report what still fails, and let the person decide whether more work is
   worth it.

## Hand it over

Give the person, in this order: the mock-up, what it decided in two or three
sentences, what still fails, the questions and lines that wait on them, and what
it cost where the harness shows that.

- **`DESIGN.md`** is written or changed at the project's root only on the
  person's yes, holding only what the design settled. When no one can answer,
  leave it as `DESIGN.proposed.md` beside the specification.
- **A correction the person makes** is offered as a rule, in their words and
  with their reason, for `DESIGN.md` or for the design language. Write it only
  on their yes.
- **Offer the pointer below** once the project has a `DESIGN.md`.
- **Offer `polish-ui`,** where it is installed, once the person has seen the
  page and means to keep it: one more pass, by an agent that did not draw it,
  that raises the page's details and repairs what is left. On their yes, load
  it and follow its *Before starting*, which says what to give that agent.

## To critique an interface that exists

Screenshot it at both widths and in each state, write its *Frame* from what the
project says, then do steps 2 and 3 of *Critique*, with no picked sketch and
the *Frame* in place of the specification. P13 is judged against the *Frame*,
and *owner* is for a fact or decision the project has not supplied. Report each
no with its place and what would fix it, and whether the fault is in the idea
or in the execution. Change nothing unasked.

## The pointer

A line in the project's always-loaded instructions keeps later work to the
design. Show the text, say that every later session will read it as an
instruction, and write it only on the person's yes, never into a `CLAUDE.md`:

- for Claude Code, as its own file, `.claude/rules/design-ui.md`;
- for Codex, as a marked region at the end of `AGENTS.md`, between
  `<!-- BEGIN design-ui pointer -->` and `<!-- END design-ui pointer -->`.

```markdown
# Interface work

Read `DESIGN.md` at the root before interface work, and the screen's
`screen-spec.md` where it has one: they hold the owner's decisions and
outrank any default. Decide a new or changed screen with the `design-ui`
skill first, then build it with `ui-build-reference` at hand.
```

## Guardrails

- **Do not write or edit the project's interface code,** even when the mock-up
  would drop in.
- **Do not polish before the choice.** A finished sketch hides a weak idea and
  costs what the other two needed.
- **Do not offer one idea in three colours.**
- **Do not replace what the person picked without asking,** even for a good
  reason.
- **Do not take a look from the category.** How a thing works may follow
  custom; how it looks comes from the subject.
- **Do not build a picture out of shapes** where the section needs a real
  one, and do not use one whose licence you have not read.
- **Do not shorten or reword the person's own sentences without asking.** Where
  one does not fit, change the layout, or show them both.
- **Do not invent facts** to fill a design. Mark what is missing.
- **Do not judge your own work as the critic,** and do not tell the critic
  what you think of it.
