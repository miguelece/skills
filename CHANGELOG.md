# Changelog

Every publish into this repository gets an entry here, newest first. The publish
tool refuses to run when this file has not moved, so the record cannot quietly
stop tracking what shipped.

An entry describing a change in behaviour carries a **Behaviour change.** marker,
so the entries that matter stay findable among the routine ones. That marker is a
judgement made by whoever publishes: nothing checks it, and nothing infers it
from which files changed — a shared resource can change behaviour across many
skills at once, while a rewritten `SKILL.md` can change none.

This is a record of what changed, not a release process. There are no versions
and no tags. Publishes made before this file existed are not backfilled; they are
a dated record in the git history and are left as they are.

## Entries

### 2027-01-01 — software-evaluation (credentials for another service)

- **Behaviour change.** In the Go, Python and TypeScript security defaults
  modules, the check for a sign-in that accepts another application's access
  token starts reporting a server that uses access of its own to get a
  credential another service accepts, such as a GitHub App's installation token,
  and hands it over on a provider's answer without checking which application
  the caller's token was issued to. It counts an endpoint that shows what the
  user may do, such as the `permissions` of GitHub's repository answer, as such
  an answer.
- A signed link to one stored file is not reported. A link to a list, a folder
  or a whole store is.
- **Behaviour change.** It accepts GitHub's `GET /user/installations` as that
  check, where the code requires an entry to be of its own App.

### 2027-01-01 — software-evaluation (sign-ins no other application can use)

- **Behaviour change.** In the Go, Python and TypeScript security defaults
  modules, the check for a sign-in that accepts another application's access
  token stops reporting two kinds of safe sign-in:
  - one that takes only tokens the user makes by hand, told by a prefix the
    provider documents, such as GitHub.com's `ghp_` and `github_pat_`. A prefix
    that also starts an application's tokens, or only calling the value a
    personal access token, is still reported;
  - one whose session gives nothing the caller's own token does not, such as a
    console that only sends the token back to its provider. It is still reported
    where anything kept here opens by the user, email, group, role or tenant the
    provider names.
- **Behaviour change.** Where the token is checked by an API of the product's own
  that issued it, and that API's source is in another repository, the check
  leaves the case unresolved and names the API.

### 2027-01-01 — software-evaluation (access taken from a second token, client-secret answers)

- **Behaviour change.** In the Go, Python and TypeScript security defaults
  modules, the check for a sign-in that accepts another application's access
  token starts reporting:
  - a role, required group or email taken from the answer to an access token
    that nothing ties to the ID token sent beside it. Endpoints that give a
    user's groups, such as Microsoft Graph's `/me/memberOf`, are now read;
  - a role the provider documents as belonging to the access token's own client,
    even where the answer names the same user as the ID token.
- It now says that a path only a setting turns on is judged as if it were on.
- **Behaviour change.** It clears more safe sign-ins, as the JWT checks do:
  - an ID token that came in the server's own token response;
  - an answer that names its client in a claim such as `azp`, or in a response
    header the provider shows;
  - a token got by exchanging one that had itself passed a check;
  - an id the provider documents as the same in both, such as Microsoft Graph's
    `id` and the ID token's `oid`.
- **Behaviour change.** That check and the two JWT checks accept a provider's
  answer signed with this application's own client secret, where no other answer
  is accepted.

### 2027-01-01 — software-evaluation (safe uses of a token, and checks that prove nothing)

- **Behaviour change.** The three JWT checks of the Go, Python and TypeScript
  security defaults modules stop reporting safe uses of a token:
  - a role, tenant or other claim of a token the provider has just accepted,
    where its client was compared or the provider is the application's own login
    service. A field the user can edit is still reported;
  - a token verified without an audience against a key set that signs for one
    application alone, such as a Supabase project's;
  - a key chosen by the header's algorithm from keys each bound to one
    algorithm;
  - in TypeScript, a decode that runs only in the user's own browser, and an
    Amazon Cognito verifier that requires a scope of this service's own API;
  - in Go and Python, a store's signed transaction or a security event with no
    expiry, where the application it names is compared.
- **Behaviour change.** They start reporting checks that prove nothing:
  - an expected audience the request itself brings, or one that is only the
    provider's own API, such as Keycloak's `account`;
  - in Go and TypeScript, code that goes on with a token after the verify
    refused it as expired;
  - a call that checks the signature alone, its payload then trusted:
    python-jose's `jws.verify`, `go-jose`'s `Verify` and `jwx`'s `jws.Verify`;
  - in TypeScript, `@nestjs/jwt` and `passport-jwt` options that turn a check
    off, and an `algorithms` list holding only `none`;
  - another user's session ended on a logout token nobody verified.
- **Behaviour change.** In Go, the algorithm check no longer leaves `go-oidc`
  and Google's `idtoken` unresolved. In Python, `urllib3` below 1.25 is no
  longer read as an unchecked connection.

### 2026-12-31 — software-evaluation (long conditions in files of their own)

- **Behaviour change.** A check in `evaluate-software` can leave a long
  condition to a named part of a file in its module. The skill opens that file
  at the first place in the code that shows a call or request the check
  describes, and hands its path to the subagent that verifies each candidate.
- **Behaviour change.** The three token checks of the Go, Python and TypeScript
  security defaults modules now work this way, each module with a
  `token-rules.md`. A review of code with no token call reads about half the
  words it did; one of code with such a call reads somewhat more. What the
  checks report is meant to be the same.

### 2026-12-31 — software-evaluation (tokens verified with no audience)

- **Behaviour change.** `jwt-claims-not-validated`, in the Go, Python and
  TypeScript security defaults modules, reports a Google ID token verified with
  no expected audience, or with one read from the token itself.
- **Behaviour change.** In TypeScript it reports an `aws-jwt-verify` verifier
  whose client or audience is `null`. In Go it reports a `go-oidc` verifier told
  to skip the expiry or the client, or given a fixed clock.
- **Behaviour change.** A setting that turns a time or audience check off is
  judged by the value the service ships with.
- **Behaviour change.** Go's check reads a JWT library it does not name by its
  source, where that can be read, so some calls it left unresolved are cleared
  and others reported.
- **Behaviour change.** No longer reported, in Go: a back-channel logout token
  whose age is held to 5 minutes, and a Security Event Token, with the expiry
  unchecked. In Python: a DPoP proof whose age is held to 5 minutes.
- **Behaviour change.** Both Python JWT checks read `urllib3`, and Google's
  `google_auth_oauthlib` sign-in flow, as clients that fetch a token.

### 2026-12-31 — ui-design (find-design-references, a new skill)

- **Added.** `find-design-references` opens real designs and hands back a short
  record of what to take from each, why it fits, what it depends on and what to
  leave. It serves four kinds of question: a named style and what it is made of,
  a range of looks for a page, one detail, and how whole sites divide and join
  their pages. For a look, it brings you four to six links and asks for your
  reaction. It never designs, and it copies no pictures or code.
- **Unchanged.** `design-ui`, `polish-ui` and `ui-build-reference`. None of them
  calls it by itself yet: ask for it by name, or name a style in your request.
- **Known limits.** Agents that did not write it used it on seven questions, and
  the text was corrected after each round; the last corrections have not been
  run. No design has been made from one of its records yet.

### 2026-12-31 — software-evaluation (sign-ins that ship off and trust any token)

- **Behaviour change.** `jwt-signature-not-verified`, in the Go, Python and
  TypeScript security defaults modules, reports a sign-in, a kind of access or a
  check of the caller that ships switched off but accepts a token nobody
  verified once it is on. The finding names the setting and the value it ships
  with, and says that the service as shipped is not exposed. The entry below
  says such a case is judged by its setting alone; this ends that.
- **Behaviour change.** The same holds for an optional route or feature that
  grants or takes away something sold, and for a mode that picks another way to
  check the caller.
- **Unchanged.** A setting that openly skips verification, turns authentication
  off, or is for development or tests is still judged by the value it ships
  with.
- **Behaviour change.** The check says which files start a service. A platform's
  own file, such as `serverless.yml`, and a script named for production count. A
  Makefile target counts only where something else runs it or nothing else
  starts the service. A `dev` script, or a compose or process file named for
  development, counts on narrower terms, so a bypass only such a file turns on
  may now go unnamed where it was unresolved.
- **Changed.** A cached key dropped or fetched again, a record verified with its
  own key, and a token the server signed after checking a credential are no
  longer in doubt. Nor is a claim stored only to say who did something, where
  another check lets the request in.
- **Known limits.** A bypass that only a Helm chart or Kubernetes manifest turns
  on passes in silence, and a false author on a record is not reported. The
  text was tried by reading source alone, against no running login service.

### 2026-12-31 — software-evaluation (tokens and receipts nobody verified)

- **Behaviour change.** `jwt-signature-not-verified`, in the Go, Python and
  TypeScript security defaults modules, reports a verify whose key the token or
  the request supplied, as in a header's `x5c`, `jwk`, `jku` or `x5u`, unless
  the code ties that key to one it trusts. A proof that its sender holds a key,
  such as a DPoP proof, passes where something else shows that the request may
  be granted.
- **Behaviour change.** It reports a call of any library whose source or
  documentation, read and quoted, shows that it returns a token's claims without
  checking the signature. `openid-client`'s `TokenSet.claims()`,
  `@nestjs/jwt`'s `JwtService.decode` and python-jose's
  `jws.get_unverified_claims` are now named.
- **Behaviour change.** It counts something sold as a decision, given or taken
  away: paid access, a plan, credits or an enrolment. An app that unlocks a plan
  on a store receipt nobody verified is reported. A receipt kept only as a
  record, or read only to ask the store about it, is not.
- **Behaviour change.** In Go it also reports claims used after a parse that
  failed, as with a `nil` key function or a dropped error, and a key function
  that accepts unsigned tokens.
- **Changed.** `jwt-claims-not-validated` and `jwt-algorithm-not-pinned` leave
  those verifies to the signature check, so each is reported once. A key and an
  algorithm list both taken from the token are still two findings.
- **Known limits.** Broken signature checking behind a setting that ships off is
  still judged by that setting. Whether a sign-in read from Supabase's
  `getSession` on a server is covered may be read either way. The changed text
  was tried by reading source alone, against no running login service, and one
  sentence was put back to its earlier wording after the last reading.

### 2026-12-31 — ui-design (polish-ui, a new skill for a page already decided)

- **Added.** `polish-ui` takes a mock-up or a built page whose design is
  decided. It lists every change on the screen, everything that reacts and
  every part, raises the details a visitor would feel, then looks for faults in
  nine separate ways. It never redesigns. On a built page it hands over decided
  changes and edits no code.
- **Added.** A new critic then compares the page with how it was, not told which
  is newer. What the pass made worse or broke is repaired once, and what stays
  broken is taken out or listed. You get a short list of the known faults to
  choose from.
- **Behaviour change.** `design-ui` offers `polish-ui`, where it is installed,
  once you have seen the finished page and mean to keep it.
- **Changed.** The notes on finish and the craft list are now shared with
  `polish-ui`, and lines that were untrue for some of their readers are
  reworded.
- **Known limits.** On three finished pages compared blind, the owner preferred
  the polished version of two. The third had a new fault, so the repair step was
  rewritten and that page polished again: it was marked ready to ship, with
  neither version preferred. One pass on a page took about two to five hours and
  $20 to $50 at list price, critic included. No page has been polished from
  start to end with the final text.

### 2026-12-30 — software-evaluation (whose token and whose key the JWT checks trust)

- **Behaviour change.** Both JWT checks, `jwt-signature-not-verified` and
  `jwt-claims-not-validated`, in the Go, Python and TypeScript security
  defaults modules judge the access token behind a profile answer more
  strictly. A match on its `aud` alone leaves the sign-in unresolved, where it
  used to pass, and an encrypted answer passes only under a key derived from
  the client secret. They now accept a client named by a token-information
  endpoint or by the answer itself, a call that answers only for this
  application's tokens, and a verified ID token paired with the answer.
- **Behaviour change.** Both checks read a token URL, or a switch that turns
  certificate checks off, from the environment the repository starts the
  service with. A token fetched from an `http://` address found there is
  reported, an internal host included. A loopback address is unresolved.
- **Behaviour change.** Both checks pass a token from the server's own sign-in
  call to a provider's API or to its own, one the server signed itself, and
  one already verified on that path. `access-token-client-not-checked` takes
  the same tokens as the server's own.
- **Behaviour change.** `jwt-signature-not-verified` no longer counts a verify
  whose key the token or the request supplied, unless the code ties that key
  to one it trusts. It judges a decode behind a setting by the value the
  setting ships with, and passes a decode that only refuses a token the
  provider then accepts.
- **Behaviour change.** The Go module reads the v3 releases of
  `golang-jwt/jwt` and `dgrijalva/jwt-go`, in `jwt-algorithm-not-pinned` too.
- **Known limits.** No check reports a verify whose key lookup gives an empty
  key for an unknown key id, or a token fetched for a client the request
  names. The changed text was tried by reading source alone, against no
  running login service.

### 2026-12-30 — software-evaluation (a sign-in from any application's access token)

- **Behaviour change.** The Go, Python and TypeScript security defaults modules
  gain `access-token-client-not-checked`, at `high`. It reports a server that
  signs a user in from the profile an access token fetches, where the caller
  supplies the token and nothing shows it was issued to this application. It
  is silent on a token from the server's own code exchange, on an account
  matched only by an id the provider documents as unique to each application,
  and on an API that only identifies its caller on each request.
- **Behaviour change.** The Go and Python `jwt-claims-not-validated` checks no
  longer leave `go-oidc`'s `Provider.UserInfo` and `mozilla-django-oidc`'s
  `get_userinfo` unresolved. The new check reads them.
- **Behaviour change.** `jwt-signature-not-verified` in the three modules no
  longer reports an access token the server got from its own request to the
  token endpoint over a checked channel, nor one matched by the `at_hash` of a
  verified ID token. One whose client, URL or helper cannot be read is
  unresolved.
- **Behaviour change.** `jwt-claims-not-validated` in the three modules reads
  the same token the same way, asks which client it was fetched for, and no
  longer accepts a cookie signed with a key written in the code.
- **Known limits.** No check reports an API that accepts any application's
  token by asking the profile endpoint on each request, or a sign-in from an ID
  token that only a provider's endpoint checked, with no audience compared.
  The JWT checks still accept a match on an access token's `aud`, which the new
  check leaves unresolved.

### 2026-12-30 — ui-design (gaps in the text, pages the checks misread)

- **Behaviour change.** In `design-ui`, a counted rule broken by colour that
  stands for data is reported with its reason, not repaired. The colour module
  in `ui-build-reference` says when such colour may go past one hue. That part
  is judgement, not a finding, and is marked so.
- **Behaviour change.** `design-ui` can take pictures of a named species, place
  or thing from Wikimedia Commons and iNaturalist, with what each licence asks
  for. It says how to cut a subject out of a linked picture, and to say where a
  picture may not show what its caption names.
