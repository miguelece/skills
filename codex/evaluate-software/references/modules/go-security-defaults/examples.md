# Examples: Go security defaults

One section per check, in the order `module.yaml` declares them. Each holds a
bad example that shows the defect the check states and a good example, the
nearest correct version, that does not trigger it. The section of the check of
kind `inventory`, which states no defect, holds a listed and an unlisted use
instead. The code is invented for the purpose and trimmed to the lines the check
reads, with the declarations it uses shown where the check reads them and the
rest assumed declared elsewhere in the package.

## go-security-defaults/predictable-random-secret

**Bad.** The reset code comes from a `math/rand` generator seeded with the
clock, and is stored and sent as the credential that resets the password:

```go
import (
    "math/rand"
    "time"
)

const alphabet = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"

var gen = rand.New(rand.NewSource(time.Now().UnixNano()))

func startPasswordReset(email string) error {
    b := make([]byte, 20)
    for i := range b {
        b[i] = alphabet[gen.Intn(len(alphabet))]
    }
    code := string(b)
    if err := resets.Insert(email, code, time.Now().Add(resetTTL)); err != nil {
        return err
    }
    return mailer.Send(email, baseURL+"/reset?code="+code)
}
```

**Good.** The code comes from `crypto/rand`:

```go
import (
    "crypto/rand"
    "time"
)

func startPasswordReset(email string) error {
    code := rand.Text()
    if err := resets.Insert(email, code, time.Now().Add(resetTTL)); err != nil {
        return err
    }
    return mailer.Send(email, baseURL+"/reset?code="+code)
}
```

## go-security-defaults/chacha8-random-secret

**Bad.** `go.mod` has a `go` line of 1.22 or later and nothing calls
`rand.Seed`, so the top-level `math/rand/v2` function draws from ChaCha8; the
value is still returned as the API key that authenticates the client:

```text
// go.mod
go 1.25
```

```go
import (
    "encoding/hex"
    "math/rand/v2"
)

func issueAPIKey(clientID string) (string, error) {
    b := make([]byte, 32)
    for i := range b {
        b[i] = byte(rand.Uint32())
    }
    key := hex.EncodeToString(b)
    if err := apiKeys.Insert(clientID, hashKey(key)); err != nil {
        return "", err
    }
    return key, nil
}
```

**Good.** The key comes from `crypto/rand`:

```go
import "crypto/rand"

func issueAPIKey(clientID string) (string, error) {
    key := rand.Text()
    if err := apiKeys.Insert(clientID, hashKey(key)); err != nil {
        return "", err
    }
    return key, nil
}
```

## go-security-defaults/jwt-algorithm-not-pinned

**Bad.** The issuer signs with RS256, but the key function returns the
public key's PEM bytes as a `[]byte` and nothing restricts the method, so a
token whose header names `HS256`, signed with those public bytes as the HMAC
secret, verifies:

```go
import "github.com/golang-jwt/jwt/v5"

var publicKeyPEM []byte // the issuer's RSA public key, PEM-encoded

func parseSession(raw string) (*jwt.Token, error) {
    return jwt.Parse(raw, func(t *jwt.Token) (any, error) {
        return publicKeyPEM, nil
    })
}
```

**Good.** The key is parsed into an `*rsa.PublicKey`, which only the RSA
method accepts, and the allowed method is pinned as well. Either alone
closes the forgery; the example shows both:

```go
import "github.com/golang-jwt/jwt/v5"

var publicKey = mustParseRSAPublicKey(publicKeyPEM) // *rsa.PublicKey

func parseSession(raw string) (*jwt.Token, error) {
    return jwt.Parse(raw, func(t *jwt.Token) (any, error) {
        return publicKey, nil
    }, jwt.WithValidMethods([]string{"RS256"}))
}
```

**Good, a key for each algorithm.** The header only picks between two keys, and
each goes with one family: a secret for `HS256`, an `*rsa.PublicKey` for the
rest:

```go
func keyFor(t *jwt.Token) (interface{}, error) {
    if t.Header["alg"] == "HS256" {
        return legacySecret, nil
    }
    return issuerKey, nil // *rsa.PublicKey
}

func readSession(raw string) (*jwt.Token, error) {
    return jwt.Parse(raw, keyFor)
}
```

## go-security-defaults/jwt-signature-not-verified

**Bad.** The bearer token is parsed without verification, and its `role` and
`sub` decide whether the caller may delete an account and who did it:

```go
import (
    "net/http"
    "strings"

    "github.com/golang-jwt/jwt/v5"
)

func deleteUser(w http.ResponseWriter, r *http.Request) {
    raw := strings.TrimPrefix(r.Header.Get("Authorization"), "Bearer ")
    claims := jwt.MapClaims{}
    if _, _, err := jwt.NewParser().ParseUnverified(raw, claims); err != nil {
        http.Error(w, "unauthorized", http.StatusUnauthorized)
        return
    }
    if claims["role"] != "admin" {
        http.Error(w, "forbidden", http.StatusForbidden)
        return
    }
    users.Remove(r.PathValue("id"), claims["sub"])
    w.WriteHeader(http.StatusNoContent)
}
```

**Good.** The token is parsed with a key function and the method pinned, so
a token the issuer did not sign is refused before its claims are read:

```go
func deleteUser(w http.ResponseWriter, r *http.Request) {
    raw := strings.TrimPrefix(r.Header.Get("Authorization"), "Bearer ")
    claims := jwt.MapClaims{}
    _, err := jwt.ParseWithClaims(raw, claims, func(t *jwt.Token) (any, error) {
        return publicKey, nil // *rsa.PublicKey
    }, jwt.WithValidMethods([]string{"RS256"}))
    if err != nil {
        http.Error(w, "unauthorized", http.StatusUnauthorized)
        return
    }
    if claims["role"] != "admin" {
        http.Error(w, "forbidden", http.StatusForbidden)
        return
    }
    users.Remove(r.PathValue("id"), claims["sub"])
    w.WriteHeader(http.StatusNoContent)
}
```

**Bad, a hand-written decode.** The middleware splits the bearer token and
decodes its payload itself, and nothing on the path checks the signature, so
the user its `sub` names is whoever a forged token says:

```go
import (
    "context"
    "encoding/base64"
    "encoding/json"
    "net/http"
    "strings"
)

func claimsOf(token string) (map[string]any, error) {
    parts := strings.Split(token, ".")
    if len(parts) != 3 {
        return nil, errMalformed
    }
    payload, err := base64.RawURLEncoding.DecodeString(parts[1])
    if err != nil {
        return nil, err
    }
    claims := map[string]any{}
    return claims, json.Unmarshal(payload, &claims)
}

func requireUser(next http.Handler) http.Handler {
    return http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
        raw := strings.TrimPrefix(r.Header.Get("Authorization"), "Bearer ")
        claims, err := claimsOf(raw)
        if err != nil {
            http.Error(w, "unauthorized", http.StatusUnauthorized)
            return
        }
        ctx := context.WithValue(r.Context(), userKey, claims["sub"])
        next.ServeHTTP(w, r.WithContext(ctx))
    })
}
```

**Good, a hand-written decode.** The same split, but an HMAC over the first
two segments is compared with the signature segment through `hmac.Equal`, and
a mismatch is refused before any claim is used:

```go
import (
    "crypto/hmac"
    "crypto/sha256"
    "encoding/base64"
    "encoding/json"
    "strings"
)

func verifiedClaims(token string) (map[string]any, error) {
    parts := strings.Split(token, ".")
    if len(parts) != 3 {
        return nil, errMalformed
    }
    mac := hmac.New(sha256.New, signingKey)
    mac.Write([]byte(parts[0] + "." + parts[1]))
    signature, err := base64.RawURLEncoding.DecodeString(parts[2])
    if err != nil || !hmac.Equal(mac.Sum(nil), signature) {
        return nil, errBadSignature
    }
    payload, err := base64.RawURLEncoding.DecodeString(parts[1])
    if err != nil {
        return nil, err
    }
    claims := map[string]any{}
    return claims, json.Unmarshal(payload, &claims)
}
```

`requireUser` then calls `verifiedClaims` in place of `claimsOf`.

**Not this defect, a token-endpoint ID token.** The server redeems the code
itself, through `Exchange` on the default client, which checks the
provider's certificate, and reads the `id_token` from that response, so the
validated TLS channel to the token endpoint stands in for the signature.
The same parse of an `id_token` the browser posted would be reported, and
so would this one if the context carried an `oauth2.HTTPClient` that set
`InsecureSkipVerify: true`:

```go
import (
    "net/http"

    "github.com/golang-jwt/jwt/v5"
)

// oauthConfig is an *oauth2.Config whose Endpoint.TokenURL is https://.
func callback(w http.ResponseWriter, r *http.Request) {
    tok, err := oauthConfig.Exchange(r.Context(), r.URL.Query().Get("code"))
    if err != nil {
        http.Error(w, "unauthorized", http.StatusUnauthorized)
        return
    }
    raw, _ := tok.Extra("id_token").(string)
    claims := jwt.MapClaims{}
    if _, _, err := jwt.NewParser().ParseUnverified(raw, claims); err != nil {
        http.Error(w, "unauthorized", http.StatusUnauthorized)
        return
    }
    if err := jwt.NewValidator(jwt.WithAudience(oauthConfig.ClientID),
        jwt.WithExpirationRequired()).Validate(claims); err != nil {
        http.Error(w, "unauthorized", http.StatusUnauthorized)
        return
    }
    sessions.Start(w, claims["sub"])
}
```

**Good, the server's own access token.** The server reads the caller's roles
from the access token its own `Exchange` just returned, on the default client,
which checks the provider's certificate. The channel that vouches for the ID
token vouches for the access token beside it, so nobody else could have written
these roles. The same parse of a token from the request's `Authorization` header
would be reported, even through this helper:

```go
import (
    "net/http"

    "github.com/golang-jwt/jwt/v5"
)

type accessClaims struct {
    RealmAccess struct {
        Roles []string `json:"roles"`
    } `json:"realm_access"`
    jwt.RegisteredClaims
}

func rolesOf(accessToken string) ([]string, error) {
    claims := accessClaims{}
    _, _, err := jwt.NewParser().ParseUnverified(accessToken, &claims)
    return claims.RealmAccess.Roles, err
}

// oauthConfig is an *oauth2.Config whose Endpoint.TokenURL is https://.
func callback(w http.ResponseWriter, r *http.Request) {
    tok, err := oauthConfig.Exchange(r.Context(), r.URL.Query().Get("code"))
    if err != nil {
        http.Error(w, "unauthorized", http.StatusUnauthorized)
        return
    }
    roles, err := rolesOf(tok.AccessToken)
    if err != nil {
        http.Error(w, "unauthorized", http.StatusUnauthorized)
        return
    }
    sessions.StartWithRoles(w, roles)
}
```

**Bad, a token URL the compose file writes `http://`.** The exchange is the
server's own, but the token URL comes from `OIDC_TOKEN_URL`, and the compose
file the README starts the service with sets it to `http://idp:8080/token`.
Nothing on that channel shows who answered, so whoever can answer on that
network writes the claims. With an `https://` address there, this would not be
reported:

```go
import (
    "net/http"
    "os"

    "github.com/golang-jwt/jwt/v5"
    "golang.org/x/oauth2"
)

var oauthConfig = &oauth2.Config{
    ClientID:     os.Getenv("OIDC_CLIENT_ID"),
    ClientSecret: os.Getenv("OIDC_CLIENT_SECRET"),
    Endpoint:     oauth2.Endpoint{TokenURL: os.Getenv("OIDC_TOKEN_URL")},
}

func callback(w http.ResponseWriter, r *http.Request) {
    tok, err := oauthConfig.Exchange(r.Context(), r.URL.Query().Get("code"))
    if err != nil {
        http.Error(w, "unauthorized", http.StatusUnauthorized)
        return
    }
    raw, _ := tok.Extra("id_token").(string)
    claims := jwt.MapClaims{}
    if _, _, err := jwt.NewParser().ParseUnverified(raw, claims); err != nil {
        http.Error(w, "unauthorized", http.StatusUnauthorized)
        return
    }
    sessions.Start(w, claims["sub"])
}
```

**Not this defect, a provider's sign-in API.** The server sends the password to
Amazon Cognito itself, with its own client id, through an SDK client that builds
an `https://` address and checks certificates, with no endpoint setting given,
and reads the ID token in the answer. No request writes that token:

```go
import (
    "context"

    "github.com/aws/aws-sdk-go-v2/aws"
    "github.com/aws/aws-sdk-go-v2/config"
    idp "github.com/aws/aws-sdk-go-v2/service/cognitoidentityprovider"
    "github.com/aws/aws-sdk-go-v2/service/cognitoidentityprovider/types"
    "github.com/golang-jwt/jwt/v5"
)

func signIn(ctx context.Context, name, pass string) (string, error) {
    cfg, err := config.LoadDefaultConfig(ctx, config.WithRegion("eu-west-1"))
    if err != nil {
        return "", err
    }
    c := idp.NewFromConfig(cfg)
    out, err := c.InitiateAuth(ctx, &idp.InitiateAuthInput{
        AuthFlow:       types.AuthFlowTypeUserPasswordAuth,
        ClientId:       aws.String(clientID),
        AuthParameters: map[string]string{"USERNAME": name, "PASSWORD": pass},
    })
    if err != nil {
        return "", err
    }
    if out.AuthenticationResult == nil {
        return "", errChallenge
    }
    claims := jwt.RegisteredClaims{}
    raw := aws.ToString(out.AuthenticationResult.IdToken)
    if _, _, err := jwt.NewParser().ParseUnverified(raw, &claims); err != nil {
        return "", err
    }
    return claims.Subject, nil
}
```

**Good, a verify in the middleware.** The handler's parse is unverified, but
the middleware its route runs through has already verified the same header and
refused a token that fails. A route registered without `requireToken` would be
reported:

```go
import (
    "net/http"
    "strings"

    "github.com/golang-jwt/jwt/v5"
)

func bearer(r *http.Request) string {
    return strings.TrimPrefix(r.Header.Get("Authorization"), "Bearer ")
}

func requireToken(next http.Handler) http.Handler {
    return http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
        _, err := jwt.Parse(bearer(r),
            func(*jwt.Token) (any, error) { return issuerKey, nil },
            jwt.WithValidMethods([]string{"RS256"}), jwt.WithAudience(api))
        if err != nil {
            http.Error(w, "unauthorized", http.StatusUnauthorized)
            return
        }
        next.ServeHTTP(w, r)
    })
}

func orders(w http.ResponseWriter, r *http.Request) {
    claims := jwt.RegisteredClaims{}
    if _, _, err := jwt.NewParser().ParseUnverified(bearer(r), &claims); err != nil {
        http.Error(w, "unauthorized", http.StatusUnauthorized)
        return
    }
    writeOrdersOf(w, claims.Subject)
}

func routes(mux *http.ServeMux) {
    mux.Handle("GET /orders", requireToken(http.HandlerFunc(orders)))
}
```

**Not this defect, a signed userinfo response.** The server sends its own
GET, with the access token from its code exchange, to the provider's `https`
userinfo URL written in the code, on the default client, which checks
certificates, and decodes the signed response unverified. The checked channel to
the provider stands in for the signature, as it does at the token endpoint. Here
its only caller is the callback of that exchange, which passes the access token
the exchange returned. A userinfo JWT the browser posted would be reported:

```go
import (
    "io"
    "net/http"

    "github.com/golang-jwt/jwt/v5"
)

const userinfoURL = "https://idp.example.com/userinfo"

func signIn(w http.ResponseWriter, r *http.Request, accessToken string) {
    req, err := http.NewRequestWithContext(
        r.Context(), http.MethodGet, userinfoURL, nil)
    if err != nil {
        http.Error(w, "server error", http.StatusInternalServerError)
        return
    }
    req.Header.Set("Authorization", "Bearer "+accessToken)
    resp, err := http.DefaultClient.Do(req)
    if err != nil {
        http.Error(w, "unauthorized", http.StatusUnauthorized)
        return
    }
    defer resp.Body.Close()
    body, err := io.ReadAll(resp.Body)
    if err != nil || resp.StatusCode != http.StatusOK {
        http.Error(w, "unauthorized", http.StatusUnauthorized)
        return
    }
    claims := jwt.MapClaims{}
    _, _, err = jwt.NewParser().ParseUnverified(string(body), claims)
    if err != nil {
        http.Error(w, "unauthorized", http.StatusUnauthorized)
        return
    }
    sessions.Start(w, claims["sub"])
}
```

**Bad, a forwarded access token.** The handler sends the caller's own bearer
token to the userinfo endpoint, over the same checked channel, and signs the
caller in from the response. The response is the provider's, but nothing asks
which application the token was issued to, so a token any other application of
the provider holds signs its holder in as that user:

```go
func exchangeSession(w http.ResponseWriter, r *http.Request) {
    accessToken := strings.TrimPrefix(
        r.Header.Get("Authorization"), "Bearer ")
    signIn(w, r, accessToken) // the function above
}
```

**Good, a forwarded access token.** The provider's introspection endpoint names
the client the token was issued to, and any other client's token, or one that
names none, is refused before the userinfo response is used:

```go
func exchangeSession(w http.ResponseWriter, r *http.Request) {
    accessToken := strings.TrimPrefix(
        r.Header.Get("Authorization"), "Bearer ")
    // introspect posts the token to the provider with this server's own
    // credentials and decodes the JSON answer.
    info, err := introspect(r.Context(), accessToken)
    if err != nil || !info.Active || info.ClientID != oauthConfig.ClientID {
        http.Error(w, "unauthorized", http.StatusUnauthorized)
        return
    }
    signIn(w, r, accessToken)
}
```

**Good, a decode that only refuses.** The caller's access token is decoded
unverified to refuse one issued to another client. The provider then has to
accept that same token before anyone is signed in, so a forged one gets
nothing:

```go
func mobileSession(w http.ResponseWriter, r *http.Request) {
    accessToken := strings.TrimPrefix(
        r.Header.Get("Authorization"), "Bearer ")
    claims := jwt.MapClaims{}
    _, _, err := jwt.NewParser().ParseUnverified(accessToken, claims)
    if err != nil || claims["azp"] != oauthConfig.ClientID {
        http.Error(w, "unauthorized", http.StatusUnauthorized)
        return
    }
    // fetchProfile sends the token to the userinfo URL, returns an error
    // for any status but 200, and decodes a plain JSON answer.
    profile, err := fetchProfile(r.Context(), accessToken)
    if err != nil {
        http.Error(w, "unauthorized", http.StatusUnauthorized)
        return
    }
    startSession(w, profile.Subject)
}
```

**Bad, a claim choosing a per-user key.** The unverified `uid` claim finds
the user whose own key then verifies the token, but the user is returned
even when that parse fails, so a caller that checks only for a user signs
in whoever the forged token names:

```go
// userByToken finds the user a token names and verifies the token with
// that user's own key.
func userByToken(raw string) (*User, error) {
    claims := jwt.MapClaims{}
    if _, _, err := jwt.NewParser().ParseUnverified(raw, claims); err != nil {
        return nil, err
    }
    uid, _ := claims["uid"].(string)
    user, err := users.Find(uid)
    if err != nil {
        return nil, err
    }
    _, err = jwt.Parse(raw, func(t *jwt.Token) (any, error) {
        return user.TokenKey, nil // []byte
    }, jwt.WithValidMethods([]string{"HS256"}))
    return user, err
}
```

**Good, a claim choosing a per-user key.** Before the verifying parse, the
claim and the user it finds only choose the key or refuse the token; the
user is returned only once the parse with that user's key succeeds, so the
`uid` that chose it is part of what was verified:

```go
func userByToken(raw string) (*User, error) {
    claims := jwt.MapClaims{}
    if _, _, err := jwt.NewParser().ParseUnverified(raw, claims); err != nil {
        return nil, err
    }
    uid, _ := claims["uid"].(string)
    user, err := users.Find(uid)
    if err != nil {
        return nil, err
    }
    if _, err := jwt.Parse(raw, func(t *jwt.Token) (any, error) {
        return user.TokenKey, nil // []byte
    }, jwt.WithValidMethods([]string{"HS256"})); err != nil {
        return nil, err
    }
    return user, nil
}
```

**Bad, jwx v1.** `go.mod` requires `github.com/lestrrat-go/jwx`
v1.2.29, and the bearer token is parsed with no key option, which v1 takes
as a parse that skips verification, so the `role` claim of a token anyone
wrote is trusted:

```go
import "github.com/lestrrat-go/jwx/jwt"

func requireAdmin(r *http.Request) error {
    raw := strings.TrimPrefix(r.Header.Get("Authorization"), "Bearer ")
    tok, err := jwt.Parse([]byte(raw))
    if err != nil {
        return err
    }
    if role, _ := tok.Get("role"); role != "admin" {
        return errForbidden
    }
    return nil
}
```

**Good, jwx v1.** The parse is given the issuer's key and its algorithm, so
the signature is verified before the claim is read:

```go
import (
    "github.com/lestrrat-go/jwx/jwa"
    "github.com/lestrrat-go/jwx/jwt"
)

func requireAdmin(r *http.Request) error {
    raw := strings.TrimPrefix(r.Header.Get("Authorization"), "Bearer ")
    tok, err := jwt.Parse([]byte(raw), jwt.WithVerify(jwa.RS256, publicKey))
    if err != nil {
        return err
    }
    if role, _ := tok.Get("role"); role != "admin" {
        return errForbidden
    }
    return nil
}
```

