---
sources:
  - id: go-errors-pkg
    title: "Go standard library: package errors, go1.27.4"
    url: https://pkg.go.dev/errors
    date: 2026-11-23
  - id: go-fmt-errorf
    title: "Go standard library: package fmt, func Errorf, go1.27.4"
    url: https://pkg.go.dev/fmt#Errorf
    date: 2026-11-23
  - id: go-blog-errors-1-13
    title: "The Go Blog: Working with Errors in Go 1.13 (Damien Neil, Jonathan Amsterdam, 2019-10-17)"
    url: https://go.dev/blog/go1.13-errors
    date: 2026-11-23
  - id: go-effective-go
    title: "Effective Go: Errors, Panic and Recover"
    url: https://go.dev/doc/effective_go
    date: 2026-11-30
  - id: go-spec-panics
    title: "The Go Programming Language Specification: Handling panics"
    url: https://go.dev/ref/spec#Handling_panics
    date: 2026-11-23
  - id: go-faq-nil-error
    title: "Go FAQ: Why is my nil error value not equal to nil?"
    url: https://go.dev/doc/faq#nil_error
    date: 2026-11-23
  - id: go-wiki-code-review
    title: "Go Wiki: Go Code Review Comments"
    url: https://go.dev/wiki/CodeReviewComments
    date: 2026-11-30
  - id: google-go-best-practices
    title: "Google Go Style Guide: Best Practices, Error handling"
    url: https://google.github.io/styleguide/go/best-practices#error-handling
    date: 2026-11-30
  - id: google-go-decisions
    title: "Google Go Style Guide: Style Decisions, Handle errors and In-band errors"
    url: https://google.github.io/styleguide/go/decisions#handle-errors
    date: 2026-11-30
  - id: uber-go-style-guide
    title: "Uber Go Style Guide: Handle Errors Once"
    url: https://github.com/uber-go/guide/blob/master/style.md#handle-errors-once
    date: 2026-11-30
  - id: go-stdlib-http-handlers
    title: "Go standard library source, go1.27.4: net/http and expvar handlers"
    url: https://github.com/golang/go/tree/go1.27.4/src/net/http
    date: 2026-11-30
  - id: go-http-handler
    title: "Go standard library: package net/http, type Handler, go1.27.4"
    url: https://pkg.go.dev/net/http#Handler
    date: 2026-11-30
  - id: go-fmt-pkg
    title: "Go standard library: package fmt, package documentation, go1.27.4"
    url: https://pkg.go.dev/fmt
    date: 2026-11-30
  - id: go-stdlib-net
    title: "Go standard library source at 7928542: package net, Conn and TCPConn"
    url: https://github.com/golang/go/tree/7928542/src/net
    date: 2026-11-30
  - id: x-crypto-ssh-tcpip
    title: "golang.org/x/crypto source at 4dc4fb5: ssh forwarded-channel connection"
    url: https://github.com/golang/crypto/blob/4dc4fb5/ssh/tcpip.go
    date: 2026-11-30
  - id: go-net-rpc
    title: "Go standard library: package net/rpc, type ServerError, go1.27.4"
    url: https://pkg.go.dev/net/rpc
    date: 2026-11-30
  - id: go-issue-49172
    title: "golang/go#49172: proposal errors.Like, declined (jba, neild, 2021)"
    url: https://github.com/golang/go/issues/49172
    date: 2026-11-30
  - id: tozd-go-errors-format
    title: "tozd/go-errors source at 4ab2a85: format.go, isForeignFormatter"
    url: https://github.com/tozd/go-errors/blob/4ab2a85/format.go
    date: 2026-11-30
  - id: errcheck
    title: "errcheck (kisielk/errcheck), README"
    url: https://github.com/kisielk/errcheck
    date: 2026-11-23
  - id: codeql-writable-file-close
    title: "CodeQL query help for Go: Writable file handle closed without error handling"
    url: https://codeql.github.com/codeql-query-help/go/go-unhandled-writable-file-close/
    date: 2026-11-27
  - id: golangci-lint-exclusion-presets
    title: "golangci-lint: False Positives, exclusion presets"
    url: https://golangci-lint.run/docs/linters/false-positives/
    date: 2026-11-30
  - id: go-vet
    title: "Go command documentation: cmd/vet, go1.27.4"
    url: https://pkg.go.dev/cmd/vet
    date: 2026-11-23
  - id: vet-errorsas
    title: "golang.org/x/tools analyzer errorsas, v0.53.0"
    url: https://pkg.go.dev/golang.org/x/tools/go/analysis/passes/errorsas
    date: 2026-11-23
  - id: vet-printf
    title: "golang.org/x/tools analyzer printf, v0.53.0"
    url: https://pkg.go.dev/golang.org/x/tools/go/analysis/passes/printf
    date: 2026-11-23
  - id: vet-httpresponse
    title: "golang.org/x/tools analyzer httpresponse, v0.53.0"
    url: https://pkg.go.dev/golang.org/x/tools/go/analysis/passes/httpresponse
    date: 2026-11-23
  - id: vet-unusedresult
    title: "golang.org/x/tools analyzer unusedresult, v0.53.0"
    url: https://pkg.go.dev/golang.org/x/tools/go/analysis/passes/unusedresult
    date: 2026-11-23