- **Behaviour change.** Joining sketches: a borrowed section keeps its ground
  only where that ground was its own, a borrowed picture brings the line that
  explains it, and a part of the leading sketch that moved is listed.
- **Behaviour change.** After a repair that adds or lengthens words, `design-ui`
  looks at the view at 320 pixels wide and on a phone held sideways. For a
  linked typeface it reads the licence and names a fallback.
- **Behaviour change.** `check_page.py` no longer reads a file's name in front
  of a label as title case, a trail beside open text as a card's stripe, or a
  stage held in the window as empty height. A stage that never holds, or that
  is nearly empty, is still reported.
- **Behaviour change.** `photograph_page.py change` takes `--quiet <ms>` for
  something that starts late, and its part-way picture is now half-way between
  the first movement and the last. A repeated `--press`, or a repeated `--waive`
  in `check_page.py`, no longer drops all but the last.
- **Known limits.** No page has been designed with this text. The repaired
  checks were tried on small test pages and on three finished designs.

### 2026-12-29 — software-evaluation (whose token fetched the user; quantum-vulnerable algorithms)

- **Behaviour change.** `jwt-signature-not-verified` and
  `jwt-claims-not-validated` in the Go, Python and TypeScript security defaults
  modules report a signed UserInfo response fetched with an access token the
  request supplied, where nothing compares the client that token was issued to.
  Anyone holding a token for another application of the same provider could sign
  in. The previous entry's exemption hid this. It now covers a response fetched
  with the server's own token, and a token whose source cannot be read is
  unresolved.
- **Behaviour change.** `python-security-defaults/jwt-claims-not-validated`
  names `mozilla-django-oidc`'s own `get_userinfo` as unresolved where the
  request supplies the token, and reports an override that calls `verify_token`
  there with no client compared.
- **Behaviour change.** The Go JWT checks say how to read a TLS switch or an
  endpoint URL that comes from configuration or a discovery document, as the
  Python and TypeScript checks already did. A client the code sets to skip
  certificate checks is reported, whatever else cannot be read.
- **Behaviour change.** Each of the three modules gains
  `quantum-vulnerable-public-key-algorithm`, the first shipped check of
  `kind: inventory`. It lists, as no defect and with no severity, the
  signatures, key pairs and classical key agreement or public-key encryption
  the code uses, one entry per kind of use per file, against the 2030 and 2035
  dates of NIST IR 8547. TLS handshakes, tests and dependencies are left out.
- **Known limits.** A sign-in from a forwarded access token is not reported
  where UserInfo answers in plain JSON, since no JWT is decoded. An access
  token from the server's own code exchange, decoded unverified for its roles
  or scopes, is still reported by the signature check.

### 2026-12-29 — ui-design (changes that feel instant, changes people miss)

- **Behaviour change.** `ui-build-reference` no longer says never to animate
  what the keyboard starts. The result shows at once, and anything that softens
  the change is over within about 100 ms. This now matches `design-ui`. The
  sources disagree on it, and the motion module says so.
- **Behaviour change.** `design-ui` gives at least a mark to a change away from
  where the person is looking, as well as to one they did not cause. It names
  its source, which is an author's advice.
- **Known limits.** No page has been designed with either.

### 2026-12-29 — ui-design (long pages, movement designed first, sharper critique)

- **Behaviour change.** `design-ui` composes a page that argues or explains
  from an outline of points, then sketches the whole page three ways. You can
  mix the three by section. A tool or a short page still starts from one opening
  screen.
- **Behaviour change.** *Frame* asks more: what the page has to communicate,
  whose page it is, how people arrive, why it matters to them, whether it stands
  alone, and what varies between visits.
- **Behaviour change.** A large movement is designed before the layout is fixed,
  as rests and the passages between them. A scrolled sequence settles on a
  nearby rest once the person lets go, and never while they scroll.
- **Behaviour change.** Every change of content on the screen is given one of
  four degrees of motion, the least of which feels instant.
- **Behaviour change.** The production bar asks three more things: that a page is
  composed and not stretched, that a page which explains or argues says early
  what question it answers and why, and that kinds of picture are mixed only by
  a rule the page shows.
- **Added.** A guide to home pages, by the job each section does. Advice on
  adding to a found picture, and on photographs beside drawn ones.
- **Added.** `ui-build-reference` has `photograph_page.py`, which pictures a page
  wherever a person might stop scrolling, and part-way through a change. It
  needs Python Playwright.
- **Fixed.** The page checks give fewer false readings, on motion, control
  edges, logo links, navigation behind a menu, accordions and drawings laid over
  a section. Text over a picture is now reported as unmeasured.
- **Known limits.** The update passed a round of three new pages. The questions
  on why a page exists and the rules on mixing pictures came out of that round.
  Critics have tried their lines in the bar on finished pages, and no new page
  has been designed with them yet. How settling should work by touch is not
  described.

### 2026-12-29 — software-evaluation (four corrections to the JWT and TLS checks)

- **Behaviour change.** `python-security-defaults/tls-capped-below-1-3` now
  reports an `ssl.SSLContext` built on `ssl.PROTOCOL_SSLv3`, which exists only
  where the linked OpenSSL was built with SSLv3.
- **Behaviour change.** `python-security-defaults/jwt-claims-not-validated` no
  longer reports a decode that every path before it in the same function keeps
  from running. A decode in a function nothing calls, or behind a configuration
  value, is still read.
- **Behaviour change.** `python-security-defaults/jwt-signature-not-verified` no
  longer reports a hand-written decode whose code checks the signature over the
  bytes decoded from the claims segment, as the Go and TypeScript checks
  already did.
- **Behaviour change.** `jwt-signature-not-verified` and
  `jwt-claims-not-validated` in `go-security-defaults` and
  `typescript-security-defaults` no longer report a signed UserInfo response the
  server fetched itself over a checked TLS channel, as the Python checks already
  did. A userinfo URL taken from a discovery document leaves the case
  unresolved, and a response that arrives in the request is still reported.
- **Added.** The TypeScript signature check cites what Node's `crypto.verify`
  and `subtle.verify` return on a bad signature.

### 2026-12-29 — task-board-management (the supervisor reads what its session spends)

- **Behaviour change.** `supervise-implementation` reads the whole session's
  spend at list price in every cycle, and grants no new lease once it reaches
  the drain point your repository's or your own instructions declare. It ships
  no limit: with none declared it logs the figure and acts on nothing.
- **Behaviour change.** A passed ceiling never holds the close or the gate. The
  overshoot goes in the tranche record and in the closing push.
- **Added.** The opening states the pool's estimated cost beside its hours, and
  how many tickets fit under the drain point. The tranche record keeps the
  limits and the session's spend.

### 2026-12-28 — quality-of-life (the commit convention without `/commit`)

- **Behaviour change.** `working-conventions` gives a commit or pull request the
  commit convention when nobody typed `/commit`. It sets the form only: when to
  commit stays the user's decision, and `commit` still runs only when typed.
- **Added.** The commit convention covers a pull request's title and
  description, and says to stage by path.

### 2026-12-28 — task-board-management (5.6 model prices, clearer briefs, a fourteenth gate item)

- **Behaviour change.** `supervise-implementation` prices `claude-opus-5-6` and
  `claude-sonnet-5-6`, reads another price table with
  `account_attempt.py --prices <file>`, and checks at the opening that every
  model the tranche will use has a price.
- **Behaviour change.** The worker brief says to declare a new test's skip
  marker and a rewritten rename, to wait in blocks shorter than the prompt
  cache's life, and to re-read a criterion's whole check. The integrator reads
  the staged diff before each commit.
- **Behaviour change.** `tranche-gate` has a fourteenth item: a table or figure
  of results that no committed command rebuilds. It is only reported.
- **Added.** A tested route for a worker whose task writes a gitignored
  directory: a directory junction on Windows, the main checkout elsewhere.
- **Added.** The tranche scan lists allocation-log rows dated after their own
  commit. The supervisor corrects them at the close, and the gate reports any
  left.

### 2026-12-28 — research-tooling (a decline keeps its reason; no captures lost in a worktree)

- **Behaviour change.** `capture-knowledge` refuses to name a capture path in a
  linked git worktree that lacks the private layer. The capture would have been
  lost with the worktree.
- **Added.** A line on the decline list may carry the reason after the date, and
  `synthesize-research` asks for one on each new decline. Lines without a reason
  stay valid.

### 2026-12-19 — ui-design (a third idea, an *owner* answer, steadier critique)

- **Behaviour change.** `design-ui` reads the main parts of a page in relation:
  what a picture, material, colour, typeface or effect suggests depends on what
  stands beside it. This is a third idea in `design-concepts.md`, a column in
  the specification, and item 13 of the production bar, *Its parts agree*.
- **Behaviour change.** The critic may answer *owner* to an item only the owner
  can settle, such as a missing business fact. It is neither a pass nor a fault
  to repair. This removes a known limit of the first publish.
- **Behaviour change.** The critic first writes what the page suggests from the
  pictures alone, then judges it. It gets about twenty pictures and the measured
  facts. Repairs are checked before it is asked once more, and a fault that a
  repair caused is told apart from one found late.
- **Behaviour change.** A pick that joins two sketches has rules for whose
  button leads, what a named part replaces and which faults to repair.
- **Added.** Guidance for an effect that follows the pointer, for choosing whom
  a picture shows, for a logo on an unsuited ground, and for measuring the
  contrast of words over pictures. The Cleveland and Met search notes are
  corrected.
- `ui-build-reference` changes only where it shares the production bar and the
  `DESIGN.md` format.
- **Known limits.** The page checks still give some false readings, among them
  contrast over pictures. Repairs made after the critic's last answer are
  listed, not judged. The skill says little about movement tied to scrolling.

### 2026-12-18 — ui-design (first publish: design-ui and ui-build-reference)

- **New skill.** `design-ui` decides what an interface should be before anyone
  builds it. It frames who a screen is for, sketches three directions that
  differ in idea, has you pick or mix them, specifies and finishes the choice,
  and has a separate critic judge it against a production bar. It hands over a
  `DESIGN.md`, a specification for each screen and one mock-up, and writes no
  project code.
- **New skill.** `ui-build-reference` is for whoever builds that design:
  researched patterns for layout, colour, typography, shape and motion, a floor
  for contrast, target size, labels, focus and reduced motion, and a script that
  checks the rendered page. The script needs Python Playwright or a browser
  tool. Nine of its detectors are copied from design-bench under the MIT
  licence, with their notices beside them.
- **Known limits.** The critic can fail a design for something only you can
  answer, such as a missing business fact. The page checks give some false
  readings, among them contrast over pictures. One round of repair is the limit,
  so a design can arrive with faults, which it reports.

### 2026-12-14 — task-board-management (refused commands are reported, not routed around; leases that commit nothing)

- **Behaviour change.** `supervise-implementation`: the worker and
  integrator briefs forbid re-running a command that a permission rule, hook
  or guard refused through another tool, script or wrapper, unless the
  refusal's own text names that route. The step stops, and the refusal is
  reported in the worker's return or on the verdict's `result` line.
- **Behaviour change.** `supervise-implementation`: a lease whose criteria
  say the branch holds no commit now gets a brief that tells the worker to
  commit nothing, and its return gives the branch as `none (no commit)`.

### 2026-12-14 — software-evaluation (TLS version caps; an inventory list in the report; JWT decode corrections)

- **Behaviour change.** Each of the Go, Python and TypeScript security
  defaults modules gains `tls-capped-below-1-3`, at `medium`: a TLS
  configuration capped at TLS 1.2 or below, which gives up TLS 1.3 and the
  post-quantum key exchange negotiated only there. Go reads a `tls.Config`'s
  `MaxVersion`. Python reads `maximum_version`, a context built on a
  fixed-version protocol, `OP_NO_TLSv1_3`, pyOpenSSL's equivalents and an
  OpenSSL configuration file the code applies. TypeScript reads
  `maxVersion`, `secureProtocol`, `tls.DEFAULT_MAX_VERSION`, the
  `--tls-max-v1.2` flag and `SSL_OP_NO_TLSv1_3`. A deliberate cap is still
  reported, with its scope and reason quoted.
- **Behaviour change.** `evaluate-software` writes reports at
  `schema-version` 6, which adds a required `inventory` list: uses the code
  makes that are not defects. A module's check declares `kind: inventory`
  and carries no `severity` to report there. `advise-from-evaluation` names
  those entries by check with their count and never advises on or ranks one.
  The validator still reads versions 2 to 5. No shipped module declares such
  a check yet.
- **Behaviour change.** `go-security-defaults/jwt-signature-not-verified`
  also reports a hand-written decode that splits a token on `.` and decodes
  its payload. In Go and TypeScript, as already in Python, a signature the
  code checks by hand first counts as the verifying decode, over input that
  holds the claims' segment or the bytes decoded from it, except on a branch
  that skips the check.
- **Behaviour change.** The Python check of that name reads a hand check's
  input the same way, by the claims' segment and not by a JWT's first two
  segments, and judges an unverified decode that only a configuration value
  switches on by that value's default and the repository's start
  environment, unresolved where neither gives one.
- **Behaviour change.** Both Python JWT checks no longer report the claims
  of a signed UserInfo response the server itself fetched from the identity
  provider over a TLS request that checks the certificate. They now count
  `assert_hostname=False` on a `requests` transport adapter as a switch that
  undoes the token-endpoint exemption.
- **Behaviour change.** `python-security-defaults/jwt-claims-not-validated`
  judges a leeway or `now` passed as a parameter by each caller's argument,
  not by the parameter's default.
- **Behaviour change.** The Go `tls-post-quantum-key-exchange-dropped` check
  reads a `tlsmlkem=0` setting beside a curve list that names a hybrid from
  the `go` line alone: on 1.27 or later it is reported only beside a TLS use
  on the default set, and on 1.24 to 1.26 it is reported.
- The Go module cites the sections and tables of NIST IR 8547 its
  post-quantum finding reads, and the TypeScript module lists Node's crypto
  page once.

### 2026-12-11 — task-board-management (the supervisor checks verdicts parse before its close; gate remediation in another repository)

- **Behaviour change.** `supervise-implementation`: before committing a
  closed tranche's record, the supervisor runs `scan_tranche.py --record`
  over it once. A verdict the scan refuses is rewritten into the run-state
  form, every field kept, and the scan re-run until it exits 0; an exit 2
  for any other cause is logged for the gate and does not block the close.
- **Behaviour change.** `tranche-gate`: a remediation commit made in a
  repository other than the one holding the tranche record names its kind
  alone, with no finding ids or other board names in its message unless
  that repository's convention says otherwise, and the report's
  *Remediation commits* table cites it as `<sha> in <repository>`.

### 2026-12-11 — software-evaluation (post-quantum key exchange in Go, Python and TypeScript; JWT hand decode; TLS switches)

