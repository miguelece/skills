---
sources:
  - id: saltzer-schroeder
    title: "The Protection of Information in Computer Systems, 1975, section on basic principles (Saltzer and Schroeder)"
    url: https://web.mit.edu/Saltzer/www/publications/protection/Basic.html
    date: 2026-11-26
  - id: owasp-authorization-cheat-sheet
    title: "Authorization Cheat Sheet (OWASP Cheat Sheet Series)"
    url: https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html
    date: 2026-11-28
  - id: owasp-top10-2025-a01
    title: "A01:2025 Broken Access Control (OWASP Top 10:2025)"
    url: https://top10.owasp.org/2025/A01_2025-Broken_Access_Control
    date: 2026-11-28
  - id: cwe-862
    title: "CWE-862: Missing Authorization (CWE 5.0)"
    url: https://cwe.mitre.org/data/definitions/862.html
    date: 2026-10-28
  - id: cwe-639
    title: "CWE-639: Authorization Bypass Through User-Controlled Key (CWE 5.0)"
    url: https://cwe.mitre.org/data/definitions/639.html
    date: 2026-10-28
  - id: owasp-asvs-5-v8
    title: "ASVS 5.0, V8 Authorization (OWASP Application Security Verification Standard)"
    url: https://github.com/OWASP/ASVS/blob/master/5.0/en/0x17-V8-Authorization.md
    date: 2026-11-28
  - id: django-login-required-middleware
    title: "Middleware reference, LoginRequiredMiddleware (Django 5.2 documentation)"
    url: https://docs.djangoproject.com/en/5.2/ref/middleware/
    date: 2026-11-26
  - id: aspnetcore-fallback-policy
    title: "Policy-based authorization in ASP.NET Core (Microsoft Learn)"
    url: https://learn.microsoft.com/en-us/aspnet/core/security/authorization/policies
    date: 2026-09-18
findings:
  - id: every-access-is-checked
    claim: >-
      Every access to every resource is checked for authority, on every
      request; checking most requests is not enough, because a single missed
      check exposes the resource, and a missing check is a weakness of its
      own.
    confidence: strong
    sources: [saltzer-schroeder, owasp-authorization-cheat-sheet, cwe-862]
  - id: one-mechanism-applied-everywhere
    claim: >-
      Access control is implemented once and reused throughout the
      application, configured globally, as a framework's filter or
      middleware, rather than applied to each route by hand, so that an
      endpoint added later is covered without anyone remembering it.
    confidence: strong
    sources:
      - owasp-top10-2025-a01
      - owasp-authorization-cheat-sheet
      - aspnetcore-fallback-policy
  - id: public-routes-are-marked
    claim: >-
      Where frameworks apply a check to every route by default, a route meant
      to be public is declared so explicitly, by a decorator or an attribute
      such as Django's login_not_required or ASP.NET Core's AllowAnonymous,
      so a public route is distinguishable by reading from one that was
      missed.
    confidence: strong
    sources: [django-login-required-middleware, aspnetcore-fallback-policy]
  - id: deny-by-default
    claim: >-
      Access decisions are based on permission rather than exclusion: the
      default is no access, the rules name the conditions under which access
      is granted, and anything they do not name is refused, except resources
      deliberately public.
    confidence: strong
    sources:
      - saltzer-schroeder
      - owasp-authorization-cheat-sheet
      - owasp-top10-2025-a01
      - cwe-862
  - id: design-states-where-authorization-is-enforced
    claim: >-
      An application's authorization documentation defines its rules for
      function-level and data-level access, and the application enforces
      them at a trusted service layer rather than in anything an untrusted
      caller controls. The standard does not itself say "central"; that
      word comes from the reuse finding above.
    confidence: evidenced
    sources: [owasp-asvs-5-v8]
  - id: each-object-is-checked-for-its-caller
    claim: >-
      Access is checked on every request for the specific record being
      reached, not only for the route: a caller who may reach one record of
      a type may not reach the others by supplying their identifiers, so the
      record's ownership is enforced, and an identifier that is random or
      hard to guess is not sufficient by itself.
    confidence: strong
    sources:
      - owasp-top10-2025-a01
      - owasp-authorization-cheat-sheet
      - owasp-asvs-5-v8
      - cwe-639
---

# Research: authorization

Read on 2026-11-26 at each source's own page: the basic-principles section
of Saltzer and Schroeder's paper, OWASP's Authorization Cheat Sheet, the
Broken Access Control entry of the OWASP Top 10:2025, CWE-862, the
authorization chapter of ASVS 5.0, Django's middleware reference and
Microsoft's page on ASP.NET Core authorization policies. Each `date` is the
page's own date where it gives one, CWE's release date and the Microsoft
page's revision date, and the reading date otherwise; the Saltzer and
Schroeder page carries no date of its own, so the paper's year is in its
title.