**Bad, an ignored parse error.** The parse is given the issuer's key, but its
error is dropped. `golang-jwt/jwt` returns the claims of a token that decodes
beside the error, so the plan a forged token names is the one applied:

```go
import "github.com/golang-jwt/jwt/v5"

func planOf(raw string) string {
    claims := jwt.MapClaims{}
    token, _ := jwt.ParseWithClaims(raw, claims, func(*jwt.Token) (any, error) {
        return issuerKey, nil
    })
    if token == nil {
        return "free"
    }
    plan, _ := claims["plan"].(string)
    return plan
}
```

**Good, an ignored parse error.** The error is still dropped, but the token's
`Valid` field, which the library sets only once every step has passed, is
tested before a claim is read:

```go
func planOf(raw string) string {
    claims := jwt.MapClaims{}
    token, _ := jwt.ParseWithClaims(raw, claims, func(*jwt.Token) (any, error) {
        return issuerKey, nil
    })
    if token == nil || !token.Valid {
        return "free"
    }
    plan, _ := claims["plan"].(string)
    return plan
}
```

**Bad, unsigned tokens accepted.** The key function hands back the library's
`none` key when the header names that method, so a token with no signature
parses without an error:

```go
func sessionKey(t *jwt.Token) (any, error) {
    if t.Method == jwt.SigningMethodNone {
        return jwt.UnsafeAllowNoneSignatureType, nil
    }
    return publicKey, nil // *rsa.PublicKey
}

func sessionUser(raw string) (string, error) {
    token, err := jwt.Parse(raw, sessionKey)
    if err != nil {
        return "", err
    }
    return token.Claims.GetSubject()
}
```

**Good, unsigned tokens accepted.** The list of accepted methods leaves `none`
out, so the parse refuses an unsigned token before any key is asked for:

```go
func sessionUser(raw string) (string, error) {
    token, err := jwt.Parse(raw, sessionKey, jwt.WithValidMethods([]string{"RS256"}))
    if err != nil {
        return "", err
    }
    return token.Claims.GetSubject()
}
```

**Bad, a key the token carries.** The key function takes the certificate from
the token's own `x5c` header and compares it with nothing, so a sender who
signs with a key of their own is granted the plan the claims name:

```go
import (
    "crypto/x509"
    "encoding/base64"

    "github.com/golang-jwt/jwt/v5"
)

func leafOf(t *jwt.Token) (*x509.Certificate, error) {
    chain, _ := t.Header["x5c"].([]any)
    if len(chain) == 0 {
        return nil, errNoCertificate
    }
    encoded, _ := chain[0].(string)
    der, err := base64.StdEncoding.DecodeString(encoded)
    if err != nil {
        return nil, err
    }
    return x509.ParseCertificate(der)
}

func grantPlan(user, raw string) error {
    claims := jwt.MapClaims{}
    _, err := jwt.ParseWithClaims(raw, claims, func(t *jwt.Token) (any, error) {
        leaf, err := leafOf(t)
        if err != nil {
            return nil, err
        }
        return leaf.PublicKey, nil
    }, jwt.WithValidMethods([]string{"ES256"}))
    if err != nil {
        return err
    }
    return plans.Grant(user, claims["productId"])
}
```

**Good, a key the token carries.** The same certificate has to chain to the
store's root, which the service holds, before its key is used:

```go
func grantPlan(user, raw string) error {
    claims := jwt.MapClaims{}
    _, err := jwt.ParseWithClaims(raw, claims, func(t *jwt.Token) (any, error) {
        leaf, err := leafOf(t)
        if err != nil {
            return nil, err
        }
        if _, err := leaf.Verify(x509.VerifyOptions{
            Roots:         storeRoots,
            Intermediates: storeIntermediates,
            KeyUsages:     []x509.ExtKeyUsage{x509.ExtKeyUsageAny},
        }); err != nil {
            return nil, err
        }
        return leaf.PublicKey, nil
    }, jwt.WithValidMethods([]string{"ES256"}))
    if err != nil {
        return err
    }
    return plans.Grant(user, claims["productId"])
}
```

**Bad, a check of the caller that ships off.** `REQUIRE_AUTH` ships `false`, so
the service as shipped asks nobody for a token. Once an operator turns it on,
a token that fails the parse is let in on the role it claims, so the caller
check anyone would rely on can be passed with a token they wrote. The entry
names the setting and says it ships off:

```go
var requireAuth = os.Getenv("REQUIRE_AUTH") == "true"

func alerts(w http.ResponseWriter, r *http.Request) {
    if requireAuth {
        raw := strings.TrimPrefix(r.Header.Get("Authorization"), "Bearer ")
        claims := jwt.MapClaims{}
        if _, err := jwt.ParseWithClaims(raw, claims, issuerKey); err != nil {
            log.Printf("token not verified: %v", err)
        }
        if claims["role"] != "alert-operator" {
            http.Error(w, "forbidden", http.StatusForbidden)
            return
        }
    }
    notify(r)
}
```

**Good, a check of the caller that ships off.** The same setting, but a failed
parse is refused, so turning it on protects the route:

```go
func alerts(w http.ResponseWriter, r *http.Request) {
    if requireAuth {
        raw := strings.TrimPrefix(r.Header.Get("Authorization"), "Bearer ")
        claims := jwt.MapClaims{}
        if _, err := jwt.ParseWithClaims(raw, claims, issuerKey); err != nil {
            http.Error(w, "unauthorized", http.StatusUnauthorized)
            return
        }
        if claims["role"] != "alert-operator" {
            http.Error(w, "forbidden", http.StatusForbidden)
            return
        }
    }
    notify(r)
}
```

**Good, a setting named for what it skips.** `INSECURE_SKIP_TOKEN_VERIFY` ships
off and says what it does, so the value it takes decides, and the unverified
parse is not reported. Shipped on, it would be:

```go
var skipVerify = os.Getenv("INSECURE_SKIP_TOKEN_VERIFY") == "true"

func callerOf(raw string) (jwt.MapClaims, error) {
    claims := jwt.MapClaims{}
    if skipVerify {
        _, _, err := jwt.NewParser().ParseUnverified(raw, claims)
        return claims, err
    }
    _, err := jwt.ParseWithClaims(raw, claims, issuerKey)
    return claims, err
}
```

**Bad, another's session ended.** The logout token is parsed without
verification, so anyone who knows or guesses a session id can end that session:

```go
func backchannelLogout(w http.ResponseWriter, r *http.Request) {
    claims := jwt.MapClaims{}
    _, _, err := jwt.NewParser().ParseUnverified(r.FormValue("logout_token"), claims)
    if err != nil {
        http.Error(w, "bad token", http.StatusBadRequest)
        return
    }
    sid, _ := claims["sid"].(string)
    sessions.DeleteByProviderID(sid)
}
```

**Good, another's session ended.** The same route verifies the logout token
before it ends the session:

```go
func backchannelLogout(w http.ResponseWriter, r *http.Request) {
    claims := jwt.MapClaims{}
    _, err := jwt.ParseWithClaims(r.FormValue("logout_token"), claims, providerKey,
        jwt.WithValidMethods([]string{"RS256"}),
        jwt.WithIssuer(providerIssuer),
        jwt.WithAudience(clientID))
    if err != nil {
        http.Error(w, "bad token", http.StatusBadRequest)
        return
    }
    sid, _ := claims["sid"].(string)
    sessions.DeleteByProviderID(sid)
}
```

## go-security-defaults/jwt-claims-not-validated

**Bad, unvalidated claims.** `go-jose`'s `Claims` verifies the signature and
fills the struct, but nothing calls `Validate`, so an expired token still
logs in:

```go
import (
    "github.com/go-jose/go-jose/v4"
    "github.com/go-jose/go-jose/v4/jwt"
)

func sessionUser(raw string) (string, error) {
    tok, err := jwt.ParseSigned(raw, []jose.SignatureAlgorithm{jose.ES256})
    if err != nil {
        return "", err
    }
    var claims jwt.Claims
    if err := tok.Claims(publicKey, &claims); err != nil {
        return "", err
    }
    return claims.Subject, nil
}
```

**Good, unvalidated claims.** The claims are validated, with no leeway,
before the subject is used:

```go
func sessionUser(raw string) (string, error) {
    tok, err := jwt.ParseSigned(raw, []jose.SignatureAlgorithm{jose.ES256})
    if err != nil {
        return "", err
    }
    var claims jwt.Claims
    if err := tok.Claims(publicKey, &claims); err != nil {
        return "", err
    }
    expected := jwt.Expected{Issuer: "https://auth.example.com", Time: time.Now()}
    if err := claims.ValidateWithLeeway(expected, 0); err != nil {
        return "", err
    }
    return claims.Subject, nil
}
```

**Bad, audience.** A Google ID token is verified against Google's key set
with no expected audience, so a token Google issued to any other app is
accepted as the user it names:

```go
import (
    "github.com/lestrrat-go/jwx/v3/jwk"
    "github.com/lestrrat-go/jwx/v3/jwt"
)

func googleUser(ctx context.Context, raw string) (string, error) {
    keys, err := jwk.Fetch(ctx, "https://www.googleapis.com/oauth2/v3/certs")
    if err != nil {
        return "", err
    }
    tok, err := jwt.Parse([]byte(raw), jwt.WithKeySet(keys),
        jwt.WithIssuer("https://accounts.google.com"))
    if err != nil {
        return "", err
    }
    sub, _ := tok.Subject()
    return sub, nil
}
```

**Good, audience.** The token must name this application's own client id:

```go
func googleUser(ctx context.Context, raw string) (string, error) {
    keys, err := jwk.Fetch(ctx, "https://www.googleapis.com/oauth2/v3/certs")
    if err != nil {
        return "", err
    }
    tok, err := jwt.Parse([]byte(raw), jwt.WithKeySet(keys),
        jwt.WithIssuer("https://accounts.google.com"),
        jwt.WithAudience(googleClientID))
    if err != nil {
        return "", err
    }
    sub, _ := tok.Subject()
    return sub, nil
}
```

**Bad, jwx v1.** `go.mod` requires `github.com/lestrrat-go/jwx`
v1.2.29; the session token from the cookie is verified, but v1 validates no
claim unless asked, so an expired token still logs its user in:

```go
import (
    "github.com/lestrrat-go/jwx/jwa"
    "github.com/lestrrat-go/jwx/jwt"
)

func sessionUser(r *http.Request) (string, error) {
    c, err := r.Cookie("session")
    if err != nil {
        return "", err
    }
    tok, err := jwt.Parse([]byte(c.Value), jwt.WithVerify(jwa.RS256, publicKey))
    if err != nil {
        return "", err
    }
    return tok.Subject(), nil
}
```

**Good, jwx v1.** `jwt.WithValidate(true)` checks `exp`, `nbf` and `iat`
as part of the parse:

```go
func sessionUser(r *http.Request) (string, error) {
    c, err := r.Cookie("session")
    if err != nil {
        return "", err
    }
    tok, err := jwt.Parse([]byte(c.Value), jwt.WithVerify(jwa.RS256, publicKey),
        jwt.WithValidate(true))
    if err != nil {
        return "", err
    }
    return tok.Subject(), nil
}
```

**Bad, leeway.** `golang-jwt/jwt` v5 checks `exp` on the bearer token, but
the leeway lets a token that expired a day ago still act as its user:

```go
import (
    "strings"

    "github.com/golang-jwt/jwt/v5"
)

func bearerUser(r *http.Request) (string, error) {
    raw := strings.TrimPrefix(r.Header.Get("Authorization"), "Bearer ")
    tok, err := jwt.Parse(raw, keyFunc,
        jwt.WithValidMethods([]string{"ES256"}),
        jwt.WithLeeway(24*time.Hour))
    if err != nil {
        return "", err
    }
    return tok.Claims.GetSubject()
}
```

**Good, leeway.** The leeway covers clock skew between servers and no more:

```go
func bearerUser(r *http.Request) (string, error) {
    raw := strings.TrimPrefix(r.Header.Get("Authorization"), "Bearer ")
    tok, err := jwt.Parse(raw, keyFunc,
        jwt.WithValidMethods([]string{"ES256"}),
        jwt.WithLeeway(30*time.Second))
    if err != nil {
        return "", err
    }
    return tok.Claims.GetSubject()
}
```

**Bad, fixed clock.** A clock left from a test holds the time `jwx` compares
`exp` with at a literal date, so a token that expired after it keeps working:

```go
import (
    "github.com/lestrrat-go/jwx/v3/jwa"
    "github.com/lestrrat-go/jwx/v3/jwt"
)

var fixedNow = time.Date(2025, time.January, 1, 0, 0, 0, 0, time.UTC)

func sessionUser(r *http.Request) (string, error) {
    c, err := r.Cookie("session")
    if err != nil {
        return "", err
    }
    tok, err := jwt.Parse([]byte(c.Value), jwt.WithKey(jwa.ES256(), publicKey),
        jwt.WithClock(jwt.ClockFunc(func() time.Time { return fixedNow })))
    if err != nil {
        return "", err
    }
    sub, _ := tok.Subject()
    return sub, nil
}
```

**Good, fixed clock.** With no clock given, `jwx` compares the time claims
with the current time:

```go
func sessionUser(r *http.Request) (string, error) {
    c, err := r.Cookie("session")
    if err != nil {
        return "", err
    }
    tok, err := jwt.Parse([]byte(c.Value), jwt.WithKey(jwa.ES256(), publicKey))
    if err != nil {
        return "", err
    }
    sub, _ := tok.Subject()
    return sub, nil
}
```

**Bad, audience left empty.** Google's own package checks the signature and
expiry, but an empty audience is compared with nothing, so a token Google
issued to any other app is accepted:

```go
import "google.golang.org/api/idtoken"

func googleUser(ctx context.Context, raw string) (string, error) {
    payload, err := idtoken.Validate(ctx, raw, "")
    if err != nil {
        return "", err
    }
    return payload.Subject, nil
}
```

**Good, audience left empty.** The call names this application's client id:

```go
func googleUser(ctx context.Context, raw string) (string, error) {
    payload, err := idtoken.Validate(ctx, raw, googleClientID)
    if err != nil {
        return "", err
    }
    return payload.Subject, nil
}
```

**Bad, a check go-oidc is told to skip.** The verifier checks the bearer
token's signature, issuer and audience, but not its expiry:

```go
import "github.com/coreos/go-oidc/v3/oidc"

func newVerifier(ctx context.Context) (*oidc.IDTokenVerifier, error) {
    provider, err := oidc.NewProvider(ctx, "https://accounts.google.com")
    if err != nil {
        return nil, err
    }
    return provider.Verifier(&oidc.Config{
        ClientID:        googleClientID,
        SkipExpiryCheck: true,
    }), nil
}

func bearerUser(ctx context.Context, v *oidc.IDTokenVerifier, r *http.Request) (string, error) {
    raw := strings.TrimPrefix(r.Header.Get("Authorization"), "Bearer ")
    tok, err := v.Verify(ctx, raw)
    if err != nil {
        return "", err
    }
    return tok.Subject, nil
}
```

**Good, a check go-oidc is told to skip.** With only the client id set,
`Verify` checks all four:

```go
func newVerifier(ctx context.Context) (*oidc.IDTokenVerifier, error) {
    provider, err := oidc.NewProvider(ctx, "https://accounts.google.com")
    if err != nil {
        return nil, err
    }
    return provider.Verifier(&oidc.Config{ClientID: googleClientID}), nil
}
```

**Bad, the provider's own API as the audience.** Keycloak puts `account` in the
audience of the tokens of most clients of a realm, so it does not show which
application a token is for:

```go
var realmKeys = mustFetchKeys(
    "https://id.example.com/realms/shop/protocol/openid-connect/certs")

func parse(raw string) (*jwt.Token, error) {
    return jwt.Parse(raw, realmKeys.Keyfunc,
        jwt.WithValidMethods([]string{"RS256"}),
        jwt.WithExpirationRequired(),
        jwt.WithAudience("account"))
}
```

**Good, the provider's own API as the audience.** The parse names this service's
own API instead:

```go
func parse(raw string) (*jwt.Token, error) {
    return jwt.Parse(raw, realmKeys.Keyfunc,
        jwt.WithValidMethods([]string{"RS256"}),
        jwt.WithExpirationRequired(),
        jwt.WithAudience("orders-api"))
}
```

**Bad, only the signature checked.** `go-jose`'s `Verify` checks the signature
and no claim, so a token that lapsed long ago still logs in:

```go
func currentUser(raw string) (string, error) {
    sig, err := jose.ParseSigned(raw, []jose.SignatureAlgorithm{jose.RS256})
    if err != nil {
        return "", err
    }
    payload, err := sig.Verify(issuerKey)
    if err != nil {
        return "", err
    }
    var claims struct{ Sub string }
    err = json.Unmarshal(payload, &claims)
    return claims.Sub, err
}
```

**Good, only the signature checked.** The same verify, and the code then
compares `exp` with the current time itself:

```go
func currentUser(raw string) (string, error) {
    sig, err := jose.ParseSigned(raw, []jose.SignatureAlgorithm{jose.RS256})
    if err != nil {
        return "", err
    }
    payload, err := sig.Verify(issuerKey)
    if err != nil {
        return "", err
    }
    var claims struct {
        Sub string
        Aud string
        Exp int64
    }
    if err := json.Unmarshal(payload, &claims); err != nil {
        return "", err
    }
    if claims.Exp <= time.Now().Unix() || claims.Aud != "orders-api" {
        return "", errors.New("expired, or a token for another service")
    }
    return claims.Sub, nil
}
```

**Bad, an expired token passed over.** The error the parse returns for an
expired token is ignored, and the user it names is signed in all the same:

```go
func currentUser(raw string) (string, error) {
    claims := &jwt.RegisteredClaims{}
    _, err := jwt.ParseWithClaims(raw, claims, sessionKey,
        jwt.WithValidMethods([]string{"HS256"}))
    if err != nil && !errors.Is(err, jwt.ErrTokenExpired) {
        return "", err
    }
    return claims.Subject, nil
}
```

**Good, an expired token passed over.** Any error refuses the token:

```go
func currentUser(raw string) (string, error) {
    claims := &jwt.RegisteredClaims{}
    _, err := jwt.ParseWithClaims(raw, claims, sessionKey,
        jwt.WithValidMethods([]string{"HS256"}))
    if err != nil {
        return "", err
    }
    return claims.Subject, nil
}
```

## go-security-defaults/access-token-client-not-checked

**Bad.** The app posts its Google access token, and the server signs in
whoever the userinfo answer names, so a token the user gave any other
application signs in here too:

```go
import (
    "github.com/coreos/go-oidc/v3/oidc"
    "golang.org/x/oauth2"
)

func (s *server) appLogin(w http.ResponseWriter, r *http.Request) {
    token := &oauth2.Token{AccessToken: r.FormValue("access_token")}
    info, err := s.google.UserInfo(r.Context(), oauth2.StaticTokenSource(token))
    if err != nil {
        http.Error(w, "sign-in refused", http.StatusUnauthorized)
        return
    }
    s.startSession(w, info.Subject)
}
```

**Good.** The app posts its ID token instead, and the verifier refuses one
that was not issued to this application's client id:

```go
func (s *server) appLogin(w http.ResponseWriter, r *http.Request) {
    verifier := s.google.Verifier(&oidc.Config{ClientID: googleClientID})
    idToken, err := verifier.Verify(r.Context(), r.FormValue("id_token"))
    if err != nil {
        http.Error(w, "sign-in refused", http.StatusUnauthorized)
        return
    }
    s.startSession(w, idToken.Subject)
}
```

**Bad, groups from a second token.** The ID token is verified, but the groups
come from an access token sent beside it, and nothing shows that both belong to
one user. A caller who holds an administrator's token from any other application
signs in as an administrator:

```go
func (s *server) appLogin(w http.ResponseWriter, r *http.Request) {
    verifier := s.provider.Verifier(&oidc.Config{ClientID: clientID})
    idToken, err := verifier.Verify(r.Context(), r.FormValue("id_token"))
    if err != nil {
        http.Error(w, "sign-in refused", http.StatusUnauthorized)
        return
    }
    token := &oauth2.Token{AccessToken: r.FormValue("access_token")}
    info, err := s.provider.UserInfo(r.Context(), oauth2.StaticTokenSource(token))
    if err != nil {
        http.Error(w, "sign-in refused", http.StatusUnauthorized)
        return
    }
    var answer struct {
        Groups []string `json:"groups"`
    }
    if err := info.Claims(&answer); err != nil {
        http.Error(w, "sign-in refused", http.StatusUnauthorized)
        return
    }
    s.startSession(w, idToken.Subject, slices.Contains(answer.Groups, "admins"))
}
```

**Good, groups from a second token.** The same sign-in, but an answer that names
another user than the ID token does is refused before its groups are read:

```go
    info, err := s.provider.UserInfo(r.Context(), oauth2.StaticTokenSource(token))
    if err != nil || info.Subject != idToken.Subject {
        http.Error(w, "sign-in refused", http.StatusUnauthorized)
        return
    }
```