- **Behaviour change.** Each of the Go, Python and TypeScript security
  defaults modules gains `tls-post-quantum-key-exchange-dropped`, at
  `medium`: a hand-set TLS key-exchange group list that names no ML-KEM
  group, which stops the hybrid post-quantum key exchange the toolchain
  offers by default. Go reads a `tls.Config`'s `CurvePreferences` on Go
  1.24 or later and a `tlsmlkem=0` setting in `go.mod`, `go.work` or a
  `//go:debug` directive. Python reads `ssl.SSLContext.set_groups`,
  `set_ecdh_curve`, pyOpenSSL's `set_tmp_ecdh`, and an OpenSSL
  configuration `Groups` line the code applies through `OPENSSL_CONF`,
  whatever OpenSSL version is linked. TypeScript reads `ecdhCurve` on
  Node's TLS, HTTPS and HTTP/2 calls and a client library's documented
  pass-through, and `tls.DEFAULT_ECDH_CURVE`.
- **Behaviour change.** `python-security-defaults/jwt-signature-not-verified`
  now also reports a hand-written decode that splits a JWT on `.` and
  base64-decodes its payload, under the same identity-or-authorization
  trace and exemptions. A signature the code checks by hand first, an HMAC
  compared with `hmac.compare_digest` or a public key's `verify` that
  refuses a mismatch, counts as the verifying decode, except on a branch
  that skips it.
- **Behaviour change.** The Python and TypeScript JWT signature and claims
  checks' token-endpoint exemption now reads a TLS switch set in the
  environment the service is started with (declared start, Dockerfile,
  loaded `.env`), ignores test-only switches, names an explicit
  `rejectUnauthorized: true` as overriding
  `NODE_TLS_REJECT_UNAUTHORIZED=0`, and, in Python, names an empty
  `CURL_CA_BUNDLE` below `requests` 2.28.0 as undoing the exemption;
  root-changing CA variables do not.
- **Behaviour change.** The Python `jwt-signature-not-verified` and
  `jwt-claims-not-validated` checks no longer exempt an `id_token` fetched
  from the token endpoint through `aiohttp`'s `verify_ssl=False`, an `ssl`
  context with `CERT_NONE` or `check_hostname` off given to `httpx`,
  `aiohttp` or `urllib.request`, `HTTPSHandler(check_hostname=False)`, a
  reassigned `ssl._create_default_https_context`, or, below `requests`
  2.32.0, an earlier `verify=False` through the same `Session` to that
  origin. The clients' certificate defaults are now cited at pinned
  releases.

### 2026-12-10 — task-board-management (briefs keep the board's names out of another repository's commits)

- **Behaviour change.** `supervise-implementation`: the worker and
  integrator briefs now keep the board's names out of a commit message in a
  repository other than the one holding the task file, unless that
  repository's convention says otherwise; provenance stays in the board's
  records.

### 2026-12-10 — software-evaluation (Python JWT leeway and clock; token-endpoint ID token exemption in Python and TypeScript)

- **Behaviour change.** The Python JWT claims check
  (`python-security-defaults/jwt-claims-not-validated`) now reports a
  PyJWT, python-jose, Authlib or `joserfc` leeway of more than 5 minutes,
  and an Authlib or `joserfc` `now` fixed to a literal time or a time
  traced to the request; a validation call or second decode clears an
  expiry finding only when it allows at most 5 minutes and has no fixed
  clock.
- **Behaviour change.** `evaluate-software`'s Python and TypeScript
  `jwt-signature-not-verified` and `jwt-claims-not-validated` checks no
  longer report an `id_token` the server read from its own code exchange or
  refresh with the identity provider's token endpoint, over
  certificate-checked TLS to a token URL not written `http://`, mirroring
  the Go module. The exemption covers every Python form and the TypeScript
  audience form. A token URL from configuration with no value in the code,
  or from a discovery document, leaves the case unresolved, and an
  `id_token` from the request is still reported.

### 2026-12-10 — research-tooling (capture-knowledge's description names the idea exit)

- `capture-knowledge`: the description now names the idea exit beside the
  finding, as the body already did.

### 2026-12-09 — research-tooling (synthesize-research's idea exit, validate-base's covers suggestion)

- `synthesize-research`: the description, the Codex short description and
  the Codex default prompt name the idea exit beside the finding, and the
  description adds the phrase "digest the captures".
- `validate_base.py` no longer suggests a path inside one of the base's
  untracked layers for a mistyped `covers` entry, matching what it already
  did for `authority`.

### 2026-12-09 — software-evaluation (imports for .pyw, .ipy, JavaScript and TypeScript; installed environments out of scope; Python and TypeScript JWT hand comparisons)

- **Behaviour change.** `evaluate-software` leaves an installed environment
  out of the evaluation's scope, for every trigger kind and every check, and
  records each one's root in `input.excluded`: a directory holding a
  `pyvenv.cfg`, a `site-packages`, `dist-packages` or `node_modules`
  directory, or a Go `vendor` directory with a `vendor/modules.txt`. A
  module whose only match sat inside one no longer loads, unless the request
  names that directory as the scope.
- **Behaviour change.** The `imports` trigger reads a `.pyw` script as a
  `.py` file and an IPython `.ipy` script as a notebook's code cell, so a
  module whose only matching import sits in one of those now loads.
- **Behaviour change.** The `imports` trigger also reads JavaScript and
  TypeScript, through a `javascript:` prefix (an entry's language ends at
  its first colon). It matches string-literal `import`, `export ... from`,
  `import = require`, `require()` and `import()` forms in `.js`, `.mjs`,
  `.cjs`, `.jsx`, `.ts`, `.mts`, `.cts` and `.tsx` files, skipping
  type-only imports and declaration files. `database-access` also loads on
  an import of `node:sqlite` or `bun:sqlite`.
- **Behaviour change.** The TypeScript and Python JWT claims checks no
  longer report an expiry switch whose time claims are compared by hand on a
  token the repository did not issue; they report a hand comparison allowing
  more than 5 minutes of skew. The Python check also reports an Authlib or
  `joserfc` decode on a third-party key set whose validation names no
  audience, unless the code compares the `aud` claim by hand with the
  application's own client id, as the TypeScript and Go checks already
  allow.

### 2026-12-09 — software-evaluation (Go JWT leeway and clocks, DPoP proofs, database imports)

- **Behaviour change.** Go `jwt-claims-not-validated`: the second form also
  covers time-claim validation widened past 5 minutes, by `golang-jwt/jwt`
  v5's `jwt.WithLeeway` or `jwx`'s `jwt.WithAcceptableSkew`, or given a
  fixed clock, a literal time or one traced to the request, by
  `jwt.WithTimeFunc`, v4's `jwt.TimeFunc`, `jwx`'s `jwt.WithClock` or a
  `go-jose` `Expected.Time`. An injected clock is unresolved unless its
  source shows one. A `go-jose` `ValidateWithLeeway` allowing more than 5
  minutes no longer clears the first form.
- **Behaviour change.** Go `jwt-claims-not-validated`: both forms share one
  definition of the later check of the time claims. A hand comparison counts
  when it is made whenever the token carries the claim, a claim the issuer
  never sets needs none, and a check of `iat` alone is not one.
- **Behaviour change.** Go `jwt-claims-not-validated` exempts a DPoP proof,
  typed `dpop+jwt` and verified with the key in its own `jwk` header, whose
  `iat` or server-issued nonce is held within 5 minutes of the current time,
  as RFC 9449 bounds it; a proof allowed a longer window or none is still
  reported.
- **Behaviour change.** `database-access` loads on a Python client's import
  in a `.py` file or a notebook cell, for thirteen modules from `sqlalchemy`
  to `sqlite3`, so it loads on a project that declares no dependency.
- **Behaviour change.** The `imports` trigger no longer matches a `.pyi`
  stub, a `%run` magic, or a file inside an installed environment: under a
  directory holding `pyvenv.cfg`, or a `site-packages` or `dist-packages`
  directory.
- `ml-evaluation-leakage`'s research names an IPython `.ipy` script among
  the files the import trigger does not read.

### 2026-12-09 — research-tooling (untracked-layer citations, the hook's skill roots, adoption's index)

- **Behaviour change.** `validate_base.py` refuses an `authority` entry or a
  manifest's `covers` entry inside one of the base's untracked layers, under
  two new rules, `authority-untracked` and `covers-untracked`, whether or not
  the path exists on the machine running it, so a fresh clone and the
  machine holding the layer give the same answer.
- **Behaviour change.** The pre-commit hook, `research-base-init`'s
  `assets/pre-commit`, looks for the scripts under `~/.claude/skills`, then
  `${CODEX_HOME:-~/.codex}/skills`, then `~/.agents/skills`, and names every
  path it tried when it refuses the commit. A set `research-base.scripts`
  key is still the only path tried.
- **Behaviour change.** Adopting a base generates the index with the base's
  own scripts and commits the index, not the scripts; the model's adoption
  step had said to commit the generator.

### 2026-12-09 — task-board-management (a digest tranche's ideas, research records re-read at a merge)

- **Behaviour change.** `supervise-implementation`: at a digest tranche's
  close the supervisor lists the knowledge base's ideas the owner has not yet
  reviewed, from the layer its `base.json` declares for ideas, and appends
  each to the record as one question, after the gate's report and the
  audit's. Each decision is written as a dated line in the idea's *Fate*.
  A repository's or the user's instructions may set another time for it.
- **Behaviour change.** The integrator brief: before confirming a stream's
  criteria, the integrator re-reads each research record the stream added or
  changed, checks its counts, scope lines and summary against its own
  *Evidence* and its claims against the sources it cites, corrects them in
  the merge, and returns the stream unmerged when a claim cannot stand once
  narrowed.
- The `digest` kind is defined by pointing at the pass `synthesize-research`
  runs over a research base's undigested captures, in the board model, the
  task schema and `to-task`.
- `scan_tranche.py` drops two helpers nothing called.

### 2026-12-09 — software-evaluation (JWT claims, one-time codes, the leakage module's imports trigger)

- **Behaviour change.** Go `jwt-claims-not-validated`: a later check of the
  token's time claims, allowing at most 5 minutes of clock skew, is now the
  only check that clears the second form's switches; a check of the audience
  or issuer alone no longer does. An allowance read from configuration is
  judged by its default in the code read.
- **Behaviour change.** Python `jwt-claims-not-validated`: the own-issued
  item now passes hand-compared expiry and revocation reads, in line with
  the TypeScript and Go checks of the same id, for the `verify_exp` form and
  the Authlib or joserfc form with no `validate()` call.
- **Behaviour change.** The Go, Python and TypeScript
  `one-time-code-accepted-twice` checks say that a state the acceptance
  saves on the account, such as a verified flag, does not consume the code:
  a replay that changes nothing while the state holds is still reported.
- **Behaviour change.** A sixth trigger kind, `imports`, written
  `language:module`, matches an import statement in a `.py` file or a
  notebook code cell. `ml-evaluation-leakage` now loads on its libraries'
  imports, so it loads on a project that declares no dependencies.
- **Behaviour change.** Each error and database case has one owner:
  `exit-request-swallowed` hands off around an await only the clause that
  swallows `CancelledError`; `related-writes-not-atomic` hands a pool
  `BEGIN` to `write-outside-its-transaction`; `database-access` states that
  no check judges MongoDB code.
- The held-read definition and the in-turn promise reason are corrected,
  and four lines are rewrapped.

### 2026-12-09 — research-tooling (glossary, graph, re-read, name suggestions, pre-commit hook)

- **Behaviour change.** `synthesize-research` re-reads a finding, filed or
  amended, against its own evidence and caveats and checks what the filing
  changed against its cited sources, and an amended record's summary may
  not describe only the older evidence.
- **Behaviour change.** `research-base-init` offers a pre-commit hook,
  `assets/pre-commit`, that runs `validate_base.py` and `index.py --check`
  on every commit and fails closed when the scripts are absent.
- `validate_base.py` suggests the nearest valid names when an authority,
  `covers` path or locator does not resolve.
- `index.py --graph RECORD [--depth N]` draws one record's citation
  neighbourhood as Mermaid.
- A pointer-only glossary of the research-base vocabulary,
  `references/research-base-glossary.md`, ships with all four skills;
  `index.py` writes it into a base `README.md` between its own
  `GENERATED GLOSSARY` markers, and `--check` reports it stale when the
  glossary changes.

### 2026-12-09 — task-board-management (cross-repository verdicts, descendant agents' cost, citation rules)

- **Behaviour change.** An integrator verdict whose merge sits in another
  repository reads `merged <sha> in <repository>`; `scan_tranche.py`
  resolves only the scanned repository's merges and lists the rest, and
  `check_test_changes.py` loads only the scanned repository's declarations.
  The verdict form, the integrator brief and the tranche gate's inputs say
  so.
- **Behaviour change.** `account_attempt.py` prices an attempt's descendant
  agents into its cap total, and the supervisor's cycle holds a lease for
  one cycle when that total is incomplete.
- `board-model.md`'s citation rules carry each exclusion paragraph beside
  the rule it belongs to, and one line is rewrapped.

### 2026-12-09 — quality-of-life (delete what a change leaves with no caller)

- **Behaviour change.** `working-conventions` adds a convention for when a
  change moves or removes a function's last caller: find the callers by
  search, treat a public entry point as live, and otherwise delete the
  function in a commit of its own in the same task, its tests pointed at
  what replaced it, or file a ticket where the deletion is out of scope.

### 2026-12-07 — task-board-management (report form: an opening answer carries its condition)

- **Behaviour change.** `references/report-form.md`, bundled with
  `task-board-triage`, `task-interview`, `focused-implementation`,
  `orchestrate-implementation` and `supervise-implementation`, adds one
  condition for a report that does open with an answer: the condition that
  bounds the answer goes in the same sentence. Its *Not shipped — answer-first
  ordering* section still withholds a rule to lead a report with its conclusion,
  and now attributes the measured cost to the order measured, the conclusion
  followed by its qualifications, and says why a report, read cold, is where
  answering first is hardest to defend.

### 2026-12-07 — research-tooling (report form: an opening answer carries its condition)

- **Behaviour change.** `references/report-form.md`, bundled with
  `research-base-audit`, adds one condition for a report that does open with an
  answer: the condition that bounds the answer goes in the same sentence. Its
  *Not shipped — answer-first ordering* section still withholds a rule to lead a
  report with its conclusion, and now attributes the measured cost to the order
  measured, the conclusion followed by its qualifications, and says why a
  report, read cold, is where answering first is hardest to defend.

### 2026-12-07 — quality-of-life (report form: an opening answer carries its condition)

