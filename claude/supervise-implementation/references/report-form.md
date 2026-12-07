# Report form

How to shape a report to the user in chat. Skills that end in a report already
fix *what* to say and *in what order*; this file covers the form that result
takes — emphasis, headings, and what must survive being made shorter.

Cite this file from the step where your skill reports, not from its preamble.
The rules are worth loading at the moment a report is about to be written and
cost nothing before that.

## Two subjects this does not govern

Kept apart by name, because a rule written for one is easily misapplied to the
others.

- Conciseness of skill prose — how a `SKILL.md` is written for an agent to read.
  That is a skill author's standard's subject and is settled there.
- The shape of a document a skill writes to disk — a handoff, a task, a finding.
  Those carry their own prescribed structure, and the rules below do not apply
  to them. A handoff's nine headings are not subject to a heading threshold.

What is left is the third thing: a report a skill emits into the conversation.

## The two tiers are marked, and the marking is load-bearing

Two rules ship here and they are not equally supported. One is measured and
replicated; the other is argued from a mechanism and has been exercised but
never given a threshold fixed in advance. A reader who cannot tell them apart
will treat both as measured, so the tier is written into each heading rather
than left for the prose to imply.

## Measured — ration emphasis

Use bold rarely. Where you would reach for it to mark something important, use a
heading instead.

That is the wording that was measured, reproduced rather than paraphrased. It
carries no numeric target on purpose: a stated bold percentage can be complied
with into a better score without the reply improving.

**What it does not show.** The measurement is of emphasis, which is a proxy.
Nothing measured whether the result is easier to understand, which is the
actual target.

## Directional — add headings by length

If the reply runs past roughly 150 words, break it into sections under short
headings. Below that, use none.

This ships as a guard attached to the emphasis rule rather than as a result in
its own right, and that framing is the reason it ships at all. Rationing
emphasis alone carries a known way to do harm: if bold is doing part of the
headings' work, removing it without supplying structure takes away navigation
rather than decoration.

**Why this is not marked measured.** The rule demonstrably acts, but no
threshold was fixed in advance to read that against, and heading density varies
from one body of material to another. The 150-word figure is a reasonable
number, not a validated one.

## Always — the four preservation guardrails

These are not structuring rules and they are not in tiers. They hold whenever a
report is made shorter, by any means, and they cost nothing. The fourth holds
even where nothing was shortened, because a question can be folded into prose on
the first pass.

1. Never drop `not`, `never`, `no`, `only` or `except`. A dropped negation
   flips meaning rather than trimming it.
2. Never compress a security warning, an irreversible-action confirmation, or a
   multi-step sequence where fragment order changes what the reader does.
3. Never strip a hedge to sound more certain than the evidence supports.
   Verbosity tracks uncertainty, so deleting the hedge hides the signal without
   improving the answer.
4. Never fold an open question into the prose around it. An item the reader has
   to decide something about goes under its own heading, carrying what was
   observed, what was deliberately not done about it, and the decision being
   asked for. Absorbed into a paragraph it reads as an observation, and an
   observation asks nothing of anyone.

The third is the one that fails quietly: an assumption stripped of its hedge
comes back as a current belief, and expansion cannot restore a distinction that
deletion destroyed.

The fourth is the only one of the four that rests on a report rather than a
measurement. It sits in this untiered category rather than beside the two rules
above because those are tiered by evidence and this one has none to declare —
and because the failure it guards is the second guardrail's shape rather than a
new one: a category of content whose meaning does not survive being absorbed
into a paragraph.

What qualifies is narrow on purpose. The test is whether the reader would have
to decide something, not whether the session happened to notice something.
Applied to anything noticed, this either captures nothing or captures the whole
report, and both failures look like compliance.

## Not shipped — answer-first ordering

Opening a report with its conclusion, or an explanation with its gist, is a
third change to a report's form, beside the two rules above. It is deliberately
not a rule here.

It was measured in one wording and it acts: told to open with the conclusion
and follow it with the reasoning and the qualifications, a model moves
qualifiers later in the reply. That prices nothing. The cost is invisible to
any metric taken on the output, because every word survives — the damage falls
on a reader who stops at the answer, and a qualifier that sat above the
conclusion now sits below it. That cost belongs to the order measured, the
conclusion first and its qualifications after, not to answering first as such.

A report is also where answering first is hardest to defend. A reply usually
answers a question the reader has just asked, so the reader already holds the
context the answer depends on. A report often closes a long run and is read
after a gap, by a reader coming to it cold, who may need the problem before the
answer. It carries several findings and decisions rather than one answer. And
the skill that emits it already fixes its order.

Ordering a report well is still worth doing, and several skills already fix an
order that is answer-first in effect. What is withheld is a stated rule
recommending it, until there is evidence it helps rather than evidence it
happens.

One condition holds wherever a report does open with an answer: the condition
that bounds the answer goes in the same sentence. "Yes, the migration is safe
to run now, as long as the backup has finished" — never the answer first and
its condition a paragraph later. It keeps the qualifier above the point where a
reader who stops at the answer stops. Like the guardrails above, it sits in no
tier, and it is argued from that mechanism rather than measured.

## This file rations its own emphasis, deliberately

A reference that rations emphasis while demonstrating it primes the behaviour it
forbids, and an agent loads this one immediately before writing a report. Where
this file marks something, it uses a heading.