The object-level finding was added later, on 2026-11-28, when the cheat
sheet, the Top 10 entry and ASVS 5.0's chapter were read again at their own
pages and CWE-639 was read for the first time; their dates moved to that
reading, and the earlier findings they support still hold on it. The four
agree, so the finding is marked `strong`: A01:2025 lists viewing or editing
someone else's account by its identifier, insecure direct object references,
among broken access control's defects, maps CWE-639 and says model access
controls should enforce record ownership; the cheat sheet's section on
lookup identifiers asks for an access check on every request for the
specific object, and calls randomised identifiers not sufficient by
themselves; ASVS 5.0 requirement 8.2.2, at level 1, restricts data-specific
access to consumers with explicit permission to those items, to mitigate
insecure direct object references and broken object level authorization;
and CWE-639's mitigations ask that every data access be checked for the
user's privilege over the record requested, and list automated static
analysis among its detection methods.

The three principles are old and agree across fifty years of sources:
complete mediation and fail-safe defaults in Saltzer and Schroeder, deny by
default and checks on every request in OWASP's cheat sheet and Top 10, and
default deny in CWE-862's mitigations. Two framework pages show what the
principles look like in code: Django's `LoginRequiredMiddleware` and ASP.NET
Core's fallback policy each apply one check to every route, with a marker for
the routes meant to be public. Microsoft's page also shows the opposite
default, which is why the first check exists: without a fallback policy, an
endpoint with no authorization metadata requires no authorization at all.

## Whether a reading can verify each candidate

Four candidates were put to this module, three at its drafting and one
after. All four are kept, each narrowed until a finding can quote what it
rests on.

- **A route that bypasses the shared check its siblings use.** Whether a
  route is protected turns on how the whole application routes requests,
  which no single line shows. The check is therefore bounded to what a
  reading can trace: a shared point that siblings visibly pass through, a
  route visibly registered outside it, and no check or public marker of its
  own. Everything a reading cannot trace, routes built from data or by
  reflection, and checks a gateway or a framework configuration may apply
  outside the code read, is named unresolved rather than reported, so the
  check never reports a route as open on the strength of what was not read.
  A route with no siblings to compare against is out of its scope.
- **A decision that allows when no rule matches.** This one is a property
  of one function or one rule table, read whole: its fall-through path is
  quoted. A decision handed to a policy engine whose policies are not in the
  repository is unresolved.
- **A record loaded by the request's identifier with no caller scope.**
  Whether a query is scoped to its caller turns on the data model, but the
  data model is in the code where it matters: the record type's owner or
  tenant field is quotable beside the load that ignores it and the handler
  that takes the identifier. What a reading cannot see is a filter applied
  away from the query site, such as an ORM's global query filter, a default
  scope or manager, or a database's row security policy, or a check made in
  a repository, service or policy layer not read; each is named unresolved,
  so the check never reports a load as unscoped on the strength of what was
  not read. A record type with no owner or tenant field has nothing to
  scope by and is out of its scope. Comparing the identifier with the
  session's user is a check and is not reported, but the good example
  scopes the query itself, reaching the record through the caller's
  identity, as the cheat sheet advises where an object can be found that
  way.
- **A design that names no central authorization point.** A design document
  is read whole, so the absence of a named point is a property of the
  document, quotable as the sections describing how requests arrive. The
  check is limited to designs whose callers have different access, since a
  design with one kind of caller has nothing to authorize.

## What this does not cover

- **Object-level authorization the code read does not show.** The
  record-scope check reports only a load it can quote whole; a scope
  applied by a global query filter, a default scope or manager or a row
  security policy whose definition is not in the code read, or a check in a
  repository, service or policy layer not followed, leaves the load
  unresolved, so some real defects go unreported.
- **A framework whose default leaves unmarked routes open**, such as ASP.NET
  Core with no fallback policy, where no route is protected and so no
  sibling shows the shared point. The first check needs a sibling to compare
  against, and a check that reads a framework's global configuration would
  be per framework. One was considered and declined for now. The two
  frameworks whose own pages call a global default the secure form, ASP.NET
  Core's fallback policy and Django's `LoginRequiredMiddleware`, are not in
  the code the library serves. The frameworks that are do not treat a
  missing global check as a defect: Next.js's authentication guide calls an
  authorization check in its Proxy optional, says it should not be the only
  line of defence, and puts the secure check in a data access layer each
  route handler and server action calls
  (<https://nextjs.org/docs/app/guides/authentication>), and FastAPI shows
  an app-wide `dependencies=` list as an option, not a requirement
  (<https://fastapi.tiangolo.com/tutorial/dependencies/global-dependencies/>).
  The one static rule of this shape found, Semgrep's
  `csharp/dotnet/security/audit/missing-or-broken-authorization`, reports
  an ASP.NET Core controller marked neither `[Authorize]` nor
  `[AllowAnonymous]` at `INFO` severity and `LOW` likelihood, and does not
  read the fallback policy (<https://github.com/semgrep/semgrep-rules>).
  Where records belong to callers, the record-scope check reports a load
  with no caller predicate whatever the global configuration says, so that
  part of the case is covered. The decline is reopened when an ASP.NET Core
  or Django codebase is among the code the library serves.
- **Deny by default in a design.** A design that names its authorization
  point but not what that point does with a request no rule covers is not
  reported: the design check asks only for the point, the one candidate put
  to this module for designs.
- **Authentication**, the identity a decision rests on, and the strength of
  the rules themselves. These checks find where authorization is missing or
  fails open, never a rule that grants the wrong role.
- **Probing a running application** for an unprotected route. The static
  phase runs nothing, so a scanner or a request replayed as another user is
  a reference, never the mechanism.
