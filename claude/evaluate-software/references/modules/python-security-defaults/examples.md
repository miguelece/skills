# Examples: Python security defaults

One section per check, in the order `module.yaml` declares them. Each holds a
bad example that shows the defect the check states and a good example, the
nearest correct version, that does not trigger it. The section of the check of
kind `inventory`, which states no defect, holds a listed and an unlisted use
instead. The code is invented for the purpose and trimmed to the lines the check
reads, with the declarations it uses shown where the check reads them and the
rest assumed imported.

## python-security-defaults/predictable-random-secret

**Bad.** The reset code comes from `random` and is stored and sent as the
credential that resets the password:

```python
import random
import string


def start_password_reset(email: str) -> None:
    code = "".join(random.choices(string.ascii_letters + string.digits, k=20))
    resets.insert(email=email, code=code, expires_at=now() + RESET_TTL)
    mailer.send(email, f"Your reset link: {BASE_URL}/reset?code={code}")
```

**Good.** The code comes from `secrets`:

```python
import secrets


def start_password_reset(email: str) -> None:
    code = secrets.token_urlsafe(32)
    resets.insert(email=email, code=code, expires_at=now() + RESET_TTL)
    mailer.send(email, f"Your reset link: {BASE_URL}/reset?code={code}")
```

## python-security-defaults/jwt-algorithm-not-pinned

**Bad.** The accepted algorithm is read from the token's own unverified
header, so a token whose header says `HS256` is checked with the public key
as an HMAC secret:

```python
import jwt


def read_session(token: str) -> dict:
    header = jwt.get_unverified_header(token)
    return jwt.decode(token, PUBLIC_KEY_PEM, algorithms=[header["alg"]])
```

**Good.** The verifier pins the one algorithm the issuer signs with:

```python
import jwt


def read_session(token: str) -> dict:
    return jwt.decode(token, PUBLIC_KEY_PEM, algorithms=["RS256"])
```

**Bad, Authlib.** The default `jwt` instance accepts every algorithm it
supports and takes the header's `alg`, with one static public key, while the
lockfile resolves `authlib==1.2.1`, below the 1.3.1 fix:

```python
from authlib.jose import jwt


def read_session(token: str) -> dict:
    claims = jwt.decode(token, PUBLIC_KEY_PEM)
    claims.validate()
    return claims
```

**Good, Authlib.** An instance built with the one algorithm the issuer
signs with:

```python
from authlib.jose import JsonWebToken

rs256_jwt = JsonWebToken(["RS256"])


def read_session(token: str) -> dict:
    claims = rs256_jwt.decode(token, PUBLIC_KEY_PEM)
    claims.validate()
    return claims
```

**Good, a key for each algorithm.** The header only picks between two keys,
each given to the decode with its own algorithm fixed:

```python
def read_session(token: str) -> dict:
    alg = jwt.get_unverified_header(token).get("alg")
    if alg == "HS256":
        return jwt.decode(token, LEGACY_SECRET, algorithms=["HS256"])
    key = issuer_keys.get_signing_key_from_jwt(token).key
    return jwt.decode(token, key, algorithms=["RS256"])
```

## python-security-defaults/jwt-signature-not-verified

**Bad.** The claims come from a decode that checks no signature, and the
`sub` they carry picks the user the request acts as:

```python
import jwt


def current_user(request: Request) -> User:
    token = request.headers["Authorization"].removeprefix("Bearer ")
    claims = jwt.decode(token, options={"verify_signature": False})
    return users.get(claims["sub"])
```

**Good.** The signature is verified, with the issuer's key and its one
algorithm, before `sub` is trusted:

```python
import jwt


def current_user(request: Request) -> User:
    token = request.headers["Authorization"].removeprefix("Bearer ")
    claims = jwt.decode(
        token, PUBLIC_KEY_PEM, algorithms=["RS256"], audience="orders-api"
    )
    return users.get(claims["sub"])
```

**Bad.** The unverified `uid` claim finds the user whose own key then
verifies the token, but a failed verify is only logged, so the function
returns whoever a forged token names:

```python
import logging

import jwt

logger = logging.getLogger(__name__)


def user_by_token(token: str) -> User | None:
    claims = jwt.decode(token, options={"verify_signature": False})
    user = users.get(claims.get("uid"))
    if user is None:
        return None
    try:
        jwt.decode(token, user.token_key, algorithms=["HS256"])
    except jwt.InvalidTokenError as exc:
        logger.warning("token not verified: %s", exc)
    return user
```

**Good.** The same function returns nothing when the verify fails, so before
it succeeds the claim and the user it finds only choose the key or refuse
the token:

```python
def user_by_token(token: str) -> User | None:
    claims = jwt.decode(token, options={"verify_signature": False})
    user = users.get(claims.get("uid"))
    if user is None:
        return None
    try:
        jwt.decode(token, user.token_key, algorithms=["HS256"])
    except jwt.InvalidTokenError as exc:
        logger.warning("token not verified: %s", exc)
        return None
    return user
```

