---
sources:
  - id: py-tutorial-errors
    title: "Python tutorial: Errors and Exceptions"
    url: https://docs.python.org/3/tutorial/errors.html
    date: 2026-12-03
  - id: py-exceptions
    title: "Python documentation: Built-in Exceptions"
    url: https://docs.python.org/3/library/exceptions.html
    date: 2026-12-03
  - id: py-try-statement
    title: "Python language reference: The try statement"
    url: https://docs.python.org/3/reference/compound_stmts.html#the-try-statement
    date: 2026-12-03
  - id: py-contextlib
    title: "Python documentation: contextlib.suppress"
    url: https://docs.python.org/3/library/contextlib.html#contextlib.suppress
    date: 2026-12-03
  - id: py-asyncio-task
    title: "Python documentation: Coroutines and tasks"
    url: https://docs.python.org/3/library/asyncio-task.html
    date: 2026-12-03
  - id: py-futures
    title: "Python documentation: concurrent.futures"
    url: https://docs.python.org/3/library/concurrent.futures.html
    date: 2026-12-03
  - id: py-logging
    title: "Python documentation: logging"
    url: https://docs.python.org/3/library/logging.html
    date: 2026-12-03
  - id: py-subprocess
    title: "Python documentation: subprocess"
    url: https://docs.python.org/3/library/subprocess.html
    date: 2026-12-03
  - id: py-asyncio-subprocess
    title: "Python documentation: asyncio subprocesses"
    url: https://docs.python.org/3/library/asyncio-subprocess.html
    date: 2026-12-03
  - id: py-os-system
    title: "Python documentation: os.system"
    url: https://docs.python.org/3/library/os.html#os.system
    date: 2026-12-03
  - id: cpython-subprocess
    title: "CPython 3.14.0 source: Lib/subprocess.py"
    url: https://raw.githubusercontent.com/python/cpython/v3.14.0/Lib/subprocess.py
    date: 2026-12-03
  - id: pep-765
    title: "PEP 765: Disallow return/break/continue that exit a finally block"
    url: https://peps.python.org/pep-0765/
    date: 2024-11-15
  - id: posix-shell
    title: "POSIX.1-2024: Shell Command Language"
    url: https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html
    date: 2026-12-03
  - id: google-py-guide
    title: "Google Python Style Guide: Exceptions"
    url: https://google.github.io/styleguide/pyguide.html#24-exceptions
    date: 2026-12-03
  - id: ruff-try-except-pass
    title: "Ruff: try-except-pass"
    url: https://docs.astral.sh/ruff/rules/try-except-pass/
    date: 2026-12-03
  - id: ruff-blind-except
    title: "Ruff: blind-except"
    url: https://docs.astral.sh/ruff/rules/blind-except/
    date: 2026-12-03
  - id: ruff-error-instead
    title: "Ruff: error-instead-of-exception"
    url: https://docs.astral.sh/ruff/rules/error-instead-of-exception/
    date: 2026-12-03
  - id: ruff-run-check
    title: "Ruff: subprocess-run-without-check"
    url: https://docs.astral.sh/ruff/rules/subprocess-run-without-check/
    date: 2026-12-03
  - id: pylint-except-order
    title: "Pylint: bad-except-order"
    url: https://pylint.readthedocs.io/en/stable/user_guide/messages/error/bad-except-order.html
    date: 2026-12-03