**Good, an answer signed with the client secret.** The provider signs its answer
with the client secret of the application the access token was issued to, so an
answer to another application's token fails the signature, and plain JSON does
not parse:

```go
// mustEnv stops the start where the variable is unset or empty.
var clientSecret = []byte(mustEnv("OAUTH_CLIENT_SECRET"))

func (s *server) appLogin(w http.ResponseWriter, r *http.Request) {
    // fetchProfile sends the token to the provider's profile URL, asking for
    // the signed form and naming no key, returns an error for any status but
    // 200, and returns the body as text.
    body, err := s.fetchProfile(r.Context(), r.FormValue("access_token"))
    if err != nil {
        http.Error(w, "sign-in refused", http.StatusUnauthorized)
        return
    }
    var profile jwt.RegisteredClaims
    _, err = jwt.ParseWithClaims(body, &profile,
        func(*jwt.Token) (any, error) { return clientSecret, nil },
        jwt.WithValidMethods([]string{"HS256"}),
        jwt.WithExpirationRequired())
    if err != nil {
        http.Error(w, "sign-in refused", http.StatusUnauthorized)
        return
    }
    s.startSession(w, profile.Subject)
}
```

**Bad, a hand-made token by name alone.** The form asks for a personal access
token, but the server takes any GitHub token. That includes one GitHub gave
another application, and whoever runs that application can sign in here as its
user:

```go
func (s *server) tokenLogin(w http.ResponseWriter, r *http.Request) {
    token := r.FormValue("personal_access_token")
    // githubUser sends the token to https://api.github.com/user, returns an
    // error for any status but 200, and checks nothing else.
    user, err := s.githubUser(r.Context(), token)
    if err != nil {
        http.Error(w, "sign-in refused", http.StatusUnauthorized)
        return
    }
    s.startSession(w, user.ID)
}
```

**Good, a hand-made token.** The same sign-in, but the server first refuses
every token that does not start with a prefix GitHub.com documents for the
tokens its users make:

```go
    token := r.FormValue("personal_access_token")
    if !strings.HasPrefix(token, "ghp_") && !strings.HasPrefix(token, "github_pat_") {
        http.Error(w, "sign-in refused", http.StatusUnauthorized)
        return
    }
```

**Good, a session that only carries the token.** The sign-in takes any GitHub
token, but the session holds only that token and the user's GitHub name. All it
opens is a request that sends the token back to GitHub, so nobody gets more here
than the token already gives them. The name is only shown to the caller:

```go
func (s *server) tokenLogin(w http.ResponseWriter, r *http.Request) {
    token := r.FormValue("token")
    // githubUser sends the token to https://api.github.com/user, returns an
    // error for any status but 200, and checks and stores nothing.
    user, err := s.githubUser(r.Context(), token)
    if err != nil {
        http.Error(w, "sign-in refused", http.StatusUnauthorized)
        return
    }
    // setSession puts both values in an encrypted cookie.
    s.setSession(w, session{Token: token, ShownName: user.Login})
}

// Only two things read the session: this route, and the page header, which
// shows ShownName to the caller.
func (s *server) listRepos(w http.ResponseWriter, r *http.Request) {
    current, err := s.readSession(r)
    if err != nil {
        http.Error(w, "sign in first", http.StatusUnauthorized)
        return
    }
    req, err := http.NewRequestWithContext(r.Context(), http.MethodGet,
        "https://api.github.com/user/repos", nil)
    if err != nil {
        http.Error(w, "request failed", http.StatusInternalServerError)
        return
    }
    req.Header.Set("Authorization", "Bearer "+current.Token)
    resp, err := s.client.Do(req)
    if err != nil {
        http.Error(w, "GitHub did not answer", http.StatusBadGateway)
        return
    }
    defer resp.Body.Close()
    w.Header().Set("Content-Type", "application/json")
    w.WriteHeader(resp.StatusCode)
    io.Copy(w, resp.Body)
}
```

**Bad, a credential for another service.** The caller's GitHub token must belong
to somebody who can push to the repository. The server then hands over a token
it got with its own App's key. Another application's token for that user gets it
too, and what it gets may open more than that application was allowed:

```go
// POST /deploy-token
func (s *server) deployToken(w http.ResponseWriter, r *http.Request) {
    token := r.Header.Get("X-GitHub-Token")
    // githubGet sends the token to https://api.github.com, decodes the answer,
    // and returns an error for any status but 200. It checks nothing else.
    var repo struct {
        Permissions struct{ Push bool }
    }
    err := s.githubGet(r.Context(), token, "/repos/example-org/website", &repo)
    if err != nil || !repo.Permissions.Push {
        http.Error(w, "not allowed", http.StatusForbidden)
        return
    }
    // installationToken asks GitHub, with this App's private key, for a token
    // that can write to example-org/website for one hour.
    installation, err := s.installationToken(r.Context())
    if err != nil {
        http.Error(w, "GitHub did not answer", http.StatusBadGateway)
        return
    }
    w.Header().Set("Content-Type", "application/json")
    w.Header().Set("Cache-Control", "no-store")
    json.NewEncoder(w).Encode(map[string]string{"token": installation})
}
```

**Good, the App's own token required.** The same route, but before it reads the
repository the server asks GitHub for the installations the token can see.
GitHub lists those of the App the token was issued to, so a token of any other
App is refused:

```go
    token := r.Header.Get("X-GitHub-Token")
    var list struct {
        Installations []struct {
            AppID int64 `json:"app_id"`
        }
    }
    listErr := s.githubGet(r.Context(), token, "/user/installations", &list)
    // Every entry is of the token's own App, so the first is enough.
    // githubAppID is a constant: this App's id.
    if listErr != nil || len(list.Installations) == 0 ||
        list.Installations[0].AppID != githubAppID {
        http.Error(w, "not allowed", http.StatusForbidden)
        return
    }
```

**Good for this check, a link to one stored file.** The caller's Google token
decides whose statement the link opens. The link lets its holder download that
one file, as if the server had sent the file itself, so nobody is signed in. A
token the user gave another application still gets the file here. Whether this
API should take one is a separate question, which this check does not read:

```go
// GET /statement
func (s *server) statement(w http.ResponseWriter, r *http.Request) {
    token := &oauth2.Token{AccessToken: r.Header.Get("X-Google-Token")}
    info, err := s.google.UserInfo(r.Context(), oauth2.StaticTokenSource(token))
    if err != nil {
        http.Error(w, "not allowed", http.StatusUnauthorized)
        return
    }
    // presign is an s3.PresignClient.
    link, err := s.presign.PresignGetObject(r.Context(), &s3.GetObjectInput{
        Bucket: aws.String("example-statements"),
        Key:    aws.String(info.Subject + ".pdf"),
    }, s3.WithPresignExpires(5*time.Minute))
    if err != nil {
        http.Error(w, "request failed", http.StatusInternalServerError)
        return
    }
    w.Header().Set("Content-Type", "application/json")
    w.Header().Set("Cache-Control", "no-store")
    json.NewEncoder(w).Encode(map[string]string{"url": link.URL})
}
```

## go-security-defaults/bcrypt-input-past-72-bytes

**Bad.** The email is joined before the password, and `go.mod` requires a
version of `x/crypto` that truncates silently, so a long enough email leaves
little or none of the password inside the 72 bytes bcrypt reads:

```text
// go.mod
require golang.org/x/crypto v0.4.0
```

```go
import "golang.org/x/crypto/bcrypt"

func hashCredential(email, password string) ([]byte, error) {
    return bcrypt.GenerateFromPassword([]byte(email+":"+password), bcrypt.DefaultCost)
}
```

**Good.** The password is hashed alone, on a version that refuses input past
72 bytes, and the account is found by its email:

```text
// go.mod
require golang.org/x/crypto v0.59.0
```

```go
import "golang.org/x/crypto/bcrypt"

func hashCredential(password string) ([]byte, error) {
    return bcrypt.GenerateFromPassword([]byte(password), bcrypt.DefaultCost)
}
```

## go-security-defaults/secret-compared-by-plain-equality

**Bad.** The webhook's signature header is compared with the MAC the server
computes over the body by `==`, with no constant-time call:

```go
import (
    "crypto/hmac"
    "crypto/sha256"
    "encoding/hex"
    "net/http"
)

func validWebhook(r *http.Request, body []byte) bool {
    mac := hmac.New(sha256.New, webhookSecret)
    mac.Write(body)
    want := hex.EncodeToString(mac.Sum(nil))
    return r.Header.Get("X-Signature") == want
}
```

**Good.** The decoded header is compared with the computed MAC by
`hmac.Equal`:

```go
import (
    "crypto/hmac"
    "crypto/sha256"
    "encoding/hex"
    "net/http"
)

func validWebhook(r *http.Request, body []byte) bool {
    got, err := hex.DecodeString(r.Header.Get("X-Signature"))
    if err != nil {
        return false
    }
    mac := hmac.New(sha256.New, webhookSecret)
    mac.Write(body)
    return hmac.Equal(got, mac.Sum(nil))
}
```

## go-security-defaults/timing-safe-compare-undone

**Bad.** A byte-wise loop returns at the first mismatch before the
constant-time call, so the time taken still tracks the guess:

```go
import (
    "crypto/hmac"
    "crypto/sha256"
)

func validSignature(body, got, key []byte) bool {
    mac := hmac.New(sha256.New, key)
    mac.Write(body)
    want := mac.Sum(nil)
    for i := range got {
        if i >= len(want) || got[i] != want[i] {
            return false
        }
    }
    return hmac.Equal(got, want)
}
```

**Good.** The constant-time call alone decides it:

```go
import (
    "crypto/hmac"
    "crypto/sha256"
)

func validSignature(body, got, key []byte) bool {
    mac := hmac.New(sha256.New, key)
    mac.Write(body)
    return hmac.Equal(got, mac.Sum(nil))
}
```

## go-security-defaults/one-time-code-accepted-twice

**Bad.** The TOTP code is checked and the login succeeds, but nothing records
that the code was used, so it works again until its window closes:

```go
import "github.com/pquerna/otp/totp"

func verifySecondFactor(user *User, code string) bool {
    if !totp.Validate(code, user.TOTPSecret) {
        return false
    }
    return true
}
```

**Good.** The time step the code matched is found and stored, and a code
from that step or an earlier one is refused. Storing the step is one
acceptable form; deleting an emailed code on use is another:

```go
import (
    "time"

    "github.com/pquerna/otp"
    "github.com/pquerna/otp/totp"
)

var exact = totp.ValidateOpts{
    Period: 30, Skew: 0, Digits: otp.DigitsSix, Algorithm: otp.AlgorithmSHA1,
}

func verifySecondFactor(user *User, code string) (bool, error) {
    now := time.Now()
    for _, offset := range []int64{-1, 0, 1} {
        at := now.Add(time.Duration(offset) * 30 * time.Second)
        ok, err := totp.ValidateCustom(code, user.TOTPSecret, at, exact)
        if err != nil || !ok {
            continue
        }
        // Atomic: succeeds only when the stored step is earlier than this one.
        return users.AdvanceLastTOTPStep(user.ID, at.Unix()/30)
    }
    return false, nil
}
```

## go-security-defaults/tls-post-quantum-key-exchange-dropped

**Bad.** `go.mod` has a `go` line of 1.24 or later, so `crypto/tls` would
offer the hybrid post-quantum key exchange by default; the server's hand-set
list names only classical curves, so it is no longer offered:

```text
// go.mod
go 1.25
```

```go
import "crypto/tls"

func serverTLSConfig(cert tls.Certificate) *tls.Config {
    return &tls.Config{
        Certificates: []tls.Certificate{cert},
        MinVersion:   tls.VersionTLS12,
        CurvePreferences: []tls.CurveID{
            tls.X25519,
            tls.CurveP256,
            tls.CurveP384,
        },
    }
}
```

**Good.** The list names `X25519MLKEM768` beside the classical curves, so the
hybrid is still offered to a client that supports it; leaving `CurvePreferences`
unset would offer it too:

```go
import "crypto/tls"

func serverTLSConfig(cert tls.Certificate) *tls.Config {
    return &tls.Config{
        Certificates: []tls.Certificate{cert},
        MinVersion:   tls.VersionTLS12,
        CurvePreferences: []tls.CurveID{
            tls.X25519MLKEM768,
            tls.X25519,
            tls.CurveP256,
            tls.CurveP384,
        },
    }
}
```

## go-security-defaults/tls-capped-below-1-3

**Bad.** The server caps its TLS version at 1.2 with no reason given, so it
never negotiates TLS 1.3 and the hybrid post-quantum key exchange `crypto/tls`
would offer on this `go` line is never used:

```text
// go.mod
go 1.25
```

```go
import "crypto/tls"

func serverTLSConfig(cert tls.Certificate) *tls.Config {
    return &tls.Config{
        Certificates: []tls.Certificate{cert},
        MinVersion:   tls.VersionTLS12,
        MaxVersion:   tls.VersionTLS12,
    }
}
```

**Good.** The same configuration with no `MaxVersion`, so the maximum stays at
the package's default of TLS 1.3 and the hybrid key exchange is offered:

```go
import "crypto/tls"

func serverTLSConfig(cert tls.Certificate) *tls.Config {
    return &tls.Config{
        Certificates: []tls.Certificate{cert},
        MinVersion:   tls.VersionTLS12,
    }
}
```

## go-security-defaults/quantum-vulnerable-public-key-algorithm

**Listed.** Two entries in one file: the P-256 key pair the service generates,
and the ECDSA signature it makes with it:

```go
func signRelease(digest []byte) ([]byte, *ecdsa.PublicKey, error) {
    key, err := ecdsa.GenerateKey(elliptic.P256(), rand.Reader)
    if err != nil {
        return nil, nil, err
    }
    signature, err := ecdsa.SignASN1(rand.Reader, key, digest)
    return signature, &key.PublicKey, err
}
```

**Not listed.** The same with ML-DSA, a post-quantum algorithm, for the key and
the signature:

```go
func signRelease(message []byte) ([]byte, *mldsa.PublicKey, error) {
    key, err := mldsa.GenerateKey(mldsa.MLDSA65())
    if err != nil {
        return nil, nil, err
    }
    signature, err := key.Sign(nil, message, nil)
    return signature, key.PublicKey(), err
}
```