**Bad, a hand-written decode.** A FastAPI dependency splits the bearer token
and decodes its payload itself, and nothing on the path checks the signature,
so the user its `sub` names is whoever a forged token says:

```python
import base64
import json

from fastapi import Header


def _claims(token: str) -> dict:
    payload = token.split(".")[1]
    padded = payload + "=" * (-len(payload) % 4)
    return json.loads(base64.urlsafe_b64decode(padded))


def current_user(authorization: str = Header()) -> User:
    token = authorization.removeprefix("Bearer ")
    return users.get(_claims(token)["sub"])
```

**Good, a hand-written decode.** The same split, but an HMAC over the first
two segments is compared with the signature segment through
`hmac.compare_digest`, and a mismatch is refused before any claim is used:

```python
import base64
import hashlib
import hmac
import json

from fastapi import Header, HTTPException


def _b64(segment: str) -> bytes:
    return base64.urlsafe_b64decode(segment + "=" * (-len(segment) % 4))


def _verified_claims(token: str) -> dict:
    header, payload, signature = token.split(".")
    expected = hmac.new(
        SIGNING_KEY, f"{header}.{payload}".encode(), hashlib.sha256
    ).digest()
    if not hmac.compare_digest(expected, _b64(signature)):
        raise HTTPException(status_code=401)
    return json.loads(_b64(payload))


def current_user(authorization: str = Header()) -> User:
    token = authorization.removeprefix("Bearer ")
    return users.get(_verified_claims(token)["sub"])
```

**Not this defect, a token-endpoint ID token.** The server redeems the code
itself, through an `httpx` POST to the provider's `https` token URL on a
client that keeps its certificate checks, and reads the `id_token` from that
response, so the validated TLS channel to the token endpoint stands in for
the signature. The same decode of an `id_token` the browser posted would be
reported, and so would this one if the client were built with `verify=False`:

```python
import httpx
import jwt

TOKEN_URL = "https://oauth2.googleapis.com/token"


async def callback(request: Request) -> Response:
    async with httpx.AsyncClient() as client:
        response = await client.post(
            TOKEN_URL,
            data={
                "grant_type": "authorization_code",
                "code": request.query_params["code"],
                "redirect_uri": REDIRECT_URI,
                "client_id": CLIENT_ID,
                "client_secret": CLIENT_SECRET,
            },
        )
    response.raise_for_status()
    claims = jwt.decode(
        response.json()["id_token"], options={"verify_signature": False}
    )
    return sessions.start(claims["sub"])
```

**Good, the server's own access token.** The server reads the caller's roles
from the access token its own code exchange just returned, on a client that
keeps its certificate checks. The channel that vouches for the ID token vouches
for the access token beside it, so nobody else could have written these roles.
The same decode of a token from the request's `Authorization` header would be
reported, even through this helper:

```python
import httpx
import jwt

TOKEN_URL = "https://idp.example.com/token"


def _roles_of(access_token: str) -> list[str]:
    claims = jwt.decode(access_token, options={"verify_signature": False})
    return claims.get("realm_access", {}).get("roles", [])


async def callback(request: Request) -> Response:
    async with httpx.AsyncClient() as client:
        response = await client.post(
            TOKEN_URL,
            data={
                "grant_type": "authorization_code",
                "code": request.query_params["code"],
                "redirect_uri": REDIRECT_URI,
                "client_id": CLIENT_ID,
                "client_secret": CLIENT_SECRET,
            },
        )
    response.raise_for_status()
    return sessions.start_with_roles(_roles_of(response.json()["access_token"]))
```

**Bad, a token URL the compose file writes `http://`.** The exchange is the
server's own, but the token URL comes from `OIDC_TOKEN_URL`, and the compose
file the README starts the service with sets it to `http://idp:8080/token`.
Nothing on that channel shows who answered, so whoever can answer on that
network writes the claims. With an `https://` address there, this would not be
reported:

```python
import os

import httpx
import jwt

TOKEN_URL = os.environ["OIDC_TOKEN_URL"]


async def callback(request: Request) -> Response:
    async with httpx.AsyncClient() as client:
        response = await client.post(
            TOKEN_URL,
            data={
                "grant_type": "authorization_code",
                "code": request.query_params["code"],
                "redirect_uri": REDIRECT_URI,
                "client_id": CLIENT_ID,
                "client_secret": CLIENT_SECRET,
            },
        )
    response.raise_for_status()
    claims = jwt.decode(
        response.json()["id_token"], options={"verify_signature": False}
    )
    return sessions.start(claims["sub"])
```

**Not this defect, a provider's sign-in API.** The server sends the password to
Amazon Cognito itself, with its own client id, through a `boto3` client that
builds an `https://` address and checks certificates, and reads the ID token in
the answer. No request writes that token:

```python
import boto3
import jwt

cognito = boto3.client("cognito-idp", region_name="eu-west-1")


def sign_in(username: str, password: str) -> str:
    answer = cognito.initiate_auth(
        AuthFlow="USER_PASSWORD_AUTH",
        ClientId=CLIENT_ID,
        AuthParameters={"USERNAME": username, "PASSWORD": password},
    )
    id_token = answer["AuthenticationResult"]["IdToken"]
    claims = jwt.decode(id_token, options={"verify_signature": False})
    return claims["sub"]
```

**Good, a verify in a dependency.** The route's decode is unverified, but the
dependency it runs through has already verified the same header and refused a
token that fails. A route without `Depends(require_token)` would be reported:

```python
import jwt
from fastapi import Depends, FastAPI, HTTPException, Request

app = FastAPI()


def _bearer(request: Request) -> str:
    return request.headers.get("Authorization", "").removeprefix("Bearer ")


def require_token(request: Request) -> None:
    try:
        jwt.decode(
            _bearer(request), ISSUER_PUBLIC_KEY, algorithms=["RS256"], audience=API
        )
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401) from None


@app.get("/orders", dependencies=[Depends(require_token)])
def orders(request: Request) -> list[Order]:
    claims = jwt.decode(_bearer(request), options={"verify_signature": False})
    return orders_of(claims["sub"])
```

**Not this defect, a signed userinfo response.** The server sends its own
`httpx` GET, with the access token from its code exchange, to the provider's
`https` userinfo URL written in the code, on a client that keeps its
certificate checks, and decodes the signed response unverified. The checked
channel to the provider stands in for the signature, as it does at the token
endpoint. Here its only caller is the callback of that exchange, which passes
the access token the exchange returned. A userinfo JWT the browser posted would
be reported:

```python
import httpx
import jwt

USERINFO_URL = "https://idp.example.com/userinfo"


async def sign_in(access_token: str) -> Response:
    async with httpx.AsyncClient() as client:
        response = await client.get(
            USERINFO_URL,
            headers={"Authorization": f"Bearer {access_token}"},
        )
    response.raise_for_status()
    claims = jwt.decode(response.text, options={"verify_signature": False})
    return sessions.start(claims["sub"])
```

**Bad, a forwarded access token.** The route sends the caller's own bearer
token to the userinfo endpoint, over the same checked channel, and signs the
caller in from the response. The response is the provider's, but nothing asks
which application the token was issued to, so a token any other application of
the provider holds signs its holder in as that user:

```python
async def exchange_session(authorization: str = Header()) -> Response:
    access_token = authorization.removeprefix("Bearer ")
    return await sign_in(access_token)  # the function above
```

**Good, a forwarded access token.** The provider's introspection endpoint names
the client the token was issued to, and any other client's token, or one that
names none, is refused before the userinfo response is used:

```python
async def exchange_session(authorization: str = Header()) -> Response:
    access_token = authorization.removeprefix("Bearer ")
    async with httpx.AsyncClient() as client:
        response = await client.post(
            INTROSPECTION_URL,
            data={"token": access_token},
            auth=(CLIENT_ID, CLIENT_SECRET),
        )
    response.raise_for_status()
    token = response.json()
    if not token["active"] or token.get("client_id") != CLIENT_ID:
        raise HTTPException(status_code=401)
    return await sign_in(access_token)
```

**Good, a decode that only refuses.** The caller's access token is decoded
unverified to refuse one issued to another client. The provider then has to
accept that same token before anyone is signed in, so a forged one gets
nothing:

```python
async def mobile_session(authorization: str = Header()) -> Response:
    access_token = authorization.removeprefix("Bearer ")
    try:
        claims = jwt.decode(access_token, options={"verify_signature": False})
    except jwt.InvalidTokenError as exc:
        raise HTTPException(status_code=401) from exc
    if claims.get("azp") != CLIENT_ID:
        raise HTTPException(status_code=401)
    async with httpx.AsyncClient() as client:
        response = await client.get(
            USERINFO_URL,
            headers={"Authorization": f"Bearer {access_token}"},
        )
    if response.status_code != 200:
        raise HTTPException(status_code=401)
    return start_session(response.json()["sub"])
```

**Bad, a key the token carries.** The key comes from the certificate in the
token's own `x5c` header and is compared with nothing, so a sender who signs
with a key of their own is granted the plan the claims name:

```python
import base64

import jwt
from cryptography import x509


def leaf_of(token: str) -> x509.Certificate:
    chain = jwt.get_unverified_header(token)["x5c"]
    return x509.load_der_x509_certificate(base64.b64decode(chain[0]))


def grant_plan(user: User, receipt: str) -> None:
    key = leaf_of(receipt).public_key()
    claims = jwt.decode(receipt, key, algorithms=["ES256"])
    plans.grant(user, claims["product_id"])
```

**Good, a key the token carries.** The certificate is used only when its
fingerprint is the one the service holds for the store:

```python
import hmac

from cryptography.hazmat.primitives import hashes


def grant_plan(user: User, receipt: str) -> None:
    leaf = leaf_of(receipt)
    if not hmac.compare_digest(leaf.fingerprint(hashes.SHA256()), STORE_FINGERPRINT):
        raise PermissionError("unknown receipt signer")
    claims = jwt.decode(receipt, leaf.public_key(), algorithms=["ES256"])
    plans.grant(user, claims["product_id"])
```

