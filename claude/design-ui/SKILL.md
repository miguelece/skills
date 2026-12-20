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
this, what they need, what they do next, and what to leave out.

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
3. **Keep the three furthest apart.** For each, say what it draws on, what
   that tells the person, and what it gives up. Say too what its main parts
   suggest side by side, and change any that suggest what the subject is not.
4. **Sketch each one cheaply:** one static opening screen, at the one width the
   person is likeliest to use, with real words and the true arrangement. No
   states and no polish; the other width is designed in *Specify*.
   - **Where the screen has two views,** sketch the one that carries the idea.
   - **Where a picture leads the sketch,** find one real picture now, from a
     source in section 2 of `references/images.md`, with its licence read. Crop
     it and give it the page's colour. The wider search and the rest of
     section 3 wait for the pick.
   - **Where an effect leads it,** show the effect working, however roughly.

   Stop when the idea can be judged.

### 3. Choose

Show the three sketches together, each with its sentence and its cost, and say
which you recommend and why. The person picks, mixes or rejects. Tell them
here how a mix is settled: the sketch they name first leads, and sets the
typeface, the headline and whatever else only one can set, unless they say
otherwise.

- **Keep what was picked.** List it under *Kept from the sketch* in the
  specification: everything the picked sketch shows, its picture, arrangement,
  colours and words, less what the person asked to change. Ask before
  replacing any of it, and say why. With no answer, keep it and put the
  objection under *Not decided*. A change counts if the person would notice it
  with the sketch beside the mock-up; lining things up does not. Repairing a
  fault the sketch had is allowed while what they picked stays recognisable,
  and is listed.
- **Sketch a joined pick once more.** When the answer joins two sketches, or
  adds a part to one, draw the result as one sketch, as cheaply as the others.
  Go on only with the person's yes to that sketch.
  - **One sketch leads:** the one the person says leads, or else the one they
    name as the page or name first. The other brings the parts they named. In a
    section of its own it keeps its background, with the ink and accent that
    were chosen to be read on it. Its headline becomes that section's heading,
    in the leader's typeface, or goes.
  - **The main button is the leader's,** in its words and form wherever it
    appears, recoloured only as far as a section's ground needs. Repeat it
    where the first is out of sight. If the other sketch's button does
    something else, make it a secondary action and say so.
  - **A part neither sketch had** goes in only where the answer asks for it, or
    where the page cannot do its job without it.
  - **A part that does nothing the rest cannot:** draw it if the person named
    it, and leave it out if they did not.
  - **A named part, other than the main button, that says what the leading
    sketch already says:** keep the named one, drop the leader's, and list the
    drop.
  - **A fault you can already see in the leading sketch:** repair it here and
    list it. Faults at other widths wait for *Specify*.
  - **Read the joined parts in relation,** the ones the person asked for too.
    Where a part now suggests what the subject is not, draw it as asked, say so
    beside the sketch, and name one change that would settle it.
  - **Draw one second view** only where the idea is likeliest to break, such
    as another time of year, an empty page or a phone.
  - **Beside the sketch, say** which one leads and what it set, and that the
    person can have the other lead instead. Then list each part that is new,
    with its reason, each that adds nothing, and each left out.
- **Rewrite the frame** where a sketch or the answer shows it was wrong.
- **If all three are rejected,** ask what is missing and explore once more from
  that answer.
- **When no one can answer,** start the critic of step 6 early, on the three
  sketches, the frame and the bar's *Purpose* and *Composition* items. Take
  its pick, and report that no person chose.

### 4. Specify

1. **Settle the values the idea needs:** type, colour, spacing, shape and
   motion. Where one needs evidence behind it, such as a type scale or a dark
   palette, read that one module in `ui-build-reference` if it is installed.
2. **Design each level,** from the whole page down to the label, using the
   table in `references/design-concepts.md`.
3. **Decide the pictures,** section by section, with `references/images.md`:
   a picture that informs, atmosphere, a pattern, or nothing. Find the real
   ones now, so the layout is made for them.
4. **Draw the one mock-up**, `mockup.html` or the platform's nearest
   equivalent: the chosen screen with its final words, at phone and wide
   widths. Show every state that looks different as its own view, reached by
   its name after `#`.
5. **Write `screen-spec.md`** in the form
   `references/screen-specification.md` gives.

### 5. Finish

Correct is not finished. Work through `references/finish.md` on the mock-up:
the idea in motion, the answer each part gives, how sections meet, shape and
depth, the details only this subject would have, and a reading as the stranger
it is for. The motion and the responses work in the mock-up, since a note about
them cannot be judged. Write what you settled under *Finish* in the
specification.

### 6. Critique

1. **Render and look.** Screenshot the mock-up at 375 and 1440 CSS pixels
   wide in every state, each motion at its start, middle and end, and one
   control of each kind in every look *Finish* gave it. At any other width the
   design language asks for, look at the resting view only, and picture it only
   where the layout changes or breaks. Show an effect under the pointer as it
   spreads, at rest and as it clears, with its edge once at twice the size.
   Then look at one level at a time: shrink or blur the page, crop a section,
   crop a block. Repair what does not say what the specification claims.
   Without a way to render, say so and claim no critique.
2. **Check the floor** yourself. Where `ui-build-reference` is installed, run
   its page checks at each width.
3. **Hand it to one separate critic**: a new agent that does not carry this
   conversation. Give it only these:
   - **About twenty pictures,** fewer for a small screen: each view at 375 and
     1440, one for each other width where the layout changes, then the states
     that look different. Join related moments on one picture only while their
     words stay readable. Where it can drive a browser, give it the mock-up
     too, to settle what a picture cannot show.
   - **What you measured,** as facts and without your opinion: how long each
     motion takes, whether it stutters, what the keyboard reaches.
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
   before. Put right once what a repair broke; if that fails, undo the repair
   and report the first fault.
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
- **Do not invent facts** to fill a design. Mark what is missing.
- **Do not judge your own work as the critic,** and do not tell the critic
  what you think of it.