- **Behaviour change.** `references/report-form.md`, bundled with
  `post-creation-audit`, `resume-handoff` and `spike`, adds one condition for a
  report that does open with an answer: the condition that bounds the answer
  goes in the same sentence. Its *Not shipped — answer-first ordering* section
  still withholds a rule to lead a report with its conclusion, and now
  attributes the measured cost to the order measured, the conclusion followed by
  its qualifications, and says why a report, read cold, is where answering first
  is hardest to defend.

### 2026-12-07 — diataxis-doc-migration (report form: an opening answer carries its condition)

- **Behaviour change.** `references/report-form.md`, bundled with
  `diataxis-migrate-docs`, `diataxis-audit-docs`, `diataxis-update-docs`,
  `diataxis-manage-docs` and `diataxis-create-docs`, adds one condition for a
  report that does open with an answer: the condition that bounds the answer
  goes in the same sentence. Its *Not shipped — answer-first ordering* section
  still withholds a rule to lead a report with its conclusion, and now
  attributes the measured cost to the order measured, the conclusion followed by
  its qualifications, and says why a report, read cold, is where answering first
  is hardest to defend.

### 2026-12-07 — quality-of-life (working-conventions: cut the filler, open with the gist)

- **Behaviour change.** `working-conventions`' reply convention,
  `references/reply-shape.md`, gains an eighth rule: no preamble, no closing
  pleasantry, and no narration of how the work went beyond what was done and
  what confirmed it; an explanation opens with a one-sentence gist. Its *Why*
  now says which rules rest on a blind pick and which on the reader's own
  stated preference.

### 2026-12-06 — quality-of-life (working-conventions: shape every reply)

- **Behaviour change.** `working-conventions` gains a convention for the
  moment before writing a reply or report to the user,
  `references/reply-shape.md`: answer first, with its binding condition in the
  same sentence; number multi-step instructions; hold a side issue to the end,
  as its own question; give time in concrete units, with how far the estimate
  can be trusted; state a cause only when the evidence names one, and say
  plainly what was done and what confirmed it; group a long list, at most five
  per labelled group; keep paragraphs short. A form a task or skill requires
  wins where they conflict, and a user's own instructions override any of
  them. The skill's description names the new moment, so it loads before a
  reply.

### 2026-12-06 — research-tooling (per-layer statuses, idea records and the outflow listing)

- **Behaviour change.** `validate_base.py`, bundled with `synthesize-research`,
  `research-base-init`, `research-base-audit` and `capture-knowledge`, reads an
  optional `statuses` list on a layer in `base.json`. A living record in that
  layer must then carry one of the listed statuses, and the default
  `exploring`, `supported` and `promoted` are refused there: the list replaces
  the default. A breach is a `value-invalid` error. A `statuses` value that is
  not a non-empty list of distinct names makes `base.json` invalid. A layer
  without the key keeps the default three.
- **Behaviour change.** `index.py` renders one table per tracked layer, under
  a heading naming the layer, in place of one table for the whole base. A
  layer with its own `statuses` is ranked in the order its list gives. A new
  `--outflow` flag lists, for each tracked record, the records in other layers
  whose `sources` name it, and the records nothing names.
- **Behaviour change.** `synthesize-research` gives a digest a third exit
  beside a finding and a decline: an idea, filed or amended from a capture's
  *Candidate ideas* by a new *Filing an idea* procedure, into a layer the base
  declares for ideas, from a new idea template. An idea cites the findings it
  rests on and never restates them, its `confidence` grades the evidence that
  its problem is real, and its status moves only on the user's word.
- **Behaviour change.** `capture-knowledge` adds a *Candidate ideas* section
  to a capture: what could be built, the problem, the prior art the source
  names and a `target` of `base` or `external`, or "none".
- `research-base-init` drafts a record that proposes something to build from
  the idea template. The research-base model gains *Outflow: from evidence to
  decisions*, and documents `statuses`; the record schema documents the key.

### 2026-12-05 — research-base tooling (required sections per layer)

- **Behaviour change.** `validate_base.py`, bundled with `synthesize-research`,
  `research-base-init`, `research-base-audit` and `capture-knowledge`, reads an
  optional `sections` list on a layer in `base.json`. Each record in that layer
  must then carry every listed heading as a level-2 heading, in that order,
  and two new errors report a breach: `section-missing` and
  `section-out-of-order`. A layer without the key is checked as before. A
  `sections` value that is not a non-empty list of distinct heading texts makes
  `base.json` invalid. The research-base model and the record schema document
  the key.

### 2026-12-03 — task-board-management (task folders follow status)

- The board model, the task schema, the task template and the `task-board-init`,
  `to-follow-on` and `to-task` skills now say that a task's folder follows its
  `status` and `revisit`, and that a gate or a blocker decides only its group in
  the index. Four wrong counts and pointers in the board model are corrected.

### 2026-12-03 — software-evaluation (four new modules, security checks aligned across languages)

- **Behaviour change.** `evaluate-software` gains four modules: Python error
  handling, TypeScript error handling, database access in any language, and test
  data that leaks into a machine-learning model's training, preprocessing or
  tuning.
- **Behaviour change.** A repository's static finding is now split by the files
  its checks read, with one fresh subagent per group, and a search stands in for
  reading only when it matches the shape of the code.
- **Behaviour change.** The TypeScript and Go JWT claims checks now report a
  token the repository's own service issued when it is accepted after its
  expiry. The Go check no longer counts an OpenID Connect `id_token_hint` read
  at the provider's own logout endpoint with its expiry unchecked, when its
  signature, issuer and audience are still checked.
- **Behaviour change.** The Python and TypeScript `jwt-signature-not-verified`
  checks no longer report a claim or header value read from an unverified decode
  only to choose the verifying key or refuse the token, as the Go check already
  does.
- **Behaviour change.** The Go, Python and TypeScript
  `one-time-code-accepted-twice` checks now also report a code checked against a
  used mark or a stored time step that accepting it never writes. The Go check
  again reports a code that confirms the setup of a factor, where nothing
  records its use.
- **Behaviour change.** The `secret-compared-by-plain-equality` checks for
  Python, TypeScript and Go share one rule on session values: a value the server
  reads from its own server-side session store is not the request's, unless it
  was copied there from a request.
- The Go security module's research notes the unmaintained jwx versions.

### 2026-12-03 — task-board-management (precedent register skills, operating values as defaults)

- **Behaviour change.** New skill `precedent-register-init` creates a central
  judgment register, at a location you name, or a repository's own
  `precedents.md`.
- **Behaviour change.** New skill `precedent-register-collect` carries a
  repository's transferable rulings to the central register on your yes, and
  can search records for rulings never recorded. An entry's *Scope* now opens
  with `transferable:` or `this repository:`.
- **Behaviour change.** New skill `precedent-register-digest` loads a
  repository's standing rulings into every session through files you agree to.
  It refuses an entry holding an HTML comment, and shows what changed at each
  regeneration.
- **Behaviour change.** `supervise-implementation` and `tranche-gate` state
  the model, context window, running-time target, per-task cap and size limit
  as defaults your repository's instructions override. The attempt accounting
  counts only the checkers that ship, plus those declared through `--also` and
  `--also-check`.
- **Behaviour change.** `supervise-implementation` sends a transferable
  guidance ruling to the repository's register and, by offer, to a central
  one.
- **Behaviour change.** `tranche-gate` checks a task id in prose only under
  directories your repository declares through `--shipped-prose`, with
  `--skip` and `--checklist` beside it, and reads the ids from `--board`. Its
  text covers published behaviour of any kind, and workers follow the
  repository's own task-id convention.
- **Behaviour change.** The board validator resolves citations against the
  whole repository wherever the board sits, and reads ignored directories from
  the root `.gitignore` instead of a built-in list.
- The board model, task schema, scripts and references explain their rules
  without one repository's history.
- The report-form reference keeps each rule and its evidence mark, and drops
  the measurements behind them.

### 2026-12-03 — software-evaluation (security checks, Go error assertions)

- **Behaviour change.** `go-security-defaults`: `jwt-signature-not-verified`
  and `jwt-claims-not-validated` no longer report an ID token the server
  fetches itself from the token endpoint over validated TLS.
- **Behaviour change.** `go-security-defaults/jwt-signature-not-verified` no
  longer reports a claim or header read before verification when it only
  chooses the verifying parse's key or refuses the token.
- **Behaviour change.** `go-security-defaults`' JWT checks read
  `lestrrat-go/jwx` v1 and v2: a v1 parse given no key option, or with no
  validation, is now reported.
- **Behaviour change.** `go-security-defaults`' random-secret checks judge a
  third-party function by what its source or documentation shows it drawing
  from: `crypto/rand` is not a defect, and a seeded `math/rand` generator is
  reported as predictable.
- **Behaviour change.** `go-security-defaults/one-time-code-accepted-twice` no
  longer reports a code that only confirms the setup of a factor not yet
  enabled for the signed-in account and gates no sign-in, reset or step-up.
- **Behaviour change.**
  `go-security-defaults/secret-compared-by-plain-equality` no longer treats a
  value read from the server's own session store as the request's. A
  client-side cookie session's value still is.
- **Behaviour change.** The Go, Python and TypeScript
  `one-time-code-accepted-twice` checks now also report a stored backup or
  recovery code accepted without being removed or marked used.
- **Behaviour change.** The Go, Python and TypeScript
  `secret-compared-by-plain-equality` checks now also report a request value
  tested for membership in a collection of stored secrets element by element,
  such as by `includes`, `in` on a list, or `slices.Contains`.
- **Behaviour change.** `python-security-defaults/jwt-algorithm-not-pinned` no
  longer reports a PyJWT 2 decode whose key is a `cryptography` key object or
  the key a `PyJWK` loads from a JWK. A key passed as text is still read.
- **Behaviour change.** `python-security-defaults/jwt-claims-not-validated` no
  longer reports a refresh flow, a test, an `aud` compared with the app's own
  client id, an own-issued token's audience where the accepted parties are
  fixed, or a logout `id_token_hint` decoded with only expiry off. The
  TypeScript check no longer reports that logout hint either.
- **Behaviour change.** The TypeScript JWT checks now read `jwt-simple`,
  `jwt-decode` and a hand-written split-and-decode whose claims reach an
  identity decision unverified.
- **Behaviour change.** The Go error type-assertion check now counts an error
  returned through an exported interface that callers implement as a path by
  which it can arrive wrapped, within the same bound as the sentinel
  comparison check.
- The modules' research and prior-art notes state each threshold and choice as
  the module's own judgement, with its reason. No check changes with them.

### 2026-12-03 — research-tooling (synthesize-research in any research base)

- **Behaviour change.** `synthesize-research` works in any repository's
  research base: it reads the layers from `base.json`, and names where a
  finding would be promoted only if the repository's instructions name a
  target. Otherwise it reports the finding as ready and leaves the target to
  you.
- The research base model and the index script state their reasons without one
  repository's history.
- The report-form reference keeps each rule and its evidence mark, and drops
  the measurements behind them.

### 2026-12-03 — quality-of-life (commit convention default, references)

- **Behaviour change.** `commit` and `post-creation-audit` now follow a
  repository's own commit convention where it has one, and use their four
  types only otherwise. The `handoff` template's commands are written in the
  repository's own shell.
- The report-form reference keeps each rule and its evidence mark, and drops
  the measurements behind them. The session-queue reference speaks of the
  skills' own scope.

### 2026-12-03 — diataxis-doc-migration (report-form reference)

- The report-form reference keeps each rule and its evidence mark, and drops
  the measurements behind them.

### 2026-12-02 — task-board-management (allocation-log times)

- supervise-implementation: an allocation-log row's Date is now read from
  the clock when the row is written, never estimated or carried from an
  earlier row (`references/run-state.md`).

### 2026-12-02 — software-evaluation (Go and Python check changes, report schema 5)

- **Behaviour change.** evaluate-software writes report `schema-version`
  5. A `coverage` entry's `examined` names only paths opened (a wildcard is
  refused) and a new `searched` list records each glob and what it looked
  for. Prior-report steering reads only `examined`, so a glob, including
  one in an older report, no longer counts as examined. A finding's
  `evidence` now states every element its check asks for as verified, with
  no pending marker.
- **Behaviour change.** `go-concurrency`: new check
  `handler-goroutine-cut-at-shutdown` (medium) reports a goroutine started
  on a request path that a graceful `net/http` shutdown does not wait for,
  including a shutdown run by a framework such as echo's `Start`; the
  module adds the `net-http` source and the `main-return-cuts-goroutines`
  finding.
- **Behaviour change.** `go-error-handling/sentinel-compared-with-equality`
  now counts a sentinel returned through an exported, caller-implemented
  interface as a path by which it can arrive wrapped, where the contract,
  the sentinel's doc or the package's own implementation expects
  implementations to return it and nothing says it comes back unwrapped;
  such `==` or `!=` comparisons are reported.
- **Behaviour change.** The `python-testing` leaked test state check no
  longer reports a write that leaves the state at its initial value, or an
  idempotent write (such as `os.environ.setdefault` or a guarded `sys.path`
  insert) made first by every test, fixture or helper that reads it,
  matching the Go check of the same name; a value differing from the
  initial one is still reported.
- The Go discarded-error check's evidence now says that an error assigned
  to `_` with no comment giving the reason is reported as an unassigned
  call is, which errcheck does only with `-blank`, not by default; what the
  check reports is unchanged.
- The Go concurrency and Go error handling research notes date each source
  by the latest reading a claim was drawn from, eight source dates moving
  to 2026-11-30, and their opening paragraphs point at those dates instead
  of listing each later reading; no check, claim or verdict changes.
- `go-security-defaults` has now been read against real Go code, in three
  static runs on 2026-12-02: a private application, casdoor and
  pocketbase. 14 of 18 findings were true defects, all of them secrets
  compared by plain equality. The four false positives, two of them on
  `jwt-signature-not-verified` for an ID token read from the server's own
  token exchange, are filed as changes to the checks, with two more for
  libraries the JWT and random-secret checks do not yet name; no check's
  text changes with this reading. Six checks found no firing site in any
  run, `bcrypt-input-past-72-bytes` among them. This notice was due with
  the 2026-12-01 publish and is carried here.
- `python-security-defaults` and `typescript-security-defaults` have now
  been read against real code, in five static runs on 2026-12-02: the
  TypeScript module on a private application, documenso and
  brokencrystals, the Python module on authentik and pygoat. All 14
  TypeScript findings were true defects, and 20 of 24 Python ones. The four
  Python false positives, five real TypeScript defects the JWT and equality
  checks' wording excludes, and two gaps in wording both modules share are
  filed as changes to the checks; no check's text changes with this
  reading. `xml-size-limits-disabled` found no site in any run.

### 2026-12-01 — software-evaluation (Go module exemptions, report schema 4)

- **Behaviour change.** The report moves to schema version 4: every
  `dynamic.started` item records the launch's directory and shell. Versions
  2 and 3 are still read, and the version 3 rules hold from version 3 on.
