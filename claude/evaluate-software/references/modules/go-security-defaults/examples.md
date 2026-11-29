# Examples: Go security defaults

One section per check, in the order `module.yaml` declares them. Each holds a
bad example that shows the defect the check states and a good example, the
nearest correct version, that does not trigger it. The code is invented for
the purpose and trimmed to the lines the check reads, with the declarations
it uses shown where the check reads them and the rest assumed declared
elsewhere in the package.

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