findings:
  - id: errors-are-checked
    claim: >-
      A returned error is handled, returned or, in a truly exceptional case,
      turned into a panic, and is not discarded by assigning it to `_`.
      `errcheck` reports a call whose error result is neither assigned nor
      explicitly discarded, and with `-blank` one assigned to `_`, skipping
      a built-in list of standard library calls documented never to fail,
      and `fmt` by default. Practice splits a discarded `Close` by
      direction: CodeQL's close query is scoped to file handles opened for
      writing, while golangci-lint's `std-error-handling` exclusion preset
      excludes every `Close`. The same preset also excludes `errcheck`'s
      reports for calls on `os.Stdout` and `os.Stderr`, the outputs an
      error report is written to, whose own failure has nowhere further to
      be reported. Go's own HTTP handlers discard the error of a write to
      the response they serve, in `serveContent`'s `io.CopyN` at
      `net/http/fs.go:431`, `TimeoutHandler`'s buffered body at
      `net/http/server.go:4098`, `pprof`'s `Symbol` at
      `net/http/pprof/pprof.go:239` and `expvar`'s handler at
      `expvar/expvar.go:360`, all at go1.27.4, and the same preset excludes
      every `Flush` as it does every `Close`. The Google Go style guide's
      *Handle errors* decision asks that a deliberately ignored error carry
      a comment explaining why ignoring it is safe. A cleanup discarded on
      a path that already returns, logs or passes on another error leaves
      no failure unnoticed, since that path reports one, which is the
      check's own rationale and needs no further source. `net.Conn`'s
      `Close` may or may not block until buffered data is sent, and
      `TCPConn.SetLinger`'s default has the operating system finish
      sending in the background, at `net/net.go:135` and
      `net/tcpsock.go:208`, so a connection's `Close` reports no failure of
      data a `Write` already accepted. The standard library's connections
      fail `SetDeadline` only on an invalid or closed descriptor, at
      `net/net.go:248`, after which the next `Read` or `Write` fails too,
      while `golang.org/x/crypto`'s SSH forwarded-channel connection fails
      every deadline call, at `ssh/tcpip.go:545`, so a discarded deadline
      error on a connection of unknown type can leave its I/O without a
      timeout.
    confidence: strong
    sources: [go-wiki-code-review, errcheck, codeql-writable-file-close,
      golangci-lint-exclusion-presets, google-go-decisions,
      go-stdlib-http-handlers, go-stdlib-net, x-crypto-ssh-tcpip]
  - id: constructed-errors-are-used
    claim: >-
      `fmt.Errorf` and `errors.New` return a value and have no side effect,
      so discarding the result is always a mistake; `go vet`'s
      `unusedresult` analyzer reports it for both by default.
    confidence: evidenced
    sources: [vet-unusedresult, go-vet]
  - id: is-walks-the-chain
    claim: >-
      `==` against a sentinel error matches only an unwrapped error, while
      `errors.Is` matches the target anywhere in the error's tree and is to
      be used in preference to equality; a function documented to return an
      error wrapping a sentinel leaves callers to check it with `errors.Is`.
    confidence: strong
    sources: [go-errors-pkg, go-blog-errors-1-13, google-go-best-practices]
  - id: as-walks-the-chain
    claim: >-
      A type assertion or type switch on an error checks only the outermost
      error, while `errors.As`, and from Go 1.26 `errors.AsType`, finds the
      first error of the type in the chain; the errors package prefers them
      to a direct type assertion. Effective Go's type assertion example
      predates wrapping. An author may test a value's own formatter
      without unwrapping and say why in a comment, as `tozd/go-errors`
      does in `isForeignFormatter`, whose comment gives `fmt.Formatter`'s
      not working with wrapping as the reason.
    confidence: strong
    sources: [go-errors-pkg, go-blog-errors-1-13, go-effective-go,
      tozd-go-errors-format]
  - id: as-target-must-be-pointer
    claim: >-
      `errors.As` panics unless its target is a non-nil pointer to a type
      implementing `error` or to an interface type; `go vet`'s `errorsas`
      analyzer reports a target that is not, and a `*error` target.
    confidence: strong
    sources: [go-errors-pkg, vet-errorsas, go-vet]
  - id: wrap-verb-decides-inspection
    claim: >-
      `%w` in `fmt.Errorf` makes the result unwrap to its operand, so
      `errors.Is` and `errors.As` see it, while `%v` keeps only the text.
      The choice is whether callers get programmatic access: wrap with `%w`
      when callers should inspect the cause, and use `%v` to keep an
      implementation detail or a system boundary out of the API, since
      wrapping makes the wrapped error part of the API.
    confidence: strong
    sources: [go-blog-errors-1-13, google-go-best-practices, go-fmt-errorf]
  - id: wrap-verb-rules
    claim: >-
      `%w` is supported only by `fmt.Errorf` and functions that wrap it, and
      its operand must implement `error`; `go vet`'s `printf` analyzer
      reports `%w` in a `Printf`-like call, and, in files at Go 1.27 or
      later, a `%w` operand that is a pointer to an error type rather than
      the error type, which defeats `errors.Is`.
    confidence: strong
    sources: [go-fmt-errorf, vet-printf]
  - id: errors-not-matched-by-text
    claim: >-
      Callers should not tell errors apart by matching their string form;
      information a caller needs programmatically belongs in a sentinel or
      a structured error type, checked with `errors.Is` or `errors.As`.
      The Go team calls comparing error strings a last resort, for when
      other classification fails, as it does where an error arrives as text
      alone: `net/rpc` passes a remote error back as a bare string.
    confidence: evidenced
    sources: [google-go-best-practices, go-net-rpc, go-issue-49172]
  - id: typed-nil-is-not-nil-error
    claim: >-
      An interface value is nil only when both its type and value are unset,
      so a nil pointer of a concrete error type returned as `error` is a
      non-nil error and the caller sees a failure that did not happen; a
      function returns an explicit `nil`, and declares `error` rather than a
      concrete type as its result.
    confidence: evidenced
    sources: [go-faq-nil-error]
  - id: check-error-before-using-result
    claim: >-
      The result returned beside an error is not valid until the error is
      checked; `go vet`'s `httpresponse` analyzer reports the common case,
      deferring `resp.Body.Close()` before the error check, as a latent nil
      dereference.
    confidence: evidenced
    sources: [vet-httpresponse, go-vet]
  - id: panic-is-not-error-handling
    claim: >-
      Ordinary error handling uses `error` results, not `panic`, and real
      library functions avoid it. A panic is acceptable to report API
      misuse, to mark unreachable code, during package initialization or in
      a `Must` function, and inside a package whose public API recovers it
      and returns an error. Terminating the program is also right when its
      own internal state has become unrecoverable and it cannot continue,
      as on a failure to read or persist state it cannot run without; a
      transient failure, or one a caller can work around, is still
      returned.
    confidence: strong
    sources: [go-effective-go, go-wiki-code-review, google-go-best-practices]
  - id: recover-keeps-panics-inside-and-re-panics
    claim: >-
      A package that panics internally converts the panic into an error at
      its public API and re-panics any value that is not its own panic type;
      recovering every panic to avoid a crash is advised against, because
      the program's state may be corrupted.
    confidence: strong
    sources: [go-effective-go, google-go-best-practices]
  - id: per-request-and-print-recovery
    claim: >-
      If an `http.Handler`'s `ServeHTTP` panics, the `net/http` server
      assumes the effect was isolated to the active request, recovers it,
      logs a stack trace to its error log and closes the connection or
      resets the stream; a handler panics with `http.ErrAbortHandler` to
      abort a response with nothing logged. Effective Go names shutting down
      a failing goroutine inside a server, without killing the others, as
      one application of `recover`. Package `fmt`'s print routines catch a
      panic from an `Error` or `String` method they call and print it
      decorated as `PANIC=` with the value, or `<nil>` for a nil receiver.
      The Google guide calls `net/http`'s recovery of handler panics a
      historical mistake and tells servers to avoid it.
    confidence: evidenced
    sources:
      - go-http-handler
      - go-effective-go
      - go-fmt-pkg
      - google-go-best-practices
  - id: recover-only-in-deferred-call
    claim: >-
      `recover` returns nil unless the goroutine is panicking and it is
      called directly by a deferred function; called anywhere else,
      including from a helper the deferred function calls, it stops nothing.
    confidence: strong
    sources: [go-spec-panics, go-effective-go]
  - id: do-not-log-and-return
    claim: >-
      A function that returns an error should not also log it, leaving the
      caller to decide; logging and returning produces duplicate log lines
      for one failure. Neither source names an exception for context the
      log adds: that context belongs in the returned error.
    confidence: evidenced
    sources: [google-go-best-practices, uber-go-style-guide]
  - id: no-in-band-errors
    claim: >-
      A function should not signal an error or a missing result with an
      in-band value such as `-1`, `""` or `nil`, which callers forget to
      check, but return an extra `error` or `ok` result. The source names
      the standard library's `strings` package, whose in-band values
      simplify string code, as an accepted trade-off against that general
      rule. Both sources show the harm as a caller that does not check the
      value, which passes it on as real data.
    confidence: evidenced
    sources: [go-wiki-code-review, google-go-decisions]
  - id: error-types-expose-their-cause
    claim: >-
      A custom error type that holds an underlying error exposes it to
      `errors.Is` and `errors.As` by implementing `Unwrap`, which builds the
      chain they walk; without it the cause is invisible to them.
    confidence: evidenced
    sources: [go-blog-errors-1-13, go-errors-pkg]