- **Behaviour change.** `go-error-handling/error-discarded` no longer
  reports a write, flush or close onto the error output just reported to or
  onto the HTTP response being served, a discard whose comment gives a
  reason, a cleanup on an error path, a connection's close, or a standard
  library connection's deadline set before checked I/O.
- **Behaviour change.** `go-error-handling`: `panic-for-expected-failure`
  passes a crash-stop on state the process cannot run without, in an
  unexported function with no error result or under a comment saying the
  state is lost; `recover-swallows-every-panic` passes a `net/http` handler
  or middleware that fails only the request, keeps the stack and re-panics
  `http.ErrAbortHandler`, and a formatter guard that reports the panic as
  `fmt` does; `error-matched-by-text` passes an error rebuilt from a string
  decoded off the wire, a text fallback after `errors.Is` or `errors.As`
  staying reported; `error-type-asserted` passes an assertion or switch
  whose comment says why the value itself is tested; the log-and-return
  check no longer exempts a log that adds context; `in-band-error-value`
  reports a special value a caller uses unchecked, documented or not, and
  passes a documented one every caller tests.
- **Behaviour change.** `go-concurrency`: the blocked-send check counts only
  the values that can be outstanding at once, so a request-reply handshake
  on a buffered channel passes; the lost goroutine error check passes
  documented best-effort detached work that logs or reports each error; the
  guarded-state escape check reports a returned slice only with a quoted
  write that reaches the caller's elements.
- **Behaviour change.** `go-testing`: the discarded benchmark result check
  requires a callee the compiler can inline and drop; the example output
  check passes output carrying the clock, an unseeded random source or the
  network; the table-loop Fatal check passes a call through a value that
  rejects every later call; the leaked test state check passes a write that
  leaves the initial value or an idempotent write every reader makes first;
  the fatal-from-goroutine check names goroutine entries with no `go`
  statement; the helper check names a helper failing only through an
  assertion library, and every unmarked helper on the path to the failing
  call.
- **Behaviour change.** The Go error handling and concurrency modules mark a
  finding in test-support code (a non-test file importing `testing`, or a
  file of a nested module only tests use) in its evidence, at unchanged
  severity.

### 2026-11-30 — software-evaluation (README-declared start)

- **Behaviour change.** `evaluate-software` gains a fifth trigger kind,
  `documented-commands`: `application-runtime` now loads when a README
  holds a fenced shell line it says starts the service, as a Go service
  must, having no manifest field for a start. The router runs that line
  unchanged, from the README's own directory, through a POSIX shell when it
  carries a POSIX environment prefix, and asks the user to pick one where
  several lines qualify. Every module header writes the new kind, as `[]`
  where empty.
- `application-runtime`'s research note says why the README form was chosen
  over inferring a `go run` command.

### 2026-11-30 — task-board-management (uncalled session, resumed mark)

- **Behaviour change.** `account_attempt.py --match-rate` no longer sets a
  model's called rows apart because a session that called no model bills
  it: such a session's billed models are listed under `uncalled` alone, so
  one idle session cannot blind a model's median.
- **Behaviour change.** A resumed session, whose cost record missed the
  span after the resume, is counted apart from the match rate's medians,
  and `--sessions` keeps its ratio but marks its harness total
  `(resumed)`.
- `supervise-implementation`'s *Joining* rule names the running time it
  reads: wall time since the opening, net of the owner waits so far.
- Two docstrings and the gate report's match-rate template are rewrapped
  near 80 columns; no output changes.

### 2026-11-30 — task-board-management (tranche target wording)

- `supervise-implementation`'s tranche target and its pool estimate
  net out what the record's `Running time:` line nets out, by the
  run-state rule, rather than owner waits alone.
- The match rate's set-apart test reads only the models a compared
  session bills with no call; the per-model tally nothing read is gone.

### 2026-11-30 — software-evaluation (churn window, libxmljs)

- **Behaviour change.** `evaluate-software`'s churn window is the
  latest reachable release tag only when that tag is more than twelve
  months before the revision; otherwise twelve months. On a repository
  younger than twelve months the window is the whole history.
- The churn text and the report schema state that a file's churn counts
  the commit that created it, so a file created inside the window reads
  at least 1.0.
- The Go predictable-random-secret exclusion states the no-op
  `rand.Seed` condition in the ChaCha8 check's words; no report changes.
- **Behaviour change.** The TypeScript XXE check reports libxmljs's
  `preserveWhitespace: true` with no `dtdattr` given, which loads the
  DTD, and excludes a flag an option given false removes.

### 2026-11-28 — task-board-management (running time, match rate)

- **Behaviour change.** `supervise-implementation` nets a tranche's
  running time of each stretch the host slept through, read from the
  operating system's sleep record, and of each awake gap over two
  heartbeat intervals, and dates the allocation log to the minute.
- **Behaviour change.** The match rate in `supervise-implementation` and
  `tranche-gate` sets apart every called row of a model any compared
  session bills with no call, so a short window's tie no longer returns
  those rows to the medians.
- A session's reconciliation prices a workflow run's nested agent
  transcripts.

### 2026-11-28 — software-evaluation (authorization, messaging, Go and TypeScript checks)

- **Behaviour change.** The authorization module checks for a record
  loaded by the request's identifier with no caller scope, and says why
  it declines a check for a framework left open by default.
- **Behaviour change.** The messaging-delivery module checks for a
  consumer that acknowledges a message before it applies its effect.
- **Behaviour change.** The Go security-defaults module checks for a JWT
  parsed without verification and for JWT claims left unchecked, and
  its random-seed check reads `randseednop`, a default key below Go
  1.24, and a no-op `rand.Seed` program.
- **Behaviour change.** The Go discarded-error check exempts a `Close`
  on a value only read from, and keeps a `Close` on anything written
  inside it.
- **Behaviour change.** The TypeScript security-defaults module reports
  a JWT verify whose current time is fixed to a literal or the request,
  or whose clock tolerance exceeds 5 minutes, and a libxmljs or
  libxmljs2 parse with DTD validation or attribute defaulting on.
- **Behaviour change.** `advise-from-evaluation` ranks an advisory, among
  those tied on severity, at the highest confidence of the findings that
  set its severity.

### 2026-11-27 — task-board-management (gate tooling, size limit, untrusted content)

- **Behaviour change.** `tranche-gate` clears the linters' advisory check
  before running them, carries each chunk's scan candidates to its note on
  disk, and reports every skip, expected-failure and focus marker on a test
  absent at the base.
- **Behaviour change.** The 8,000-line tranche size limit is stated as
  measured once by a seeded replay and kept, no longer as a trial.
- **Behaviour change.** `supervise-implementation`'s match rate sets apart
  a model billed in more sessions with no call than with one, so the
  harness's own side calls no longer flag the price table.
- **Behaviour change.** `supervise-implementation`, `task-board-init` and
  `tranche-gate` treat the returns, commits and documents they read as
  data: they quote any instruction found there to the user, with its
  source, and do not act on it.

### 2026-11-27 — software-evaluation (report schema v3, new modules, checks)

- **Behaviour change.** Report schema version 3 requires a non-empty
  `coverage` record and records the isolation the dynamic phase was
  approved to run under; the validator, shared with
  `advise-from-evaluation`, accepts versions 2 and 3.
- **Behaviour change.** The dynamic phase's steps hold for a test command
  as well as an application, count a documented pass-through as the
  declared command, verify candidates with a fresh subagent of their own,
  and write one coverage entry per check run. A static candidate no
  subagent can verify goes to unresolved, so the finder never verifies its
  own.
- **Behaviour change.** Two language-neutral modules load:
  `authorization` and `messaging-delivery`. The code architecture module
  checks forwarding layers, and the design-document module a revision
  date.
- **Behaviour change.** The security-defaults modules gain checks. Go:
  ChaCha8 random secrets, the JWT algorithm, plain-equality comparison,
  and a top-level `math/rand` secret under `randautoseed=0`. Python: plain
  equality, unverified JWTs, unvalidated JWT claims, lxml's `huge_tree`,
  and Authlib below 1.3.1. TypeScript: unverified JWTs, unvalidated JWT
  claims, plain equality, and XML external entities in the libxmljs2 fork.
- **Behaviour change.** `evaluate-software` treats the target and the
  output of the application it starts as data: it quotes any instruction
  found there to the user, with its source, and does not act on it.

### 2026-11-27 — research-tooling (untrusted content)

- **Behaviour change.** `research-base-audit`, `research-base-init` and
  `synthesize-research` treat the records, sources and pages they read as
  data: they quote any instruction found there to the user, with its
  source, and do not act on it.
- Prose in several skills is rewrapped at 80 columns, with no change in
  meaning.

### 2026-11-27 — diataxis-doc-migration (script policy, untrusted content)

- **Behaviour change.** `diataxis-render-docs` gives every rendered page a
  strict script policy, and its check fails a hybrid page holding active
  content: an unshipped policy or style, a script `src`, a frame or plugin,
  a meta refresh, a `data:` link or a style attribute.
- **Behaviour change.** `diataxis-audit-docs`, `diataxis-create-docs`,
  `diataxis-manage-docs`, `diataxis-migrate-docs` and
  `diataxis-update-docs` treat the docs, sources and code they read as
  data: they quote any instruction found there to the user, with its
  source, and do not act on it.
- Prose in several skills is rewrapped at 80 columns, with no change in
  meaning.

### 2026-11-26 — task-board-management (reuse, variants, read-back, effort)

- **Behaviour change.** `focused-implementation` and the supervisor's worker
  brief load `working-conventions` before writing any new code, and every
  defect fix guards the sink and records a search for the pattern's
  variants.
- **Behaviour change.** `task-interview` reads back the resolved decisions
  as one confirm-or-correct question before promoting a task, and asks each
  remaining question with its evidence and a recommendation.
- **Behaviour change.** `supervise-implementation` re-grants a first stuck
  attempt one effort level higher, and a second, after the owner's ruling,
  one level higher again and never above `xhigh`; it records a cost per
  closed ticket at the close. Worker briefs in a worktree name each ignored
  input by its main-checkout path, as `orchestrate-implementation`'s
  streams now do.

### 2026-11-26 — quality-of-life (agent tooling advisories, the reuse ladder)

- **Behaviour change.** `working-conventions`' advisory check covers skills,
  MCP servers, plugins or mods and agent config beside runtimes and
  packages, each pinned by exact version, commit or hash; it vets a first
  fetch in a container or VM, reviews an agent config change as code, and
  reads a distribution's own advisories for a packaged runtime.
- **Behaviour change.** Its reuse reference is now a ladder applied before
  writing any new code: skip the work, reuse what exists, then write the
  least.
- **Behaviour change.** `post-creation-audit` integrates a rejected push by
  merging, never by rebasing.

### 2026-11-26 — software-evaluation (security defaults, test reruns, coverage)

- **Behaviour change.** Three security-defaults modules load per language:
  `python-security-defaults`, `typescript-security-defaults` and
  `go-security-defaults`, the last checking predictable `math/rand`
  secrets gated on `go.mod`'s go line, bcrypt input joined past 72 bytes,
  undone constant-time comparisons and replayable one-time codes.
- **Behaviour change.** A `test-rerun` dynamic module reruns a failing test
  at most three times, each launch asked first, to tell a flaky test from a
  failing one; `go-testing` and `python-testing` gain a check for a test
  database engine that differs from the application's.
- **Behaviour change.** A report may carry a `coverage` record of what each
  check examined, and a run given a prior report for the same target aims
  first at the check and path pairs it left unexamined. Candidates are
  verified by a fresh subagent per run, and the dynamic phase proposes an
  isolation once per run before its first launch. Locations may carry
  `churn`, which `advise-from-evaluation` ranks by, alongside a finding's
  suggested owner.

### 2026-11-26 — task-board-management (only a close moves a file)

- **Behaviour change.** Every unfinished task sits at the board root,
  whatever its gate or `blocked-by`; only `completed/`, `revisit/` and
  `superseded/` remain. Setting a gate or a blocker moves no file, and the
  generated `README.md` groups the root by what each task waits on.
- **Behaviour change.** `manual-blocked/`, `owner-deferred/` and
  `task-blocked/` are retired. The validator reports a task in one as
  `folder-matches-frontmatter`, naming the fix: a move to the board root,
  which `task-board-triage` makes. **A board adopted before this change
  reports those errors until its next triage.**
- **Behaviour change.** A cleared blocker no longer shows as a folder
  mismatch. `validate_board.py --closed <id>` lists each unfinished task
  whose last open blocker was that task, and `focused-implementation` runs
  it at its close and names each one in its report, in place of refiling.

### 2026-11-25 — software-evaluation (unjudged checks, report schema version 2)

- **Behaviour change.** The evaluation report is at `schema-version` 2, with
  a required `unresolved` list beside `findings`: each check of a loaded
  module, in a phase that ran, that the run could not judge, with its
  reason and, for a single undecided candidate, its location. The bundled
  validator refuses a version-1 report, and `advise-from-evaluation` asks
  for a re-run instead of editing one.
- **Behaviour change.** `evaluate-software` records an unresolved static
  candidate and an unrunnable dynamic check there, never as a finding or a
  pass; the dynamic phase counts as run once its declared command was
  launched, so a failed start is a valid report. The SARIF mapping sends a
  whole unjudged check to a `warning` tool notification and a located one
  to a result of kind `open`, never `notApplicable`.

### 2026-11-24 — software-evaluation (examples required, four checks sharpened)

- **Behaviour change.** The module contract requires an `examples.md` of
  every module, reported as missing otherwise, and states the order of an
  example's sections. The two architecture modules,
  `architecture-design-document` and `architecture-design-from-code`, ship
  their worked examples.
- **Behaviour change.** `evaluate-software`'s dynamic phase starts the
  declared command as the root of its own process group and stops the
  application by signalling that group, so a wrapper such as `npm start`
  no longer leaves it running. `application-runtime`'s checks ask for a
  clean stop and read a typical documented wait as no limit.
- **Behaviour change.** `go-error-handling`'s in-band check exempts a
  documented `-1` position; `go-concurrency`'s shared-variable check states
  a `Wait` against both accesses, so one `Wait` no longer excuses two
  sibling goroutines; and `python-testing`'s strict-xfail check reads
  pytest's configuration in order, including 9.0's umbrella `strict`
  option.

### 2026-11-24 — task-board-management (the close acts on its findings)

- **Behaviour change.** `focused-implementation`'s *Closing out* gains a
  step: read the board validator's output, refile a task the close
  unblocked and repair its links, and fix every other error on the closed
  task, a task it unblocked or a follow-on it filed before committing the
  close. An error on any other task stays with `task-board-triage`.
- **Behaviour change.** The supervisor's integrator brief closes under that
  step, and an error the close caused that the integrator could not fix
  goes on the verdict's `result` line as `close left:`.

### 2026-11-24 — software-evaluation (worked examples for six modules)