findings:
  - id: suppression-is-for-known-errors
    claim: >-
      Suppressing an exception completely is for very specific errors where
      carrying on silently is known to be right, such as a missing file when
      removing it. Google's guide accepts a catch-all only where it raises
      the exception again or records it at an isolation point, and Ruff
      reports a handler that only passes, recommending a log.
    confidence: strong
    sources: [py-contextlib, google-py-guide, ruff-try-except-pass]
  - id: broad-clauses-catch-the-unexpected
    claim: >-
      `Exception` catches almost everything. Good practice is to name the
      exceptions meant to be handled, as specifically as possible, and let
      unexpected ones propagate. Ruff reports a clause catching `Exception`
      unless it raises it again or logs it with its traceback.
    confidence: strong
    sources: [py-tutorial-errors, google-py-guide, ruff-blind-except]
  - id: try-bodies-hold-the-guarded-call
    claim: >-
      The more code a `try` body holds, the likelier it is that a line not
      expected to raise does. Moving code into the `else` clause avoids
      catching an exception that the guarded code did not raise.
    confidence: strong
    sources: [py-tutorial-errors, google-py-guide]
  - id: first-matching-clause-runs
    claim: >-
      The `except` clauses are tried in order and the first that matches
      runs. A clause matches its class and every class derived from it, so a
      derived class listed after its base is never reached.
    confidence: strong
    sources: [py-try-statement, py-tutorial-errors, pylint-except-order]
  - id: exit-exceptions-should-propagate
    claim: >-
      `KeyboardInterrupt` and `SystemExit` derive from `BaseException` and
      not `Exception`, so that code catching `Exception` does not stop the
      interpreter from exiting. A bare `except:` matches any exception.
      Exceptions outside `Exception` mean that the program should end, and
      are not typically handled.
    confidence: strong
    sources: [py-exceptions, py-tutorial-errors, py-try-statement]
  - id: cancellation-should-propagate
    claim: >-
      A coroutine that catches `asyncio.CancelledError` should generally
      raise it again once its clean-up is done. `TaskGroup` and `timeout`
      use cancellation internally and may misbehave if it is swallowed; code
      that does mean to suppress it also has to call `uncancel`. The
      documentation's own example catches it when awaiting a task it has
      just cancelled.
    confidence: evidenced
    sources: [py-asyncio-task]
  - id: finally-control-flow-discards
    claim: >-
      A `return`, `break` or `continue` that leaves a `finally` block
      discards the exception being raised. An exception raised there instead
      keeps the first as its context. From Python 3.14 the compiler warns of
      the three statements, though not inside a nested function, nor for a
      loop within the block.
    confidence: strong
    sources: [py-try-statement, py-tutorial-errors, pep-765]
  - id: executors-hold-exceptions
    claim: >-
      An exception raised by a call given to an executor surfaces only when
      its result is asked for: from a future's `result` or `exception`, or
      as `map`'s iterator reaches that value.
    confidence: evidenced
    sources: [py-futures]
  - id: gather-returns-exceptions-as-results
    claim: >-
      With `return_exceptions=True`, `asyncio.gather` treats an exception as
      a successful result and puts it in the list it returns.
    confidence: evidenced
    sources: [py-asyncio-task]
  - id: context-is-kept-unless-suppressed
    claim: >-
      An exception raised while another is being handled keeps it as its
      context, and the traceback shows both. `from None` hides the first
      from the traceback. One raised after the `except` clause has ended has
      no such context, and the name the clause bound is cleared by then.
    confidence: strong
    sources: [py-exceptions, py-tutorial-errors, py-try-statement]
  - id: exit-prints-no-traceback
    claim: >-
      When `SystemExit`, which `sys.exit` raises, is not handled, the
      interpreter exits and prints no traceback.
    confidence: evidenced
    sources: [py-exceptions]
  - id: exception-text-can-be-empty
    claim: >-
      `str` of an exception gives its arguments, or an empty string where it
      has none, and not its type. `logger.exception`, or a call given
      `exc_info`, adds the exception's type and traceback to the record.
    confidence: strong
    sources: [py-exceptions, py-logging, ruff-error-instead]
  - id: commands-do-not-raise-by-default
    claim: >-
      `subprocess.run` raises for a non-zero exit status only with
      `check=True`. `subprocess.call` and `os.system` return the status, and
      a `Popen` or asyncio process keeps it in `returncode`, so each leaves
      the test to the caller.
    confidence: strong
    sources: [py-subprocess, py-asyncio-subprocess, py-os-system, ruff-run-check]
  - id: shell-status-is-the-last-command
    claim: >-
      A shell pipeline's exit status is its last command's unless `pipefail`
      is set, and a sequential list's is that of the last pipeline run.
      `set -e` ignores a failure inside a pipeline and stops at one between
      commands. With `shell=True`, the status Python reads is the shell's.
    confidence: strong
    sources: [posix-shell, py-subprocess]
  - id: command-errors-carry-output-as-data
    claim: >-
      `CalledProcessError` holds captured output in its `output`, `stdout`
      and `stderr` attributes. Its text gives only the command and its exit
      status or signal.
    confidence: strong
    sources: [py-subprocess, cpython-subprocess]
---

# Python error handling: findings behind the checks

Researched 2026-12-03, from the language's own documentation first: the
tutorial, the language reference and the standard library's pages, then POSIX
for what a shell's exit status means. The rules of Ruff and Pylint and Google's
Python style guide follow, for what practice treats as a defect. Except for
PEP 765, each `date` is the day the page was read.

Where a check differs from the tool or page it cites:

- **A `raise` with no `from` is not reported.** Ruff asks for `from` on every
  `raise` in a handler. Python already keeps the caught exception as context
  and prints it, so nothing is lost. What is reported is a replacement that
  hides it.
- **`check=False` clears nothing.** Ruff accepts it as a statement that
  failure is to be ignored. It does not say why ignoring it is safe, so a
  comment has to.
- **A specific exception can still be swallowed.** Ruff's rule against a
  handler that only passes is about clauses catching everything. The check
  asks instead whether the failure could have been expected and left nothing
  undone.
- **The Python documentation's own pipeline examples read one status.** They
  show how to join two processes, and the output of the last is what the
  example is after. The check reports one only where the earlier command's
  failure spoils the result.
- **A coroutine that returns on cancellation is reported**, even one that only
  ends its own task. The documentation says the exception should generally be
  raised again, and describes no exception for that case.

A confidence of `evidenced` means one page states the claim directly. The
finding on an exception's context is read from two statements: the context is
set while another exception is being handled, and the handler's name is
cleared when its clause ends.

Not covered, and why:

- **`assert` used to validate input.** It is removed when Python runs
  optimised, which is a missing check and not a lost failure.
- **An exception both logged and raised again.** It is reported twice, not
  lost.
- **An asyncio task never awaited.** The event loop logs its exception, though
  late.
- **A command run with no timeout.** It hangs, which is not a failure that
  went unnoticed.
- **A shell on Windows.** The sources read cover the POSIX shell's exit status
  only.
- **What a test expects to be raised**, which is a defect of the test.
