---
sources:
  - id: ts-eslint-floating
    title: "typescript-eslint: no-floating-promises"
    url: https://typescript-eslint.io/rules/no-floating-promises/
    date: 2026-12-03
  - id: ts-eslint-misused
    title: "typescript-eslint: no-misused-promises"
    url: https://typescript-eslint.io/rules/no-misused-promises/
    date: 2026-12-03
  - id: ts-eslint-return-await
    title: "typescript-eslint: return-await"
    url: https://typescript-eslint.io/rules/return-await/
    date: 2026-12-03
  - id: node-cli-rejections
    title: "Node.js documentation: --unhandled-rejections=mode"
    url: https://nodejs.org/api/cli.html#--unhandled-rejectionsmode
    date: 2026-12-03
  - id: node-process-rejection
    title: "Node.js documentation: process, event unhandledRejection"
    url: https://nodejs.org/api/process.html#event-unhandledrejection
    date: 2026-12-03
  - id: node-events-capture
    title: "Node.js documentation: events, Capture rejections of promises"
    url: https://nodejs.org/api/events.html#capture-rejections-of-promises
    date: 2026-12-03
  - id: node-errors
    title: "Node.js documentation: errors, Error propagation and interception"
    url: https://nodejs.org/api/errors.html#error-propagation-and-interception
    date: 2026-12-03
  - id: express-migrating-5
    title: "Express: Migrating to Express 5, rejected promises"
    url: https://expressjs.com/en/guide/migrating-5.html
    date: 2026-12-03
  - id: express-error-handling
    title: "Express: Error handling"
    url: https://expressjs.com/en/guide/error-handling.html
    date: 2026-12-03
  - id: mdn-async-function
    title: "MDN: async function"
    url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/async_function
    date: 2026-12-03
  - id: mdn-for-each
    title: "MDN: Array.prototype.forEach()"
    url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/forEach
    date: 2026-12-03
  - id: mdn-promise-constructor
    title: "MDN: Promise() constructor"
    url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/Promise
    date: 2026-12-03
  - id: mdn-promise-catch
    title: "MDN: Promise.prototype.catch(), Gotchas when throwing errors"
    url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/catch
    date: 2026-12-03
  - id: mdn-all-settled
    title: "MDN: Promise.allSettled()"
    url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/allSettled
    date: 2026-12-03
  - id: mdn-try-catch
    title: "MDN: try...catch"
    url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/try...catch
    date: 2026-12-03
  - id: mdn-error-cause
    title: "MDN: Error: cause"
    url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/cause
    date: 2026-12-03
  - id: mdn-error-message
    title: "MDN: Error: message"
    url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/message
    date: 2026-12-03
  - id: mdn-json-stringify
    title: "MDN: JSON.stringify()"
    url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON/stringify
    date: 2026-12-03
  - id: eslint-async-executor
    title: "ESLint: no-async-promise-executor"
    url: https://eslint.org/docs/latest/rules/no-async-promise-executor
    date: 2026-12-03
  - id: eslint-unsafe-finally
    title: "ESLint: no-unsafe-finally"
    url: https://eslint.org/docs/latest/rules/no-unsafe-finally
    date: 2026-12-03
  - id: eslint-no-empty
    title: "ESLint: no-empty"
    url: https://eslint.org/docs/latest/rules/no-empty
    date: 2026-12-03
  - id: eslint-preserve-caught-error
    title: "ESLint: preserve-caught-error"
    url: https://eslint.org/docs/latest/rules/preserve-caught-error
    date: 2026-12-03
  - id: google-ts-guide
    title: "Google TypeScript Style Guide: Exceptions"
    url: https://google.github.io/styleguide/tsguide.html
    date: 2026-12-03
  - id: cwe-390
    title: "CWE-390: Detection of Error Condition Without Action"
    url: https://cwe.mitre.org/data/definitions/390.html
    date: 2026-12-03
