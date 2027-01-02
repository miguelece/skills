# Token rules

The conditions the token checks name. A check says which forms make a place a
candidate; the parts here decide whether it is reported, cleared or left
unresolved. A part named by several checks holds what they have in common, and
each check adds its own difference beside the mention ("here also"), in the part
itself by name, or in a part only it uses.

How to read a part:

- A name in backticks that starts with a hash sign is another part of this file.
  Where a part names one, read that one too.
- In a list headed "all of these", every line must hold. In one headed "one of
  these", a single line is enough.
- "This defect" is the defect of the check that sent you here.
- Three checks have short names here:
  - the signature check is
    `python-security-defaults/jwt-signature-not-verified`;
  - the claims check is `python-security-defaults/jwt-claims-not-validated`;
  - the client check is
    `python-security-defaults/access-token-client-not-checked`.

Contents, parts that more than one check or part uses:

- `key-supplier`: does the token or the request supply the verifying key?
- `declared-starts`: what environment is the service started with?
- `more-starts`: which other files are a start, and what sets no value?
- `configured-value`: what value does a TLS switch or a token URL have?
- `server-channel`: do the client and the URL of a server's request hold?
- `server-token-request`: did the server's own token request bring the token?
- `own-store-field`: is a stored token still the server's own?
- `sign-in-call`: did the server's own sign-in call bring the token?
- `at-hash-match`: does an ID token's signature cover the access token?
- `signed-userinfo`: did the server itself fetch the UserInfo response?
- `whose-access-token`: is the token that fetched the response the server's?
- `shown-for-this-app`: was that token issued for this application?
- `aud-names-an-api`: does a match on an access token's `aud` count?
- `skipped-check`: does a check that a setting can skip count?
- `other-access-token`: what holds for any other access token?

Contents, parts only the signature check uses, save where an entry says so,
whose forms and decisions they speak of:

- `verifying-parse`: does a verify count?
- `survived-failure`: does a verify count when the code goes on after it fails?
- `earlier-verify`: does a verify made earlier on the path clear a decode?
- `read-to-choose-key`: does a read made before the verify only serve it?
- `no-access-use`: do the claims give no one anything?
- `transaction-statement`: is a purchase or the like confirmed by its signer?
- `provider-accepted-token`: did the provider accept the decoded token? A part
  of the claims check reads its list of refusals too.
- `signature-fetched-token`: what else holds for a token the server fetched?
- `kept-claims`: how are claims the server kept or signed itself judged?
- `deciding-setting`: does the service as started take the branch?
- `as-if-turned-on`: is a setting that ships off still reported?

Contents, parts only the claims check uses, whose forms they speak of:

- `later-time-check`: does a later check of `exp` and `nbf` count?
- `validation-setting`: how is a configured or passed-in value read?
- `own-client-compared`: does the code itself compare the token's client?
- `own-issued-token`: is a token the service issues itself exempt?
- `one-application-key-set`: does the key set sign for this application alone?
- `refused-only-access-token`: are the claims used only to refuse the token?
- `unchecked-expiry`: may this kind of token, or a signed record, go without its
  expiry or audience checked by the call?
- `claims-fetched-token`: what else holds for a token the server fetched?

Contents, parts only the client check uses, save the first two, which other
parts name too:

- `sign-in-token-source`: is the access token the caller's or the server's?
- `sign-in-client-check`: does a check show the token was issued to this app?
- `per-app-account-id`: is the account found by an id unique to each app?
- `own-login-service`: does the endpoint belong to the app's own login service?
- `hand-made-token`: does the sign-in take only tokens no application is given?
- `token-carrying-session`: does the session give more than the caller's token?
- `handed-credential`: does a credential another service accepts count as a
  sign-in?

## key-supplier

Decides whether the token or the request supplies the key a verify uses.

It supplies the key where one of these is so, unless a later list in this part
says that it does not:

- it carries the key or its certificate;
- it names the address the key is fetched from.

It does not supply the key where the code takes as that key or address only one
of these, before the claims are used for more than finding what it compares that
key or address with:

- A held value: a key, the certificate whose key is used, or the value the
  address is made from, that equals one the code, its configuration or a store
  holds, any other refused. Equal means whole, or for a key or certificate by
  its fingerprint.
- A certificate, the same one whose key is used, linked to a root held that way,
  each signature on the way verified and each signer shown to be a certificate
  authority.
- A key, or its address, read from another token or statement whose own
  signature was verified first with a key that passes by this part.
- An address that takes from the token or the request no more than a tenant or
  realm, judged as `#server-channel` judges a tenant in the token URL's path.
  The tenant or realm stands in one of these places:
  - in the path of a host the code or its configuration gives;
  - in front of a domain the code or its configuration gives, checked to be a
    single label.
- A key or address tied to the identity, where no claim of the token but the
  identity, or the issuer and subject that make it up, finds an account or gives
  it access. Another claim may be compared to refuse the token. It is one of
  these:
  - a key or an address that is itself the identity the code takes, as a DID is;
  - a key the document at that address gives;
  - an address made from an issuer by which, together with the subject, the code
    finds the account;
  - an address made from an issuer that a document at the identity's own address
    lists;
  - an address that names, in the path of a host the code or its configuration
    gives, the account the code takes as the identity.

A comparison a setting can skip, a verify's own issuer option included, counts
as `#skipped-check` says.

Even where the code takes only one of those, the verify does not count where
both of these are so:

- a key fetched from an address the token or the request names is kept;
- a token naming another address can pick that key by its `kid`.

These supply no key:

- A `kid` that only picks a key, from a set or as the last part of an address,
  at an issuer or host that passes by this part, or that the code, its
  configuration or a store gives.
- The key carried by a DPoP proof, or by another proof that its sender holds
  that key, such as a credential request's key proof. A token or credential may
  be bound to that key. All of these must hold:
  - The proof's claims only refuse the request, or are a nonce the server issued
    or the proof's own id, such as `jti`, looked up or marked used.
  - Something other than the proof, such as an access token or a code, shows
    that the request may be granted.
  - The code does not take the proof as showing which client or user sent it, as
    it does a client assertion.

## declared-starts

Says what "the environment the repository starts the service with" is for the
signature check and the claims check.

It is made of these:

- the start the repository declares, such as a compose file;
- the Dockerfile that builds the image that start runs;
- a `.env` file that start or the code loads.

Other files that declare a start are in `#more-starts`, for what the check sends
there. For anything else, that a file is named only there does not say that it
is no start.

It is not a test run's environment, and a Helm chart or Kubernetes manifest is
not a start the repository declares.

A variable the repository does not set is unset, so the default holds.

## more-starts

Says which other files count as a start, and which values count as set by none.

Read this part only for what the check sends here. These are starts too:

- A `package.json` `start` script.
- `[project.scripts]`.
- A Procfile or another process manager's file.
- A README's start line.
- A platform's own file that names the code it runs, such as `serverless.yml`,
  `fly.toml` or `app.yaml`, as a Procfile is.
- A Makefile target or another task runner's, such as a Taskfile's, or a
  `package.json` script that is neither `start` nor one named for production,
  such as `start:prod`, but only where one of these holds:
  - the `start` script, a README, a compose, process manager's or platform's
    file, or the image's command runs it;
  - the repository declares no other start, a Dockerfile that gives a command
    counting as another.
- A target or script for development, such as `dev`, but only where one of these
  holds:
  - the `start` script, a compose, process manager's or platform's file, or the
    image's command runs it, a README not being enough;
  - the repository declares no other start, a Dockerfile that gives a command
    counting as another. It then never counts for a setting that says it skips a
    verify or is for development or tests.

A start's file may hold a block of values for each environment or stage:

- Where the start's command names a block, that block counts, with any value the
  file gives every environment that the block does not replace.
- Where the command names none, each block is a start of its own, but one for
  development counts only as a `dev` script does. A default the file gives
  itself is not a name the command gives.

A compose or process file named for development, such as
`docker-compose.dev.yml` or `Procfile.dev`, counts only as a `dev` script does.

A Dockerfile a declared start builds is part of that start, whatever stage or
command that start picks, and never a second one. The exception is a start that
would count only because the repository declares no other.

These set no value:

- a `.env` file a start names but the repository does not hold;
- the `export` lines of a documentation page other than the README;
- a value any page or comment tells its reader to put in a file;
- a variable an infrastructure file, such as a Terraform one, leaves empty;
- a test script, a test setup file or a CI job, for a switch it sets only for a
  test run.

## configured-value

Decides what value a TLS switch or a token URL read from configuration has.

Take the first of these that gives a value:

1. The configuration file or environment the repository starts the service with
   (`#declared-starts`, and `#more-starts` where the check counts those starts
   too). A fallback written in a compose file, such as
   `${TOKEN_URL:-https://id.example.com/token}`, is included.
2. The code read, by what it gives when none is configured.

These URLs fail:

- An `http://` URL that is neither a placeholder nor a loopback address, one
  naming an internal host, such as another compose service, included.
- A loopback `http://` URL the code writes with no configuration that can
  replace it.

A URL whose `https://` the code itself writes meets the URL condition, whatever
host the configuration gives it.

A URL whose `http://` the code writes with a configured host is judged by that
host's value, and is unresolved where none is given.

The case is unresolved where one of these holds:

- Neither a start nor the code gives a value.
- Two starts the repository declares for one service give values that lead to
  different results. Name both. A start that sets none has the code's default.
- A URL read this way, other than one whose `https://` the code writes with a
  configured host, is only a placeholder or a loopback address, `http://` or
  `https://`.

Two starts do not disagree about an address where one gives an address that is
neither a placeholder nor a loopback one, which then decides even if it fails,
and the other gives one of these:

- only a placeholder or loopback address, itself or through the code's default;
- no address, where the code and the library it calls have no default either.

In the signature check that does not hold for an address that also picks whether
a verify runs: two starts disagree about it as over any other value. In that
check too, an empty string, or a null, the code writes as a setting's default
shows no address for a request the code sends.

## server-channel

Decides whether the client and the URL of a request the server sends hold.

It is written for the token request and the token URL. A part or check that
sends another request here reads that request and its URL in their place. All of
these must hold:

- The client: the request keeps certificate checks on. It does not where one of
  the switches listed in this part is set for it.
- The scheme: the URL is not written `http://`.
- The host, or a tenant or realm in the path: it is not taken from the request,
  or one of these holds:
  - It is compared, whole value against whole value, with one listed in the
    code, in the service's configuration or in a store, in a list only the
    service's own operators can add to. A comparison a setting can skip counts
    as `#skipped-check` says.
  - It is a tenant or realm on a host the request does not name, the code gives
    access only inside it, and the code finds the account by one of these,
    together with the subject or the provider's own user id:
    - that tenant or realm;
    - the token's own issuer, where the provider gives each tenant one of its
      own;
    - a tenant id that issuer is made from, such as Entra's `tid`.

**The switches.** Each turns certificate checks off:

- `verify=False` on one of these:
  - a `requests` call or session;
  - an `httpx` client or call;
  - the Authlib client built on either;
  - a `boto3` or other SDK's client;
  - `KeycloakOpenID`.
- `ssl=False` or `verify_ssl=False` on an `aiohttp` request, session or
  connector.
- A framework's own setting for certificate checks turned off, such as
  `OIDC_VERIFY_SSL` false for `mozilla-django-oidc`.
- An `ssl` context with `CERT_NONE` or `check_hostname` false, such as
  `ssl._create_unverified_context()` returns, given to one of these:
  - `httpx`'s `verify`;
  - `aiohttp`'s `ssl` or `ssl_context`;
  - `urllib.request`'s `context` or handler.
- For a `urllib3` pool, pool manager or request the code uses without
  `requests`, one of these:
  - a `cert_reqs` of `CERT_NONE`;
  - `assert_hostname=False`;
  - an `ssl_context` with `CERT_NONE`.
- `assert_hostname=False`, as through an `init_poolmanager` override, since
  `urllib3` then skips the host name match at every version `requests` admits.
  It is given to the pool manager of a `requests` transport adapter mounted on
  one of these:
  - the `Session` that sends the token request;
  - an Authlib or requests-oauthlib `OAuth2Session`.
- `HTTPSHandler(check_hostname=False)`.
- For `urllib.request`, `ssl._create_default_https_context` assigned:
  - in the signature check, to an unverified context, anywhere in the code read;
  - in the claims check, to anything.
- `verify=False` on an earlier request through the same `requests` `Session` to
  the token URL's origin, below `requests` 2.32.0.
- `CURL_CA_BUNDLE` set to an empty string, with `REQUESTS_CA_BUNDLE` unset or
  empty, below `requests` 2.28.0. This is for a `requests` call or session, or
  an Authlib or requests-oauthlib client built on one, that keeps `trust_env`
  on.

**In the claims check these are switches too:**

- any of `verify=False`, `ssl=False` and `verify_ssl=False` on any client the
  first two switches name;
- an `ssl` context with `CERT_NONE` or `check_hostname` false given to any other
  client the request goes through, save one given to `urllib3` with only
  `check_hostname` false, since `urllib3` matches the name itself.

**These are not switches:**

- An `ssl` context a `requests` transport adapter passes, since `requests` sets
  its verify mode from `verify`.
- `REQUESTS_CA_BUNDLE`, a `CURL_CA_BUNDLE` naming a bundle, `SSL_CERT_FILE` and
  `SSL_CERT_DIR`. They change which roots are trusted, not whether the
  certificate is checked.

**Where a switch is set.** It counts where it is set in the code read or in the
environment the repository starts the service with (`#declared-starts`, and
`#more-starts` where the check counts those starts too). One set only for a test
run does not count.

**The `requests` version.** Quote it from the lockfile, or from the manifest
where it pins one exactly. Where neither can be read, a place that turns on the
version is unresolved.

A TLS switch or a URL read from configuration, a URL whose `http://` or
`https://` the code writes with a configured host included, is judged by
`#configured-value`.

The case is unresolved where the source or value of the client or the URL cannot
be read, a URL taken from a discovery document included. In the signature check
that is so whatever address the document came from.

A **failed channel** is a client or URL shown to break one of these conditions,
a URL that fails under `#configured-value` included. One left unresolved is not
a failed channel, so it meets a part that asks only for no failed channel.

## server-token-request

Decides whether a token came from a token request the server itself sent.

It did where the token is an `id_token` or `access_token` in the response of any
token request the server itself sends to the identity provider's token endpoint,
such as a code exchange, refresh, password, device or client credentials grant.
The code read traces the token to one of these:

- what `fetch_token` or `refresh_token` returns from an Authlib `OAuth2Session`
  or `AsyncOAuth2Client`, or from a requests-oauthlib `OAuth2Session`, read by
  its `id_token` or `access_token` key. One Authlib's `fetch_token` reads from
  the `#` fragment of its `authorization_response` is not such a token: it is
  the request's own;
- the `credentials` of a `google_auth_oauthlib` `Flow`. The client file or
  mapping it is given, which Google issues with its own `https://` token URL,
  meets the URL condition where the repository does not hold that file or
  mapping;
- the body of a POST the code sends to the token URL through `requests`,
  `httpx`, `aiohttp`, `urllib3` or `urllib.request`;
- what a framework that makes such a request returns from it or hands to a
  callback, such as what `python-keycloak`'s `KeycloakOpenID.token` returns,
  where neither the code nor a package it uses has that call return, or hands
  that callback, a token the request supplies;
- a field that meets `#own-store-field`, where the check allows one.

The request's client and URL must also meet `#server-channel`.

A token traced to the request, other than through a cookie that meets
`#own-store-field`, did not come this way.

The case is unresolved where one of these holds:

- the source of a helper, framework or store on the way to the decode, or what
  is written to it, cannot be read;
- `#server-channel` leaves the client or the URL unresolved;
- a grant returned the token in exchange for an access token, ID token or
  assertion the request supplies.

A failed channel (`#server-channel`) ends the exemption, whatever else of its
conditions is unread. One unread step still leaves the case unresolved then:
`#signature-fetched-token` names it for the signature check,
`#claims-fetched-token` for the claims check.

## own-store-field

Decides whether a token read back from where the server kept it is still its
own.

This is the rule for the token whose claims are used. The access token that
fetched a UserInfo response has a field rule of its own, and not this one. The
field is one of a server-side store, or of a cookie or token of the server's
own, and all of these hold:

- Only tokens the check allows there are written to that field.
  `#signature-fetched-token` lists them for the signature check,
  `#claims-fetched-token` for the claims check.
- For a cookie or token: its signature or authenticated encryption is checked
  when it is read, with a key not written in the code read.
- For a cookie or token whose signature or encryption does not cover the
  cookie's name: no value the request supplies is signed or encrypted under the
  same key in a form that could be sent back in its place. A value under another
  name in the same session is not such a value.

The case is unresolved where one of these holds:

- The source of that store, or what is written to it, cannot be read.
- The key of that cookie or token has a fallback in the code read, or is shown
  only in the environment the repository starts the service with. A cookie or
  token with such a key is unresolved for it, not one that fails to meet this
  part.

## sign-in-call

Decides whether a token came from a sign-in call the server itself sent.

