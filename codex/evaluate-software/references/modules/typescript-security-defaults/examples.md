# Examples: TypeScript security defaults

One section per check, in the order `module.yaml` declares them. Each holds a
bad example that shows the defect the check states and a good example, the
nearest correct version, that does not trigger it. The section of the check of
kind `inventory`, which states no defect, holds a listed and an unlisted use
instead. The code is invented for the purpose and trimmed to the lines the check
reads, with the declarations it uses shown where the check reads them and the
rest assumed imported.

## typescript-security-defaults/predictable-random-secret

**Bad.** The reset code comes from `Math.random()` and is stored and sent as
the credential that resets the password:

```typescript
async function startPasswordReset(email: string): Promise<void> {
  const code = Math.random().toString(36).slice(2, 10);
  await resets.insert({ email, code, expiresAt: Date.now() + 15 * 60_000 });
  await mailer.send(email, `Your reset link: ${baseUrl}/reset?code=${code}`);
}
```

**Good.** The code comes from Node's cryptographic generator:

```typescript
import { randomBytes } from "node:crypto";

async function startPasswordReset(email: string): Promise<void> {
  const code = randomBytes(32).toString("base64url");
  await resets.insert({ email, code, expiresAt: Date.now() + 15 * 60_000 });
  await mailer.send(email, `Your reset link: ${baseUrl}/reset?code=${code}`);
}
```

## typescript-security-defaults/jwt-algorithm-not-pinned

**Bad.** The accepted algorithm is read from the token's own unverified
header, so a token whose header says `HS256` is checked with the public key
as an HMAC secret:

```typescript
import jwt from "jsonwebtoken";

function readSession(token: string): jwt.JwtPayload {
  const decoded = jwt.decode(token, { complete: true });
  if (decoded === null) {
    throw new Error("malformed token");
  }
  const claims = jwt.verify(token, publicKeyPem, {
    algorithms: [decoded.header.alg as jwt.Algorithm],
  });
  if (typeof claims === "string") {
    throw new Error("unexpected payload");
  }
  return claims;
}
```

**Good.** The verifier pins the one algorithm the issuer signs with:

```typescript
function readSession(token: string): jwt.JwtPayload {
  const claims = jwt.verify(token, publicKeyPem, { algorithms: ["RS256"] });
  if (typeof claims === "string") {
    throw new Error("unexpected payload");
  }
  return claims;
}
```

**Bad.** `jwt-simple`'s `decode` is given the header's own `alg` as its
fourth argument, which overrides the library's switch to `RS256` for a
public key, so a token whose header says `HS256` is checked with the public
key as an HMAC secret:

```typescript
import { decode } from "jwt-simple";

function readSession(token: string): SessionClaims {
  const header = JSON.parse(
    Buffer.from(token.split(".")[0], "base64url").toString("utf8"),
  );
  return decode(token, publicKeyPem, false, header.alg);
}
```

**Good.** The fourth argument pins the algorithm the issuer signs with:

```typescript
import { decode } from "jwt-simple";

function readSession(token: string): SessionClaims {
  return decode(token, publicKeyPem, false, "RS256");
}
```

**Good, a key for each algorithm.** The header only picks between two keys,
each given to the verify with its own algorithm fixed, and the list holds no
HMAC algorithm beside the public key:

```typescript
import { decodeProtectedHeader, jwtVerify } from "jose";

async function readSession(token: string) {
  const { alg } = decodeProtectedHeader(token);
  if (alg === "HS256") {
    return jwtVerify(token, legacySecret, { algorithms: ["HS256"] });
  }
  return jwtVerify(token, issuerKeys, {
    algorithms: ["RS256"],
    audience: "orders-api",
  });
}
```

**Good, the header's algorithm limited first.** The verify is given the
header's own algorithm, but any outside two signature algorithms has been
refused by then:

```typescript
const ALLOWED = new Set(["RS256", "ES256"]);

function readSession(token: string) {
  const alg = jwt.decode(token, { complete: true })?.header.alg;
  if (!alg || !ALLOWED.has(alg)) throw new Error("unexpected algorithm");
  return jwt.verify(token, publicKeyPem, {
    algorithms: [alg as jwt.Algorithm],
  });
}
```

**Bad, unsigned tokens alone.** The one algorithm the verify accepts is
`none`, so it returns the claims of any token without a signature:

```typescript
function readSession(token: string) {
  return jwt.verify(token, "", { algorithms: ["none"] });
}
```

## typescript-security-defaults/jwt-signature-not-verified

**Bad.** The bearer token is decoded, never verified, and its `sub` and
`role` decide who the caller is and whether they are an administrator:

```typescript
import jwt from "jsonwebtoken";

app.delete("/users/:id", async (req, res) => {
  const token = req.get("authorization")?.replace(/^Bearer /, "") ?? "";
  const claims = jwt.decode(token);
  if (claims === null || typeof claims === "string" || claims.role !== "admin") {
    return res.sendStatus(403);
  }
  await users.remove(req.params.id, { by: claims.sub });
  res.sendStatus(204);
});
```

**Good.** The token is verified, with the algorithm pinned, before its
claims are read:

```typescript
app.delete("/users/:id", async (req, res) => {
  const token = req.get("authorization")?.replace(/^Bearer /, "") ?? "";
  let claims: jwt.JwtPayload;
  try {
    const verified = jwt.verify(token, publicKeyPem, { algorithms: ["RS256"] });
    if (typeof verified === "string") return res.sendStatus(401);
    claims = verified;
  } catch {
    return res.sendStatus(401);
  }
  if (claims.role !== "admin") return res.sendStatus(403);
  await users.remove(req.params.id, { by: claims.sub });
  res.sendStatus(204);
});
```

**Bad.** The unverified `uid` claim finds the user whose own key then
verifies the token, but a failed verify is only logged, so the function
returns whoever a forged token names:

```typescript
import jwt from "jsonwebtoken";

async function userByToken(token: string): Promise<User | null> {
  const claims = jwt.decode(token);
  if (claims === null || typeof claims === "string") return null;
  const user = await users.findById(claims.uid);
  if (user === null) return null;
  try {
    jwt.verify(token, user.tokenKey, { algorithms: ["HS256"] });
  } catch (error) {
    logger.warn("token not verified", error);
  }
  return user;
}
```

**Good.** The same function returns nothing when the verify fails, so before
it succeeds the claim and the user it finds only choose the key or refuse
the token:

```typescript
async function userByToken(token: string): Promise<User | null> {
  const claims = jwt.decode(token);
  if (claims === null || typeof claims === "string") return null;
  const user = await users.findById(claims.uid);
  if (user === null) return null;
  try {
    jwt.verify(token, user.tokenKey, { algorithms: ["HS256"] });
  } catch (error) {
    logger.warn("token not verified", error);
    return null;
  }
  return user;
}
```

**Bad.** `jwt-simple`'s `decode` is called with `noVerify` set to `true`,
and the subject it returns is the account the request acts as:

```typescript
import { decode } from "jwt-simple";

app.get("/account", async (req, res) => {
  const claims = decode(req.cookies.session, "", true);
  res.json(await accounts.findBySubject(claims.sub));
});
```

**Good.** The same call verifies, with the key and the algorithm pinned:

```typescript
import { decode } from "jwt-simple";

app.get("/account", async (req, res) => {
  let claims: SessionClaims;
  try {
    claims = decode(req.cookies.session, publicKeyPem, false, "RS256");
  } catch {
    return res.sendStatus(401);
  }
  res.json(await accounts.findBySubject(claims.sub));
});
```

**Bad.** A hand-written parser splits the token and decodes its payload,
and the guard admits any request whose token parses, since nothing on that
path verifies it:

```typescript
function parsePayload(token: string): Record<string, unknown> {
  const [, payload] = token.split(".");
  return JSON.parse(Buffer.from(payload, "base64url").toString("utf8"));
}

class SessionGuard implements CanActivate {
  canActivate(context: ExecutionContext): boolean {
    const request = context.switchToHttp().getRequest();
    request.user = parsePayload(request.headers.authorization ?? "");
    return Boolean(request.user.sub);
  }
}
```

**Good.** The same parser only feeds a log line, and the guard's decision
rests on a verify of the token:

```typescript
class SessionGuard implements CanActivate {
  canActivate(context: ExecutionContext): boolean {
    const request = context.switchToHttp().getRequest();
    const token = request.headers.authorization ?? "";
    logger.debug("token claims", parsePayload(token));
    const verified = jwt.verify(token, publicKeyPem, { algorithms: ["RS256"] });
    if (typeof verified === "string") return false;
    request.user = verified;
    return Boolean(verified.sub);
  }
}
```

**Good, a hand-verified decode.** The parser checks an HMAC over the first two
segments against the signature segment through `crypto.timingSafeEqual`, and
refuses a mismatch before any claim is used:

```typescript
import { createHmac, timingSafeEqual } from "node:crypto";

function verifiedPayload(token: string): Record<string, unknown> | null {
  const [header, payload, signature] = token.split(".");
  if (!header || !payload || !signature) return null;
  const expected = createHmac("sha256", signingKey)
    .update(`${header}.${payload}`)
    .digest();
  const given = Buffer.from(signature, "base64url");
  if (given.length !== expected.length || !timingSafeEqual(given, expected)) {
    return null;
  }
  return JSON.parse(Buffer.from(payload, "base64url").toString("utf8"));
}

class SessionGuard implements CanActivate {
  canActivate(context: ExecutionContext): boolean {
    const request = context.switchToHttp().getRequest();
    const claims = verifiedPayload(request.headers.authorization ?? "");
    if (!claims) return false;
    request.user = claims;
    return Boolean(claims.sub);
  }
}
```

**Bad.** A server route reads the caller's role from `jwt-decode`, which
only decodes:

```typescript
import { jwtDecode } from "jwt-decode";

app.post("/reports/export", async (req, res) => {
  const claims = jwtDecode<{ sub: string; role: string }>(req.cookies.session);
  if (claims.role !== "analyst") return res.sendStatus(403);
  res.json(await reports.exportFor(claims.sub));
});
```

**Good.** A browser page decodes its own session token only to show the
user's name; the server verifies the token on every request:

```typescript
import { jwtDecode } from "jwt-decode";

function renderGreeting(token: string): string {
  const { name } = jwtDecode<{ name: string }>(token);
  return `Signed in as ${name}`;
}
```

**Not this defect, a token-endpoint ID token.** The server redeems the code
itself, through `fetch` to the provider's `https` token URL with Node's
certificate checks left on, and decodes the `id_token` from that response by
hand, so the validated TLS channel to the token endpoint stands in for the
signature. The same decode of an `id_token` the browser posted would be
reported, and so would this one if the request went through a dispatcher
whose `connect` set `rejectUnauthorized: false`:

```typescript
const TOKEN_URL = "https://oauth2.googleapis.com/token";

app.get("/callback", async (req, res) => {
  const response = await fetch(TOKEN_URL, {
    method: "POST",
    body: new URLSearchParams({
      grant_type: "authorization_code",
      code: String(req.query.code),
      redirect_uri: REDIRECT_URI,
      client_id: CLIENT_ID,
      client_secret: CLIENT_SECRET,
    }),
  });
  if (!response.ok) return res.sendStatus(401);
  const { id_token: idToken } = (await response.json()) as { id_token: string };
  const payload = idToken.split(".")[1];
  const claims = JSON.parse(Buffer.from(payload, "base64url").toString("utf8"));
  req.session.userId = claims.sub;
  res.redirect("/");
});
```

**Good, the server's own access token.** The server reads the caller's roles
from the access token its own code exchange just returned, with Node's
certificate checks left on. The channel that vouches for the ID token vouches
for the access token beside it, so nobody else could have written these roles.
The same decode of a token from the request's `Authorization` header would be
reported, even through this helper:

```typescript
import { decodeJwt } from "jose";

const TOKEN_URL = "https://idp.example.com/token";

type AccessClaims = { realm_access?: { roles?: string[] } };

function rolesOf(accessToken: string): string[] {
  return decodeJwt<AccessClaims>(accessToken).realm_access?.roles ?? [];
}

app.get("/callback", async (req, res) => {
  const response = await fetch(TOKEN_URL, {
    method: "POST",
    body: new URLSearchParams({
      grant_type: "authorization_code",
      code: String(req.query.code),
      redirect_uri: REDIRECT_URI,
      client_id: CLIENT_ID,
      client_secret: CLIENT_SECRET,
    }),
  });
  if (!response.ok) return res.sendStatus(401);
  const tokens = (await response.json()) as { access_token: string };
  req.session.roles = rolesOf(tokens.access_token);
  res.redirect("/");
});
```

