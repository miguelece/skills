# The cycle's limits and responses

Re-read this first, at step 1 of every cycle. It holds every number a cycle
decides with, so nothing depends on what a compaction kept.

## Capacity

| Role | At once | Model, effort | Counts against |
| --- | --- | --- | --- |
| Worker | 3 | the session's, `medium` | the task's cap |
| Integrator | 1 | the session's, `high` | the task's cap |
| Analyst | 1 per cycle | the session's, `high` | overhead, not the task |

The model is the session's by default, passed by its alias, unless the
repository's instructions name another.

A cycle launches at most three leases and one integration, then ends its turn.

## Grants

A grant is an **advisory** call budget stated in the worker's brief. Pick one
and log why:

- **standard**: 40 calls;
- **large**: 70 calls, for a task whose plan or a prior attempt shows it needs
  more.

Nothing enforces a grant. After each attempt, account for it:

```text
scripts/account_attempt.py <transcript.jsonl> --grant "<size>: <n> calls" --justification "<why>"
```

On every accounting call, pass the checkers the repository's instructions
declare: `--also NAME` for one that checks whatever its arguments, and
`--also-check NAME` for a script that checks only when run with `--check`.
Without them a repository's own checkers go uncounted.

The transcript is the subagent's own, under the session's project directory.
Write its figures into the allocation log: model and effort, API calls, the
four token counts, the list-price cost, the raw verification share, the
grant and its justification. The share is a logged figure and never
escalates: it counts test runners, linters, validators, `--check` builds,
check scripts and reviewing a change (`git diff`, `git show` of a commit).

## The per-task cap

**$20 at list price** by default, unless the repository's or the user's
instructions set another, across all of a task's attempts and integrations.
Check it at admission, before granting: if the spend so far plus the next
grant's estimate would pass the cap, escalate instead. Estimate a standard
grant at about $2.4 and a large one at about $9, integration included; these
are estimates for the default model, and another model's prices move them.
An overshoot by the attempt already running is accepted.

The spend is what each attempt's transcripts price, not scaled to the bill:
its own and every descendant's, the agents it launched at any depth, which
`account_attempt.py` finds by their meta files' parent chain and sums into
the record's `total`. When the total is incomplete (`null`, with its floor
in `total.priced_cost_usd`), hold the task's next admission for one cycle
and account the attempt again. Check the cap against the floor only when
waiting cannot complete the figure: a transcript that cannot be attributed,
or a call at a rate its model's row lacks. Never check the cap while a model
has no price: add its row, as at the opening, and account again. Where the
run has its own table, pass `--prices <run-dir>/prices.json` on every
accounting call.
The harness bills calls no transcript holds, so the priced figure reads a few
percent under the bill and the cap acts a little above its stated figure.

## The session's spend

The repository's or the user's instructions set a **drain point** and a
**ceiling**; this skill ships neither. Both count the whole session at list
price: the opening, your own turns and every agent. Read the spend every
cycle, at step 6 before leasing:

```text
scripts/account_attempt.py <project-dir>/<session id>.jsonl --reconcile
```

The figure is `reconciliation.priced_usd`. Write it to the lease table's
header. Where a call has no price it is a floor; act on it all the same.

- **At or past the drain point**, grant no new lease, a re-grant included:
  let the work in flight finish and integrate, then close the tranche.
- **At or past the ceiling**, do the same and log the overshoot. Never hold
  the close or the gate for it.
- **With no limit declared**, log the figure and act on nothing.

## Stuck attempts

An attempt is **stuck** when it repeated a check without getting anywhere.
The script reads it from the transcript and lists each episode under
`stuck_episodes`:

- the same check failing the same way 3 times, edits between or not;
- the same check giving the same result 4 times with no edit between;
- 6 steps alternating an edit and a check whose result does not change.

"The same" is the command text and the result with its timings stripped,
and a changed result clears the pattern. The thresholds are the OpenHands
SDK's defaults, borrowed and not yet calibrated against supervised attempts.

A stuck attempt can still have moved a criterion: the integrator's verdict
decides that, not the episodes. The per-task cap stays the backstop.

The first stuck attempt's re-grant runs at one effort level above the
attempt it replaces (`medium` to `high`), and the allocation log records
that effort on its row. First attempts stay at `medium`, and a second stuck
attempt still escalates.

## Responses

| What happened | Response |
| --- | --- |
| A criterion moved, the grant was exceeded | Top up: log it, no ask |
| No criterion confirmed, cause named, fix inside the task | Re-size: a fresh grant from a clean worktree, no ask |
| No criterion confirmed, the same failure again, no new diagnosis | Escalate (judgement: analyst) |
| The fix changes the criteria or scope, or another stream's files | Escalate (judgement: analyst) |
| The first stuck attempt on a task | Re-grant from a clean worktree with the stuck episodes in the brief, at one effort level above the attempt it replaces (`medium` to `high`), logged in the allocation log, no ask |
| The second stuck attempt on the same task | Escalate (mechanical) |
| The next grant would take the task past the cap | Escalate before granting (mechanical) |
| Never started, or cut off by a harness limit before any work | Not a stall: re-launch |
| A draft or gated piece of a tranche item | Routine entry, one line |
| A model other than the one the tranche opened with in the accounting | Log it for the gate's report |

## The size limit

**8,000 changed lines** by default, the limit the gate declares, and
measured once by a seeded replay: no study sizes it, and one replay that only
just passed licenses no higher limit. Count it every cycle, at step 6 before
leasing:

```text
scripts/scan_tranche.py --repo <path> --base <tranche base> --tip HEAD --size --board <board>
```

It leaves out generated regions and every file under the board. Write it to
the lease table's header. At or past the limit, grant no new lease: let the
work in flight finish and integrate, then close the tranche.

## Mechanical entries

Their options are fixed:

- **over the cap**: raise this task's cap to a stated figure, re-scope it, or
  release it;
- **stuck twice**: re-grant once more with both attempts' episodes in the
  brief, at one effort level above the attempt it replaces and never above
  `xhigh` (`high` to `xhigh`), re-scope, or release.

## Each cycle, in order

1. Re-read: this file, the record's current sections, the lease table, the
   answered entries, the board; reconcile every lease against its agent.
2. Collect returns and account for each; correct each branch's
   `Start commit` to `git merge-base <main line> <branch>`, logged, before
   any integrator.
3. Test for stalls; log each condition.
4. Respond per the table; check the precedent register before writing an
   entry; write entries, park streams, act on answers.
5. Integrate: one integrator, if none is in flight.
6. Lease: count the size and read the session's spend; at the size limit or
   the drain point, no new lease. Otherwise up to three workers, criteria
   first, in interference order.
7. Write back, append drafts, at most one push, end the turn.

On the owner's message: ask the open entries first. On a heartbeat: run a
cycle only if none has run since the last heartbeat, and never ask.
