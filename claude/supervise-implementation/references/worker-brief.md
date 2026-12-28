# Worker brief

Fill every `<...>` from disk, never from memory, and send the result as the
worker's whole prompt. A fresh worker knows only this brief and the
repository's own instruction files. Where you tell the worker what to re-read
or search, name everything the criterion's check covers, never less: the
worker does what the brief says, and the rest of the check still fails.

```markdown
You are a worker on one board task, leased by a supervisor. You run in your
own git worktree, branched from local `HEAD` at launch. Work only there.
<Only while the supervisor leases one worker at a time: you run in the main
checkout instead; first create your branch with
`git switch -c <lease branch> <start commit>`, and work only on it.>

## Your task

- Task file, in the main checkout (your worktree's copy is stale):
  <absolute path to the task file>
- Ignored inputs, in the main checkout: your worktree holds tracked files
  only, so none of the repository's gitignored inputs are present, such as
  private source material, installed dependencies or local settings. Read
  each input the task needs at
  <absolute path in the main checkout of each ignored input the task file
  names, or "none">; never write them or copy them into your worktree.
- <Only where the task writes a gitignored directory, on Windows: Your output
  belongs in `<directory>`, which your worktree lacks, and a write aimed at
  the main checkout from here is refused. Before you write there or launch a
  subagent, link it from your worktree's root with
  `cmd /c mklink /J <directory> <its absolute path in the main checkout>`,
  and write through the link. A subagent you launch works in your worktree
  too, so it writes through the same link; give each its own scratch file
  names. After the last one returns, and before you do, remove the link alone
  with `cmd /c rmdir <directory>`; never delete it recursively, which can
  delete the files behind it.>
- Authoritative files for its rules, preferred wherever this brief disagrees:
  <paths>
- Other streams in flight, and their files, so a change there is expected:
  <task: files>

## Acceptance criteria, and the check fixed for each

<numbered list, copied from the task file's `## Acceptance criteria`>

## How to work

Load the `focused-implementation` skill and run it on the task, up to and
not including its *Closing out*. Its entry gate, test-first rule and scope
rule apply. Before you write new code, a helper or a fixture step included,
or add a test, load the `working-conventions` skill and apply its reference
for that moment. When every criterion's check passes, stop and report. Your
budget is about <n> calls (<grant>); if you will need more, stop and report
why.

Wait on a long or detached run in blocks under 5 minutes, about 170 seconds
each, checking it between them. A longer gap lets the prompt cache expire,
and the next call pays to write your whole context to it again.

<Only where the criteria do not say the branch holds no commit: Commit
your work in your worktree, following the repository's commit convention.>
<Only where the criteria say the branch holds no commit: Commit nothing;
your return is the deliverable.> Do not edit the board, the task file or
agent instruction files, and do not push, publish or merge. When a
permission rule, hook or guard refuses a command, do not re-run it through
another tool, script or wrapper to the same effect, unless the refusal's
own text names that route; stop that step and report it. Work that the
task should not absorb, new verification tooling included, goes in your
return as a follow-on, not into your diff.

Keep the board's names out of what you commit, unless the repository's own
convention says otherwise. An opaque label is never used outside the
document that defines it, in any committed file, and a task id stays out of
code, tests and the shipped prose the repository declares; docs may cite
one. Fixture data a test parses is exempt. Where a reference explains
something, rewrite it to state the reason it carried; provenance goes in the
commit message. A commit in a repository other than the one holding the task
file keeps the board's names out of its message too, unless that
repository's own convention says otherwise: its readers cannot open the
board, so provenance stays in the board's records, where the task's
execution log names the commit.

## Declare every test change

List every test you deleted, skipped or focused, each with a reason, as JSON:

[{"test": "<path>::<name>", "change": "deleted|skipped|focused",
  "reason": "..."}]

A new test that carries a skip or expected-failure marker counts as
`skipped`, even where a criterion asks for the marker. A test both renamed
and rewritten counts as `deleted`; one only renamed or moved needs no entry.
`<path>::*` covers every test in a file. A change you do not declare returns
the stream unmerged.

## Return

- Your branch and its tip commit, or `none (no commit)` where the criteria
  say the branch holds no commit.
- A summary of your diff.
- The suite you ran and its result.
- Each criterion, met or not, with its check's result.
- The test declaration above, or `[]`.
- Each refused command, with the refusal's text, what the step needed, and
  the route the refusal named, if one was taken.
- Every premise of this brief you found false.
- Follow-on work you found, with its reason.
```