**Bad, a token URL the compose file writes `http://`.** The exchange is the
server's own, but the token URL comes from `OIDC_TOKEN_URL`, and the compose
file the README starts the service with sets it to `http://idp:8080/token`.
Nothing on that channel shows who answered, so whoever can answer on that
network writes the claims. With an `https://` address there, this would not be
reported:

```typescript
import { decodeJwt } from "jose";

const TOKEN_URL = process.env.OIDC_TOKEN_URL!;

app.get("/callback", async (req, res) => {
  const response = await fetch(TOKEN_URL, {
    method: "POST",
    body: new URLSearchParams({
      grant_type: "authorization_code",
      code: String(req.query.code),
      redirect_uri: REDIRECT_URI,
      client_id: CLIENT_ID,
      client_secret: CLIENT_SECRET,
    }),
  });
  if (!response.ok) return res.sendStatus(401);
  const tokens = (await response.json()) as { id_token: string };
  req.session.userId = decodeJwt(tokens.id_token).sub;
  res.redirect("/");
});
```

**Not this defect, a provider's sign-in API.** The server sends the password to
Amazon Cognito itself, with its own client id, through an SDK client that builds
an `https://` address, and reads the ID token in the answer. No request writes
that token:

```typescript
import {
  CognitoIdentityProviderClient,
  InitiateAuthCommand,
} from "@aws-sdk/client-cognito-identity-provider";
import { decodeJwt } from "jose";

const cognito = new CognitoIdentityProviderClient({ region: "eu-west-1" });

app.post("/login", async (req, res) => {
  const answer = await cognito.send(
    new InitiateAuthCommand({
      AuthFlow: "USER_PASSWORD_AUTH",
      ClientId: CLIENT_ID,
      AuthParameters: {
        USERNAME: String(req.body.username),
        PASSWORD: String(req.body.password),
      },
    }),
  );
  const idToken = answer.AuthenticationResult?.IdToken;
  if (!idToken) return res.sendStatus(401);
  req.session.userId = decodeJwt(idToken).sub;
  res.sendStatus(204);
});
```

**Good, a verify in the middleware.** The handler's decode is unverified, but
the middleware its route runs through has already verified the same header and
refused a token that fails. A route registered without `requireToken` would be
reported:

```typescript
import type { NextFunction, Request, Response } from "express";
import { decodeJwt, jwtVerify } from "jose";

const bearer = (req: Request) =>
  (req.headers.authorization ?? "").replace(/^Bearer /, "");

async function requireToken(req: Request, res: Response, next: NextFunction) {
  try {
    await jwtVerify(bearer(req), issuerKey, {
      algorithms: ["RS256"],
      audience: API,
    });
  } catch {
    return res.sendStatus(401);
  }
  next();
}

app.get("/orders", requireToken, async (req, res) => {
  const { sub } = decodeJwt(bearer(req));
  res.json(await ordersOf(sub));
});
```

**Not this defect, a signed userinfo response.** The server sends its own
GET, with the access token from its code exchange, to the provider's `https`
userinfo URL written in the code, with Node's certificate checks left on,
and decodes the signed response unverified. The checked channel to the provider
stands in for the signature, as it does at the token endpoint. Here its only
caller is the callback of that exchange, which passes the access token the
exchange returned. A userinfo JWT the browser posted would be reported:

```typescript
import type { Request } from "express";
import { decodeJwt } from "jose";

const USERINFO_URL = "https://idp.example.com/userinfo";

async function signIn(req: Request, accessToken: string): Promise<void> {
  const response = await fetch(USERINFO_URL, {
    headers: { authorization: `Bearer ${accessToken}` },
  });
  if (!response.ok) throw new Error("userinfo request failed");
  const claims = decodeJwt(await response.text());
  req.session.userId = claims.sub;
}
```

**Bad, a forwarded access token.** The route sends the caller's own bearer
token to the userinfo endpoint, over the same checked channel, and signs the
caller in from the response. The response is the provider's, but nothing asks
which application the token was issued to, so a token any other application of
the provider holds signs its holder in as that user:

```typescript
app.post("/session", async (req, res) => {
  const accessToken = req.get("authorization")?.replace("Bearer ", "") ?? "";
  await signIn(req, accessToken); // the function above
  res.sendStatus(204);
});
```

**Good, a forwarded access token.** The provider's introspection endpoint names
the client the token was issued to, and any other client's token, or one that
names none, is refused before the userinfo response is used:

```typescript
app.post("/session", async (req, res) => {
  const accessToken = req.get("authorization")?.replace("Bearer ", "") ?? "";
  const response = await fetch(INTROSPECTION_URL, {
    method: "POST",
    headers: { authorization: `Basic ${btoa(`${CLIENT_ID}:${CLIENT_SECRET}`)}` },
    body: new URLSearchParams({ token: accessToken }),
  });
  if (!response.ok) return res.sendStatus(401);
  const token = (await response.json()) as { active: boolean; client_id?: string };
  if (!token.active || token.client_id !== CLIENT_ID) return res.sendStatus(401);
  await signIn(req, accessToken);
  res.sendStatus(204);
});
```

**Good, a decode that only refuses.** The caller's access token is decoded
unverified to refuse one issued to another client. The provider then has to
accept that same token before anyone is signed in, so a forged one gets
nothing:

```typescript
app.post("/mobile-session", async (req, res) => {
  const accessToken = req.get("authorization")?.replace("Bearer ", "") ?? "";
  const claims = jwt.decode(accessToken) as { azp?: string } | null;
  if (claims?.azp !== CLIENT_ID) return res.sendStatus(401);
  const response = await fetch(USERINFO_URL, {
    headers: { authorization: `Bearer ${accessToken}` },
  });
  if (!response.ok) return res.sendStatus(401);
  const profile = (await response.json()) as { sub: string };
  startSession(req, profile.sub);
  res.sendStatus(204);
});
```

**Bad, a token set the code builds.** The app posts an ID token, and the route
wraps it in a `TokenSet` to read its claims. `claims()` only decodes, so the
session belongs to whoever a forged token names:

```typescript
import { TokenSet } from "openid-client"; // 5.x

app.post("/mobile-session", async (req, res) => {
  const claims = new TokenSet({ id_token: req.body.idToken }).claims();
  startSession(req, claims.sub);
  res.sendStatus(204);
});
```

**Good, a token set the code builds.** The posted token is verified against the
provider's key set first, for this application's client id, and its claims are
read from that verify:

```typescript
import { createRemoteJWKSet, jwtVerify } from "jose";

const providerKeys = createRemoteJWKSet(new URL("https://id.example.com/jwks"));

app.post("/mobile-session", async (req, res) => {
  const { payload } = await jwtVerify(req.body.idToken, providerKeys, {
    issuer: "https://id.example.com",
    audience: CLIENT_ID,
  });
  startSession(req, payload.sub);
  res.sendStatus(204);
});
```

**Bad, a key the token carries.** The key comes from the certificate in the
token's own `x5c` header and is compared with nothing, so a sender who signs
with a key of their own is granted the plan the claims name:

```typescript
import { X509Certificate } from "node:crypto";
import { decodeProtectedHeader, jwtVerify } from "jose";

function leafOf(token: string): X509Certificate {
  const [leaf] = decodeProtectedHeader(token).x5c ?? [];
  return new X509Certificate(Buffer.from(leaf ?? "", "base64"));
}

async function grantPlan(userId: string, receipt: string) {
  const { payload } = await jwtVerify(receipt, leafOf(receipt).publicKey, {
    algorithms: ["ES256"],
  });
  await plans.grant(userId, payload.productId);
}
```

**Good, a key the token carries.** The certificate is used only when its
fingerprint is the one the service holds for the store:

```typescript
async function grantPlan(userId: string, receipt: string) {
  const leaf = leafOf(receipt);
  if (leaf.fingerprint256 !== STORE_FINGERPRINT) {
    throw new Error("unknown receipt signer");
  }
  const { payload } = await jwtVerify(receipt, leaf.publicKey, {
    algorithms: ["ES256"],
  });
  await plans.grant(userId, payload.productId);
}
```

**Bad, a check of the caller that ships off.** `REQUIRE_AUTH` ships off, so the
service as shipped asks nobody for a token. Once an operator turns it on, a
token that fails the verify is let in on the role it claims, so the check can be
passed with a token anyone wrote. The entry names the setting and says it ships
off:

```typescript
const requireAuth = process.env.REQUIRE_AUTH === "true";

function claimsOf(token: string): jwt.JwtPayload {
  try {
    return jwt.verify(token, issuerKey, { algorithms: ["RS256"] }) as jwt.JwtPayload;
  } catch (error) {
    logger.debug("token not verified", error);
    return (jwt.decode(token) ?? {}) as jwt.JwtPayload;
  }
}

app.post("/alerts", (req, res) => {
  if (requireAuth) {
    const token = (req.headers.authorization ?? "").replace("Bearer ", "");
    if (claimsOf(token).role !== "alert-operator") return res.sendStatus(403);
  }
  notify(req.body);
  return res.sendStatus(202);
});
```

**Good, a check of the caller that ships off.** The same setting, but a token
that fails the verify gives no claims, so turning it on protects the route:

```typescript
function claimsOf(token: string): jwt.JwtPayload {
  try {
    return jwt.verify(token, issuerKey, { algorithms: ["RS256"] }) as jwt.JwtPayload;
  } catch {
    return {};
  }
}
```

**Good, a setting named for what it skips.** `INSECURE_SKIP_TOKEN_VERIFY` ships
off and says what it does, so the value it takes decides, and the unverified
decode is not reported. Shipped on, it would be:

```typescript
const skipVerify = process.env.INSECURE_SKIP_TOKEN_VERIFY === "true";

function claimsOf(token: string): jwt.JwtPayload {
  if (skipVerify) return (jwt.decode(token) ?? {}) as jwt.JwtPayload;
  return jwt.verify(token, issuerKey, { algorithms: ["RS256"] }) as jwt.JwtPayload;
}
```

**Good, a role the provider vouched for.** Supabase, this application's own
project, accepts the token first, and the role is read from `app_metadata`,
which a user cannot write:

```typescript
async function isAdmin(token: string): Promise<boolean> {
  const { data, error } = await supabase.auth.getUser(token);
  if (error || !data.user) return false;
  const claims = decodeJwt(token);
  const meta = claims.app_metadata as { role?: string } | undefined;
  return meta?.role === "admin";
}
```

**Good, a page's own route guard.** The component runs only in the browser of
the user the token signs in, and the role is sent to no server:

```tsx
function AdminRoute({ children }: { children: ReactNode }) {
  const token = localStorage.getItem("token");
  const role = token ? jwtDecode<{ role: string }>(token).role : null;
  return role === "admin" ? children : <Navigate to="/login" />;
}
```

**Bad, another's session ended.** The logout token is decoded, never verified,
so anyone who knows or guesses a session id can end that session:

```typescript
app.post("/backchannel-logout", async (req, res) => {
  const { sid } = decodeJwt(req.body.logout_token);
  await sessions.deleteByProviderId(sid as string);
  res.sendStatus(200);
});
```

**Good, another's session ended.** The same route verifies the logout token
before it ends the session:

```typescript
app.post("/backchannel-logout", async (req, res) => {
  const { payload } = await jwtVerify(req.body.logout_token, providerKeys, {
    algorithms: ["RS256"],
    issuer: PROVIDER_ISSUER,
    audience: CLIENT_ID,
  });
  await sessions.deleteByProviderId(payload.sid as string);
  res.sendStatus(200);
});
```

## typescript-security-defaults/jwt-claims-not-validated

**Bad, expiry.** The session cookie's token is verified with its expiry
check turned off, so a token that lapsed long ago still logs in:

```typescript
app.use((req, res, next) => {
  try {
    req.user = jwt.verify(req.cookies.session, publicKeyPem, {
      algorithms: ["RS256"],
      ignoreExpiration: true,
    });
    next();
  } catch {
    res.sendStatus(401);
  }
});
```

**Good, expiry.** The expiry check keeps its default:

```typescript
app.use((req, res, next) => {
  try {
    req.user = jwt.verify(req.cookies.session, publicKeyPem, {
      algorithms: ["RS256"],
    });
    next();
  } catch {
    res.sendStatus(401);
  }
});
```

**Bad, fixed verification time.** The bearer token's expiry is compared
with a literal date in the past rather than the current time, so a token
that lapsed after that date still passes:

```typescript
import { jwtVerify } from "jose";

async function authenticate(req: Request): Promise<User> {
  const token = req.headers.authorization?.replace(/^Bearer /, "") ?? "";
  const { payload } = await jwtVerify(token, publicKey, {
    algorithms: ["ES256"],
    currentDate: new Date("2024-01-01T00:00:00Z"),
  });
  return users.findById(payload.sub as string);
}
```

**Good, fixed verification time.** The verify gives no `currentDate`, so
it compares the claims with the current time:

```typescript
async function authenticate(req: Request): Promise<User> {
  const token = req.headers.authorization?.replace(/^Bearer /, "") ?? "";
  const { payload } = await jwtVerify(token, publicKey, {
    algorithms: ["ES256"],
  });
  return users.findById(payload.sub as string);
}
```

**Bad, large clock tolerance.** The session cookie's token is verified with
an hour of clock tolerance, so it keeps logging in for an hour after it
expires:

```typescript
app.use((req, res, next) => {
  try {
    req.user = jwt.verify(req.cookies.session, publicKeyPem, {
      algorithms: ["RS256"],
      clockTolerance: 3600,
    });
    next();
  } catch {
    res.sendStatus(401);
  }
});
```

**Good, large clock tolerance.** The tolerance is 30 seconds, enough for
the skew between servers' clocks:

```typescript
app.use((req, res, next) => {
  try {
    req.user = jwt.verify(req.cookies.session, publicKeyPem, {
      algorithms: ["RS256"],
      clockTolerance: 30,
    });
    next();
  } catch {
    res.sendStatus(401);
  }
});
```

**Bad, audience.** A Google ID token is verified against Google's key set
with no audience, so a token Google issued to any other app is accepted as
the user it names:

```typescript
import { createRemoteJWKSet, jwtVerify } from "jose";

const googleKeys = createRemoteJWKSet(
  new URL("https://www.googleapis.com/oauth2/v3/certs"),
);

async function signInWithGoogle(idToken: string): Promise<User> {
  const { payload } = await jwtVerify(idToken, googleKeys, {
    issuer: "https://accounts.google.com",
  });
  return users.findOrCreateByEmail(payload.email as string);
}
```

**Good, audience.** The verify names this application's own client id as
the audience it accepts:

```typescript
async function signInWithGoogle(idToken: string): Promise<User> {
  const { payload } = await jwtVerify(idToken, googleKeys, {
    issuer: "https://accounts.google.com",
    audience: googleClientId,
  });
  return users.findOrCreateByEmail(payload.email as string);
}
```

**Bad, client id given as null.** The Cognito verifier checks the signature,
issuer and expiry, but `null` tells it to compare no client:

```typescript
import { CognitoJwtVerifier } from "aws-jwt-verify";

const verifier = CognitoJwtVerifier.create({
  userPoolId: "eu-west-1_example",
  tokenUse: "access",
  clientId: null,
});

async function caller(token: string): Promise<string> {
  const claims = await verifier.verify(token);
  return claims.sub;
}
```

**Good, client id given as null.** The verifier names the client whose tokens
it accepts:

```typescript
const verifier = CognitoJwtVerifier.create({
  userPoolId: "eu-west-1_example",
  tokenUse: "access",
  clientId: COGNITO_CLIENT_ID,
});
```

**Good, client id given as null.** No client is compared, but the verifier
requires a scope of this service's own API, which Cognito puts only in tokens
of the clients allowed to ask for it:

```typescript
const verifier = CognitoJwtVerifier.create({
  userPoolId: "eu-west-1_example",
  tokenUse: "access",
  clientId: null,
  scope: "orders/write",
});
```

**Bad, an audience from the request.** The audience the ID token must name is
the client id the same request posts, so a token of any other application
passes with that application's id beside it:

```typescript
app.post("/login/google", async (req, res) => {
  const ticket = await google.verifyIdToken({
    idToken: req.body.credential,
    audience: req.body.clientId,
  });
  await signIn(res, ticket.getPayload()!.email!);
});
```

**Good, an audience from the request.** The id the request posts is refused
unless it is one of this application's own:

```typescript
const OUR_CLIENT_IDS = [WEB_CLIENT_ID, IOS_CLIENT_ID];

app.post("/login/google", async (req, res) => {
  if (!OUR_CLIENT_IDS.includes(req.body.clientId)) return res.sendStatus(401);
  const ticket = await google.verifyIdToken({
    idToken: req.body.credential,
    audience: req.body.clientId,
  });
  await signIn(res, ticket.getPayload()!.email!);
});
```

**Good, a key set for one application.** No audience is given, but the key set
is this application's own Supabase project's, which signs for no one else:

```typescript
const projectKeys = createRemoteJWKSet(
  new URL("https://example-project.supabase.co/auth/v1/.well-known/jwks.json"),
);

async function caller(token: string): Promise<string> {
  const { payload } = await jwtVerify(token, projectKeys, {
    algorithms: ["ES256"],
    issuer: "https://example-project.supabase.co/auth/v1",
  });
  return payload.sub as string;
}
```

**Bad, a passport strategy.** The strategy tells the `verify` it makes to ignore
the expiry, so a token that lapsed long ago still logs in:

```typescript
export class JwtStrategy extends PassportStrategy(Strategy) {
  constructor() {
    super({
      jwtFromRequest: ExtractJwt.fromAuthHeaderAsBearerToken(),
      secretOrKey: process.env.JWT_SECRET,
      ignoreExpiration: true,
    });
  }

  validate(payload: { sub: string }) {
    return { id: payload.sub };
  }
}
```

**Good, a passport strategy.** The same strategy, with the expiry checked:

```typescript
export class JwtStrategy extends PassportStrategy(Strategy) {
  constructor() {
    super({
      jwtFromRequest: ExtractJwt.fromAuthHeaderAsBearerToken(),
      secretOrKey: process.env.JWT_SECRET,
    });
  }

  validate(payload: { sub: string }) {
    return { id: payload.sub };
  }
}
```

**Bad, an expired token passed over.** The failure the verify reports for an
expired token is caught, and the user it names is signed in all the same:

```typescript
function currentUser(token: string): string {
  try {
    return (jwt.verify(token, secret, { algorithms: ["HS256"] }) as Claims).sub;
  } catch (err) {
    if (err instanceof jwt.TokenExpiredError) {
      return (jwt.decode(token) as Claims).sub;
    }
    throw err;
  }
}
```

**Good, expiry compared by hand.** The verify is told to ignore the expiry, and
the code then compares `exp` with the current time itself:

```typescript
function currentUser(token: string): string {
  const claims = jwt.verify(token, secret, {
    algorithms: ["HS256"],
    ignoreExpiration: true,
  }) as Claims;
  if (!claims.exp || claims.exp <= Date.now() / 1000) {
    throw new Error("expired");
  }
  return claims.sub;
}
```

## typescript-security-defaults/access-token-client-not-checked

**Bad.** The page posts its Google access token, and the server signs in
whoever the userinfo answer names, so a token the user gave any other
application signs in here too:

```typescript
app.post("/login/google", async (req, res) => {
  const answer = await fetch("https://openidconnect.googleapis.com/v1/userinfo", {
    headers: { Authorization: `Bearer ${req.body.accessToken}` },
  });
  if (!answer.ok) return res.sendStatus(401);
  const profile = await answer.json();
  req.session.userId = await findOrCreateUser(profile.sub, profile.email);
  res.sendStatus(204);
});
```

**Good.** Google is asked which client the token was issued to, and a token
of any other client is refused before the profile is read:

```typescript
import { OAuth2Client } from "google-auth-library";

const google = new OAuth2Client();

app.post("/login/google", async (req, res) => {
  const token = req.body.accessToken;
  const info = await google.getTokenInfo(token).catch(() => null);
  if (!info || info.aud !== GOOGLE_CLIENT_ID) return res.sendStatus(401);
  const answer = await fetch("https://openidconnect.googleapis.com/v1/userinfo", {
    headers: { Authorization: `Bearer ${token}` },
  });
  if (!answer.ok) return res.sendStatus(401);
  const profile = await answer.json();
  req.session.userId = await findOrCreateUser(profile.sub, profile.email);
  res.sendStatus(204);
});
```

**Bad, a role from a second token.** The ID token is verified, but the role
comes from an access token sent beside it, and nothing shows that both belong to
one user. A caller who holds an administrator's token from any other application
signs in as an administrator:

```typescript
import { createRemoteJWKSet, jwtVerify } from "jose";

const keys = createRemoteJWKSet(new URL(`${ISSUER}/keys`));

app.post("/login/provider", async (req, res) => {
  const { payload } = await jwtVerify(req.body.idToken, keys, {
    issuer: ISSUER,
    audience: CLIENT_ID,
  });
  const answer = await fetch(`${ISSUER}/userinfo`, {
    headers: { Authorization: `Bearer ${req.body.accessToken}` },
  });
  if (!answer.ok) return res.sendStatus(401);
  const profile = await answer.json();
  req.session.userId = payload.sub;
  req.session.isAdmin = profile.role === "admin";
  res.sendStatus(204);
});
```

**Good, a role from a second token.** The same sign-in, but an answer that names
another user than the ID token does is refused before its role is read:

```typescript
  const profile = await answer.json();
  if (profile.sub !== payload.sub) return res.sendStatus(401);
```

**Good, an answer signed with the client secret.** The provider signs its answer
with the client secret of the application the access token was issued to, so an
answer to another application's token fails the signature, and plain JSON does
not parse:

```typescript
import { jwtVerify } from "jose";

if (!process.env.OAUTH_CLIENT_SECRET) throw new Error("no client secret");
const clientSecret = new TextEncoder().encode(process.env.OAUTH_CLIENT_SECRET);

app.post("/login/provider", async (req, res) => {
  const answer = await fetch("https://login.example.com/info?format=jwt", {
    headers: { Authorization: `Bearer ${req.body.accessToken}` },
  });
  if (!answer.ok) return res.sendStatus(401);
  const { payload } = await jwtVerify(await answer.text(), clientSecret, {
    algorithms: ["HS256"],
    requiredClaims: ["exp"],
  });
  req.session.userId = payload.sub;
  res.sendStatus(204);
});
```

**Bad, a hand-made token by name alone.** The form asks for a personal access
token, but the server takes any GitHub token. That includes one GitHub gave
another application, and whoever runs that application can sign in here as its
user:

```typescript
app.post("/login/token", async (req, res) => {
  const token = req.body.personalAccessToken;
  const answer = await fetch("https://api.github.com/user", {
    headers: { Authorization: `Bearer ${token}` },
  });
  if (!answer.ok) return res.sendStatus(401);
  const user = await answer.json();
  req.session.userId = user.id;
  res.sendStatus(204);
});
```

**Good, a hand-made token.** The same sign-in, but the server first refuses
every token that does not start with a prefix GitHub.com documents for the
tokens its users make:

```typescript
  const token = req.body.personalAccessToken;
  if (typeof token !== "string" || !/^(ghp_|github_pat_)/.test(token)) {
    return res.sendStatus(401);
  }
```

**Good, a session that only carries the token.** The sign-in takes any GitHub
token, but the session holds only that token and the user's GitHub name. All it
opens is a request that sends the token back to GitHub, so nobody gets more here
than the token already gives them. The name is only shown to the caller:

```typescript
// The session is kept on the server and found by a random id in the cookie.
app.post("/login/token", async (req, res) => {
  const token = req.body.token;
  const answer = await fetch("https://api.github.com/user", {
    headers: { Authorization: `Bearer ${token}` },
  });
  if (!answer.ok) return res.sendStatus(401);
  const user = await answer.json();
  req.session.token = token;
  req.session.shownName = user.login;
  res.sendStatus(204);
});

// Only two things read the session: this route, and the page header, which
// shows shownName to the caller.
app.get("/repos", async (req, res) => {
  if (!req.session.token) return res.sendStatus(401);
  const answer = await fetch("https://api.github.com/user/repos", {
    headers: { Authorization: `Bearer ${req.session.token}` },
  });
  res.status(answer.status).json(await answer.json());
});
```

**Bad, a credential for another service.** The caller's GitHub token must belong
to somebody who can push to the repository. The server then hands over a token
it got with its own App's key. Another application's token for that user gets it
too, and what it gets may open more than that application was allowed:

```typescript
app.post("/deploy-token", async (req, res) => {
  const token = req.get("X-GitHub-Token");
  const answer = await fetch("https://api.github.com/repos/example-org/website", {
    headers: { Authorization: `Bearer ${token}` },
  });
  if (!answer.ok) return res.sendStatus(403);
  const repo = await answer.json();
  if (!repo.permissions?.push) return res.sendStatus(403);
  // installationToken asks GitHub, with this App's private key, for a token
  // that can write to example-org/website for one hour.
  res.set("Cache-Control", "no-store").json({ token: await installationToken() });
});
```

**Good, the App's own token required.** The same route, but before it reads the
repository the server asks GitHub for the installations the token can see.
GitHub lists those of the App the token was issued to, so a token of any other
App is refused:

```typescript
  const token = req.get("X-GitHub-Token");
  const list = await fetch("https://api.github.com/user/installations", {
    headers: { Authorization: `Bearer ${token}` },
  });
  if (!list.ok) return res.sendStatus(403);
  const { installations } = (await list.json()) as {
    installations: { app_id: number }[];
  };
  // GITHUB_APP_ID is a constant: this App's id, a number.
  if (!installations.some((entry) => entry.app_id === GITHUB_APP_ID)) {
    return res.sendStatus(403);
  }
```

