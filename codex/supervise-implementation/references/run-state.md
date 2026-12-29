# Run-state formats

Two places hold a tranche's state, split by how often they change.

- **The tranche record** is a plan task on the board, committed. It keeps the
  audit trail.
- **The run directory**, `.supervise-implementation/` at the repository root,
  is rewritten every cycle and never committed. Its own `.gitignore` holds
  `*`, so it ignores itself and no tracked file changes. `git clean -x`
  deletes it.

Never put run files under the board folder: the board validator reads every
`.md` file there.

## The run directory

```text
.supervise-implementation/
├── .gitignore          # one line: *
├── leases.md           # the lease table
├── prices.json         # only where the bundled table lacks a model's row
├── declared/           # each attempt's declared test changes, as JSON
│   └── <task>-<attempt>.json
├── drafts/             # the analyst's draft entries
│   └── E<n>.md
└── archive/            # earlier tranches' run files, moved at each opening
    └── <tranche>/      # its leases.md, declared/ and drafts/
```

Each opening moves the previous tranche's run files under `archive/<tranche>/`,
named by that tranche record's `id`, and `.tranche-gate/`'s under
`.tranche-gate/<tranche>/`. Archives are kept, never pruned: they are the only
copy of each tranche's lease table and patches. They are local only, like the
rest of the run directory, so `git clean -x` deletes them.

## The lease table

`leases.md` opens with the tranche's id, its base commit, the heartbeat's job
id, the last cycle's number and time, the size it counted and the session's
spend it read, then one row per attempt:

```markdown
| Task | Attempt | State | Agent id | Branch | Start commit | Grant | Spend so far |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <task-id> | 1 | running | <agent-id> | <branch> | <sha> | standard: 40 calls | $0.00 |
```

The `Start commit` cell holds `HEAD` as read at lease until collection
replaces it with `git merge-base <main line> <branch>`.

`State` is one of `running`, `returned`, `integrating`, `merged`,
`unmerged`, `parked on E<n>` or `released`. Store the agent id, not only a
name: after a restart a subagent is reached by its id. The task's criteria
live in its task file, under `## Acceptance criteria`; the row only names the
task.

## The tranche record's added sections

The plan task carries `orchestrate-implementation`'s plan sections, plus
these, in this order:

```markdown
## Tranche

- Opened: <date>, on the owner's word; base commit <sha>.
- Size limit: 8,000 changed lines by default, outside the board, the
  gate's, measured once by a seeded replay.
- Target: 6 to 8 hours of running time by default, net of what the
  `Running time:` line nets out; pool estimate <hours> from <n> tickets at
  opening.
- Spend limits: <drain point and ceiling, at list price over the whole
  session, and the instructions that set them | none declared>; pool estimate
  <cost | none, with the reason>.
- Session spend: <total at the first lease>, <total at the last integration>,
  <the overshoot past the ceiling, or none>.
- Running time: <hours, opening to last integration, net of owner waits,
  slept intervals and awake gaps, written at the close; then each excluded
  stretch with its evidence, as the rule below says>.
- Window: <threshold read, or "not readable">; worktree.baseRef: <value>.
- Match rate: <`account_attempt.py --match-rate`'s figure, written at the
  close, for the gate's report>.
- Cost per closed ticket: <`<task>` $<sum of its allocation-log `Cost`
  rows>, one entry per task the tranche closed, written at the close>.

## Scope

- At opening: <task ids>.
- Joined: <task id>, <date>, `part-of` <tranche item>.
- Writes an ignored directory: <task id>: <directory>, <linked into the
  worktree | leased in the main checkout>; no line when no task does.

## Allocation log

| Date | Cycle | Task | Attempt | Event | Model, effort | Calls | Tokens in / write / read / out | Cost | Verif. | Grant, justification |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

<An attempt row's `Calls`, `Tokens` and `Cost` carry the record's `total`,
the attempt with its descendants. When it launched agents of its own, its
`Event` cell names their count and cost, and its grant cell the worker's
own calls beside the grant, since a grant budgets the worker's own calls.
An incomplete total is entered as its floor, marked incomplete with the
cause.>

<Session costs, printed at the close by `account_attempt.py --sessions
<run-dir>/leases.md --project <project-dir>`, one row per session the
attempts ran in. Each `Cost` above stays transcript-priced, not scaled.>

| Session | Attempts | Priced | Harness total | Ratio |
| --- | --- | --- | --- | --- |
| <session id> | `<task>` <n>, ... | <`priced_usd`> | <`recorded_usd` \| absent> | <`ratio` \| absent> |

## Previous tranche's session costs

<Written at opening, when the previous tranche's run directory was archived:
the rows `account_attempt.py --sessions
.supervise-implementation/archive/<tranche>/leases.md --project
<project-dir>` prints. The previous record is not edited; a row still absent
stays absent, with no estimate.>

| Session | Attempts | Priced | Harness total | Ratio |
| --- | --- | --- | --- | --- |

## Escalations

<one entry per escalation, in the format below>

## Integrator verdicts

- <date>, <task> attempt <n>: criteria moved <list>; tests <verdict>;
  <merged sha [in <repository>] | unmerged: reason>.
```