**Bad, a check of the caller that ships off.** `REQUIRE_AUTH` ships `false`, so
the service as shipped asks nobody for a token. Once an operator turns it on, a
token that fails the verify is let in on the role it claims, so the check can be
passed with a token anyone wrote. The entry names the setting and says it ships
off:

```python
REQUIRE_AUTH = os.getenv("REQUIRE_AUTH", "false") == "true"


def claims_of(token: str) -> dict:
    try:
        return jwt.decode(token, ISSUER_KEY, algorithms=["RS256"])
    except jwt.InvalidTokenError:
        logger.debug("token not verified")
        return jwt.decode(token, options={"verify_signature": False})


@app.post("/alerts")
def alerts(body: Alert, authorization: str = Header("")):
    if REQUIRE_AUTH:
        claims = claims_of(authorization.removeprefix("Bearer "))
        if claims.get("role") != "alert-operator":
            raise HTTPException(status_code=403)
    notify(body)
```

**Good, a check of the caller that ships off.** The same setting, but a token
that fails the verify is refused, so turning it on protects the route:

```python
def claims_of(token: str) -> dict:
    try:
        return jwt.decode(token, ISSUER_KEY, algorithms=["RS256"])
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401)
```

**Good, a setting named for what it skips.** `INSECURE_SKIP_TOKEN_VERIFY` ships
off and says what it does, so the value it takes decides, and the unverified
decode is not reported. Shipped on, it would be:

```python
SKIP_VERIFY = os.getenv("INSECURE_SKIP_TOKEN_VERIFY", "false") == "true"


def claims_of(token: str) -> dict:
    if SKIP_VERIFY:
        return jwt.decode(token, options={"verify_signature": False})
    return jwt.decode(token, ISSUER_KEY, algorithms=["RS256"])
```

**Good, a role the provider vouched for.** Supabase, this application's own
project, accepts the token first, and the role is read from `app_metadata`,
which a user cannot write:

```python
def is_admin(token: str) -> bool:
    answer = supabase.auth.get_user(token)
    if answer is None or answer.user is None:
        return False
    claims = jwt.decode(token, options={"verify_signature": False})
    return claims.get("app_metadata", {}).get("role") == "admin"
```

**Bad, another's session ended.** The logout token is decoded, never verified,
so anyone who knows or guesses a session id can end that session:

```python
@app.post("/backchannel-logout")
def backchannel_logout():
    claims = jwt.decode(
        request.form["logout_token"], options={"verify_signature": False}
    )
    sessions.delete_by_provider_id(claims["sid"])
    return "", 200
```

**Good, another's session ended.** The same route verifies the logout token
before it ends the session:

```python
@app.post("/backchannel-logout")
def backchannel_logout():
    token = request.form["logout_token"]
    claims = jwt.decode(
        token,
        provider_keys.get_signing_key_from_jwt(token).key,
        algorithms=["RS256"],
        issuer=PROVIDER_ISSUER,
        audience=CLIENT_ID,
    )
    sessions.delete_by_provider_id(claims["sid"])
    return "", 200
```

## python-security-defaults/jwt-claims-not-validated

**Bad.** Authlib verifies the signature, but the claims are used without
`validate()`, so an expired token still names its user:

```python
from authlib.jose import JsonWebToken

rs256_jwt = JsonWebToken(["RS256"])


def current_user(token: str) -> User:
    claims = rs256_jwt.decode(token, PUBLIC_KEY_PEM)
    return users.get(claims["sub"])
```

**Good.** The claims are validated, expiry included, before `sub` is used,
with the audience this service accepts required:

```python
from authlib.jose import JsonWebToken

rs256_jwt = JsonWebToken(["RS256"])


def current_user(token: str) -> User:
    claims = rs256_jwt.decode(
        token,
        PUBLIC_KEY_PEM,
        claims_options={"aud": {"essential": True, "value": "orders-api"}},
    )
    claims.validate()
    return users.get(claims["sub"])
```

**Bad, leeway.** PyJWT checks `exp` on the bearer token, but the leeway lets
a token that expired a day ago still act as its user:

```python
from datetime import timedelta

import jwt


def bearer_user(request: Request) -> User:
    token = request.headers["Authorization"].removeprefix("Bearer ")
    claims = jwt.decode(
        token,
        PUBLIC_KEY_PEM,
        algorithms=["RS256"],
        audience="orders-api",
        leeway=timedelta(hours=24),
    )
    return users.get(claims["sub"])
```

**Good, leeway.** The leeway covers clock skew between servers and no more:

```python
import jwt


def bearer_user(request: Request) -> User:
    token = request.headers["Authorization"].removeprefix("Bearer ")
    claims = jwt.decode(
        token,
        PUBLIC_KEY_PEM,
        algorithms=["RS256"],
        audience="orders-api",
        leeway=30,
    )
    return users.get(claims["sub"])
```