It did where the token is an `id_token` or `access_token` in the answer to a
sign-in, sign-up, challenge or refresh call the server itself sends to one of
these:

- the identity provider's own API, such as Amazon Cognito's `InitiateAuth`,
  `AdminInitiateAuth` or `RespondToAuthChallenge`, Firebase's
  `accounts:signInWithPassword` or Supabase's `signInWithPassword`;
- the login, registration, challenge or refresh route of the application's own
  API.

The token may also be read back from a field that meets `#own-store-field`,
where the check allows one.

The conditions of `#server-channel` hold here. So do the unresolved cases of
`#server-token-request` and its rule on a failed channel, but not its list of
what the token is traced to. Each is read with that call, its client and its URL
in place of the token request's. For those conditions:

- A call sent without TLS over another protocol, such as gRPC with
  `grpc.insecure_channel`, is judged as one to an `http://` URL is, unless it
  goes over a Unix socket.
- An SDK that builds an `https://` address itself meets the URL condition,
  whatever region or project the configuration gives it, unless one of these
  holds:
  - its options turn TLS off, which is judged as an `http://` URL is;
  - its options or the environment give it another endpoint, which is judged as
    a token URL is.
- A start that sets no endpoint, where the code gives none either, leaves the
  SDK its own `https://` address.
- A region, project, user pool or domain that the request gives is judged as a
  host taken from the request is. So is a client id or API key the request gives
  that picks the project or user pool.
- A tenant is judged as one in the token URL's path is.

The case is unresolved where the call exchanges an access token, ID token or
assertion the request supplies. These are not such an exchange:

- a one-time code;
- a passkey's answer to that call's own challenge;
- a challenge's session value.

A call that reads the session from the request, such as Supabase's `getSession`,
is not a sign-in call.

## at-hash-match

Decides whether an ID token's signature covers an access token.

It does where the code read does all of these, by the point the check names:

- hashes the access token and compares it with the `at_hash` of an ID token
  whose signature the code verified;
- verified that signature with a key that neither that ID token nor the request
  supplies (`#key-supplier`);
- did not fetch that key over a failed channel (`#server-channel`);
- refuses a mismatch and a missing `at_hash`.

## signed-userinfo

Decides whether a UserInfo response was fetched in a way that exempts its
claims.

The claims of a signed UserInfo response are exempt where all of these hold:

- the server itself fetches the response from the identity provider's userinfo
  or profile endpoint, OpenID Connect or not, traced in the code read to a
  request it sends there;
- that request, its client and the userinfo URL meet `#server-channel`, read in
  place of the token request, its client and the token URL;
- the access token that fetched it passes `#whose-access-token`.

No comparison of `sub` is required. A UserInfo response not traced to a request
the server itself sends to that endpoint is still reported.

## whose-access-token

Decides whether the access token that fetched a UserInfo response clears it.

The response is exempt only where one of these holds:

- The access token is the server's own, by the list in this part.
- The code read shows it was issued for this application, by
  `#shown-for-this-app`.

A path that meets neither, and that this part, `#shown-for-this-app`,
`#aud-names-an-api` or `#skipped-check` leaves unresolved, stays unresolved,
even where the token came from the request.

Any other case is read by `#other-access-token`. So is an access token that came
back from exchanging an access token, ID token or assertion the request
supplies, even if the new token or the response passes a check.

The access token is the server's own where the code read traces it to one of
these:

- A request the server sends: the response of its own code exchange, refresh,
  password or device grant, or of a sign-in, sign-up, challenge or refresh call
  to the provider's own API, such as Amazon Cognito's `InitiateAuth`. The grant
  or call is made with one of these:
  - a secret or key the request does not supply;
  - where it uses neither, a client id the request does not supply, or one
    checked against a list the code holds.
- The response of a call the server sends to the login, registration, challenge
  or refresh route of the application's own API. This call needs no secret, key
  or client id.
- A framework that makes such a grant and returns the token or hands it to a
  callback. A package whose source cannot be read leaves the case unresolved.
  Neither of these may be so:
  - The code read itself hands that callback a token the request supplies.
  - The code read uses, enables or leaves on by default a path of that
    framework, or of another package, that returns such a token or hands the
    callback one. Examples are listed in this part.
- A field of a server-side store, or of a cookie or token of the server's own,
  where all of these hold:
  - Only such a token, or one that passed a check of `#shown-for-this-app`, is
    written to that field.
  - For a cookie or token: its signature or authenticated encryption is checked
    when it is read, with a key not written in the code read. A key with a
    fallback there, or shown only in the environment the repository starts the
    service with, leaves the case unresolved.
  - For a cookie or token: no value the request supplies is signed or encrypted
    under its key in a form that could be sent back in its place.

The code, verifier, user's password or refresh token of any such grant or call
may come from the request.

These tokens are the request's, not the server's own:

- one the server obtained, handed to the browser or app unsealed, and got back;
- one a redirect brings in its query or fragment, whatever `state` came with it.

Paths that hand on a token the request supplies include these:

- `mozilla-django-oidc` calls `get_userinfo` with the request's bearer token
  where its Django REST framework `OIDCAuthentication`, or a subclass that keeps
  its `authenticate` or hands the token on itself, is enabled and uses the
  backend in question.
- `dj-rest-auth` calls an allauth adapter's `complete_login` with a posted
  `access_token` where a `SocialLoginView` that takes one names that adapter.
- `drf-social-oauth2` calls a social-core backend's `user_data` with a posted
  `token`.

## shown-for-this-app

Decides whether an access token that is not the server's own was issued for this
application.

It is shown where the server's own code, or a library it calls, makes one of the
five checks in this part and refuses a mismatch and a missing value. It does so
on every path that brings such a token, and before an account, a session or
access is created or granted on the claims.

1. **The named client.** The client the provider names for that same access
   token is compared, whole value against whole value, with this application's
   own client id at that provider or one it lists as accepted, in a list no user
   can add to. The provider names it in one of these:
   - the token's own `azp`, `client_id` or other claim the provider documents
     for the client;
   - the field an introspection or token-information answer about the token
     gives the client.
2. **The response's audience.** The `aud`, `azp` or `client_id` of the response,
   or another claim of it the provider documents for the client, is compared as
   the named client is.
3. **A call only this client can make.** That same access token is sent to an
   endpoint the provider documents as answering only for a token issued to the
   client that calls. The call is made with this application's own client id,
   and its secret where the endpoint takes one. A failure is refused, an answer
   that the token is not active included.
4. **An ID token** that passes the ID token check of `#sign-in-client-check`,
   with the response read as its answer. What that check leaves unresolved is
   unresolved here.
5. **A response keyed by the client secret.** All of these hold:
   - It is a JWE whose key the code derives from this application's own client
     secret, or a signed JWT whose HMAC signature the code verifies with that
     secret.
   - The request does not supply that secret.
   - The code read does not contain it. One written there, outright or as a
     fallback other than an empty one, leaves the case unresolved, as does one
     shown only in the environment the repository starts the service with.
   - The server's own call does not send the provider the key to use, as
     Yandex's `jwt_secret` parameter does.

The second and the fifth also need a response of any other form refused, or read
on a branch judged on its own. A plain JSON one is judged by
`python-security-defaults/access-token-client-not-checked`.

A response decrypted with a private key is not the fifth, since another client
can register the matching public key. Nor is one the provider signs with its own
key, unless a JWE that is the fifth encloses it. Each is judged by the other
four, the `aud` of a signed JWT inside it counting as the response's.

For an `aud` in the access token, or in an introspection answer about it, read
`#aud-names-an-api`. For a check a setting can skip, read `#skipped-check`.

## aud-names-an-api

Decides whether a match on an access token's `aud` shows its client.

An `aud` in the access token, or in an introspection answer about it, names the
API the token is for and not its client.

These are no match:

- an `aud` naming the provider's own API, such as Keycloak's `account`;
- a comparison that accepts such an `aud`.

Any other match on it, or a comparison such a match alone can satisfy, leaves
the case unresolved, unless one of these holds:

- The provider documents that no other client's token carries that value. The
  match then counts as the named client check of `#shown-for-this-app` does.
- The server only identifies the caller of its own API, and all of these hold. A
  match with that API's own identifier is then the check it needs and counts.
  - It identifies the caller by the response, asked for on each request or read
    from a cache keyed by that same token or a hash of it, or by its subject
    once its signature is verified.
  - It creates no session, token or account from the response.
  - It hands out no stored session, token or account.

## skipped-check

Decides whether a check that a setting can skip counts as made.

A check the code or its library skips when a setting is unset, empty or switched
off counts only where one of these holds:

- The code read, or the environment the repository starts the service with,
  gives that setting a value that makes the check run. An example file to copy
  is not that environment.
