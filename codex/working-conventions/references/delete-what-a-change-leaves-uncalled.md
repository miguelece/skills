# Delete what a change leaves with no caller

Applies when a change moves or removes a function's last production caller,
in any project: a call redirected to a new function, a path deleted, or a
wrapper left between a caller and the code that now does the work.

1. **Find the callers by search before deciding.** Grep for the name across
   the code and the tests, and read past generated copies, which are not
   callers. A caller in a test alone is not a production caller.
2. **Treat a public entry point as live.** A command-line flag, an exported
   name another repository may import, or anything a published document
   tells a reader to call is not dead because this repository does not call
   it. Leave it, and say why in the change.
3. **Delete the function in a commit of its own, in the same task.** Nothing
   else goes in that commit, so the history shows the removal on its own and
   a later reader can restore it from version control in one step.
4. **Move its tests, do not drop them.** Where a test of the deleted function
   was the only coverage of a behaviour of the code it called, point that
   test at the code that replaced it, with every assertion kept. Delete only
   the tests that covered nothing else.
5. **When the deletion falls outside the task's scope,** file a ticket for it
   instead, naming the function, its last caller and the change that left it.

## Why

A function nothing calls still reads as live. The next reader takes its name
as part of the design, edits it when the behaviour changes, and keeps its
tests passing, all for code that never runs. Each such function is found
later only by a review that reads the whole file, never by one that reads the
change that orphaned it, because that change shows the new caller and not the
old function it left behind. Deleting it in the change that orphaned it costs
one commit, and version control keeps it, so the deletion is cheap to undo.
Moving its tests keeps the coverage the function happened to route, which a
deletion would otherwise lose without anyone deciding to.