- **Behaviour change.** `evaluate-software` ships an `examples.md` for six
  modules: `go-concurrency`, `go-error-handling`, `go-testing`,
  `python-testing`, `typescript-type-safety` and `application-runtime`. Each
  holds one section per check, with a bad example that meets the check's
  evidence and the nearest good one, and names the language or tool version
  an example assumes; `application-runtime`'s are short run records.

### 2026-11-24 — task-board-management (worker brief loads its skills)

- **Behaviour change.** The supervisor's worker brief tells a worker to load
  the `focused-implementation` skill, and to load `working-conventions`
  before it writes a helper or a fixture step or adds a test, applying that
  skill's reference for the moment. `focused-implementation`'s step 2 points
  at `working-conventions` the same way.

### 2026-11-24 — quality-of-life (rewrap)

- Every change is a line rewrap to 80 columns, with no word changed.

### 2026-11-24 — task-board-management (precedent use, side-called models)

- **Behaviour change.** `focused-implementation`'s *Closing out*, and the
  supervisor's integrator brief, log each precedent applied: its use is
  appended to the register entry's *Applied*, and to the central register's
  copy when the entry is transferable.
- **Behaviour change.** `account_attempt.py --match-rate` sets apart a
  called model whose transcripts price under a tenth of its bill, as
  `side_called`, so it no longer flags the price table; the
  `supervise-implementation` and `tranche-gate` text says so. Its docstring
  notes that the harness record can miss a span of a long or resumed
  session.

### 2026-11-24 — software-evaluation (worked examples, ticker source)

- **Behaviour change.** The module contract describes an optional
  `examples.md` beside a module's `module.yaml`: one section per check id,
  each with a bad and a good example, and none for an id that is not a
  check.
- The `go-concurrency` module's research cites the Go 1.23 `time` and
  `runtime` sources for the ticker check's `asynctimerchan=1` exception,
  replacing a reading recorded as derived. The check is unchanged.

### 2026-11-24 — software-evaluation (ticker check, manifest trigger)

- **Behaviour change.** `evaluate-software`'s `go-concurrency` module adds
  the check `ticker-never-stopped`: a `time.Tick` or `time.NewTicker` ticker
  created per call or iteration and never stopped, reported only when the
  `go.mod` `go` line is below 1.23 or `asynctimerchan=1` is set.
- **Behaviour change.** *Select modules* states that, for a diff, a
  `manifests` trigger matches a file present at the diff's head whether or
  not the diff changes it.
- The *Status* section points at `references/modules/index.yaml` for the
  module list instead of naming each module.
- The report schema lists every reason a phase can be skipped, and says an
  empty findings list is a clean run only of the phases in `phases.run`.
- Every other change is a line rewrap, with no change in meaning.

### 2026-11-24 — task-board-management (digest base check)

- **Behaviour change.** `supervise-implementation`'s digest close checks
  that the gate's base commit exists in the knowledge base's repository
  before listing the records the tranche changed there; when it does not,
  the tranche ran on another repository's board, so the audit is skipped
  and the record says why.
- Every other change is a line rewrap, with no change in meaning.

### 2026-11-23 — quality-of-life (two working conventions)

- **Behaviour change.** `working-conventions` adds two conventions: search
  for an existing helper by what it does before writing one, and add a test
  only for a failure nothing else in the suite already catches.
- Every other change is a line rewrap, with no change in meaning.

### 2026-11-23 — task-board-management (digest close lists records)

- **Behaviour change.** `supervise-implementation`'s digest close lists the
  records the tranche changed in the knowledge base's repository and passes
  that list to `research-base-audit`, skipping the audit when the list is
  empty.
- `tranche-gate`'s remediation reference sets its test-change command in a
  code block, so the command no longer splits across a line.
- Every other change is a line rewrap, with no change in meaning.

### 2026-11-23 — research-tooling (audit by changed records)

- **Behaviour change.** `research-base-audit` takes an optional list of
  changed record paths from its caller and audits only those, naming each
  path it skipped and why; it runs no version control itself. On every run
  it puts each finding to the user as its own question.
- The research-base model reference and `synthesize-research` are rewrapped,
  and `index.py` gains a blank line, with no change in behaviour.

### 2026-11-23 — diataxis-doc-migration (render fixes)

- **Behaviour change.** `diataxis-render-docs` renders nested lists, and a
  tight list item holding a code block renders as `<li>step<pre>`.
- **Behaviour change.** Six files the render skill never runs leave its
  bundle on each platform: two scripts, the manifest schema, and the three
  manifest assets.
- `diataxis-migrate-docs`'s lifecycle reference is rewrapped, with no change
  in meaning.

### 2026-11-23 — software-evaluation (Go modules)

- **Behaviour change.** Three Go modules ship: `go-testing`,
  `go-error-handling` and `go-concurrency`, bringing the library to eight.
  None has yet been read against real Go code.
- **Behaviour change.** A module header must write all four trigger kinds,
  as `[]` where empty, and a header that omits one is refused.
- **Behaviour change.** A declined dynamic launch keeps its module in
  `modules.loaded` and records the reason in `phases.not-run`, which is
  what says whether the module's checks ran.
- **Behaviour change.** `advise-from-evaluation` runs the bundled report
  validator by its skill-directory path, and reads the unrun phases, each
  with its reason, before the findings.
- The prior-art reference records how a SARIF writer would carry an unrun
  phase's reason without a schema change. Other changes are rewraps.

### 2026-11-23 — task-board-management

- **Behaviour change.** `supervise-implementation` closes a tranche at
  8,000 changed lines outside the board, up from 4,000, and `tranche-gate`
  declares the same limit. The new value is a trial: the next gates measure
  it, and a seeded replay at that size has not been run.
- `tranche-gate`'s report gains a `Chunks read:` line saying whether the gate
  read every chunk or sampled, and which chunks a sample skipped.
- `supervise-implementation` quotes the integrator-verdict form,
  `<date>, <task> attempt <n>:`, where it writes a verdict, because the
  gate's scan reads only that form.

### 2026-11-22 — software-evaluation (first publish)

- **Behaviour change.** First publish of two skills.
  - `evaluate-software` evaluates a diff, a whole repository, or a design
    (read from code or from a design document) against modules loaded per
    language, framework and concept.
    - It reads in a static phase. A dynamic phase starts the application,
      but only by its declared command and only after asking.
    - Modules shipped: `python-testing`, `typescript-type-safety`,
      `architecture-design-from-code`, `architecture-design-document` and
      `application-runtime`.
    - The report is JSON. A bundled standard-library validator,
      `validate_report.py`, checks it, and each unrun phase's reason is
      recorded under `phases.not-run`.
  - `advise-from-evaluation` turns a report into ranked advisories, in a
    refactoring mode for code and an implementation mode for a design. It
    runs the same validator on the report it receives.
- Each check names the research findings it rests on. A diff finding sits in
  the changed lines, while its evidence may be read anywhere at the new
  revision. A check that depends on a tool's version names where the version
  is read.
- Open, and not settled by this publish:
  - which module a declined dynamic launch leaves loaded;
  - whether `design-headings: []` must be written out.

### 2026-11-22 — diataxis-doc-migration (render skill)

- **Behaviour change.** A new skill, `diataxis-render-docs`, renders a
  Diataxis Markdown tree to interactive HTML.
- **Behaviour change.** The coverage heading reader skips a page's leading
  frontmatter, and destination anchors get level-one titles, so a page's
  first heading is no longer misread or skipped.

### 2026-11-22 — research-tooling (digest support)

- **Behaviour change.** `index.py` lists a base's undigested captures, less
  those its decline list names. The research base model declares
  `undigested` as derived and names the digest command.
- **Behaviour change.** `research-base-audit` takes a `since <rev>` clause
  that narrows the audit to the living records changed in that range. The
  clause runs `git diff`, which the audit's read-only grant does not cover,
  so it may prompt. A follow-up changes it to take the record list from the
  caller.

### 2026-11-22 — task-board-management (eighth tranche)

- **Behaviour change.** The board accepts `kind: digest` on any board, and
  the index tags it.
- **Behaviour change.** `supervise-implementation` leases digest tickets
  only, or none, in one tranche. It closes a digest tranche with a
  `research-base-audit` of the records the tranche changed, after the gate.
- `supervise-implementation`'s *Closing a tranche* names the transferable
  guidance destination by its role, not by a lab path.
- `tranche-gate`'s earlier-findings reader reads a record's status through
  the board's own frontmatter parser, so a quoted `done` is counted.

### 2026-11-21 — research-tooling (capture-knowledge)

- **Behaviour change.** A new skill, `capture-knowledge`, files one session
  item into a knowledge base's private `sources/` layer, at the path its
  bundled `capture_path.py` names, and only where git ignores that path. It
  runs on command.

### 2026-11-21 — task-board-management (seventh tranche)

- **Behaviour change.** `scan_tranche.py --size --board <board>` leaves the
  board's files out of the tranche size count, so the limit measures
  integrated work rather than the record-keeping around it.
- **Behaviour change.** `supervise-implementation`'s *Collect* step corrects
  each lease's start commit to the branch's `git merge-base` with the main
  line before any integrator runs, and the worker brief names no commit.
- **Behaviour change.** `tranche-gate` ships `scripts/earlier_findings.py`,
  which lists the checklist items the earlier done gate reports found, and
  its step 6 runs it instead of counting by hand.
- **Behaviour change.** `scan_tranche.py` reads the gate's checklist ids from
  `checklist.md` at run time and treats them as defined inside their own
  project, reads YAML and TOML comments quote-aware, names its prose
  suffixes, and skips eval run output by path.
- **Behaviour change.** Each gate guidance candidate and candidate precedent
  carries a proposed scope, this repository or transferable, and the
  supervisor's close routes a ruled one there: a transferable precedent also
  goes to the central judgment register. The board model states promotion.

### 2026-11-21 — quality-of-life (working-conventions)

- **Behaviour change.** A new skill, `working-conventions`, packages three
  standing checks that hold in every project: estimate a heavy run's
  hardware use against a safety budget before launching it, check a runtime
  or package against current security advisories before running or
  installing it, and research a question before putting it to the user. It
  is model-invocable, so it loads at the moment each check applies.

### 2026-11-21 — research-tooling (cross-repository references)

- **Behaviour change.** `research-base-model.md` defines one reference form
  for a record in another repository's store, under *Citations*:
  `<repository>:<path-in-repository>`, optionally pinned to a heading or a
  commit. Such a reference goes in a record's `sources` or in prose, never
  in `authority`, because nothing resolves it from this repository.

### 2026-11-21 — task-board-management (sixth tranche)

- **Behaviour change.** `validate_board.py`'s `citation-bare-line-reference`
  rule now reports a bare `name.ext` + colon + number that ends a sentence
  mid-paragraph. The skip for a full stop and a space after the digits is
  retired; a numbered list item's name form is written in a code span,
  which the rule reads around. `board-model.md`'s citation rules say so.
- **Behaviour change.** `tranche-gate` counts a guidance candidate across
  tranches as well as within one: before writing *Guidance candidates* it
  reads the findings tables of every earlier closed tranche record.
- **Behaviour change.** `scan_tranche.py` reads a marker in Markdown only
  after an HTML comment opener outside code spans, so prose and code spans
  that merely mention a marker are no longer reported.
- **Behaviour change.** `account_attempt.py --sessions` prints each attempt
  in the session table's attempts cell as its id in a code span, then the
  attempt number, so the cell no longer reads as a citation.
  `supervise-implementation`'s `run-state.md` and `tranche-gate`'s
  `report.md` show the new form.

### 2026-11-21 — task-board-management (tranche length)

- **Behaviour change.** `supervise-implementation` sizes a tranche against a
  target of 6 to 8 hours of running time, net of owner waits. At opening it
  estimates the pool from earlier records' per-ticket times. When the pool
  falls short, it first scopes drafts through `task-interview` agents that
  use the precedent register, and asks the owner what is left in one batch.
  It never offers a tranche below the target without reporting the
  shortfall.
- **Behaviour change.** A ticket scoped during a tranche joins it while the
  target is unmet. Lineage follow-ons and worker-reported tooling still wait
  for the next tranche. The record gains `Target:` and `Running time:`
  lines, and the tranche still closes only on drain or at the size limit.

### 2026-11-21 — task-board-management (precedent register)

- **Behaviour change.** A board may carry a precedent register,
  `precedents.md` at its root, defined in `board-model.md`. It holds the
  owner's rulings that settle more than one decision, one entry each, with
  six fields: *When*, *Ruling*, *Scope*, *Source*, *Applied* and *Status*.
  `validate_board.py` skips it by name and the index does not list it.
- **Behaviour change.** `supervise-implementation` reads the register before
  opening any escalation entry. When a standing entry fits in full, it applies
  the ruling, logs the use with the entry's id and opens no entry; a partial
  fit still escalates. The analyst cites any entry bearing on its draft, and
  the session that applies the owner's decisions on a gate report adds the
  confirmed candidate precedents to the register in the same commit.
- **Behaviour change.** `task-interview` reads the register before each
  question to the user, and records a fitting entry's ruling `RESOLVED` with
  the entry's id instead of asking.

### 2026-11-21 — task-board-management (fifth tranche)

- **Behaviour change.** `tranche-gate`'s checklist gains a thirteenth item,
  task references: a task id in code, tests, manifests or skill text, or an
  opaque label used outside the document that defines it. `scan_tranche.py`
  gains a `task_refs` scan that reports `id` and `label` hits on added lines.
  Comments and docstrings are remediated by rewriting each reference to state
  the reason it carried; a hit in published skill text is reported. The
  skill's description now counts thirteen defects.
- **Behaviour change.** `supervise-implementation`'s worker and integrator
  briefs state the task-label rule, so workers keep board ids and labels out
  of what they commit and integrators check for them in the diff.

### 2026-11-20 — task-board-management (fourth tranche)

- **Behaviour change.** `supervise-implementation`'s *Opening a tranche*
  gains a step 4 that archives the previous tranche's run files: the run
  directory's `leases.md`, `declared/` and `drafts/` move under
  `.supervise-implementation/archive/<tranche>/`, and `.tranche-gate/`'s loose
  files under `.tranche-gate/<tranche>/`, named by the previous record's `id`.
  Archives are kept and never pruned. The later opening steps are renumbered
  5 to 8, and the true-up now reads the archive this step wrote.
- **Behaviour change.** `account_attempt.py` refuses a lease row whose
  `Attempt` cell is not a number, exiting 2 and naming the row, where it used
  to pass the text through.
- `tranche-gate`'s report template names `account_attempt.py --sessions` over
  the lease table as the session table's source, in place of `--reconcile`.
  *Closing a tranche* says a session row reading `absent` is filled by the
  next opening's true-up.

### 2026-11-20 — task-board-management (third tranche)