findings:
  - id: floating-promises-are-unhandled
    claim: >-
      A promise statement is handled by awaiting it, returning it, or giving
      it `.catch` with an argument or `.then` with two; a one-argument
      `.then`, a bare `.finally` and an array of promises passed to no
      combinator are not handled. `void` marks a promise as deliberately not
      awaited and changes nothing at run time, so its rejection is still
      unhandled. Some libraries handle their own promises' rejections, and
      the lint rule can be told which calls are safe.
    confidence: evidenced
    sources: [ts-eslint-floating]
  - id: unhandled-rejection-ends-node
    claim: >-
      When a promise rejects and no handler is attached within a turn of the
      event loop, Node emits `unhandledRejection`, and where nothing listens
      it raises the rejection as an uncaught exception, which ends the
      process; this has been the default since Node 15. The event is for
      detecting and tracking rejections that have not been handled.
    confidence: strong
    sources: [node-cli-rejections, node-process-rejection, node-errors]
  - id: void-callbacks-drop-the-promise
    claim: >-
      The compiler accepts an async function where a callback returning
      `void` is expected, and the promise it returns is then left unhandled,
      as for `forEach`, a DOM event listener or a JSX attribute. Node calls
      async event listeners problematic for this reason, and its
      `captureRejections` option routes their rejections to the emitter's
      error event. `forEach` does not wait for promises.
    confidence: strong
    sources: [ts-eslint-misused, node-events-capture, mdn-for-each]
  - id: express-forwards-rejections-from-5
    claim: >-
      Express 5 made a rejected promise returned by a handler or middleware
      pass to the error handling middleware, as if `next` had been called
      with it; under Express 4 the handler has to catch the error and call
      `next` itself. A rejection Express is not given is unhandled and
      crashes the process.
    confidence: strong
    sources: [express-migrating-5, express-error-handling]
  - id: late-await-leaves-rejection-unhandled
    claim: >-
      An async function's promise chain is built in stages, as each `await`
      is reached. A promise already started joins it only at its own
      `await`, so when it rejects while an earlier one is still awaited the
      rejection is unhandled, even where the caller has a `catch`.
      `Promise.all` joins them in one step and avoids it.
    confidence: evidenced
    sources: [mdn-async-function]
  - id: catch-needs-an-awaited-promise
    claim: >-
      A promise returned from a `try` block without `await` leaves its
      rejection to the caller; awaiting it lets the block's `catch` run.
    confidence: evidenced
    sources: [ts-eslint-return-await]
  - id: executor-errors-reject-only-synchronously
    claim: >-
      An error thrown while a promise's executor runs rejects the promise.
      One thrown by an async executor does not, because the executor's own
      return value is ignored, and one thrown later, in a callback such as a
      timer's, acts as an uncaught error that the promise's `catch` never
      receives.
    confidence: strong
    sources: [mdn-promise-constructor, mdn-promise-catch, eslint-async-executor]
  - id: callback-errors-must-be-read
    claim: >-
      Most asynchronous Node functions that take a callback pass an error as
      its first argument, and one that is set means an error occurred that
      should be handled. A promise wrapping such a function rejects with it.
    confidence: strong
    sources: [node-errors, eslint-async-executor]
  - id: all-settled-reports-failure-as-data
    claim: >-
      `Promise.allSettled` fulfils once every promise has settled, whatever
      the outcomes, and reports a failure only as an entry whose `status` is
      `rejected`, with its `reason`.
    confidence: evidenced
    sources: [mdn-all-settled]
  - id: ignored-errors-need-a-reason
    claim: >-
      It is very rarely correct to do nothing with a caught exception, and
      where it is, a comment explains why. ESLint reports an empty `catch`
      block and accepts one holding any comment. Detecting an error and
      taking no action on it is a catalogued weakness.
    confidence: strong
    sources: [google-ts-guide, eslint-no-empty, cwe-390]
  - id: catch-takes-every-error
    claim: >-
      A `catch` block runs for any exception thrown in its `try` block. To
      silence only the errors that are expected, the block tests which error
      it caught and rethrows the others.
    confidence: evidenced
    sources: [mdn-try-catch]
  - id: finally-control-flow-overrides
    claim: >-
      A `return`, `throw`, `break` or `continue` that leaves a `finally`
      block overrides whatever the `try` or `catch` block was doing,
      including throwing an error.
    confidence: strong
    sources: [mdn-try-catch, eslint-unsafe-finally]
  - id: cause-keeps-the-original
    claim: >-
      An error thrown for a caught one keeps it through the `cause` option,
      so the original stays readable. ESLint reports a built-in error thrown
      in a `catch` without the caught error as its cause, one that copies
      only the message included, and by default skips a `catch` that binds
      no parameter.
    confidence: strong
    sources: [mdn-error-cause, eslint-preserve-caught-error, google-ts-guide]
  - id: error-message-is-not-enumerable
    claim: >-
      An error's `message` and `cause` are not enumerable, and
      `JSON.stringify` visits only enumerable own properties unless the
      value defines `toJSON`, so it leaves both out.
    confidence: strong
    sources: [mdn-error-message, mdn-error-cause, mdn-json-stringify]
---

# TypeScript error handling: findings behind the checks

Researched 2026-12-03, from the language and platform documentation first:
MDN, Node.js and Express. The lint rules of typescript-eslint and ESLint and
Google's TypeScript style guide follow, for what practice treats as a defect.
The pages carry no publication date, so each `date` is the day the page was
read.

Where a check differs from the tool it cites:

- **A `void` before a promise clears nothing.** typescript-eslint accepts it
  by default, and the same page warns that the rejection is still unhandled.
- **A listener for unhandled rejections clears nothing.** typescript-eslint
  allows that a project with one may in some cases do without the rule. Node
  describes the event as a way to detect rejections that were not handled,
  and the failed operation still has no code answering it.
- **A comment on an empty `catch` has to give a reason.** ESLint accepts any
  comment; Google's guide asks for the justification.
- **A promise is reported only where it is shown that it can reject.** The
  lint rules read types alone, and a type does not say whether a function
  handles its own failures.

A confidence of `evidenced` means one page states the claim directly. The
Express finding is `strong` because the framework documents its own change.
That version 4 leaves the rejection to the handler is read from the migration
guide's account of what version 5 changed.

Not covered, and why:

- **A promise used as a condition**, such as an `if` on an async function's
  result. It is a missing `await`, not a lost failure.
- **Throwing a value that is not an `Error`**, or using a caught value as a
  type nothing checked. Both concern the value's type.
- **An error both logged and rethrown.** It is reported twice, not lost.
- **An `EventEmitter` or a stream with no `error` listener.** It is neither a
  promise nor a caught error.
- **An assertion left unawaited in a test**, which is a defect of the test.