**Good for this check, a link to one stored file.** The caller's Google token
decides whose statement the link opens. The link lets its holder download that
one file, as if the server had sent the file itself, so nobody is signed in. A
token the user gave another application still gets the file here. Whether this
API should take one is a separate question, which this check does not read:

```typescript
import { GetObjectCommand, S3Client } from "@aws-sdk/client-s3";
import { getSignedUrl } from "@aws-sdk/s3-request-presigner";

const s3 = new S3Client({});

app.get("/statement", async (req, res) => {
  const answer = await fetch("https://openidconnect.googleapis.com/v1/userinfo", {
    headers: { Authorization: `Bearer ${req.get("X-Google-Token")}` },
  });
  if (!answer.ok) return res.sendStatus(401);
  const profile = await answer.json();
  const file = new GetObjectCommand({
    Bucket: "example-statements",
    Key: `${profile.sub}.pdf`,
  });
  const url = await getSignedUrl(s3, file, { expiresIn: 300 });
  res.set("Cache-Control", "no-store").json({ url });
});
```

## typescript-security-defaults/secret-compared-by-plain-equality

**Bad.** The webhook's signature header is compared with the HMAC the
server computes over the body by `!==`, which stops at the first byte that
differs:

```typescript
import { createHmac } from "node:crypto";

app.post("/webhook", (req, res) => {
  const expected =
    "sha256=" + createHmac("sha256", webhookSecret).update(req.rawBody).digest("hex");
  if (req.get("x-hub-signature-256") !== expected) {
    return res.sendStatus(401);
  }
  handleEvent(req.body);
  res.sendStatus(204);
});
```

**Good.** Both are compared as digests of the same fixed size by
`crypto.timingSafeEqual`:

```typescript
import { createHash, createHmac, timingSafeEqual } from "node:crypto";

app.post("/webhook", (req, res) => {
  const expected =
    "sha256=" + createHmac("sha256", webhookSecret).update(req.rawBody).digest("hex");
  const presented = req.get("x-hub-signature-256") ?? "";
  const a = createHash("sha256").update(presented).digest();
  const b = createHash("sha256").update(expected).digest();
  if (!timingSafeEqual(a, b)) {
    return res.sendStatus(401);
  }
  handleEvent(req.body);
  res.sendStatus(204);
});
```

## typescript-security-defaults/timing-safe-compare-undone

**Bad.** The raw API key is compared in constant time, but the length check
before the call returns early on the secret's length, and the prefix check
returns early on its content:

```typescript
import { timingSafeEqual } from "node:crypto";

function apiKeyMatches(presented: string, stored: string): boolean {
  const a = Buffer.from(presented);
  const b = Buffer.from(stored);
  if (a.length !== b.length) return false;
  if (!presented.startsWith(stored.slice(0, 4))) return false;
  return timingSafeEqual(a, b);
}
```

**Good.** Both sides are reduced to digests of the same fixed size, so the
call needs no check before it and nothing returns early:

```typescript
import { createHash, timingSafeEqual } from "node:crypto";

function apiKeyMatches(presented: string, stored: string): boolean {
  const a = createHash("sha256").update(presented).digest();
  const b = createHash("sha256").update(stored).digest();
  return timingSafeEqual(a, b);
}
```

## typescript-security-defaults/one-time-code-accepted-twice

**Bad.** The TOTP code is verified, and the success path returns without
recording the time step it matched, so the same code logs in again until it
expires:

```typescript
import { verify } from "otplib";

async function checkSecondFactor(user: User, token: string): Promise<boolean> {
  const result = await verify({ secret: user.totpSecret, token });
  return result.valid;
}
```

**Good.** The last accepted time step is passed back as `afterTimeStep`, and
the new one is stored on success. This is one acceptable form; a store of
used codes serves as well:

```typescript
async function checkSecondFactor(user: User, token: string): Promise<boolean> {
  const result = await verify({
    secret: user.totpSecret,
    token,
    afterTimeStep: user.lastTotpTimeStep,
  });
  if (!result.valid) return false;
  await users.update(user.id, { lastTotpTimeStep: result.timeStep });
  return true;
}
```

## typescript-security-defaults/xml-external-entities-enabled

**Bad.** The request body is parsed with entity substitution on, so a
document declaring an entity that names a local file has it read into the
result:

```typescript
import { parseXml } from "libxmljs";

app.post("/import", (req, res) => {
  const doc = parseXml(req.body, { replaceEntities: true });
  res.json({ items: doc.find("//item").length });
});
```

**Good.** The parser keeps its default, with no entity substitution and no
DTD loading:

```typescript
app.post("/import", (req, res) => {
  const doc = parseXml(req.body);
  res.json({ items: doc.find("//item").length });
});
```

**Bad, `libxmljs2`.** The fork is called on an uploaded document with
entity substitution and external subset loading on:

```typescript
import { parseXml } from "libxmljs2";

app.post("/feeds", upload.single("feed"), (req, res) => {
  const doc = parseXml(req.file.buffer.toString(), { noent: true, dtdload: true });
  res.json({ entries: doc.find("//entry").length });
});
```

**Good, `libxmljs2`.** The fork keeps its default, which sets neither flag:

```typescript
app.post("/feeds", upload.single("feed"), (req, res) => {
  const doc = parseXml(req.file.buffer.toString());
  res.json({ entries: doc.find("//entry").length });
});
```

**Bad, attribute defaults.** The original is given its deprecated
`dtdattr` on an uploaded document, which fills default attributes from
the document's DTD and so loads the external subset it names, with no
`noent`:

```typescript
import { parseXml } from "libxmljs";

app.post("/orders", upload.single("order"), (req, res) => {
  const doc = parseXml(req.file.buffer, { dtdattr: true });
  res.json({ lines: doc.find("//line").length });
});
```

**Good, attribute defaults.** The parser keeps its default and loads no
DTD; a default the program needs is applied in its own code:

```typescript
app.post("/orders", upload.single("order"), (req, res) => {
  const doc = parseXml(req.file.buffer);
  res.json({ lines: doc.find("//line").length });
});
```

**Bad, `preserveWhitespace`.** The original is told to keep whitespace on
an uploaded document, restating the option's documented default, with no
`dtdattr` given. Its option mapping turns `preserveWhitespace: true` into
`XML_PARSE_DTDATTR`, so the parse loads the external subset the document's
`DOCTYPE` names:

```typescript
import { parseXml } from "libxmljs";

app.post("/invoices", upload.single("invoice"), (req, res) => {
  const doc = parseXml(req.file.buffer, { preserveWhitespace: true });
  res.json({ notes: doc.get("//note")?.text() ?? "" });
});
```

**Good, `preserveWhitespace`.** The option is left out: the real default
sets no flag and already keeps whitespace, so nothing is loaded:

```typescript
app.post("/invoices", upload.single("invoice"), (req, res) => {
  const doc = parseXml(req.file.buffer);
  res.json({ notes: doc.get("//note")?.text() ?? "" });
});
```

**Bad, flags.** The original is given the validation and
attribute-defaulting flags directly on a request body:

```typescript
import { parseXml, XMLParseFlags } from "libxmljs";

app.post("/import", (req, res) => {
  const doc = parseXml(req.body, {
    flags: [XMLParseFlags.XML_PARSE_DTDATTR, XMLParseFlags.XML_PARSE_DTDVALID],
  });
  res.json({ items: doc.find("//item").length });
});
```

**Good, flags.** The flags kept are ones that load nothing:

```typescript
app.post("/import", (req, res) => {
  const doc = parseXml(req.body, {
    flags: [XMLParseFlags.XML_PARSE_NONET, XMLParseFlags.XML_PARSE_NOCDATA],
  });
  res.json({ items: doc.find("//item").length });
});
```

**Bad, a flag kept.** The attribute-defaulting flag is passed in `flags`
on a request body, and no option the call gives removes it:

```typescript
app.post("/catalog", (req, res) => {
  const doc = parseXml(req.body, {
    flags: [XMLParseFlags.XML_PARSE_DTDATTR, XMLParseFlags.XML_PARSE_NOCDATA],
  });
  res.json({ products: doc.find("//product").length });
});
```

**Good, a flag removed.** The same `flags` list beside
`preserveWhitespace: false`, which strips whitespace and, through the
option mapping, removes `XML_PARSE_DTDATTR` from the list, so the parse
sets no loading flag and is not reported. Dropping the flag from the list
is the clearer form; this one shows the exclusion:

```typescript
app.post("/catalog", (req, res) => {
  const doc = parseXml(req.body, {
    flags: [XMLParseFlags.XML_PARSE_DTDATTR, XMLParseFlags.XML_PARSE_NOCDATA],
    preserveWhitespace: false,
  });
  res.json({ products: doc.find("//product").length });
});
```

**Bad, `libxmljs2` validation.** The fork validates a message from a
queue, which loads the external DTD it names:

```typescript
import { parseXmlString } from "libxmljs2";

queue.on("message", (msg) => {
  const doc = parseXmlString(msg.body, { dtdvalid: true, nonet: true });
  store(doc.root().name());
});
```

`nonet` forbids only network access, so a `DOCTYPE` naming a local file
is still read.

**Good, `libxmljs2` validation.** The fork parses with its defaults:

```typescript
queue.on("message", (msg) => {
  const doc = parseXmlString(msg.body);
  store(doc.root().name());
});
```

**Bad, `libxmljs2` attribute defaults.** The fork fills default
attributes from the DTD of an uploaded document, which loads its external
subset:

```typescript
import { parseXml } from "libxmljs2";

app.post("/feeds", upload.single("feed"), (req, res) => {
  const doc = parseXml(req.file.buffer.toString(), { dtdattr: true });
  res.json({ entries: doc.find("//entry").length });
});
```

**Good, `libxmljs2` attribute defaults.** The default the program needs
is applied in its own code, so no DTD is loaded:

```typescript
app.post("/feeds", upload.single("feed"), (req, res) => {
  const doc = parseXml(req.file.buffer.toString());
  const lang = doc.root()?.attr("lang")?.value() ?? "en";
  res.json({ entries: doc.find("//entry").length, lang });
});
```

## typescript-security-defaults/tls-post-quantum-key-exchange-dropped

**Bad.** The agent's hand-set list names only classical groups, so the
hybrid post-quantum key exchange the runtime would offer by default is no
longer offered on any request made through it:

```typescript
import https from "node:https";

const agent = new https.Agent({
  keepAlive: true,
  ecdhCurve: "X25519:P-256",
});

export function fetchReport(path: string) {
  return https.get({ host: "reports.example.com", path, agent });
}
```

**Good.** The agent sets no `ecdhCurve`, so the runtime's default list,
with its hybrid group, is offered; where a list is needed, naming
`X25519MLKEM768` first keeps the hybrid offered beside the classical
groups:

```typescript
const agent = new https.Agent({ keepAlive: true });

const listedAgent = new https.Agent({
  keepAlive: true,
  ecdhCurve: "X25519MLKEM768:X25519:P-256",
});
```

## typescript-security-defaults/tls-capped-below-1-3

**Bad.** The server pins its protocol method to TLS 1.2, a form sometimes
offered as hardening, so it never negotiates TLS 1.3 and the hybrid
post-quantum key exchange the runtime would offer is never used:

```typescript
import https from "node:https";
import { readFileSync } from "node:fs";

const server = https.createServer(
  {
    key: readFileSync("server.key"),
    cert: readFileSync("server.crt"),
    secureProtocol: "TLSv1_2_method",
  },
  handleRequest,
);
```

**Good.** The same options with neither `secureProtocol` nor `maxVersion`,
so the maximum stays at the runtime's default of TLS 1.3 and the hybrid
key exchange is offered:

```typescript
const server = https.createServer(
  {
    key: readFileSync("server.key"),
    cert: readFileSync("server.crt"),
  },
  handleRequest,
);
```

## typescript-security-defaults/quantum-vulnerable-public-key-algorithm

**Listed.** Two entries in one file, an `RS256` verification and an
elliptic-curve key pair:

```typescript
export function readPartnerToken(token: string) {
  return jwt.verify(token, partnerPublicKey, { algorithms: ["RS256"] });
}

export function newDeviceKey() {
  return generateKeyPairSync("ec", { namedCurve: "P-256" });
}
```

**Not listed.** The token is signed with a shared secret and the key pair is
post-quantum:

```typescript
export function issueSession(claims: SessionClaims) {
  return jwt.sign(claims, sessionSecret, { algorithm: "HS256" });
}

export function newReleaseKey() {
  return generateKeyPairSync("ml-dsa-65");
}
```