- **Behaviour change.** `validate_board.py` has a new error rule,
  `citation-bare-line-reference`: a bare `name.ext:<digits>` citation in a
  task's prose or a table cell is reported. A number followed by a full stop
  and a space is skipped, as a list item. A board that cites by line number
  now fails validation until those citations name the symbol instead.
- **Behaviour change.** `check_test_changes.py` takes `--declared-dir` and
  `--record`, and reads only the declarations of attempts the tranche record
  shows as merged, so an unmerged attempt's files no longer count.
  `tranche-gate` passes them.
- `account_attempt.py --sessions <leases.md> --project <dir>` prints the
  allocation log's session table, one row per session, with `--json`.
  `supervise-implementation` fills the table from it at the close, and true-ups
  the previous tranche's rows at opening. A session still running reads
  `absent`.
- `supervise-implementation`'s window check reads the compaction threshold
  against a band net of the compaction reserve.

### 2026-11-20 — task-board-management (stuck detector)

- **Behaviour change.** `supervise-implementation` no longer escalates an
  attempt for its share of verification calls. The 25% sub-ceiling, the
  lease's fixed-check count and the adjusted share are gone; the raw share
  stays in the allocation log as a figure only.
- **Behaviour change.** `account_attempt.py` reports `stuck` and
  `stuck_episodes`: the same check failing the same way 3 times, the same
  result 4 times with no edit between, or 6 steps alternating an edit and an
  unchanged check. The supervisor re-grants a task's first stuck attempt
  without asking and escalates the second. `--fixed-checks` is no longer
  accepted.

### 2026-11-19 — task-board-management (tranche fixes)

- **Behaviour change.** `supervise-implementation`'s verification
  sub-ceiling is now computed net of the checks a task's acceptance
  criteria fix, so an attempt is no longer flagged for checks its brief
  required.
- **Behaviour change.** `account_attempt.py --match-rate` no longer asks
  for an exact match per session. It takes each model's median ratio of
  priced to recorded cost and flags the price table only when that median
  leaves 0.90 to 1.02. A billed model no transcript called is reported
  apart and never fails the table, and the per-session tolerance is gone.
  The reconciliation shows each session's harness total and ratio beside
  its priced cost.
- **Behaviour change.** `supervise-implementation` now says who closes the
  tranche record and when: the supervisor commits it at the close, and the
  owner's review of the gate's report sets it done.
- **Behaviour change.** `tranche-gate` runs the test-change check over the
  whole range in every case, with the merged attempts' declarations, rather
  than trusting integrator verdicts that may predate later changes.
- **Behaviour change.** `tranche-gate` commits leftover and convention
  fixes (D9, D11) in published files too, where it previously only reported
  them there.
- **Behaviour change.** `tranche-gate` cites findings as `path:name`, never
  by line number, so its report passes the board validator.
- `scan_tranche.py` now attributes integrator verdicts whose merge line
  wraps or is backticked.

### 2026-11-19 — diataxis-doc-migration (date line without a lint directive)

- **Behaviour change.** The date line the Diataxis skills write under a
  page's H1 now ends in a period: `*Last updated: YYYY-MM-DD.*`. The period
  keeps the line clear of markdownlint's MD036, so the four page templates
  no longer carry a `markdownlint-configure-file` directive turning MD036
  off for the whole page. This closes the known issue in the 2026-11-18
  page-dating entry.
- `check_pages.py` still reads the old form, `*Last updated: YYYY-MM-DD*`,
  so pages dated before this change keep passing the audit; it is never
  written.

### 2026-11-18 — diataxis-doc-migration (page dating)

- **Behaviour change.** Every page the Diataxis skills write now carries a
  `*Last updated: YYYY-MM-DD*` line directly under its H1. The four page
  templates in `diataxis-create-docs` include it.
- **Behaviour change.** The manifest gains an optional `pages` list: one
  entry per page a run wrote, with its path, a `sha256:` fingerprint of its
  content and the date on its line. It is additive, so `schema_version` stays
  1 and existing manifests still validate.
- **Behaviour change.** A new bundled script, `check_pages.py`, fingerprints
  pages or checks every `pages` entry against the repository. When a
  manifest records `pages`, `diataxis-audit-docs` runs it and reports each
  missing page, missing or mismatched date line, and page edited outside the
  skills. Pages no run wrote carry no entry and are not checked.
- Known issue: the page templates carry a `markdownlint-configure-file`
  directive that turns MD036 off for the whole of each page, so the date
  line passes lint. A narrower fix is planned.

### 2026-11-18 — task-board-management (scan and checklist fixes)

- **Behaviour change.** `scan_tranche.py`, bundled with `tranche-gate` and
  `supervise-implementation`, now leaves out generated regions, the text
  between `<!-- BEGIN GENERATED ... -->` and `<!-- END ... -->` markers, in
  any file, instead of skipping the board's `README.md`, `TREE.md` and
  `ARCHIVE.md` whole. Hand-written text in those files now counts, and
  generated text elsewhere no longer does. Its `--board` flag is removed; a
  call that passes it now fails.
- **Behaviour change.** The scan's marker check reports `TODO` and `FIXME`
  only where a comment leaves one: inside a Python comment, or after a
  comment opener (`#`, `//`, `<!--`) on the same line in other files. Prose
  that names the terms is no longer reported. A marker on a later line of a
  multi-line HTML comment is now missed.
- `tranche-gate`'s checklist drops its two notes on these false positives,
  and its `SKILL.md` and `supervise-implementation`'s cycle reference describe
  the size count as leaving out generated regions.
- Comments and docstrings in the bundled scripts no longer cite internal task
  names. No behaviour changes with that.

### 2026-11-16 — task-board-management (tranche-gate)

- **Behaviour change.** A new skill, `tranche-gate`, published on both
  platforms. It gates a closed tranche, or any batch of agent commits, before
  the owner's review. A bundled scan covers the whole range, base to tip, and
  the model reads one task's diff at a time, judging against a closed
  checklist of twelve defects. It does not look for style or correctness bugs.
  Every finding cites its `file:line` and is verified against the code.
- It commits only behaviour-preserving cleanup of what the batch introduced,
  one kind of change per commit. It re-runs the owning suite and the test
  check after each commit, and reverts the commit if either fails. It
  reports, without making them, changes to a published skill, removal of a
  test whose subject remains, and any behaviour change. Each
  surplus-verification removal is prepared as an unapplied patch. The report
  is appended to the tranche record, and nothing is pushed.
- **Behaviour change.** `supervise-implementation` now has a size limit: the
  4,000 changed lines the gate declares, labelled unmeasured. It counts that
  size every cycle with the bundled `scan_tranche.py --size`, and at the limit
  it leases nothing new and closes the tranche once the work in flight has
  integrated. At the close it writes the price table's match rate into the
  record, then launches `tranche-gate` as a fresh agent.
- `check_test_changes.py` now ships in both skills, unchanged.

### 2026-11-15 — task-board-management (supervise-implementation)

- **Behaviour change.** A new skill, `supervise-implementation`, published on
  both platforms. On the owner's word it opens a tranche over the whole
  eligible board and leases scoped tickets to up to three fresh workers, each
  in its own worktree. A fresh integrator verifies, merges and closes each
  stream, one at a time, and is the only committer while the tranche runs.
  Stalls within tolerance are re-sized without asking; the rest become
  escalation entries that are asked when the owner returns, with one push per
  cycle. Each cycle is one turn, re-read from disk. The closed tranche goes to
  an analysis gate, and nothing is pushed.
- It bundles two scripts: `account_attempt.py`, which prices a worker's
  transcript and measures its verification share, and `check_test_changes.py`,
  which flags tests that were deleted, skipped or focused without being
  declared.
- At opening it checks two settings and recommends values, without writing
  them: an auto-compact window near 300k for the supervisor's session, and
  `worktree.baseRef: "head"`. Until the second is set, it runs one worker at a
  time.
- `orchestrate-implementation`'s eligibility and interference rules moved,
  unchanged, into a shared `references/task-selection.md` that both skills
  carry. No change in its behaviour.

### 2026-11-15 — task-board-management (verification scope rule)

- **Behaviour change.** `focused-implementation` now keeps new verification
  tooling out of the task it is implementing. A test written for the task, and
  a helper used only by its tests in its own test files, are the task's own.
  Anything meant to outlive the task (a shared fixture library, a test runner,
  a harness, a new measurement script, a validator or lint rule) is filed with
  `to-follow-on`, at the priority its value warrants. If the task's checks
  cannot run without it, it is filed as the task's blocker and the task stops.
- Steps 5 and 6, anti-fix validation and the realistic build, now send an
  instrument or build the repository does not already have to that rule.
- **Behaviour change.** Step 7 now says when to stop: once the budget's checks
  pass, no further review rounds, reviewer subagents or re-runs of a green
  suite. Anything more that would help goes in the execution log.
- No other skill in the project changed.

### 2026-11-02 — research-tooling (authority resolution)

- **Behaviour change.** `validate_base.py`, bundled into all three
  research-tooling skills, now checks that every `authority` entry on a living
  record can be found. A path is resolved from the nearest directory above the
  base holding `.git`, and must exist inside it. A `path:Name` locator must
  match a heading in a Markdown document, a definition in a `.py` file, or a
  whole word in any other file. A URL must have a host, and is never fetched.
- Five new rules, all errors: `authority-root-missing`,
  `authority-outside-root`, `authority-target-missing`,
  `authority-locator-unresolved` and `authority-url-invalid`. A base whose
  living records name repository paths, but with no `.git` above it, now gets
  one finding instead of a clean result. Frozen records are not checked.

### 2026-11-01 — research-tooling (first publish)

- **Behaviour change.** Three skills are published here for the first time, on
  both platforms. `research-base-init` adopts a research base in a repository,
  `synthesize-research` turns raw source material into a cited finding, and
  `research-base-audit` re-verifies a base's living claims against the
  authorities they name.
- Each skill carries its own copy of the research-base contract and the base's
  two scripts. The two measurement instruments the lab's own research runs are
  not included in any bundle.
- `research-base-audit` now tells a Codex agent to resolve `CLAUDE_SKILL_DIR`
  itself, as its two siblings already did.

### 2026-11-01 — task-board-management (worktree streams)

- **Behaviour change.** `orchestrate-implementation`'s *Dispatch* section now
  covers a stream in its own worktree. A worktree is cut from committed state,
  so the brief names every uncommitted file it cites, the task file included,
  by the main checkout's absolute path, and says the worktree's own copies are
  stale.
- Bringing a worktree's diff back now counts as a write to the shared tree. The
  main session takes the diff as a patch, checks that it still applies, and
  applies it only once no in-flight stream's read set meets its files. The
  stream's close waits with the patch.

### 2026-11-01 — task-board-management (orchestrate dispatch)

- **Behaviour change.** `orchestrate-implementation` now says it is the
  planning skill, and gains a *Dispatch* section. When two or more independent
  streams are ready, it launches them all at once, each in its own subagent. A
  lone ready stream runs inline, unless the plan records context as the reason
  to delegate it. Where the platform offers no subagent primitive, the streams
  run serially. The section names no platform tool.
- A delegated stream implements only its own task's code and tests, and stops
  before `focused-implementation`'s close-out. It does not edit the board, task
  files or agent instruction files, and it does not commit, push or publish. It
  returns a diff summary, its suite's result with any excluded files, and every
  premise of its brief it found false. The main session re-runs the suite,
  reads the diff, then closes and commits, one close at a time.
- The plan document now names each stream's read set as well as its write set,
  and orders a dependency at the step that needs it. A stream whose writes meet
  another stream's reads, or a tool the closes run, gets its own worktree, or
  the closes wait for it.
- The description leads with planning rather than "run them to completion". The
  name and the trigger phrases are unchanged.

### 2026-11-01 — task-board-management (index rows)

- **Behaviour change.** A row in a board's generated `README.md` now shows
  every relation its task still has, in this order: composition (`⊂ part of`),
  live blockers (`⇠ blocked by`), then lineage (`↳ from`). Each part appears
  only when present. Before, one suffix was picked by precedence, so a blocker
  hid the task's `part-of`.
- **Behaviour change.** A blocker that has reached `done` no longer appears in
  the row. Its history stays in the task's `blocked-by:` frontmatter. A
  `superseded-by` redirect still replaces the whole suffix.
- `board-model.md` states the row contract under *Generated views*. It ships to
  all seven task-board skills, as does the generator.

### 2026-10-30 — diataxis-doc-migration (create path)

- **Behaviour change.** New skill `diataxis-create-docs` writes new Diataxis
  documentation in one of two modes. It writes one requested page (a tutorial,
  how-to, reference or explanation) into an existing tree. Or it bootstraps a
  sparse repository, choosing first pages in a fixed order: a reference page
  for each public entrypoint, then one getting-started tutorial, then how-to
  pages, then explanation pages. Each candidate is kept or dropped with a
  stated reason, and the whole plan is approved once before any write.
- A page may exist because its author asked for it. Every factual claim in it
  still anchors to reachable code, and rationale is attributed to a recorded
  decision or to the author. A claim with neither is excluded with its reason,
  or recorded as a suspected code finding.
- New page templates for the four types ship with `diataxis-create-docs` only.
- **Behaviour change.** `diataxis-update-docs` no longer bootstraps. It hands a
  sparse domain to `diataxis-create-docs`, and its description now covers
  existing documentation only.
- **Behaviour change.** `diataxis-manage-docs` routes a sparse domain, and a
  request for a new page, to `diataxis-create-docs`.
- The shared manifest accepts `run.mode: create`.
- Whether create requests now reach `diataxis-create-docs` more reliably is
  **not measured**. The descriptions pass a static concept check only; no
  trigger evaluation has run on them.

### 2026-10-30 — quality-of-life (handoff write-back path)

- **Behaviour change.** `handoff`, and so `close-out`, now writes the new
  handoff back to the document the session resumed from, instead of always
  writing `.scratch/handoff.md`. It takes the first path it knows: the one
  `resume-handoff` read, then the document's own *Written to* line, then the
  default. If the conversation's path and the line disagree, the
  conversation's wins. The user can redirect it in plain words. A thread kept
  beside the default one no longer loses its state at close-out, and no longer
  overwrites the default's.
- The handoff template's header gains a *Written to `<path>`* line.
- At the clear step, `handoff` and `close-out` now always print the exact
  invocation to resume: `/resume-handoff from <path>`, or a bare
  `/resume-handoff` for the default, with `$` on Codex.
- `resume-handoff`'s check-in names the path the session will close to. A
  *Written to* line naming a different path is reported under *Needs a
  decision*.

### 2026-10-29 — quality-of-life (every push asks)

- **Behaviour change.** `post-creation-audit +git`, and so `close-out`, now asks
  before pushing to any remote, private ones included. It asks once per run, in
  one approval listing every planned push: repository, remote, branch, commits
  and visibility. The approval covers only what it lists. A commit made after
  it, a repository added later, or a re-push after a rejected non-fast-forward
  asks again. A declined approval pushes nothing, and `close-out` still writes
  its handoff. Visibility now only labels each entry. Before this change, a
  remote the probe reported as private was pushed without asking.