---

# Research: Go error handling

The findings above were read from the Go project's own documentation, the
errors and fmt packages, the specification, the FAQ, Effective Go, the Go
1.13 errors post and the Code Review Comments wiki, from the Google Go style
guide's error handling section, from the `errcheck` README and from four
`go vet` analyzers at golang.org/x/tools v0.53.0, first read on 2026-11-23
against Go 1.27.4. Each entry under `sources` is dated by the latest reading
a claim was drawn from, at the version or commit its title names where it
names one: a source added since by the reading that added it, and a source
read again for a later finding by that reading. A finding is `strong`
where the language's documentation and an independent source agree, or a
specification states it, and `evidenced` where one source states it
directly.

## Reading, not running

`errcheck` and `go vet` carry several of these checks mechanically:
`errorsas`, `printf`, `httpresponse` and `unusedresult`. This module runs
none of them, because it serves the static phase: each check is applied by
reading the code, and a linter is a check's reference, never its mechanism.
The checks read production code, files not ending in `_test.go`; test code
is read by the Go testing module, which checks error comparisons in tests
itself. Test-support code among those files, a file importing `testing` or
one of a nested module only tests use, is reported and marked in each
finding's evidence, not exempted, after the path-based *Test* label of
GitHub code scanning
([About code scanning alerts](https://docs.github.com/en/code-security/code-scanning/managing-code-scanning-alerts/about-code-scanning-alerts),
read 2026-11-30). For a diff, a finding is in the changed lines, while the
function a call resolves to, a sentinel's declaration or a caller that
inspects an error is read where it lives, inside or outside the diff.

Two checks rest on the version of Go a package is built with, read from the
`go` line of the `go.mod` that holds it: equality against a sentinel and a
type assertion on an error are defects only where `errors.Is` and
`errors.As` exist, from Go 1.13. `errors.AsType`, from Go 1.26, is named as
an alternative and decides nothing. `go vet` reports a pointer `%w` operand
only in files at Go 1.27 or later, but the defect that operand causes does
not depend on the version, so that check reads none.

## Choosing between `%w` and `%v`

The Go 1.13 post and the Google guide agree that neither verb is the
default: `%w` makes the wrapped error part of the API, and `%v` is right at
a system boundary or for an implementation detail. A reading cannot tell
from one `fmt.Errorf` which the author meant, so the check on this finding
reports only the case with a visible consequence: a `%v` wrap whose cause a
caller then inspects with `errors.Is` or `errors.As`, which can never match.
Wrapping an implementation detail with `%w` is left out, because whether
the detail is meant to be API is the author's decision.

## In-band values every caller tests

Both sources report the in-band shape whether or not a doc comment explains
the value, so the check departs from them by the lab's judgement, not a
source's: a value whose doc comment says what it means, and that every
caller in the repository, at least one, tests before using it, is exempt,
while a caller using the value unchecked is evidence on its own, documented
or not, and overrides the `Index` exemption too. A real-code reading of
2026-11-30 found the shape-only rule reported three documented values every
caller tested, in `labstack/echo` and one private project, and missed two
undocumented `-1` positions in `hashicorp/raft` that every caller used as a
slice index unchecked, so a miss panics.

## Recovering per request and around formatting

The sources split on recovery at a request boundary: the `net/http`
`Handler` contract and Effective Go's server example recover per request or
per goroutine, and the Google guide, which this module otherwise follows,
calls the standard server's recovery a historical mistake. The module
follows the Google guide except under `net/http`. There a handler or
middleware that recovers per request causes nothing the guide warns of,
since the server would recover the same panic per request anyway, so such a
recover is exempt when it fails only that request, keeps the stack and
re-panics `http.ErrAbortHandler`, the sentinel the server treats as an
abort. A worker loop's recover outside `net/http`, Effective Go's
`safelyDo` included, is what keeps a process alive after a panic, so it
stays reported. A recover guarding only a call into a caller-supplied
`Error` or `String` method is exempt on `fmt`'s own example, when it
reports the panic in the output or the error: the method belongs to the
caller, and nothing is hidden. A real-code reading of 2026-11-30 judged a
per-request recovery middleware in `labstack/echo` and two formatter guards
in `uber-go/zap` false positives under the earlier, end-the-process rule.

## What this does not cover

Each of these was considered and left out, for the reason given.

- **Error string form**, lowercase and without trailing punctuation, as the
  Code Review Comments and Effective Go advise. A style rule: a capitalised
  message misbehaves nowhere, so there is no defect a finding could be
  verified against.
- **Messages that repeat the cause or say only "failed to"**, and where
  `%w` sits in the message. Readability advice from the Google guide.
- **Indented error flow.** Layout advice with no defect behind it.
- **`errors.Join` and multiple `%w` operands.** Both are valid since Go
  1.20; no source names a misuse a reading could verify.
- **Returning `errors.ErrUnsupported` unwrapped.** The errors package
  advises wrapping it, but no source names a failure that follows.
- **`log.Fatal` against `log.Exit` at initialization.** Specific to the
  Google logging library.
- **Errors lost from goroutines**, and `errgroup` as the pattern that
  carries them back. A concurrency module reads goroutines and channels.
- **Error checks inside tests.** The Go testing module reads them.