- The code refuses to start or to sign in without such a value.

The case is unresolved where the code hands the setting untested to a library
that skips the check, and shows no value for it.

A plain inequality with a setting that may be empty is not a skipped check.

## other-access-token

Decides the case where the access token that fetched a UserInfo response is
neither the server's own nor shown to be issued for this application, or came
back from an exchange of one the request supplies. A path that
`#whose-access-token` leaves unresolved stays so, and the list of tokens here
does not decide it.

The response is not exempt where the access token can come from one of these,
since any application of the same provider may hold or obtain such a token:

- the request: its header, body or query, or a cookie that does not meet the
  field conditions of `#whose-access-token`;
- a grant made with a client id the request supplies and the code checks against
  no list.

That decides the case whatever the client or URL is, an unread, placeholder or
localhost one included.

The case is instead unresolved where one of these holds:

- The source of the token, or of a step that may make one of the five checks of
  `#shown-for-this-app`, cannot be read.
- A gateway the service relies on puts the token in the header it is read from.
- The access token came back from exchanging an access token, ID token or
  assertion the request supplies, even if the new token or the response passes a
  check. Its new token counts as the server's own only where
  `#sign-in-token-source` counts it so.
- Nothing else in this part decides the case.

A **failed token path** is a path this part shows is not exempt. It decides the
case, whatever else is unread, save a step where a verify of the response may
sit. It is not a failed channel, which is about the client and the URL of a
request.

## verifying-parse

Decides whether a verify of the same token counts, so that a decode beside it is
not reported.

One of these calls is a verifying decode:

- a PyJWT, python-jose, Authlib or `joserfc` `jwt.decode` of a signed token, or
  a python-jose `jws.verify`, given a key, with signature verification on;
- `google.oauth2.id_token`'s `verify_token`, `verify_oauth2_token` or
  `verify_firebase_token`;
- another call, of a library named here or not, whose source, read here, shows
  it checks the signature and throws, returns an error, or answers false or
  nothing on a mismatch.

Each of these calls counts only where all of these hold:

- The code waits for it.
- When it fails, the code refuses the request or goes on using no claim of the
  token. `#survived-failure` says which failures the code may go on after.
- Neither the token nor the request supplies its key, by `#key-supplier`.
- It reads the same string the claims were decoded from, one that no claim can
  replace. Where that string is empty, the code refuses it or reads no claim
  from it.

A signature the code checks itself on that path before the decision is a
verifying decode of the same token that counts, under any form, where all of
these hold:

- It is one of these:
  - an HMAC compared with the token's signature segment, as with
    `hmac.compare_digest`;
  - a public key's `verify`, as with `cryptography` or the key python-jose's
    `jwk.construct` returns, whose `verify` answers false on a mismatch.
- Its input holds the segment the claims are decoded from, or the bytes decoded
  from it, such as a JWT's first two segments. One over input that leaves that
  segment out does not count.
- Its key passes by `#key-supplier`.
- The token is refused on a mismatch.

A check that a branch skips, such as for a header naming `none`, does not count
for that branch.

A token read whole from a claim of another token of the same issuer that such a
verifying decode accepted is verified with it.

A path through code whose source cannot be read, where the verify may sit,
leaves the case unresolved.

## survived-failure

Decides whether a verify still counts where the code goes on after it fails.

A verify after whose failure the code uses the token's claims still counts in
one case, and in no other. The code goes on only for failures the library's
source, read here, shows it gives only once the signature has matched, such as
PyJWT's `ExpiredSignatureError`.

## earlier-verify

Decides whether a verify made earlier on the path clears an unverified decode of
the same token.

A verifying decode has already accepted the token on that path, in a middleware
the route runs through included. The unverified decode is then not this defect
where the code read shows all of these:

- both read the same value;
- the verifying decode took a key neither the token nor the request supplies
  (`#key-supplier`);
- the request is refused when that decode fails, unless for a failure that
  leaves the verify counting by `#survived-failure`.

Each of these is judged on its own, and the earlier verify does not clear it:

- a second token, such as one in the body beside a verified header;
- a route registered without that middleware;
- a request the middleware lets through unverified.

## read-to-choose-key

Decides whether claims read before the verify are used only to make it.

This is about a claim or header value read from the unverified decode, such as a
header's `kid`, the `iss` claim or a user or client id, and whatever is looked
up by it. It is not this defect where both hold:

- before a verifying decode of the same token that counts by `#verifying-parse`,
  it is used only to choose that decode's key or to refuse the token;
- every identity or authorization decision is made only after that decode
  succeeds, on what it verified.

A record found by a claim, and returned only once that decode succeeds, is that
case where the decode used the record's own key, or a key of its issuer that
counts by `#key-supplier`. A key a tenant registered counts only for that
tenant's own records.

**Still this defect, a key the token or the request supplies.** The verifying
decode itself is this defect where all of these hold. Report the unverified read
that chose the key with it, once.

- `#key-supplier` finds that the token or the request supplies its key.
- Its claims reach a decision.
- Nothing else in the signature check clears those claims.

**Still this defect, a record touched too early:**

- a looked-up user or record that is returned, logged in, granted or written to,
  such as a session, a counter or a last-seen time, before the verify succeeds
  or on its failure path;
- a user looked up by `sub` with no verifying decode.

These two are no such write:

- a record written only to keep a signed statement, where `#no-access-use` holds
  for it;
- dropping a cached key, or the document it is read from, so that it is fetched
  again, or replacing it with the one fetched again from the same address.

The list of records touched too early does not undo an exemption the signature
check gives on another ground, such as that of a token the server's own token
request brought.

## no-access-use

Decides whether unverified claims are used in a way that gives no one anything.

None of these is this defect:

- Claims only logged or displayed. A page that only shows a person that a
  purchase or plan is held displays it. Telling an app or another program so
  gives it, and is a decision.
- Claims, or the id of a user looked up by one only for this, only stored to say
  who did something, where both hold:
  - nothing in the code read gives or refuses access by them;
  - it is another check, such as the provider's own answer to a request sent
    with that token, that lets the request in.
- A signed statement, such as a store's receipt, kept only as a record, unless
  something in the code read consults that record for a decision the signature
  check lists.

## transaction-statement

Decides whether an unverified read of a signed statement about a transaction is
safe because its signer confirms it.

The statement is about a purchase, a subscription or another transaction, and is
never a token that names a user to sign in. The read is not this defect where
both hold:

- Every decision the signature check lists is made on the answer of the API of
  the party that signs the statement.
- The code uses the claims only for these:
  - to refuse the statement;
  - to look up or mark as handled the statement's own id;
  - to choose, by the kind of event it names, what to ask;
  - to ask that API about that transaction, at an address neither the statement
    nor the request gives. A claim may pick among the signer's own addresses
    that the code or its configuration lists;
  - to find the record the answer updates, by the transaction id it asks about
    or by a value the answer is shown to repeat.

## provider-accepted-token

Decides whether an unverified decode is safe because the provider accepted that
same token.

The decode is of an access token, or of an ID token sent to the provider's own
endpoint for checking one. It is not this defect where the provider accepts the
token and its claims are used only in the ways listed.

The provider accepts the token where all of these hold:

- the code sends that same token to that provider;
- it does so over no failed channel (`#server-channel`);
- it grants nothing unless the provider answers with one of these:
  - a userinfo or profile request that succeeds;
  - a token-information answer that says the token is valid;
  - an introspection answer whose `active` is true;
  - an exchange of that token that succeeds.

A 200 status alone is not acceptance from an endpoint that gives one for an
invalid token.

The claims may be used for these:

- to choose a provider whose whole issuer or URL the configuration, or a
  server-side store no user can add to, lists;
- to set a session or a stored answer to end no later than the token's own
  expiry;
- to refuse the token, or a profile answer fetched beside it, on a claim that
  says who issued it, for whom, when or how. This holds even where that
  comparison does not show the token's client as a UserInfo response needs.
  - Such claims include its client, audience, issuer, tenant, type, nonce,
    expiry, issue time, subject, verified email, `at_hash`, token or session id,
    and authentication level.
  - A role, group, scope or other permission it carries is not such a claim.

These may be used too:

- The token's other claims, once the provider has accepted it and one of the two
  cases here holds. They include a role, group, scope or tenant and, of an ID
  token, the claims that name the user.
  - Its client, or an `aud` naming this application or its own API, has been
    compared, whole value against whole value, with this application's own id,
    its own API's identifier or one it lists as accepted, in a list no user can
    add to. A mismatch and a missing value are refused.
  - The provider is the application's own login service, such as its Supabase
    project reached through that host's own client library or API, and nothing
    in the code read lets another application register a client with it, or with
    a sign-in front in the repository that hands out its tokens. Save a login
    service the repository contains, an issuer a general OAuth or OpenID Connect
    client reaches by a configured URL is not one.

  Neither case covers a claim that the provider's documentation or the code read
  shows the user can write, such as Supabase's `user_metadata`.