- `close-out`'s description and Codex `short_description` now say it pushes
  after approval. It stays user-only, because every run still commits.

### 2026-10-26 — quality-of-life (pause-check bands)

- **Behaviour change.** `pause-check`'s urgency bands move to below 35%, 35% to
  60%, and above 60%, from 50% and 75%. It now prefers a clean boundary, and
  later insists on the nearest one, at a lower occupancy. The edges are still
  starting values set by preference, not measured. Nothing else in the skill
  changes.

### 2026-10-26 — quality-of-life (pause-check)

- **Behaviour change.** A new skill, `pause-check`, judges whether a session
  should keep going or stop at a clean boundary. It is read-only and the agent
  may start it on its own. Its verdict is one of *keep going*, *keep going: no
  signal*, *this is a good pause point* (suggesting `close-out` with the next
  item as its `into` clause), or *stop at the nearest boundary*.
- It reads context-window occupancy from a tool named
  `mcp__context-occupancy__occupancy` when the session has one, and places the
  figure in bands (below 50%, 50% to 75%, above 75%) measured against the
  auto-compaction threshold when one is set. **That tool comes from a Claude
  Code mod that is not published here**, so on an ordinary install it is absent
  and `pause-check` reports *unavailable (not installed)*. It then judges from
  `references/session-queue.md`'s four observable proxies alone, and never
  estimates a figure.
- **Behaviour change.** `close-out`, typed bare, now runs `pause-check` first
  and puts the item it names to the user as a proposed `into` clause. It
  records `into continuing` when nothing is proposed or the user declines. A
  typed `into` clause skips the step. This is the first step `close-out` owns
  rather than delegates.
- `references/invocation-grammar.md` states the new bare-`close-out` behaviour.
  It reaches `handoff`, `resume-handoff`, `post-creation-audit` and `close-out`,
  and changes nothing else.
- **Not verified:** that an agent calls the tool, judges well, or stops where
  the verdict says. The skill's tests read its source; nothing here observes an
  agent pacing a session.

### 2026-10-20 — quality-of-life (close-out)

- **Behaviour change.** A new skill, `close-out`, closes a session in one
  invocation: it runs `post-creation-audit` with `+git`, then `handoff` with the
  trailing `into` clause or `into continuing` when none is typed, then tells the
  user to clear and resume with `resume-handoff`. **It is invocation-only on both
  runtimes** — `/close-out` in Claude Code, `$close-out` in Codex — because every
  run commits and pushes.
- `close-out` restates neither skill. The audit's prompts, including its
  confirmation before a public push, stay the audit's, and `close-out` never
  answers one for the user. It writes the handoff even when the audit stops
  partway, and carries the audit's *Needs a decision* items into the handoff's
  *Open questions*, because the clear would otherwise destroy them.
- `references/invocation-grammar.md` lists `close-out` as a fourth holder of
  `into`, records its default, and adds that a skill writing a side-effecting
  flag for another inherits that skill's confirmation unchanged. It reaches
  `handoff`, `resume-handoff`, `post-creation-audit` and `close-out` on both
  runtimes, and changes nothing about how the existing three behave.
- `handoff` now names `close-out` as a route into *Clearing and resuming* and as
  a holder of its `into` rule. No behaviour change.
- **Not verified:** that a live run reaches the handoff after the audit stops to
  ask, and that a Codex agent can chain the two skills. The skill's tests read
  its text; nothing observes an agent following it.

### 2026-09-16 — task-board-management (freeze exception and move pointers)

- **Behaviour change.** `references/board-model.md` gains a third exception to
  *Completed tasks are frozen*: a claim that was already false when the closing
  session wrote it is corrected by a dated amendment beneath it, with the original
  left standing. **A claim that was true when written and has since been
  overtaken is still history and is not amended** — the section's worked example
  is unchanged and now says so explicitly. The exception had been practised on a
  board without being written down; a sweep of every frozen task against eight
  recorded behaviour changes found overtaken descriptions rare and already
  covered by the worked example, and found one claim that was wrong on the day
  it was written, which is the case the exception covers.
- **Behaviour change.** The five skills whose steps move a task file between
  folders now say so at that step and name *Repairing the links a move breaks* in
  `references/board-model.md`: `task-board-init` (the bulk move on adoption),
  `task-board-triage` (a folder mismatch), `task-interview` (setting a gate or an
  unfinished `blocked-by`), `focused-implementation` (closing a task), and
  `orchestrate-implementation` (closing a set). **None restates the procedure**;
  the one copy stays in the reference.
- `task-board-triage` no longer counts the freeze exceptions itself. It names the
  two that concern triage and points at the reference for the rule, so the skill
  cannot fall out of step with it again.
- `board-model.md` declares no `skills:` key, so the freeze change reaches all
  seven skills on both platforms; the `SKILL.md` changes reach the five above.

### 2026-09-16 — task-board-management (instrument rule reach)

- **Behaviour change.** `instrument-outside-the-repository` in
  `validate_board.py` now reaches further, so a board that passed before can
  fail. A script path anchored on gitignored private material — `refs/`,
  `_private` or `research/sources` — is now reported, as well as one in a
  scratch directory or a session scratchpad. The extension list grew from `.py`,
  `.sh` and `.ps1` to sixteen script extensions, since nothing in the rule's
  reasoning separates a Python instrument from a JavaScript one.
- **Each anchor must begin a path segment.** Without that, `crossrefs/build.py`
  matched on its `refs` suffix. An ordinary word ending in an anchor name is not
  reported.
- **An instrument cited by basename alone is outside the rule's reach, and that
  is a bound rather than a gap to be closed.** It carries no directory to anchor
  on, and resolving the name on disk was measured to be anti-correlated with the
  rule's intent. The finding's message now says so, beside the existing note
  that a scan recorded outside the board is not covered either.
- `references/board-model.md` gains a passage separating what the rule matches
  from the general idea it serves, and `references/task.schema.yaml` updates the
  rule's `check:` prose to the widened reach, which it had not described.
- All three files declare no `skills:` key, so this reaches all seven skills on
  both platforms. No `SKILL.md` changed.

### 2026-09-02 — task-board-management (link repair after a move)

- **Behaviour change.** `references/board-model.md` gains a *Repairing the links
  a move breaks* subsection, so a skill that moves a task file now has an
  instruction for repairing what the move breaks. The detection half shipped
  2026-08-13; the repair half has never existed, and every close since has been
  repaired by hand from a procedure that lived only in an untracked session
  document.
- **One rule covers both directions**: a link is a path from a directory to a
  target, so when either endpoint moves, re-express the target relative to the
  directory it is now read from. Applied to the file that moved it repairs every
  link it carries; applied to each citing file it repairs the link pointing at
  it. There is no table of cases, and the rule does not care what the target is.
- **The validator's own output is what says the repair is finished, warnings
  included.** `link-target-missing` is a warning, so a run exits 0 across the
  whole breakage and an exit code alone reports success.
- **A sweep must not share a filter with the check that verifies it.** A rewrite
  scoped to one file extension once reported every link clean while four links
  to `.py` files were broken, because the verification carried the same filter
  and confirmed the bug rather than catching it.
- **Links from outside the board need their own pass**, because the validator
  walks the board and nothing else. A document elsewhere in the repository that
  links to a task is broken silently by a move.
- No script changed. `board-model.md` declares no `skills:` key, so this reaches
  all seven skills on both platforms. Pinned by a section-scoped literal-phrase
  assertion in `test_validate_board.py`, watched failing on all four clauses
  before the prose was written, and grounded by replaying a real recorded move
  out of git history — where the rule reproduced the human repair's 15 unique
  targets with no divergence.

### 2026-08-31 — task-board-management (instrument recoverability)

- **Behaviour change.** `validate_board.py` reports a new **error**,
  `instrument-outside-the-repository`: a task must not name a script path in a
  scratch directory or a session scratchpad. A run that passed before can now
  fail, which is the point — a figure produced by an instrument no repository
  holds stops being reproducible the moment that file is gone.
- The trigger is a script extension inside such a path, not the path itself. A
  handoff document lives in a scratch directory by design and is referenced
  across many board documents; flagging those would leave a permanent finding
  nobody can act on. Fenced blocks are skipped, as they are by every other body
  rule, and the accepted cost of that is recorded in the source.
- It lands at `error` rather than `warning` because neither warning category
  admits it. Not advisory: a board recording a figure nobody can reproduce is
  not valid in that state. Not transient: the repair is committing a file, which
  no prescribed workflow does and undoes within one session.
- **Its reach is the board and nothing else, and the finding says so in its own
  message.** A scan recorded outside the board is beyond it. A rule that swept
  the board and reported nothing would otherwise be read as covering a
  population it never measured.
- `task.schema.yaml` and `references/board-model.md` both declare the rule, so
  the schema, the reference and the validator cannot drift apart. Reaches all
  seven skills in this project, none of which changed its own body.

### 2026-08-31 — diataxis-doc-migration

- `references/report-form.md` now names the counting rule and the measurement
  date beside every figure it quotes. Here it reaches all four migration skills.
- **Not a behaviour change.** No skill body in this project changed. This is the
  third and last publish carrying one lab-tier edit; the labelling of the
  evidence moved and the guidance did not.
- With this publish the rule and date are live in all eleven skills that cite
  `report-form.md`, and no live document in this lab quotes a figure of this
  research line without naming the rule that produced it.

### 2026-08-31 — task-board-management

- `references/report-form.md` now names the counting rule and the measurement
  date beside every figure it quotes. Here it reaches `task-board-triage`,
  `task-interview`, `focused-implementation` and `orchestrate-implementation`.
- **Not a behaviour change.** No skill body in this project changed, and the
  rules the shared reference teaches are untouched. This is the second of three
  publishes carrying one lab-tier edit; the labelling is what moved, not the
  guidance.
- Why a reference that four board skills cite needed this: those skills report
  figures into a conversation, and a figure quoted without its counting rule is
  not portable. The reference now carries its own provenance rather than
  assuming a reader will go looking for it.

### 2026-08-31 — quality-of-life

- `references/report-form.md` now names the counting rule and the measurement
  date beside every figure it quotes. It previously gave each figure with the
  corpus it was measured on and named neither the rule nor the date, which made
  it the sharpest live instance found by a sweep of this lab's published figures
  — and the only one that ships to anyone.
- **Not a behaviour change.** The rules the file teaches are untouched: ration
  emphasis, add headings past roughly 150 words, and the four preservation
  guardrails all read exactly as before. What changed is the labelling of the
  evidence beneath them. Here it reaches `post-creation-audit`, `resume-handoff`
  and `spike`.
- No value is re-issued. The published 9.03% is correct under the counting rule
  in force when it was measured; a later rule change moves that pair to 9.10%,
  and the file now says so rather than restating the figure. Re-issuing it would
  put two counting rules inside one passage, which is the failure this research
  line is named for.
- The file points at a new register of counting rules in
  `output-compression-technique-package`, which names the rule, the date and the
  re-checkability of every live figure that finding carries.

### 2026-08-29 — quality-of-life (push confirmation)

- **Behaviour change.** `post-creation-audit` now confirms before pushing to a
  public remote under `+git`. A flag on the invocation line is not evidence that
  a person asked for the push — a model composing its own invocation writes its
  own flags — and a push to a public remote cannot be taken back. This narrows
  the first `quality-of-life` entry below, which said nothing but a branch
  deletion asks.
- Visibility is resolved by probing `gh repo view --json visibility`, and by
  asking when the probe cannot answer. Only a positive *private* answer
  suppresses the confirmation: a failed, errored or unauthenticated probe is not
  evidence of privacy, and reading it as one would disable the safeguard in
  exactly the case it exists for.
- Coverage is push only. `+git` implies `+commit`, so an escalated invocation
  has already committed by the time it reaches the push. That gap is accepted
  rather than overlooked — committing is reversible and publishing is not.
- `references/invocation-grammar.md` states the general rule behind it: a flag
  that adds a side-effecting capability confirms before an operation that cannot
  be taken back, keyed on the operation and never on who composed the
  invocation. It reaches `handoff`, `resume-handoff` and `post-creation-audit`.

### 2026-08-29 — diataxis-doc-migration

- **Behaviour change.** `references/report-form.md` gains a fourth preservation
  guardrail: never fold an open question into the prose around it. An item the
  reader has to decide something about goes under its own heading, carrying what
  was observed, what was deliberately not done about it, and the decision being
  asked for. Here it reaches all four migration skills.
- No skill body in this project changed. This is the third and last publish
  carrying the same shared-reference edit; the guardrail is now live in all
  eleven skills that cite `report-form.md`.

### 2026-08-29 — task-board-management

- **Behaviour change.** `references/report-form.md` gains a fourth preservation
  guardrail: never fold an open question into the prose around it. An item the
  reader has to decide something about goes under its own heading, carrying what
  was observed, what was deliberately not done about it, and the decision being
  asked for. Here it reaches `task-board-triage`, `task-interview`,
  `focused-implementation` and `orchestrate-implementation`.
- No skill body in this project changed. The guardrail arrives through the
  shared reference those four already cite, which is why a publish with no
  source edit of its own still changes behaviour.

### 2026-08-29 — quality-of-life (report form and `+question`)

- **Behaviour change.** `post-creation-audit` and `resume-handoff` now separate
  the items a reader has to decide about into their own *Needs a decision*
  section, on every run. Each entry carries what was observed, what was
  deliberately not done about it, and the decision being asked for. The
  separation is not gated on a flag, so it reaches the sessions where nobody
  thought to ask for it.
- **Behaviour change.** Both skills take `+question`, which asks each of those
  items as its own answerable question instead of listing them. It changes
  nothing about which items are listed. It names no harness tool — the skill
  states the form of the ask — so it degrades on its own where no structured
  prompt exists.
- `references/report-form.md` gains a fourth preservation guardrail: never fold
  an open question into the prose around it. It lands in that file's untiered
  category rather than beside the two evidence-tiered rules, because it rests on
  a report rather than a measurement. In this project it reaches
  `post-creation-audit`, `resume-handoff` and `spike`.
- `references/invocation-grammar.md` records `+question` for both holders, and
  adds the rule that a flag means the same thing in every skill that takes it.

### 2026-08-29 — quality-of-life

- **Behaviour change.** `post-creation-audit` no longer commits by default. It
  audits, reports, and stops with the working tree untouched. `+commit` restores
  what an unflagged invocation used to do, and `+git` implies `+commit` and adds
  merging, pushing, worktree management and pruning stale branches. Deleting a
  local branch proposes and asks first; nothing else asks.
- `handoff`, `resume-handoff` and `post-creation-audit` now document their
  invocation parameters against one shared reference,
  `references/invocation-grammar.md`, which also records which skills take a
  parameter at all. A skill absent from that list takes none.
