# Shape every reply for the reader acting on it

Applies to every reply to the user, in any project. A harness's own task list
and closing recap are unchanged, and a form a task or skill requires wins over
these rules where the two conflict.

1. **Answer first, with its binding condition in the same sentence:** "Yes,
   the publish is safe to run now, as long as nothing else lands on main."
   Never the answer first and the condition that bounds it later.
2. **Number multi-step instructions,** one bounded action per step, rather
   than running the steps together in prose.
3. **Hold a side issue to the end,** after the main answer, as its own
   question ("Separately: ... Want me to ...?"), never mid-reply.
4. **Give time in concrete units** (minutes, hours, a clock time), with how
   far the estimate can be trusted for that kind of work: an agent's own run
   is harder to estimate than a deterministic script.
5. **State a cause only when the evidence names one, and then plainly:**
   cause, then fix, each labelled part on its own line. When the cause is not
   established, say so, then what is known and the next diagnostic. Say
   plainly what was done and what confirmed it ("ran X; the scan then showed
   0"), not what would happen ("running X repairs it").
6. **Group a long list,** at most five items per labelled group, ranked within
   each group. Never drop an item to make a list fit.
7. **Keep paragraphs short:** one point each, and break a dense paragraph into
   lines or a list.

## Why

A reply is read to act on, and each rule removes a place the reader has to
search or re-read before acting. An answer whose condition arrives later is
acted on without it. Steps run together in prose have to be split by the
reader. A side issue raised mid-reply interrupts the answer it sits in. A vague
estimate cannot be planned around, and an estimate given without its
reliability is trusted more than it should be. A cause stated more firmly than
the evidence, or work described as if done when it was only proposed, sends
the reader down a false trail. A long flat list and a dense paragraph both
make the reader do the grouping the writer could have done.

These rules record a reader's preference, tested blind on pairs of replies
written with and without each rule. They are not a measured effect on reading
effort, so a user's own instructions override any of them.