- A claim of the access token that names the user, such as its subject, email or
  Microsoft Entra's `oid`, once it is shown equal to the same value in that
  provider's answer about it. Such a claim is judged by this line alone: neither
  case of the token's other claims clears it.

Unless another part clears it or leaves it unresolved, a claim used in a way
none of these lists is this defect whatever the provider answers. So a request
to the provider that cannot be read does not by itself leave the case
unresolved, save where a verify of the token may sit in it.

## signature-fetched-token

Says what the signature check adds to the shared parts on a token or signed
statement the server fetched itself.

OpenID Connect lets a validated TLS channel to the token endpoint stand in for
an ID token's signature, and the same channel carries the access token beside
it. For a token that comes any other way the channel stands in for nothing.

**A token request or a sign-in call**, read by `#server-token-request` or
`#sign-in-call`:

- No condition is set on the client id or secret of the request, save on a
  client id or API key that picks the project or user pool, which
  `#sign-in-call` judges.
- A token read back from a field that meets `#own-store-field` is exempt under
  any form of the signature check.
- The token `mozilla-django-oidc` hands `get_userinfo` from its own code
  exchange is one a framework hands to a callback. It is exempt only where
  neither the code nor a package it uses hands that callback a token the request
  supplies, as the packages do that `#whose-access-token` lists.
- A token traced to the request is not exempt on this ground. It may come from
  its header, a cookie that does not meet `#own-store-field`, the body or the
  query. Examples:
  - one a browser or mobile app posts after signing in on its own;
  - one a library or framework returns from the request's own parameters.
    Authlib's `fetch_token` does so where its `authorization_response` holds a
    `#`, whether or not it is given a token URL.
- After a failed channel (`#server-channel`), a step whose source cannot be
  read, where a verify of the token may sit, still leaves the case unresolved.
  Name the client or URL that failed with it.

**A signed statement from its signer.** The claims of a signed statement other
than a UserInfo response, such as a store's transaction, are not this defect
where they are read from one of these:

- the answer to a request the server sends to the API of the party that signs
  it;
- a field that meets `#own-store-field`.

The client and URL conditions of `#sign-in-call`, its unresolved cases and its
rule on a failed channel hold here, each read with that request in place of the
call.

**A field read back**, by `#own-store-field`. Only these tokens may be written
to it:

- one from the server's own token request, by `#server-token-request`;
- one from a sign-in call, by `#sign-in-call`, or from a signer's own API, as
  this part says;
- one verified before it was stored;
- one matched by `at_hash` before it was stored.

## kept-claims

Decides which token a decode is judged by, and how claims the server kept, or
signed into a token of its own, are judged.

- Each path to the decode is judged by the token that reaches it, whatever the
  field, a helper two callers share or a comment calls it.
- Claims the server keeps on its own side, or signs into a token of its own that
  it verifies on reading it back, are judged by the token they were read from.
- A token the code itself signs is judged by the token or other source it took
  the claims from, where the decode reads it in one of these places:
  - where it was signed;
  - back from a field of a server-side store, or of a cookie, to which only
    these are written: tokens the code signs, or ones exempt as fetched by the
    server under `#signature-fetched-token` and the parts it names. The cookie
    meets every other condition of `#own-store-field`.
- A token so read that was signed from a user record, after the code checked a
  credential, such as a password, against that record, is exempt. The address
  that record came from is not judged here.
- A session whose data the client holds, such as Flask's default one, is judged
  as a cookie under `#own-store-field`, its key included, and not as a
  server-side store.

## deciding-setting

Decides whether the service, as the repository starts it, takes the branch a
setting picks.

This part adds no report, but `#as-if-turned-on` can add one where this part
clears the case, so read that one too. Each of these is judged by the value the
setting takes:

- a decode of any form reached only on a branch a configuration value selects;
- a verify a configuration value turns off;
- claims that reach a decision only where a configuration value is set.

The value is read as `#configured-value` reads a TLS switch, a shipped default
configuration file included. An empty string, or a null, the code writes as a
setting's default is a default like any other, one the code tests for presence
included. It shows no address for a request the code sends.

Two paragraphs of this part come before the unresolved cases of
`#configured-value`:

- the one on a start that leaves the feature off, for whether two starts
  disagree;
- the one on a setting nothing sets, where the code gives no default and no
  start gives a value.

Where several values decide, each is read so. Then:

- It is not this defect where the value does one of these, unless
  `#as-if-turned-on` gives a report:
  - does not take the branch;
  - keeps on a verify that counts by `#verifying-parse`;
  - keeps the claims from every decision.
- In any other case the decode is traced as any other.

**A start that leaves the feature off.** A start that leaves off the whole
feature the decode belongs to, as one that leaves blank an id or key the code
tests before it uses the feature, does not disagree with one that turns it on,
which then decides. A start that verifies the same token does disagree, unless
the decode runs only once a setting turns on one of the things
`#as-if-turned-on` lists. The start that turns that setting on then decides. A
setting that says it skips a verify or is for development or tests is no such
setting.

**A setting nothing sets.**

- A switch the code tests and nothing sets, as in a comparison with `true`, has
  the result the code gives an unset one.
- Any other deciding value with no default in the code read, and set by nothing
  the repository starts, leaves the case unresolved. Examples are a key whose
  presence picks the branch, or one the code requires at start. It does not
  where one of these holds:
  - `#as-if-turned-on` gives a report;
  - the setting says what it does, as `#as-if-turned-on` describes. That part
    then judges it unset, the two cases it still leaves unresolved included;
  - the code is not this defect with the value or without it.

**Values that decide none of these.** These are not deciding values:

- one of these that is only given to a verify or to a sign-in or token request:
  - a key, a key set's address, an issuer, an audience or a client id;
  - a tenant, project or user pool one of those is made from;
- a key that only seals a cookie.

One the code also tests for presence, other than to refuse to start or to refuse
the request without it, is a setting by that test. An issuer the key's address
is judged by is read by `#skipped-check`, and by no other rule.

A record in a database, or a resource an operator creates while the service
runs, is not such a value. A branch that needs one is traced as if it existed.

## as-if-turned-on

Decides whether a setting that ships off is still reported, by judging it as if
it were on.

This part adds a report and never clears one. A setting is judged as if turned
on, whether it ships off, empty, with no value or with another of its values,
where both of these hold:

- Turning it on, or giving it the value that does, such as `false` for a
  `disable-auth` flag, turns on one of these:
  - a sign-in;
  - a kind of access;
  - a check of the caller;
  - a route or feature that holds one of these or gives or takes away something
    sold.
- No start gives it that value. A start that does decides, while one that gives
  it another value does not.

These settings are included: an id or key the code tests before it uses one of
those things, and a role name or a list of users it gives access to.

- A setting that only takes a verify away from a sign-in or check that also runs
  without it, as one that turns off an introspection or leaves its address blank
  does, turns on none of those things.
- A setting whose name or value names another way to sign in or to check the
  caller, such as a mode that reads the token locally, turns on a kind of
  access. So does one that lets in another kind of token or caller, such as
  older tokens or anonymous requests.

The feature's other settings are then read as `#deciding-setting` and this part
say. A verify the setting turns on counts for a decode only while it is on, so a
decode that also runs while it is off is still judged by the value the setting
ships with.

The entry names the setting and the value it ships with, or that nothing gives
it one, and says that the service as shipped does not take the branch.

**A setting that says what it does is not judged so.** That is a setting whose
name, documentation or a comment on it, or whose value that takes the branch,
says one of these of the branch the decode is on, and not only of the other one:

- It accepts tokens unverified or turns authentication off, as `DISABLE_AUTH` or
  an auth mode of `none` does.
- It is for development or tests.
- It relies on a proxy in front that has verified the token.

To read what it says:

- A value that takes the branch can say it by itself, as `mock` does, or
  `development` for `NODE_ENV`, or any value but `production`.
- A note beside the decode that only says what the call does, or that work is
  left undone, is not a comment on the setting.
- A name that says less, as one that only holds `dev`, such as `DEV_LOGIN`,
  which may be for developers, says none of these.
- A name of a development, debug or test mode, such as `DEV_MODE` or `DEBUG`,
  does say it.

The value such a setting takes decides, or, where nothing sets it, the code's
default or what the code does with it unset. The case is still unresolved for
one of these:

- a signing or verification key, or its address, with no default in the code
  read, whose absence takes the branch;