A merge in a repository other than the one holding the record names it:
`merged <sha> in <repository>`, by its main checkout's directory name, never
a path. A verdict naming none belongs to the record's own repository.

`Event` is `grant`, `re-grant`, `top-up`, `stall: <diagnosis>`, `escalated
E<n>` or `released`. The execution log stays last, as in every task.
`Date` is the time to the minute with its UTC offset, in the form
`YYYY-MM-DD HH:MM +01:00`, so a gap can be read from the rows that bound it.
The time is read from the clock when the row is written, never estimated or
carried from an earlier row.

The `Running time:` line is the wall time from the opening to the last
integration, less three kinds of stretch, each cited so the gate can re-read
it. Its one reader is the next opening's pool estimate, a rate of work per
ticket, which a stretch with no work in it would shrink:

- **Owner waits**, each the time a question to the owner stood open.
- **Slept intervals.** The line nets out each stretch the host slept
  through, read at the close from the operating system's sleep record over
  the span from the opening to the last integration, not inferred from a gap
  between cycles, which cannot tell a sleeping host from a heartbeat that
  failed while awake. No turn runs while the host sleeps, so the whole slept
  time is excluded, whatever was in flight. The record, by host:
  - Windows: the System log, read with `Get-WinEvent`; Kernel-Power 506
    to 507 on a Modern Standby host, Kernel-Power 42 to
    Power-Troubleshooter 1 on one that sleeps in S3 or hibernates.
  - macOS: the Sleep and Wake lines of `pmset -g log`.
  - Linux: the journal's entries `journalctl -t systemd-sleep` reads,
    matched by their identifier, not by a string, since their wording
    varies with the systemd version.

  Each excluded interval is cited by its start, its end and the command that
  read it. Where the log cannot be read, nothing is excluded and the line
  says so, for the gate: no permission, a log rotated past the opening, or
  no systemd.
- **Awake gaps.** An awake gap is a stretch in which work waited on the
  supervisor and no cycle took it up, from an agent's return, its
  transcript's last timestamp, to the cycle that collected it, or from a
  grant to its launch, with slept intervals and owner waits taken out. The
  cycle's time is its allocation-log row's `Date`. One longer than two
  heartbeat intervals, about an hour, is excluded, cited by its two times,
  and logged as a `stall: awake gap` row in the allocation log, for the
  gate's report. The threshold is derived, not measured: a return should
  wait at most one heartbeat interval, so a gap over two means at least one
  heartbeat failed, and no run has yet measured one.

The session table is filled once, at the close, from one `--sessions` run
over the lease table, so the lease table's columns are a contract the script
reads them by. It finds each attempt's transcript by its agent id, groups the
attempts by session, prices every transcript of each session and reads
Claude Code's own record of that session's cost: `Priced` is its
`priced_usd`, `Harness total` its `recorded_usd` and `Ratio` the one over the
other. The ratio reads a few percent under 1 because the harness bills calls
no transcript holds. A session still running has no record yet, the
supervisor's own included, so its row reads `absent` rather than an estimate;
the supervisor's own row is filled at the next tranche's opening, under
*Previous tranche's session costs* in the new record. A resumed session whose
record repeated itself and missed the span after the resume keeps its ratio
and reads `(resumed)` beside its harness total, so a ratio far above 1 there
is the record's miss, not the table's.
A lease row whose transcript is not found is named on stderr and the run
exits 1; `--json` prints the same rows as JSON.

## Escalation entry

Each entry is decidable on its own: it states the facts the decision needs
and points to the rest, because a worker's transcript ages off disk.

```markdown
### E<n>: <one-line title>

- **Opened:** <date>, cycle <n>; task <id>, attempt <n>.
- **Condition:** <stall unexplained | fix leaves the task | over the
  second stuck attempt | over the per-task cap | draft or gated piece>.
- **Urgency:** <blocking | routine>.
- **Cause:** <as diagnosed>.
- **Options:**
  1. <option> — evidence: <...>; cost: <...>; can be undone: <yes | no>.
  2. <option> — evidence: <...>; cost: <...>; can be undone: <yes | no>.
- **Recommendation:** <option>, because <reason>.
- **Evidence:** allocation-log rows <...>; verdict <...>; commits <...>;
  worktree <path>; agent id <...>.
- **While it waits:** <what is parked, and which tasks wait on it>.
- **Status:** <open | answered | withdrawn>.
- **Answer:** <date>, in the owner's words.
```

A routine entry is one line: `### E<n>: <piece> is <draft | gated>, for the
gate's report`, with its status.