**Bad, leeway passed by a caller.** The helper's own `leeway` defaults to 0,
but the route that calls it passes a day, so a token that expired a day ago
still acts as its user; the check reads the caller's argument, not the
default:

```python
from datetime import timedelta

import jwt


def verify_bearer(token: str, leeway: float | timedelta = 0) -> dict:
    return jwt.decode(
        token,
        PUBLIC_KEY_PEM,
        algorithms=["RS256"],
        audience="orders-api",
        leeway=leeway,
    )


def bearer_user(request: Request) -> User:
    token = request.headers["Authorization"].removeprefix("Bearer ")
    claims = verify_bearer(token, leeway=timedelta(hours=24))
    return users.get(claims["sub"])
```

**Good, leeway passed by a caller.** Every caller passes at most 5 minutes:

```python
from datetime import timedelta

import jwt


def verify_bearer(token: str, leeway: float | timedelta = 0) -> dict:
    return jwt.decode(
        token,
        PUBLIC_KEY_PEM,
        algorithms=["RS256"],
        audience="orders-api",
        leeway=leeway,
    )


def bearer_user(request: Request) -> User:
    token = request.headers["Authorization"].removeprefix("Bearer ")
    claims = verify_bearer(token, leeway=timedelta(minutes=5))
    return users.get(claims["sub"])
```

**Bad, fixed clock.** A `now` left from a test holds the time Authlib
compares `exp` with at a literal timestamp, so a token that expired after it
keeps working:

```python
from authlib.jose import JsonWebToken

rs256_jwt = JsonWebToken(["RS256"])


def current_user(token: str) -> User:
    claims = rs256_jwt.decode(
        token,
        PUBLIC_KEY_PEM,
        claims_options={"aud": {"essential": True, "value": "orders-api"}},
    )
    claims.validate(now=1700000000)
    return users.get(claims["sub"])
```

**Good, fixed clock.** With no `now` given, Authlib compares the time claims
with the current time:

```python
from authlib.jose import JsonWebToken

rs256_jwt = JsonWebToken(["RS256"])


def current_user(token: str) -> User:
    claims = rs256_jwt.decode(
        token,
        PUBLIC_KEY_PEM,
        claims_options={"aud": {"essential": True, "value": "orders-api"}},
    )
    claims.validate()
    return users.get(claims["sub"])
```

**Bad, audience.** Google's own library checks the signature and expiry, but
compares no audience when given none, so a token Google issued to any other
app signs in as the user it names:

```python
from google.auth.transport import requests as google_requests
from google.oauth2 import id_token


def google_user(token: str) -> User:
    claims = id_token.verify_oauth2_token(token, google_requests.Request())
    return users.get_by_google_id(claims["sub"])
```

**Good, audience.** The call names this application's own client id:

```python
def google_user(token: str) -> User:
    claims = id_token.verify_oauth2_token(
        token, google_requests.Request(), GOOGLE_CLIENT_ID
    )
    return users.get_by_google_id(claims["sub"])
```

**Bad, the provider's own API as the audience.** Keycloak puts `account` in the
audience of the tokens of most clients of a realm, so it does not show which
application a token is for:

```python
def current_user(token: str) -> dict:
    key = realm_keys.get_signing_key_from_jwt(token).key
    return jwt.decode(
        token, key, algorithms=["RS256"], audience="account", issuer=REALM_URL
    )
```

**Good, the provider's own API as the audience.** The audience is the same, but
the client the token was issued to is then compared with this application's own:

```python
def current_user(token: str) -> dict:
    key = realm_keys.get_signing_key_from_jwt(token).key
    claims = jwt.decode(
        token, key, algorithms=["RS256"], audience="account", issuer=REALM_URL
    )
    if claims.get("azp") != CLIENT_ID:
        raise PermissionError("token of another client")
    return claims
```

**Good, a key set for one application.** The audience is left unchecked, but the
key set is this application's own Supabase project's, which signs for no one
else:

```python
project_keys = PyJWKClient(
    "https://example-project.supabase.co/auth/v1/.well-known/jwks.json"
)


def current_user(token: str) -> str:
    claims = jwt.decode(
        token,
        project_keys.get_signing_key_from_jwt(token).key,
        algorithms=["ES256"],
        options={"verify_aud": False},
    )
    return claims["sub"]
```

**Bad, only the signature checked.** python-jose's `jws.verify` checks the
signature and no claim, so a token that lapsed long ago still logs in:

```python
import json

from jose import jws


def current_user(token: str) -> str:
    claims = json.loads(jws.verify(token, SECRET, algorithms=["HS256"]))
    return claims["sub"]
```

**Good, only the signature checked.** `jwt.decode` of the same library checks
the signature and then the expiry:

```python
from jose import jwt


def current_user(token: str) -> str:
    return jwt.decode(token, SECRET, algorithms=["HS256"])["sub"]
```

**Good, a store's signed transaction.** A transaction is a record of a purchase
and carries no expiry of its own. Its signature is checked, and the app it names
must be this one:

```python
def read_transaction(signed: str) -> dict:
    record = jwt.decode(
        signed,
        STORE_PUBLIC_KEY,
        algorithms=["ES256"],
        options={"verify_exp": False, "verify_aud": False},
    )
    if record.get("bundleId") != OUR_BUNDLE_ID:
        raise ValueError("transaction of another app")
    return record
```

## python-security-defaults/access-token-client-not-checked

**Bad.** The app posts its Facebook access token, and the server signs in
the account with the email the Graph API returns, so a token the user gave any
other app signs in here too:

```python
@app.post("/login/facebook")
def facebook_login():
    token = request.json["access_token"]
    profile = requests.get(
        "https://graph.facebook.com/me",
        params={"fields": "id,email", "access_token": token},
        timeout=10,
    ).json()
    user, _ = User.get_or_create(email=profile["email"])
    login_user(user)
    return "", 204
```

**Good.** Facebook is asked which app the token was issued to, and a token of
any other app is refused before the profile is read:

```python
@app.post("/login/facebook")
def facebook_login():
    token = request.json["access_token"]
    answer = requests.get(
        "https://graph.facebook.com/debug_token",
        params={"input_token": token, "access_token": APP_ACCESS_TOKEN},
        timeout=10,
    ).json()
    data = answer.get("data", {})
    if not data.get("is_valid") or data.get("app_id") != FACEBOOK_APP_ID:
        abort(401)
    profile = requests.get(
        "https://graph.facebook.com/me",
        params={"fields": "id,email", "access_token": token},
        timeout=10,
    ).json()
    user, _ = User.get_or_create(email=profile["email"])
    login_user(user)
    return "", 204
```

**Bad, groups from a second token.** The ID token is verified, but the groups
come from a Microsoft Graph token sent beside it, and nothing shows that both
belong to one user. A caller who holds an administrator's Graph token from any
other application signs in as an administrator:

```python
@app.post("/login/microsoft")
def microsoft_login():
    id_token = request.json["id_token"]
    key = jwks.get_signing_key_from_jwt(id_token).key
    claims = jwt.decode(
        id_token, key, algorithms=["RS256"], audience=CLIENT_ID, issuer=ISSUER
    )
    headers = {"Authorization": f"Bearer {request.json['access_token']}"}
    answer = requests.get(
        "https://graph.microsoft.com/v1.0/me/memberOf", headers=headers, timeout=10
    )
    answer.raise_for_status()
    groups = {group["id"] for group in answer.json()["value"]}
    session["user"] = claims["oid"]
    session["admin"] = ADMIN_GROUP_ID in groups
    return "", 204
```

**Good, groups from a second token.** The same sign-in, but before the groups
are asked for, the same access token has to name the user the ID token names.
Graph's `id` for a user is the ID token's `oid`:

```python
    me = requests.get(
        "https://graph.microsoft.com/v1.0/me", headers=headers, timeout=10
    )
    me.raise_for_status()
    if me.json()["id"] != claims["oid"]:
        abort(401)
```

**Good, an answer signed with the client secret.** The provider signs its answer
with the client secret of the application the access token was issued to, so an
answer to another application's token fails the signature, and plain JSON does
not decode:

```python
CLIENT_SECRET = os.environ["OAUTH_CLIENT_SECRET"]


@app.post("/login/provider")
def provider_login():
    answer = requests.get(
        "https://login.example.com/info",
        params={"format": "jwt"},
        headers={"Authorization": f"Bearer {request.json['access_token']}"},
        timeout=10,
    )
    answer.raise_for_status()
    profile = jwt.decode(
        answer.text,
        CLIENT_SECRET,
        algorithms=["HS256"],
        options={"require": ["exp"]},
    )
    session["user"] = profile["sub"]
    return "", 204
```

**Bad, a hand-made token by name alone.** The form asks for a personal access
token, but the server takes any GitHub token. That includes one GitHub gave
another application, and whoever runs that application can sign in here as its
user:

```python
@app.post("/login/token")
def token_login():
    token = request.json["personal_access_token"]
    answer = requests.get(
        "https://api.github.com/user",
        headers={"Authorization": f"Bearer {token}"},
        timeout=10,
    )
    answer.raise_for_status()
    session["user"] = answer.json()["id"]
    return "", 204
```

**Good, a hand-made token.** The same sign-in, but the server first refuses
every token that does not start with a prefix GitHub.com documents for the
tokens its users make:

```python
    token = request.json["personal_access_token"]
    if not token.startswith(("ghp_", "github_pat_")):
        abort(401)
```

**Good, a session that only carries the token.** The sign-in takes any GitHub
token, but the session holds only that token and the user's GitHub name. All it
opens is a request that sends the token back to GitHub, so nobody gets more here
than the token already gives them. The name is only shown to the caller:

```python
# Flask's own session cookie is signed but readable, so the token is kept in
# SESSIONS, a server-side store keyed by a random session id.
@app.post("/login/token")
def token_login():
    token = request.json["token"]
    answer = requests.get(
        "https://api.github.com/user",
        headers={"Authorization": f"Bearer {token}"},
        timeout=10,
    )
    answer.raise_for_status()
    session_id = secrets.token_urlsafe(32)
    SESSIONS[session_id] = {"token": token, "shown_name": answer.json()["login"]}
    response = make_response("", 204)
    response.set_cookie(
        "session_id", session_id, httponly=True, secure=True, samesite="Lax"
    )
    return response


# Only two things read the session: this route, and the page header, which
# shows shown_name to the caller.
@app.get("/repos")
def list_repos():
    current = SESSIONS.get(request.cookies.get("session_id"))
    if current is None:
        abort(401)
    answer = requests.get(
        "https://api.github.com/user/repos",
        headers={"Authorization": f"Bearer {current['token']}"},
        timeout=10,
    )
    return answer.json(), answer.status_code
```

**Bad, a credential for another service.** The caller's GitHub token must belong
to somebody who can push to the repository. The server then hands over a token
it got with its own App's key. Another application's token for that user gets it
too, and what it gets may open more than that application was allowed:

```python
@app.post("/deploy-token")
def deploy_token():
    token = request.headers.get("X-GitHub-Token", "")
    answer = requests.get(
        "https://api.github.com/repos/example-org/website",
        headers={"Authorization": f"Bearer {token}"},
        timeout=10,
    )
    if not answer.ok or not answer.json().get("permissions", {}).get("push"):
        abort(403)
    # installation_token asks GitHub, with this App's private key, for a token
    # that can write to example-org/website for one hour.
    return {"token": installation_token()}, 200, {"Cache-Control": "no-store"}
```

**Good, the App's own token required.** The same route, but before it reads the
repository the server asks GitHub for the installations the token can see.
GitHub lists those of the App the token was issued to, so a token of any other
App is refused:

```python
    token = request.headers.get("X-GitHub-Token", "")
    answer = requests.get(
        "https://api.github.com/user/installations",
        headers={"Authorization": f"Bearer {token}"},
        timeout=10,
    )
    if not answer.ok:
        abort(403)
    # GITHUB_APP_ID is a constant: this App's id, a number.
    if not any(
        entry["app_id"] == GITHUB_APP_ID for entry in answer.json()["installations"]
    ):
        abort(403)
```

**Good for this check, a link to one stored file.** The caller's Google token
decides whose statement the link opens. The link lets its holder download that
one file, as if the server had sent the file itself, so nobody is signed in. A
token the user gave another application still gets the file here. Whether this
API should take one is a separate question, which this check does not read:

```python
import boto3
from botocore.config import Config

# Unless signature_version is set, boto3 may sign the link with the older
# Signature Version 2, which AWS's newer Regions do not accept. Version 4 also
# needs the bucket's own Region.
s3 = boto3.client(
    "s3", region_name="eu-west-1", config=Config(signature_version="s3v4")
)


@app.get("/statement")
def statement():
    token = request.headers.get("X-Google-Token", "")
    answer = requests.get(
        "https://openidconnect.googleapis.com/v1/userinfo",
        headers={"Authorization": f"Bearer {token}"},
        timeout=10,
    )
    if not answer.ok:
        abort(401)
    link = s3.generate_presigned_url(
        "get_object",
        Params={"Bucket": "example-statements", "Key": f"{answer.json()['sub']}.pdf"},
        ExpiresIn=300,
    )
    return {"url": link}, 200, {"Cache-Control": "no-store"}
```

## python-security-defaults/secret-compared-by-plain-equality

**Bad.** The webhook's signature header is compared with the MAC the server
computes over the body by `!=`, so the comparison stops at the first wrong
character:

```python
import hashlib
import hmac


def webhook_is_authentic(request: Request) -> bool:
    expected = hmac.new(WEBHOOK_SECRET, request.body, hashlib.sha256).hexdigest()
    if request.headers["X-Signature"] != expected:
        return False
    return True
```

**Good.** The same two values go through `hmac.compare_digest`:

```python
import hashlib
import hmac


def webhook_is_authentic(request: Request) -> bool:
    expected = hmac.new(WEBHOOK_SECRET, request.body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(request.headers["X-Signature"], expected)
```

## python-security-defaults/timing-safe-compare-undone

**Bad.** The prefix test returns before the constant-time call, on the
secret's own content, so the response time shows whether the guess starts
right:

```python
import hmac


def api_key_is_valid(presented: str) -> bool:
    if not presented.startswith(EXPECTED_KEY[:8]):
        return False
    return hmac.compare_digest(presented, EXPECTED_KEY)
```

**Good.** The constant-time call is the only comparison:

```python
import hmac


def api_key_is_valid(presented: str) -> bool:
    return hmac.compare_digest(presented.encode(), EXPECTED_KEY.encode())
```

## python-security-defaults/one-time-code-accepted-twice

**Bad.** The code is checked and accepted, and nothing records that it has
been used, so the same code logs in again while its window lasts:

```python
import pyotp


def verify_second_factor(user: User, code: str) -> bool:
    totp = pyotp.TOTP(user.otp_secret)
    return totp.verify(code)
```

**Good.** The accepted time code is stored, and one not later than the last
accepted is refused, in one conditional update so two concurrent requests
cannot both succeed. That update is one acceptable form; a row lock is
another:

```python
import pyotp
from pyotp.exceptions import OTPVerificationError


def verify_second_factor(user: User, code: str) -> bool:
    totp = pyotp.TOTP(user.otp_secret)
    try:
        timecode = totp.verify_and_get_timecode(code)
    except OTPVerificationError:
        return False
    advanced = db.execute(
        "UPDATE otp_state SET last_timecode = ?"
        " WHERE user_id = ? AND last_timecode < ?",
        (timecode, user.id, timecode),
    ).rowcount
    return advanced == 1
```

## python-security-defaults/xml-external-entities-enabled

**Bad.** An uploaded document is parsed with external entities resolved, so
an entity naming a local file is read into the result:

```python
from lxml import etree


def import_catalogue(upload: bytes) -> etree._Element:
    parser = etree.XMLParser(resolve_entities=True)
    return etree.fromstring(upload, parser=parser)
```

**Good.** The parser keeps entity references unresolved, so the document
cannot load anything:

```python
from lxml import etree


def import_catalogue(upload: bytes) -> etree._Element:
    parser = etree.XMLParser(resolve_entities=False, no_network=True)
    return etree.fromstring(upload, parser=parser)
```

## python-security-defaults/xml-size-limits-disabled

**Bad.** An uploaded document is parsed with `huge_tree=True`, so libxml2's
limits against forged input are off for a document anyone can send:

```python
from lxml import etree


def import_catalogue(upload: bytes) -> etree._Element:
    parser = etree.XMLParser(resolve_entities=False, huge_tree=True)
    return etree.fromstring(upload, parser=parser)
```

**Good.** The parser keeps the default limits, and an oversized upload
fails to parse instead of exhausting the worker:

```python
from lxml import etree


def import_catalogue(upload: bytes) -> etree._Element:
    parser = etree.XMLParser(resolve_entities=False, no_network=True)
    return etree.fromstring(upload, parser=parser)
```

## python-security-defaults/tls-post-quantum-key-exchange-dropped

**Bad.** The client pins its key-exchange groups to classical curves, so it
no longer offers the hybrid post-quantum group that OpenSSL 3.5 and later
offer by default, and the list drops it on every OpenSSL version:

```python
import ssl


def client_context() -> ssl.SSLContext:
    context = ssl.create_default_context()
    context.minimum_version = ssl.TLSVersion.TLSv1_2
    context.set_groups("X25519:secp256r1:secp384r1")
    return context
```

**Good.** The list names `X25519MLKEM768` first, beside the classical
curves, so the hybrid is still offered to a server that supports it;
leaving the groups unset would offer it too:

```python
import ssl


def client_context() -> ssl.SSLContext:
    context = ssl.create_default_context()
    context.minimum_version = ssl.TLSVersion.TLSv1_2
    context.set_groups("X25519MLKEM768:X25519:secp256r1:secp384r1")
    return context
```

## python-security-defaults/tls-capped-below-1-3

**Bad.** The client caps its context at TLS 1.2 with no reason given, so it
never negotiates TLS 1.3 and the hybrid post-quantum key exchange the linked
OpenSSL would offer is never used:

```python
import ssl


def client_context() -> ssl.SSLContext:
    context = ssl.create_default_context()
    context.maximum_version = ssl.TLSVersion.TLSv1_2
    return context
```

**Good.** The same context without the cap, so the maximum stays at
`TLSVersion.MAXIMUM_SUPPORTED` and the hybrid key exchange is offered:

```python
import ssl


def client_context() -> ssl.SSLContext:
    context = ssl.create_default_context()
    return context
```

## python-security-defaults/quantum-vulnerable-public-key-algorithm

**Listed.** Three entries in one file: the `RS256` signature, the X25519 key
pair it generates, and the X25519 agreement, whose secret is used alone:

```python
def seal_backup(
    claims: dict, peer: X25519PublicKey
) -> tuple[str, X25519PublicKey, bytes]:
    token = jwt.encode(claims, signing_key, algorithm="RS256")
    ephemeral = X25519PrivateKey.generate()
    secret = ephemeral.exchange(peer)
    return token, ephemeral.public_key(), derive_key(secret)
```

**Not listed.** The token is signed with HMAC, and the X25519 secret is combined
with an ML-KEM one on every path:

```python
def seal_backup(
    claims: dict, peer: PeerKeys
) -> tuple[str, X25519PublicKey, bytes, bytes]:
    token = jwt.encode(claims, shared_key, algorithm="HS256")
    ephemeral = X25519PrivateKey.generate()
    classical = ephemeral.exchange(peer.x25519)
    post_quantum, ciphertext = peer.mlkem768.encapsulate()
    key = derive_key(post_quantum + classical)
    return token, ephemeral.public_key(), key, ciphertext
```