- a value the code requires at start.

## later-time-check

Decides whether a later check of a token's time claims makes up for a call that
skips them.

This is about the first form, and the second with `verify_exp` set false or with
its time claims widened. A later check of the time claims is one of these, where
it allows at most 5 minutes of leeway or clock skew and is given no fixed clock:

- a validation call:
  - a `validate()` call under the first form;
  - a second decode of the same token with `verify_exp` left on, under the
    second;
- the `exp` the token carries, and its `nbf` where the decode leaves that
  unchecked, compared, in the code read, with the current time and a token
  outside them refused.

It comes before the token's other claims are used.

A comparison counts when it is made whenever the token carries the claim, as the
libraries make theirs. None is needed of a claim the code read shows its issuer
never sets. Where the issuer writes an end time under a name of its own in place
of `exp`, such as `expiry`, that claim is the one the code must compare, since
no library checks it.

A check of the token's audience, issuer, `iat` or any other claim alone is not
one.

An allowance read from configuration is judged by `#validation-setting`.

## validation-setting

Decides how the claims check reads an allowance, a clock, a switch or an
audience that comes from configuration or from a caller.

**An allowance read from configuration**, a leeway given to a call under the
first or second form included, is judged by the value the code read gives it
when none is configured. It leaves the case unresolved where the code read gives
none.

**A leeway or `now` passed in as a parameter** of a function or a constructor,
an attribute it is stored in included:

- It is judged by each argument a caller in the code read passes for it,
  followed through any further parameter to where the value is set.
- It is judged by the parameter's default only for a caller that omits it or
  where no caller is in the code read.
- An argument read from configuration is judged as an allowance read from
  configuration is.
- The case is reported where any caller's argument is over the bound, which is 5
  minutes, or a fixed clock. Quote that caller.
- The case is unresolved where a caller's argument cannot be read and none is
  over the bound.

**A setting that turns a time or audience check off** is judged as
`#configured-value` judges a TLS switch, by the value a start gives it, else by
what the code does with it unset.

- The starts are those of `#declared-starts` and `#more-starts`.
- Where no start gives it a value, what the code does with it unset decides, and
  the case is not unresolved for the missing value.
- Two starts that lead to different results leave the case unresolved, both
  named.
- It is never judged as if turned on.

**An audience a call is given** from a setting is not reported by the claims
check, though the setting may be empty, save where its default in the code names
the provider's own API and no start gives it another value. Nor is a call that
goes without one, by its own option or by a branch of the code, only while that
setting is empty. This wins over the rule on a setting that turns a check off.

The rule on a skipped check is not read for an audience a call is given. The
rule on an `aud` naming the provider's own API is read for one the code writes,
a setting's default in the code included where no start gives it another value,
as the check says, and not for one only a setting gives. Both are read for a
comparison the code itself makes, each as far as `#own-client-compared` says.

## own-client-compared

Decides whether the code itself compares the token's audience or client, where
the call checks none.

This is about `verify_aud` set false, or a validation or verify naming no
expected `aud` value. A comparison, in the code read, clears that where all of
these hold:

- What is compared is one of these:
  - the `aud` of the token whose claims are used;
  - where that token is an access token, its `azp`, `client_id` or other claim
    the provider documents for the client, or the client an introspection or
    token-information answer about it names.
- It is compared, whole value against whole value, with this application's own
  client id or audience or a client it lists as accepted, in a list no user can
  add to.
- It is made before the claims are used.
- A mismatch and a missing value are both refused.

**A Firebase ID token** is cleared the same way by its `iss`, compared whole
value against whole value with the issuer of this application's own project,
which ends in the id its `aud` names. That comparison too is made before the
claims are used and refuses a mismatch and a missing value.

Read these two beside any comparison this part names:

- `#skipped-check`, where a setting can skip any comparison this part names, one
  with a client an answer names, of a Firebase `iss` or of a UserInfo response's
  own client included.
- `#aud-names-an-api`, for a comparison of the token's own claims, and only for
  its rule that an `aud` naming the provider's own API, or a comparison that
  accepts one, is no match. Its rule on any other match is only for a UserInfo
  response's access token.

**A UserInfo response's own client.** A UserInfo response counts here only where
both of these hold. Otherwise `#signed-userinfo` and `#whose-access-token` read
it.

- What is compared, in the way this part asks, is its own `aud`, `azp` or
  `client_id`, or another claim of it the provider documents for the client.
- The access token that fetched it came from no exchange that
  `#sign-in-token-source` leaves unresolved.

## own-issued-token

Decides whether a token the repository's own service issues is exempt.

The service issues and verifies the token, with a key it holds or a key set it
publishes. In each case here its parties are also bounded, by one of these:

- The issuer serves only this one party.
- The code read fixes which of its parties' tokens are accepted, such as a
  stored token row looked up among the providers this one trusts.

With that, these are not this defect:

- `verify_aud` set false on such a token.
- `verify_exp` set false, or the time claims widened, on such a token, or such a
  token decoded by Authlib or `joserfc` with no `validate()` call, or with one
  widened or given a fixed clock. Both of these must hold:
  - its claims only choose the tokens or sessions to revoke or end;
  - it is not an `id_token_hint`.

Any other such token with `verify_exp` set false, its time claims widened, no
`validate()` call or one widened or given a fixed clock is not exempt on this
ground.

## one-application-key-set

Decides whether a key set signs tokens for this application alone, so that an
audience left unchecked lets no other application's token in.

This is about `verify_aud` set false, or a validation or verify naming no
expected `aud` value. It is not this defect where both hold:

- The provider's documentation or source, read here, shows that the key set
  signs only for this application's own project. A Supabase project's key set
  and a Clerk instance's are such.
- Nothing in the code read has that project issue tokens to other parties'
  clients, as its own OAuth server or registered OAuth applications would, or a
  sign-in front in the repository that hands the project's own tokens to clients
  that register with it.

That project's own signing secret, such as the shared secret of a Supabase
project, is judged as its key set is. This application's own client secret,
where it verifies a UserInfo response, is not: read `#signed-userinfo`.

A host read from configuration does not leave this open where the path the code
writes, or the library that reads the key set, shows the provider. This wins
over the unresolved case for a key set URL read from configuration.

These are not such key sets, since each signs for other applications too:

- a Google key set, the one for Firebase ID tokens included;
- an Amazon Cognito pool's;
- an Auth0 or Microsoft Entra tenant's;
- a Keycloak realm's.

## refused-only-access-token

Decides whether an access token's claims are used for nothing but refusing it.

Under any form of the claims check, an access token whose claims are used for
nothing but refusing it, on a claim `#provider-accepted-token` lists as one a
token may be refused on, is not this defect where both hold:

- The code sends that same token to the provider that issued it, over no failed
  channel (`#server-channel`).
- It grants nothing unless the provider accepts it. A 200 status alone is not
  acceptance from an endpoint that gives one for an invalid token.

## unchecked-expiry

Decides whether a token is of a kind whose expiry may go unchecked, or is
bounded another way, and whether a signed record's audience may too.

Each kind has its own conditions.

**A logout hint.** An OpenID Connect `id_token_hint` decoded at the provider's
own logout endpoint with `verify_exp` false or its time claims widened.
RP-Initiated Logout lets the provider accept the hint after its `exp`, and its
claims only choose the session to end. One decoded with its audience or issuer
unchecked as well is still reported. All of these hold:

- its signature, issuer and audience are still checked;
- an `issuer` and an `audience` are passed, a client registered with the
  provider that the hint names being one such audience;
- `verify_aud` is left on.

**A DPoP proof**, under any form of the claims check, typed `dpop+jwt` and
verified with the key in its own `jwk` header. RFC 9449 bounds a proof's age by
its creation time, and the proof only shows, for one request, that the client
holds its key. A proof allowed a longer window or none is still reported. All of
these hold:

- Its creation time is compared, in the code read, with the current time. That
  is its `iat` or the time a nonce the server issued carries.
- A proof dated more than 5 minutes from the current time is refused.
- Both come before its other claims are used for more than refusing it.
- A window read from configuration is judged by the value the code read gives
  it.

**A signed record of something that happened**, such as a store's transaction or
a Security Event Token other than a logout token, with its expiry or audience
left unchecked by the call, under any form of the claims check. Such a record
often carries no `exp`, and RFC 8417 advises the issuer of a Security Event
Token to set none. All of these hold:

- its claims, such as the `events` of a Security Event Token, are read to learn
  what happened, never to sign anyone in, to say who is calling or to give a
  role;
- its signature is still checked, and any issuer it names still compared;
- its audience or the app it names, such as `bundleId`, is still compared with
  this application's own, by the call or by the code, a mismatch and a missing
  one refused.

## claims-fetched-token

Says what the claims check adds to the shared parts on a token the server
fetched itself.

The server fetched such a token for itself and no one presents it.

**A token request or a sign-in call**, read by `#server-token-request` or
`#sign-in-call`:

- The request or call is made with one of these, save a call to the
  application's own API, which needs no client id:
  - a secret or key the request does not supply;
  - where it uses neither, a client id the request does not supply or one
    checked against a list the code holds.
- A token read back from a field is exempt only where only the audience goes
  unchecked.
- A token traced to the request, other than through a cookie that meets
  `#own-store-field`, is not exempt on this ground.
- After a failed channel (`#server-channel`), validation done in a helper whose
  source cannot be read still leaves the case unresolved. Name the client or URL
  that failed with it.

**A field read back**, where only the audience goes unchecked, by
`#own-store-field`. Only these tokens may be written to it:

- one from a token request that meets `#server-token-request` and the conditions
  of this part;
- one from a sign-in call that meets `#sign-in-call` and those conditions;
- one matched by `at_hash` before it was stored, by `#at-hash-match`, with the
  audience of its ID token checked as the claims check asks. One verified in
  another way is not enough.

## sign-in-token-source

Decides whether the access token sent to the endpoint is the caller's or the
server's own.

The part on the access token that fetched a UserInfo response is the signature
and claims checks' rule and does not decide here.

The token is the server's own, and not the caller's, where the code read traces
it to one of these:

- The response of a request the server itself sends: a code exchange, refresh,
  password or device grant, or a sign-in, sign-up, challenge or refresh call to
  the provider's own API, such as Amazon Cognito's `InitiateAuth`. It is made
  with one of these:
  - a client secret or key the request does not supply;
  - where the client has neither, a client id the request does not supply or one
    checked against a list the code holds.
- The response of a call the server sends to the login, registration, challenge
  or refresh route of the application's own API. It needs no secret, key or
  client id.
- A framework that makes such a grant and returns the token or hands it to a
  callback, such as `mozilla-django-oidc`'s login backend, unless the code read
  uses a path of it that hands on a token the request supplies. Authlib's
  `fetch_token` has such a path: it returns the token in the `#` fragment of its
  `authorization_response`.
- A field of a server-side store, or of a cookie or token of the server's own,
  where all of these hold:
  - Only such a token, or one that passed a check of `#sign-in-client-check`, is
    written to that field.
  - For a cookie or token: its signature or authenticated encryption is checked
    when it is read, with a key not written in the code read.
  - For a cookie or token: no value the request supplies is signed or encrypted
    under that key in a form that could be sent back in its place.

The code, verifier, user's password or refresh token of any such request or call
may come from the request.

These tokens are the caller's, not the server's own:

- one a redirect brings in its query or fragment, whatever `state` or nonce came
  with it;
- one the server obtained, handed to the browser or app unsealed, and got back.

The case is unresolved where one of these holds:

- The token came from exchanging an access token, ID token or assertion the
  request supplies. What `#sign-in-call` lists as no such exchange is none here
  either. An access token sent as an assertion is still judged as an access
  token. The new token is the server's own only where one of these holds:
  - The token or assertion the request supplied was itself shown to be this
    application's, on every path and before an account, a session or access is
    given:
    - an access token, by a check of `#sign-in-client-check`;
    - an ID token or other assertion, by its audience and its signature, each
      checked as the ID token check of that part asks.
  - The provider documents that this kind of exchange refuses an access token
    not issued to this application, or an ID token or other assertion not
    addressed to a client id set up for it. Refusing an access token by its
    `aud` alone is not enough.
- The key of that cookie or token has a fallback written in the code read, an
  example application beside it not counted, or is shown only in the environment
  the repository starts the service with.
- The source of the token cannot be read, a helper with no caller in the code
  read included.

## sign-in-client-check

Decides whether a check shows that the access token was issued to this
application.

It is one of the four checks here. It counts only where, on a mismatch or a
missing value, the code either refuses the sign-in or uses nothing from any
answer that access token fetched. A check of a token or an answer that came from
exchanging one the request supplies is none, unless `#sign-in-token-source`
counts the new token as the server's own.

**The client the provider names for the token**, compared, whole value against
whole value, with this application's own client id or one it lists as accepted,
in a list no user can add to. It is read from one of these:

- A token-information endpoint, such as these:
  - `aud` or `azp` from Google's tokeninfo, or `audience` or `issued_to` from
    its v2 API;
  - `app_id` from Facebook's `debug_token` or Kakao's `access_token_info`;
  - `client_id` from LINE's verify endpoint, Twitch's validate endpoint or an
    introspection answer;
  - `application.id` from Discord's `/oauth2/@me`.
- An entry of GitHub's `GET /user/installations`, which GitHub documents as
  listing the installations of the token's own App. The code requires one of
  these, whatever it also asks about the user:
  - an entry's `app_id`, `client_id` or `app_slug`, compared as above;
  - an entry's `id`, compared with that of an installation known to be this
    App's. GitHub named it in an answer to the App's own key or to a token from
    the server's own grant, or in a webhook whose signature the server checked.
    Or the server gets that installation's token with that key before it signs
    the user in or hands that token over, and refuses where that fails.

  A match on an account's name or id, or on a repository, is none, and neither
  is a list that is not empty.
- The profile answer itself, where it is no introspection answer: its `aud`,
  `azp` or `client_id`. Another claim or response header of it counts where the
  provider documents or shows it as the client, such as GitHub's
  `X-OAuth-Client-Id`.
- A JWT access token's own claim for the client, such as `azp` or `client_id`,
  read with or without verifying the token, since the provider refuses a forged
  one.

An `aud` in such a JWT, or in an introspection answer, names the API the token
is for, so the rules below hold for it. They do not hold for the one in a
profile answer or in the answer of Google's tokeninfo, which names the client.

- One naming the provider's own API, such as Keycloak's `account`, is not a
  match, nor is a comparison that accepts one.
- Any other match on it leaves the case unresolved, and so does one test that
  either the `aud` or another claim, such as `azp`, can pass. Neither does where
  the provider documents that no other client's token carries that `aud`.
- Another comparison the code requires beside it, such as of `azp`, is judged by
  itself.
- Keycloak's lists by default each other client the token holds a role of, and
  leaves out the one it was issued to.

**A call that answers only for this client**, made with this application's own
client id, and its secret where the endpoint takes one. It goes to an endpoint
that answers only for a token issued to that client. A failed call and an answer
that the token is not active are both refused.
Examples:

- Twitch's API documents this for its `Client-Id` header.
- GitHub's `POST /applications/{client_id}/token` is read to do so.

**An ID token from the same provider**, where all of these hold:

- Its keys, its compared `iss`, or the endpoint that checked or returned it
  shows that provider. Google and Firebase are two, and so are two realms with
  keys of their own.
- One of these vouches for it:
  - the code checked its signature with a key that neither that token nor the
    request supplies (`#key-supplier`), and that was not fetched over a failed
    channel (`#server-channel`);
  - the provider's own endpoint checked it;
  - it came in the answer to the server's own token request or sign-in call, as
    `#server-token-request` or `#sign-in-call` decides, their rule on an
    exchange aside.
- It came from no exchange of an access token, ID token or assertion the request
  supplies, save one whose new token `#sign-in-token-source` counts as the
  server's own. Any other such exchange leaves the case unresolved.
- Its audience is compared as the client the provider names is, by the code or
  by a provider's endpoint given that client id.
- One of these is so:
  - the access token matches its `at_hash`;
  - the answer, or another the code fetched with that same access token, names
    the same user as the ID token, and the code read grants no access by a value
    taken from such an answer that the provider documents as the roles of the
    access token's own client, such as ZITADEL's
    `urn:zitadel:iam:org:project:roles`. The same user is shown where one of
    these equals the ID token's:
    - its `sub`;
    - another user id the provider documents as the same in both, such as
      Microsoft Graph's `id` and the ID token's `oid`;
    - an email the ID token marks verified;
  - each value that names the session's user, or finds or creates the account,
    is taken from the ID token, and on no path does the answer supply a value
    that does one of these:
    - names the session's user;
    - finds or creates the account, as a saved email or phone does where any
      sign-in matches accounts on it;
    - marks the account's email verified;
    - grants access, or is a role, group, tenant, domain or policy the sign-in
      requires.

The last of these clears only the sign-in it is made in, and shows no stored or
exchanged token to be this application's. A name or picture that decides nothing
does not count there, nor does a value not listed above that is used only to
refuse the sign-in.

**An answer keyed by this application's own client secret**, encrypted or
signed, as the fifth check of `#shown-for-this-app` asks. An answer of any other
form is refused, or read on a branch judged on its own.

What some libraries check:

- `google-api-python-client`'s `tokeninfo` returns the client as `audience` and
  `issued_to` and compares neither.
- `google-auth`'s `verify_oauth2_token` given no `audience` validates no
  audience.
- Authlib's `userinfo` compares no client in a plain answer. From 1.10.0 on it
  refuses a signed one whose `aud` is missing or not its client id. That is a
  check only where `userinfo_signed_response_alg` is configured, since it then
  refuses a plain one.
- `mozilla-django-oidc`'s `get_userinfo` and `pyoidc`'s `do_user_info_request`
  also take a plain answer, so neither makes the client secret's check.
- social-core's `do_auth` compares the client itself for its Google backend from
  7.3.0 and for its GitHub backend from 7.4.0. A backend that does not leaves
  the comparison to the code. Like any login package, it is judged by its source
  at the version the repository's lockfile or manifest installs, together with
  the code that finds the account.

A comparison the code or its library skips when a setting is unset, empty or
switched off is judged by `#skipped-check`.

**These are not a check:**

- reading only that a token-information or introspection endpoint answered, or
  its `active`, `is_valid`, scope or expiry, unless one of these holds:
  - the call is GitHub's `POST /applications/{client_id}/token`;
  - the provider documents that it answers so only for a token issued to the
    client that calls it;
- a client id that is configured and compared with nothing, or that the request
  supplies;
- a match on part of a value;
- the answer's email being verified or in an allowed domain;
- a user's id or email the request also sends, compared with the answer's;
- Facebook's `appsecret_proof`.

Where the provider offers no way to name the client the case is still reported,
unless another part clears it or leaves it unresolved.

The case is unresolved where the source of a step that may make such a check
cannot be read.

## per-app-account-id

Decides whether accounts are found only by an id that another application's
token cannot reproduce.

It is not this defect, whatever other check is missing, where all of these hold:

- The token came from no exchange that `#sign-in-token-source` leaves
  unresolved.
- Every path of that provider's sign-in finds and creates the account, and
  grants it any role, membership or credential, by the provider's own user id,
  and none by email, phone or name.
- That id is taken from the answer, or refused unless it equals the answer's.
- No other sign-in matches an account on an email saved from the answer.
- The provider documents that id as unique to each application.
  - Facebook, Kakao and Naver do for the id their profile endpoint returns, and
    Microsoft Entra does for `sub`.
  - Google's `sub`, Entra's `oid` and Microsoft Graph's `id` are the same in
    every application, so none of those is.
  - LINE's id is the same across one LINE provider's channels, so it is not.
  - GitHub documents its `id` as one per user with no application named, so it
    is not.

## own-login-service

Decides whether the endpoint belongs to this application's own login service.

It is not this defect where all of these hold:

- The token came from no exchange that `#sign-in-token-source` leaves
  unresolved.
- The endpoint belongs to one of these:
  - a login service the repository contains;
  - a hosted project that serves this application alone and is reached through
    that host's own client library or by a request to that host's own API for
    the project, whatever URL is configured.
- Another application can register no client there. This product's own clients
  and those the service builds in are not counted.

An API of this product's own that the repository does not contain leaves the
case unresolved, unless another part clears it. The finding names the API. Once
its source is read, it is judged as if the repository contained it. Both of
these must be shown:

- The API is this product's own. A document or a comment says so, its host is
  under the product's own domain, or the product's own sign-in sends the user's
  password to it, from the page or through its server. A separate program that
  other makers' applications sign in to as well, such as a media or chat server
  the operator installs, is not the product's own.
- It issues the caller's token itself. The code calls its login, registration or
  refresh route or sends the browser there, or a document says so.

The name of a setting, a localhost address, a host the request can name, or a
configured host that nothing ties to the product shows neither. The case is
still reported where anything read shows one of these:

- The API is another company's, or people sign in to other products through it
  too.
- The token was issued by another provider, other than a hosted project the list
  above clears.

An issuer a general OAuth or OpenID Connect client reaches by a configured URL
is any other provider, even under the product's own domain. It is neither
cleared nor left unresolved here.

## hand-made-token

Decides whether a sign-in takes only tokens that no application is given.

Judge each path or branch that takes a token from the caller by itself. One is
not this defect, whatever other check is missing, where both of these hold:

- Before it signs a user in on the answer, the server refuses every token except
  a kind the provider documents as made by the user in the provider's own
  settings. A value it sends down another path or branch is judged there.
- It tells that kind by a prefix the provider documents for it, such as `ghp_`
  and `github_pat_` on GitHub.com. The provider documents no kind starting that
  way that an application is given, or can create or renew.

A refusal a setting can turn off counts only as `#skipped-check` says. A token
read back from a server-side store, or from a cookie or token sealed as
`#sign-in-token-source` asks, has passed the refusal where every token written
there passed it or is the server's own.

None of these is such a refusal:

- a list, pattern or prefix that also lets in a kind the user does not make,
  such as:
  - GitHub's `gho_` or `ghu_`, or its older tokens of 40 hex digits;
  - Hugging Face's `hf_oauth_`, by `hf_`;
  - the impersonation tokens a GitLab administrator creates, by `glpat-`;
- refusing only the prefixes of applications' tokens;
- a test that runs only in the browser, that only warns, or that only picks the
  provider to ask;
- calling the value a personal access token.

Whoever the user handed the token to can still sign in with it, which this check
does not read.

## token-carrying-session

Decides whether a session gives anything the caller's own token does not.

Follow everything that reads the session this sign-in issues. A job started from
it, a token or key issued from it, and another service that accepts it are read
as the session is. It is not this defect, whatever other check is missing, where
all of these hold:

- The session holds the token the caller sent. One kept on the server is found
  only by this session's own id, never by the user. A refresh token sent with it
  may be held too, and goes only to the same provider. A token it brings back
  counts as the one the caller sent.
- Each thing the session lets the caller read, change or run is one of these:
  - a request that sends that token to the provider that answered, with nothing
    beside it that could open more, such as a key of the server's own or a
    header that names the user;
  - something kept only in this session, or fetched with that token and kept
    under it;
  - one open to everyone, or alike to everyone who signs in where anyone can
    open an account and sign in, and which saves nothing in the user's name and
    sends or shows nothing in that name to anyone else. A read or change the
    server makes with its own access can only be this one, whatever role,
    membership or permission it asked the provider about first.
- Nothing kept here, such as an account, a role, a preference or a cached
  answer, is found, opened or given by a user, email, group, role or tenant that
  an answer to that token names.

These do not count against it:

- a value from the answer, or a label worked out from it, that is only shown to
  the caller or logged;
- a count that only limits calls;
- a comparison that only turns a caller away. One that lets the caller through
  to something kept here gives it.

Where something that reads the session cannot be read, the case is unresolved,
unless what was read already breaks one of these conditions.

## handed-credential

Decides whether handing the caller a credential signs a user in.

It does, and the case is judged as any sign-in is, where all of these hold:

- Another service accepts the credential, whoever runs that service: the
  provider itself, a cloud, a cluster or a media server. Examples are a GitHub
  App's installation token, a cloud role's temporary keys, a Kubernetes bearer
  token and a provider token got with a stored refresh token. One that only this
  server accepts, such as a client certificate it signs, is a token of its own.
- The server stored it, made it, or got it with access of its own: a key,
  secret, role or service account it holds, or a grant it stored.
- The answer decides whether the caller gets it, whom it names or what it opens.
  A membership or a permission read for the token's user decides so too. The
  answer decides nothing where the credential names no user and the code hands
  the same access to anybody: with no token, or with one from any account at a
  provider where anyone can open an account.

Handing over what starts a session of this application at the login service it
uses, such as a Firebase custom token or a Supabase sign-in link, is issuing
that session.

Neither of these is such a credential:

- One shown to open nothing the caller's own token does not, such as that token
  narrowed. What the token's user may do does not show it, since the token may
  be allowed less. A session or token of the server's own is judged by
  `#token-carrying-session` instead.
- A signed link, form or token that the code lets only download or upload one
  stored file, or confirm that files are stored, such as an S3 presigned URL. It
  is no token of the server's own either. Handing it over signs nobody in, as
  sending or taking that file does not. A link that opens a list, a folder or a
  whole store is a credential, and so is a key that signs links.

Any other credential the server got by sending the caller's token in exchange
for it, with a key or secret of its own, is no such credential where
`#sign-in-token-source` counts the new token as the server's own, and is
unresolved otherwise. The case is also unresolved where what the credential
opens, whom it names or how the server got it cannot be read.

That it soon expires, or opens one repository, one room or one document edited
live, clears nothing.
