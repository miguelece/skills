---
sources:
  - id: mdn-math-random
    title: "MDN Web Docs: Math.random()"
    url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/random
    date: 2026-11-26
  - id: node-crypto
    title: "Node.js v26.13.1 documentation: Crypto (randomBytes, randomUUID, timingSafeEqual)"
    url: https://nodejs.org/api/crypto.html
    date: 2026-11-26
  - id: nanoid-readme
    title: "Nano ID README (security, non-secure API)"
    url: https://github.com/ai/nanoid
    date: 2026-11-26
  - id: owasp-forgot-password
    title: "OWASP Cheat Sheet Series: Forgot Password Cheat Sheet"
    url: https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html
    date: 2026-11-26
  - id: rfc-8725
    title: "RFC 8725: JSON Web Token Best Current Practices (BCP 225), February 2020"
    url: https://www.rfc-editor.org/rfc/rfc8725.html
    date: 2026-11-26
  - id: jsonwebtoken-readme
    title: "jsonwebtoken README: jwt.verify options"
    url: https://github.com/auth0/node-jsonwebtoken
    date: 2026-11-26
  - id: jsonwebtoken-v9-notes
    title: "jsonwebtoken wiki: Migration Notes, v8 to v9"
    url: https://github.com/auth0/node-jsonwebtoken/wiki/Migration-Notes:-v8-to-v9
    date: 2026-11-26
  - id: ghsa-qwph-4952-7xr6
    title: "GHSA-qwph-4952-7xr6 (CVE-2022-23540): insecure default algorithm in jwt.verify()"
    url: https://github.com/auth0/node-jsonwebtoken/security/advisories/GHSA-qwph-4952-7xr6
    date: 2022-12-21
  - id: ghsa-hjrf-2m68-5959
    title: "GHSA-hjrf-2m68-5959 (CVE-2022-23541): key retrieval function allows RSA to HMAC forgery"
    url: https://github.com/auth0/node-jsonwebtoken/security/advisories/GHSA-hjrf-2m68-5959
    date: 2022-12-21
  - id: openid-connect-core
    title: "OpenID Connect Core 1.0 incorporating errata set 2 (3.1.3, 3.1.3.6, 3.1.3.7, 3.1.3.8, 3.2.2.9, 3.2.2.11, 3.3.2.12, 3.3.3.6, 3.3.3.7, 5.3, 5.3.2, 5.3.4, 5.7, 8, 10.1, 10.2, 12.2, 16.11, 16.17)"
    url: https://openid.net/specs/openid-connect-core-1_0.html
    date: 2023-12-15
  - id: node-tls-v24
    title: "Node.js v24.24.0 documentation, doc/api/tls.md (tls.connect, rejectUnauthorized; tls.createSecureContext's ecdhCurve, tls.DEFAULT_ECDH_CURVE; maxVersion, secureProtocol and secureOptions, tls.DEFAULT_MAX_VERSION and its 'TLSv1.3' default)"
    url: https://github.com/nodejs/node/blob/v24.24.0/doc/api/tls.md
    date: 2026-12-11
  - id: node-https-v24
    title: "Node.js v24.24.0 documentation, doc/api/https.md (https.request accepts tls.connect options, ecdhCurve among them; an https.Agent given them)"
    url: https://github.com/nodejs/node/blob/v24.24.0/doc/api/https.md
    date: 2026-12-11
  - id: node-cli-v24
    title: "Node.js v24.24.0 documentation, doc/api/cli.md (NODE_TLS_REJECT_UNAUTHORIZED; the roots NODE_EXTRA_CA_CERTS, NODE_USE_SYSTEM_CA, --use-system-ca, --use-openssl-ca, SSL_CERT_FILE and SSL_CERT_DIR set; --openssl-config and OPENSSL_CONF load a configuration file, and no flag sets TLS groups; --tls-max-v1.2 sets tls.DEFAULT_MAX_VERSION to 'TLSv1.2')"
    url: https://github.com/nodejs/node/blob/v24.24.0/doc/api/cli.md
    date: 2026-12-11
  - id: node-options-source-v24
    title: "Node.js v24.24.0 source, lib/internal/options.js (getAllowUnauthorized reads NODE_TLS_REJECT_UNAUTHORIZED from process.env on each call)"
    url: https://github.com/nodejs/node/blob/v24.24.0/lib/internal/options.js
    date: 2026-12-11
  - id: node-tls-wrap-source-v24
    title: "Node.js v24.24.0 source, lib/internal/tls/wrap.js (tls.connect sets rejectUnauthorized from getAllowUnauthorized, then spreads the caller's options)"
    url: https://github.com/nodejs/node/blob/v24.24.0/lib/internal/tls/wrap.js
    date: 2026-12-11
  - id: undici-client-v8
    title: "undici v8.14.1 documentation, docs/docs/api/Client.md (connect accepts tls.connect options)"
    url: https://github.com/nodejs/undici/blob/v8.14.1/docs/docs/api/Client.md
    date: 2026-12-09
  - id: undici-agent-v8
    title: "undici v8.14.1 documentation, docs/docs/api/Agent.md (Agent inherits every Client option)"
    url: https://github.com/nodejs/undici/blob/v8.14.1/docs/docs/api/Agent.md
    date: 2026-12-09
  - id: rfc-6749
    title: "RFC 6749: The OAuth 2.0 Authorization Framework, October 2012 (section 3.2, the token endpoint; section 7, the resource server validates the token; section 10.9, ensuring endpoint authenticity; section 10.16, misuse of an access token to impersonate the resource owner)"
    url: https://www.rfc-editor.org/rfc/rfc6749.html#section-10.16
    date: 2026-12-29
  - id: rfc-6819
    title: "RFC 6819: OAuth 2.0 Threat Model and Security Considerations, January 2013 (section 4.4.2.6, token substitution in an OAuth login)"
    url: https://www.rfc-editor.org/rfc/rfc6819.html#section-4.4.2.6
    date: 2026-12-29
  - id: rfc-9068
    title: "RFC 9068: JSON Web Token (JWT) Profile for OAuth 2.0 Access Tokens, October 2021 (section 2.2, the aud and client_id claims; section 3, the resource aud names; section 6, the client must not inspect the token)"
    url: https://www.rfc-editor.org/rfc/rfc9068.html
    date: 2026-12-30
  - id: cognito-verify-jwt
    title: "Amazon Cognito developer guide, Verifying JSON web tokens (client_id in an access token, aud in an ID token; verification at each sign-in)"
    url: https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-using-tokens-verifying-a-jwt.html
    date: 2026-12-29
  - id: openid-client-5-7-1
    title: "openid-client v5.7.1 documentation, docs/README.md (client.callback's response_type check), and source, lib/client.js (callback, validateIdToken) and lib/token_set.js (claims)"
    url: https://github.com/panva/node-openid-client/blob/v5.7.1/docs/README.md
    date: 2024-11-22
  - id: cognito-access-token
    title: "Amazon Cognito developer guide, Understanding the access token (aud, client_id, scope, and verifying the signature)"
    url: https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-using-the-access-token.html
    date: 2026-12-30
  - id: openid-client-6-9-1
    title: "openid-client v6.9.1 source, src/index.ts (authorizationCodeGrant, fetchUserInfo)"
    url: https://github.com/panva/openid-client/blob/v6.9.1/src/index.ts
    date: 2026-11-20
  - id: cookie-parser-1-4-7
    title: "cookie-parser 1.4.7 source, index.js (signedCookie, signedCookies)"
    url: https://github.com/expressjs/cookie-parser/blob/1.4.7/index.js
    date: 2024-10-08
  - id: cookie-signature-1-0-6
    title: "cookie-signature 1.0.6 source, index.js (sign, unsign)"
    url: https://github.com/tj/node-cookie-signature/blob/1.0.6/index.js
    date: 2015-02-03
  - id: keycloak-26-8-4-audience
    title: "Keycloak 26.8.4 server administration documentation, con-audience.adoc (the Audience Resolve mapper in the default client scope roles)"
    url: https://github.com/keycloak/keycloak/blob/26.8.4/docs/documentation/server_admin/topics/clients/oidc/con-audience.adoc
    date: 2026-12-21
  - id: keycloak-26-8-4-realm-manager
    title: "Keycloak 26.8.4 source, RealmManager.java, setupAccountManagement"
    url: https://github.com/keycloak/keycloak/blob/26.8.4/services/src/main/java/org/keycloak/services/managers/RealmManager.java
    date: 2026-12-21
  - id: keycloak-26-8-4-audience-resolve
    title: "Keycloak 26.8.4 source, AudienceResolveProtocolMapper.java, setAudience"
    url: https://github.com/keycloak/keycloak/blob/26.8.4/services/src/main/java/org/keycloak/protocol/oidc/mappers/AudienceResolveProtocolMapper.java
    date: 2026-12-21
  - id: zitadel-claims
    title: "ZITADEL documentation, Claims (aud, the audience of the token; urn:zitadel:iam:org:project:roles)"
    url: https://zitadel.com/docs/apis/openidoauth/claims
    date: 2026-12-30
  - id: zitadel-4-23-2-auth-request
    title: "ZITADEL v4.23.2 source, internal/api/oidc/auth_request.go (audienceFromProjectID)"
    url: https://github.com/zitadel/zitadel/blob/v4.23.2/internal/api/oidc/auth_request.go
    date: 2026-12-22
  - id: openid-connect-registration
    title: "OpenID Connect Dynamic Client Registration 1.0 incorporating errata set 2 (section 2, userinfo_signed_response_alg; section 3.2, client_secret)"
    url: https://openid.net/specs/openid-connect-registration-1_0.html#RegistrationResponse
    date: 2023-12-15
  - id: rfc-7591
    title: "RFC 7591: OAuth 2.0 Dynamic Client Registration Protocol, July 2015 (section 3.2.1, client_secret; section 5, self-asserted client metadata)"
    url: https://www.rfc-editor.org/rfc/rfc7591.html
    date: 2026-12-30
  - id: singpass-jwks
    title: "Singpass developer documentation, JSON Web Key Sets (JWKS)"
    url: https://docs.developer.singpass.gov.sg/docs/technical-specifications/technical-concepts/json-web-key-sets-jwks
    date: 2026-05-28
  - id: rfc-8693
    title: "RFC 8693: OAuth 2.0 Token Exchange, January 2020 (section 2.1, the server validates the subject token)"
    url: https://www.rfc-editor.org/rfc/rfc8693.html#section-2.1
    date: 2026-12-30
  - id: oidc-rp-initiated-logout
    title: "OpenID Connect RP-Initiated Logout 1.0 (final, September 2022), section 2, id_token_hint"
    url: https://openid.net/specs/openid-connect-rpinitiated-1_0.html#RPLogout
    date: 2026-12-03
  - id: jose-verify-options
    title: "jose documentation: JWTVerifyOptions"
    url: https://github.com/panva/jose/blob/main/docs/jwt/verify/interfaces/JWTVerifyOptions.md
    date: 2026-11-26
  - id: rfc-6238
    title: "RFC 6238: TOTP, Time-Based One-Time Password Algorithm, May 2011"
    url: https://www.rfc-editor.org/rfc/rfc6238.html
    date: 2026-11-26
  - id: nist-sp-800-63b-4
    title: "NIST SP 800-63B-4: Authentication and Authenticator Management, section 3.1.2 (look-up secrets)"
    url: https://pages.nist.gov/800-63-4/sp800-63b.html
    date: 2026-12-03
  - id: owasp-mfa
    title: "OWASP Cheat Sheet Series: Multifactor Authentication Cheat Sheet"
    url: https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html
    date: 2026-12-03
  - id: otplib-security
    title: "otplib guide: Security"
    url: https://otplib.yeojz.dev/guide/security
    date: 2026-11-26
  - id: otplib-advanced
    title: "otplib guide: Advanced usage (afterTimeStep, replay protection)"
    url: https://otplib.yeojz.dev/guide/advanced-usage
    date: 2026-11-26
  - id: codeql-js-xxe
    title: "CodeQL query help: XML external entity expansion (js/xxe)"
    url: https://codeql.github.com/codeql-query-help/javascript/js-xxe/
    date: 2026-11-26
  - id: owasp-xxe
    title: "OWASP Cheat Sheet Series: XML External Entity Prevention Cheat Sheet"
    url: https://cheatsheetseries.owasp.org/cheatsheets/XML_External_Entity_Prevention_Cheat_Sheet.html
    date: 2026-11-26
  - id: libxmljs-types
    title: "libxmljs v1.0.11 source, lib/types.ts (parse options, flags, defaults)"
    url: https://github.com/libxmljs/libxmljs/blob/v1.0.11/lib/types.ts
    date: 2023-10-18
  - id: libxmljs-parse
    title: "libxmljs v1.0.11 source, lib/parse.ts (options mapped to libxml2 flags)"
    url: https://github.com/libxmljs/libxmljs/blob/v1.0.11/lib/parse.ts
    date: 2023-10-18
  - id: jsonwebtoken-verify-source
    title: "jsonwebtoken v9.0.3 source, verify.js (the signature required by key, the accepted algorithms by key type, and the nbf, exp and aud checks)"
    url: https://github.com/auth0/node-jsonwebtoken/blob/v9.0.3/verify.js
    date: 2025-12-04
  - id: jose-decode-jwt
    title: "jose documentation: decodeJwt"
    url: https://github.com/panva/jose/blob/main/docs/util/decode_jwt/functions/decodeJwt.md
    date: 2026-11-26
  - id: codeql-js-decode-jwt
    title: "CodeQL experimental query help: JWT decoded without verification (CWE-347, JavaScript)"
    url: https://github.com/github/codeql/blob/main/javascript/ql/src/experimental/Security/CWE-347/decodeJwtWithoutVerification.qhelp
    date: 2026-11-26
  - id: jwt-simple-source
    title: "jwt-simple v0.6.1 source, lib/jwt.js (decode, isPublicKey, algorithmMap), and v0.5.6 and v0.6.0 for the earlier public-key test"
    url: https://github.com/hokaccha/node-jwt-simple/blob/v0.6.1/lib/jwt.js
    date: 2026-12-03
  - id: jwt-decode-source
    title: "jwt-decode v4.0.0 source, lib/index.ts (jwtDecode)"
    url: https://github.com/auth0/jwt-decode/blob/v4.0.0/lib/index.ts
    date: 2026-12-03
  - id: codeql-js-jwt-model
    title: "CodeQL experimental JavaScript JWT model, JWT.qll, at commit 820d0a58ebf08b2ebae05f6db6295fa47846e3f2"
    url: https://github.com/github/codeql/blob/820d0a58ebf08b2ebae05f6db6295fa47846e3f2/javascript/ql/src/experimental/Security/CWE-347/JWT.qll
    date: 2026-12-03
  - id: rfc-7519
    title: "RFC 7519: JSON Web Token (JWT), May 2015"
    url: https://www.rfc-editor.org/rfc/rfc7519.html
    date: 2026-11-26
  - id: google-verify-id-token
    title: "Google for Developers: Verify the Google ID token on your server side"
    url: https://developers.google.com/identity/gsi/web/guides/verify-google-id-token
    date: 2026-11-26
  - id: github-webhook-validation
    title: "GitHub Docs: Validating webhook deliveries"
    url: https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries
    date: 2026-11-26
  - id: cloudflare-timing-attacks
    title: "Cloudflare Workers examples: Using timingSafeEqual (protect against timing attacks)"
    url: https://developers.cloudflare.com/workers/examples/protect-against-timing-attacks/
    date: 2026-04-23
  - id: mdn-array-includes
    title: "MDN Web Docs: Array.prototype.includes()"
    url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/includes
    date: 2026-12-03
  - id: mdn-array-indexof
    title: "MDN Web Docs: Array.prototype.indexOf()"
    url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/indexOf
    date: 2026-12-03
  - id: mdn-array-some
    title: "MDN Web Docs: Array.prototype.some()"
    url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/some
    date: 2026-12-03
  - id: mdn-array-find
    title: "MDN Web Docs: Array.prototype.find()"
    url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/find
    date: 2026-12-03
  - id: libxmljs2-types
    title: "libxmljs2 v0.37.0 source, index.d.ts (ParserOptions)"
    url: https://github.com/marudor/libxmljs2/blob/v0.37.0/index.d.ts
    date: 2025-06-01
  - id: libxmljs2-document
    title: "libxmljs2 v0.37.0 source, src/xml_document.cc (options mapped to libxml2 flags)"
    url: https://github.com/marudor/libxmljs2/blob/v0.37.0/src/xml_document.cc
    date: 2025-06-01
  - id: libxml2-parser-header
    title: "libxml2 v2.15.4 source, include/libxml/parser.h (xmlParserOption)"
    url: https://github.com/GNOME/libxml2/blob/v2.15.4/include/libxml/parser.h
    date: 2026-09-04
  - id: libxmljs2-vendored-libxml2
    title: "libxmljs2 v0.37.0 source, vendor/libxml (libxml2 2.9.9: parser.c, SAX2.c)"
    url: https://github.com/marudor/libxmljs2/tree/v0.37.0/vendor/libxml
    date: 2025-06-01
  - id: libxmljs-vendored-libxml2
    title: "libxmljs v1.0.11 source, vendor (libxml2 2.9.12 at 22f1521: parser.c, SAX2.c; libxml2.config: xmlversion.h)"
    url: https://github.com/libxmljs/libxmljs/tree/v1.0.11/vendor
    date: 2023-10-18
  - id: node-http2-v24
    title: "Node.js v24.24.0 documentation, doc/api/http2.md (http2.connect accepts tls.connect options; http2.createSecureServer accepts tls.createServer options)"
    url: https://github.com/nodejs/node/blob/v24.24.0/doc/api/http2.md
    date: 2026-12-11
  - id: node-secure-context-source-v24
    title: "Node.js v24.24.0 source, lib/internal/tls/secure-context.js (ecdhCurve defaults to tls.DEFAULT_ECDH_CURVE or 'auto')"
    url: https://github.com/nodejs/node/blob/v24.24.0/lib/internal/tls/secure-context.js
    date: 2026-12-11
  - id: node-crypto-context-source-v24
    title: "Node.js v24.24.0 source, src/crypto/crypto_context.cc (SecureContext::SetECDHCurve calls SSL_CTX_set1_curves_list for any value but 'auto'; SecureContext::Init maps secureProtocol to a minimum and maximum version, and SetMaxProto sets maxVersion, both through SSL_CTX_set_max_proto_version)"
    url: https://github.com/nodejs/node/blob/v24.24.0/src/crypto/crypto_context.cc
    date: 2026-12-11
  - id: node-bundled-openssl-version-v24
    title: "Node.js v24.24.0 source, deps/openssl/openssl/VERSION.dat (the bundled OpenSSL is 3.5.10)"
    url: https://github.com/nodejs/node/blob/v24.24.0/deps/openssl/openssl/VERSION.dat
    date: 2026-12-11
  - id: node-changelog-v24
    title: "Node.js changelog for 24.x at v24.24.0, Version 24.5.0 of 2025-07-31 (distributed with OpenSSL 3.5.1)"
    url: https://github.com/nodejs/node/blob/v24.24.0/doc/changelogs/CHANGELOG_V24.md
    date: 2026-12-11
  - id: node-changelog-v22
    title: "Node.js changelog for 22.x at v22.20.0, Version 22.20.0 of 2025-09-24 (bundles OpenSSL 3.5.2; third-party builds linking an external OpenSSL unaffected)"
    url: https://github.com/nodejs/node/blob/v22.20.0/doc/changelogs/CHANGELOG_V22.md
    date: 2026-12-11
  - id: openssl-t1-lib-source
    title: "OpenSSL source at tag openssl-3.5.10, ssl/t1_lib.c (TLS_DEFAULT_GROUP_LIST; tls_valid_group refuses a group whose minimum version exceeds the maximum)"
    url: https://github.com/openssl/openssl/blob/openssl-3.5.10/ssl/t1_lib.c
    date: 2026-12-11
  - id: openssl-capabilities-source
    title: "OpenSSL source at tag openssl-3.5.10, providers/common/capabilities.c (the ML-KEM TLS groups, TLS 1.3 and later only)"
    url: https://github.com/openssl/openssl/blob/openssl-3.5.10/providers/common/capabilities.c
    date: 2026-12-11
  - id: openssl-set1-curves-man
    title: "OpenSSL documentation at tag openssl-3.5.10, doc/man3/SSL_CTX_set1_curves.pod (group list syntax)"
    url: https://github.com/openssl/openssl/blob/openssl-3.5.10/doc/man3/SSL_CTX_set1_curves.pod
    date: 2026-12-11
  - id: got-https-v16
    title: "got v16.3.1 documentation, documentation/5-https.md (the https option passes ecdhCurve to the TLS context)"
    url: https://github.com/sindresorhus/got/blob/v16.3.1/documentation/5-https.md
    date: 2026-12-11
  - id: nist-ir-8547
    title: "NIST IR 8547: Transition to Post-Quantum Cryptography Standards, final, October 2026 (sections 1, 3.1.2, 3.2, 3.2.1, 3.2.2, 4.1.1 and 4.1.2, Tables 2, 4 and 5)"
    url: https://doi.org/10.6028/NIST.IR.8547
    date: 2026-12-11
  - id: nist-ir-8547-draft
    title: "NIST IR 8547, initial public draft, November 2024 (Tables 2 and 4, dates by security strength)"
    url: https://nvlpubs.nist.gov/nistpubs/ir/2024/NIST.IR.8547.ipd.pdf
    date: 2024-11-12
  - id: node-crypto-v24
    title: "Node.js v24.24.0 documentation, doc/api/crypto.md (OpenSSL options: SSL_OP_NO_TLSv1_3 turns off TLS 1.3; crypto.verify: verifies a signature for the data with the given key, returning true or false; createSecretKey, generateKeyPair, sign, diffieHellman, publicEncrypt, privateEncrypt and encapsulate, by key type)"
    url: https://github.com/nodejs/node/blob/v24.24.0/doc/api/crypto.md
    date: 2026-12-11
  - id: rfc-8446
    title: "RFC 8446: The Transport Layer Security (TLS) Protocol Version 1.3, August 2018 (section 1.2, major differences from TLS 1.2)"
    url: https://www.rfc-editor.org/rfc/rfc8446#section-1.2
    date: 2026-12-11
  - id: node-webcrypto-v24
    title: "Node.js v24.24.0 documentation, doc/api/webcrypto.md (subtle.verify: HMAC, RSASSA-PKCS1-v1_5, RSA-PSS, ECDSA, Ed25519 and others, fulfilling with true or false; sign, generateKey, deriveBits and encrypt, by algorithm)"
    url: https://github.com/nodejs/node/blob/v24.24.0/doc/api/webcrypto.md
    date: 2026-12-11
  - id: github-code-search-tls-max-version
    title: "GitHub code search for maxVersion: 'TLSv1.2' in TypeScript, read by the matched fragments, best match first"
    url: https://github.com/search?q=%22maxVersion%3A+%27TLSv1.2%27%22+language%3ATypeScript&type=code
    date: 2026-12-11
  - id: jsonwebtoken-sign-source
    title: "jsonwebtoken v9.0.3 source, sign.js (SUPPORTED_ALGS and the HS256 default)"
    url: https://github.com/auth0/node-jsonwebtoken/blob/v9.0.3/sign.js
    date: 2025-12-04
  - id: jose-6-3-1-jws-algorithms
    title: "jose v6.3.1 source, src/lib/jws_algorithms.ts (signature algorithms, ML-DSA included)"
    url: https://github.com/panva/jose/blob/v6.3.1/src/lib/jws_algorithms.ts
    date: 2026-12-08
  - id: jose-6-3-1-jwe-algorithms
    title: "jose v6.3.1 source, src/lib/jwe_algorithms.ts (ECDH-ES and RSA-OAEP key management)"
    url: https://github.com/panva/jose/blob/v6.3.1/src/lib/jwe_algorithms.ts
    date: 2026-12-08
  - id: jose-6-3-1-generate-key-pair
    title: "jose v6.3.1 source, src/key/generate_key_pair.ts (generateKeyPair)"
    url: https://github.com/panva/jose/blob/v6.3.1/src/key/generate_key_pair.ts
    date: 2026-12-08
  - id: jose-6-3-1-remote-jwks
    title: "jose v6.3.1 source, src/jwks/remote.ts (createRemoteJWKSet)"
    url: https://github.com/panva/jose/blob/v6.3.1/src/jwks/remote.ts
    date: 2026-12-08
  - id: tweetnacl-1-0-3-readme
    title: "tweetnacl 1.0.3 README (nacl.box, nacl.sign and their key pairs)"
    url: https://github.com/dchest/tweetnacl-js/blob/1.0.3/README.md
    date: 2020-02-10
  - id: noble-curves-2-5-2-readme
    title: "@noble/curves 2.5.2 README (keygen, sign, verify, getSharedSecret)"
    url: https://github.com/paulmillr/noble-curves/blob/2.5.2/README.md
    date: 2026-12-22
  - id: typescript-public-key-use-sample
    title: "Eleven public TypeScript repositories read by hand, firebase/firebase-admin-node e8a49702, harness/mcp-server 3c8e2ce1, BrightSec/brokencrystals fb70bc57, WebThingsIO/gateway cec41bc3, cloudflare/wildebeest b056670a, matrix-org/matrix-appservice-irc d3edeaa8, cofacts/rumors-api f7db6e8e, workos/authkit-remix c3f883df, deeplay-io/verdaccio-openid-connect bf993a1f, streamr-dev/network 92b024f8 and opengovsg/FormSG 27defda3"
    url: https://github.com/cloudflare/wildebeest/tree/b056670a7204bc4d852c8a0cda9a3c9e39f8a0e1
    date: 2026-12-29
  - id: rfc-7662
    title: "RFC 7662: OAuth 2.0 Token Introspection, October 2015 (section 2.2, active and client_id)"
    url: https://www.rfc-editor.org/rfc/rfc7662.html#section-2.2
    date: 2026-12-30
  - id: rfc-9700
    title: "RFC 9700: Best Current Practice for OAuth 2.0 Security, January 2025 (section 4.6, access token injection)"
    url: https://www.rfc-editor.org/rfc/rfc9700.html#section-4.6
    date: 2026-12-30
  - id: google-token-types
    title: "Google Cloud documentation, Token types (user access tokens, and the aud and azp the tokeninfo endpoint returns)"
    url: https://docs.cloud.google.com/docs/authentication/token-types
    date: 2026-12-29
  - id: google-oauth2-v2-discovery
    title: "Google OAuth2 API v2 discovery document, revision 20200213 (Tokeninfo's audience and issued_to; Userinfo)"
    url: https://www.googleapis.com/discovery/v1/apis/oauth2/v2/rest
    date: 2026-12-30
  - id: google-openid-connect
    title: "Google for Developers, OpenID Connect (the sub claim; validating an ID token)"
    url: https://developers.google.com/identity/openid-connect/openid-connect
    date: 2026-11-19
  - id: google-openid-configuration
    title: "Google's OpenID provider configuration document (subject_types_supported)"
    url: https://accounts.google.com/.well-known/openid-configuration
    date: 2026-12-30
  - id: facebook-login-security
    title: "Meta for Developers, Facebook Login security (Token Hijacking)"
    url: https://developers.facebook.com/documentation/facebook-login/security.md
    date: 2026-12-30
  - id: facebook-debug-token
    title: "Meta for Developers, Graph API v27.0 reference, debug_token (app_id, is_valid)"
    url: https://developers.facebook.com/docs/graph-api/reference/debug_token
    date: 2026-12-30
  - id: facebook-user
    title: "Meta for Developers, Graph API v27.0 reference, User (id)"
    url: https://developers.facebook.com/docs/graph-api/reference/user/
    date: 2026-12-30
  - id: facebook-secure-requests
    title: "Meta for Developers, Graph API, Secure Graph API Calls (appsecret_proof)"
    url: https://developers.facebook.com/docs/graph-api/guides/secure-requests
    date: 2026-12-30
  - id: kakao-login-rest-api
    title: "Kakao Developers, Kakao Login REST API (Retrieve access token information, app_id)"
    url: https://developers.kakao.com/docs/en/kakaologin/rest-api
    date: 2026-12-30
  - id: kakao-login-common
    title: "Kakao Developers, Kakao Login, Understanding, in Korean (the user number, unique to each app)"
    url: https://developers.kakao.com/docs/ko/kakaologin/common
    date: 2026-12-30
  - id: naver-profile-api
    title: "NAVER Developers, member profile API, in Korean (the id, unique to each application)"
    url: https://developers.naver.com/docs/login/profile/profile.md
    date: 2026-12-30
  - id: line-secure-login
    title: "LINE Developers, Secure login process (verifying an access token's channel)"
    url: https://developers.line.biz/en/docs/line-login/secure-login-process/
    date: 2026-03-30
  - id: line-user-ids
    title: "LINE Developers, Get user IDs (one user ID per provider)"
    url: https://developers.line.biz/en/docs/messaging-api/getting-user-ids/
    date: 2026-08-27
  - id: discord-oauth2
    title: "Discord Developer Documentation, OAuth2 (Get Current Authorization Information)"
    url: https://docs.discord.com/developers/topics/oauth2
    date: 2026-12-23
  - id: twitch-validate
    title: "Twitch Developers, Validating Tokens (client_id)"
    url: https://dev.twitch.tv/docs/authentication/validate-tokens/
    date: 2026-12-30
  - id: twitch-oidc
    title: "Twitch Developers, OIDC guide (the UserInfo endpoint's aud)"
    url: https://dev.twitch.tv/docs/authentication/getting-tokens-oidc/
    date: 2026-12-30
  - id: twitch-api-users
    title: "Twitch Developers, API reference, Users (the Client-Id header must match the access token's client)"
    url: https://dev.twitch.tv/docs/api/reference/users/
    date: 2026-12-30
  - id: github-check-token
    title: "GitHub REST API, OAuth authorizations (Check a token)"
    url: https://docs.github.com/en/rest/apps/oauth-applications
    date: 2026-12-30
  - id: go-github-v94-0-0-authorizations
    title: "go-github v94.0.0 source, github/authorizations.go (AuthorizationsService.Check)"
    url: https://github.com/google/go-github/blob/v94.0.0/github/authorizations.go
    date: 2026-12-23
  - id: github-user-ids
    title: "GitHub Docs, Best practices for creating an OAuth app (the durable user id)"
    url: https://docs.github.com/en/apps/oauth-apps/building-oauth-apps/best-practices-for-creating-an-oauth-app
    date: 2026-12-30
  - id: entra-id-token-claims
    title: "Microsoft identity platform, ID token claims reference (sub and oid)"
    url: https://learn.microsoft.com/en-us/entra/identity-platform/id-token-claims-reference
    date: 2026-12-05
  - id: entra-userinfo
    title: "Microsoft identity platform, UserInfo endpoint (the claims it returns)"
    url: https://learn.microsoft.com/en-us/entra/identity-platform/userinfo
    date: 2026-12-05
  - id: open-webui-advisory
    title: "GitHub advisory GHSA-rq84-p6rr-vf89, CVE-2026-70482 (Open WebUI)"
    url: https://github.com/advisories/GHSA-rq84-p6rr-vf89
    date: 2026-08-04
  - id: gauzy-advisory
    title: "Repository advisory GHSA-58x4-7mw9-gmqg (Gauzy)"
    url: https://github.com/ever-co/gauzy/security/advisories/GHSA-58x4-7mw9-gmqg
    date: 2026-09-26
  - id: social-core-advisory
    title: "Repository advisory GHSA-x5pv-rhr4-f8h7 (social-core, GitHub backend)"
    url: https://github.com/python-social-auth/social-core/security/advisories/GHSA-x5pv-rhr4-f8h7
    date: 2026-12-10
  - id: parse-server-app-ids-advisory
    title: "GitHub advisory GHSA-r657-33vp-gp22, CVE-2022-39231 (parse-server, Facebook and Spotify app ids)"
    url: https://github.com/advisories/GHSA-r657-33vp-gp22
    date: 2022-09-21
  - id: openid-client-5-7-1-userinfo
    title: "openid-client v5.7.1 source, lib/client.js (userinfo)"
    url: https://github.com/panva/openid-client/blob/v5.7.1/lib/client.js
    date: 2024-11-22
  - id: oauth4webapi-3-8-9
    title: "oauth4webapi v3.8.9 source, src/index.ts (processUserInfoResponse)"
    url: https://github.com/panva/oauth4webapi/blob/v3.8.9/src/index.ts
    date: 2026-11-20
  - id: google-auth-library-11-4-1
    title: "google-auth-library v11.4.1 source, src/auth/oauth2client.ts (getTokenInfo, verifyIdToken)"
    url: https://github.com/googleapis/google-cloud-node/blob/google-auth-library-v11.4.1/core/packages/google-auth-library-nodejs/src/auth/oauth2client.ts
    date: 2026-12-14
  - id: google-auth-library-11-4-0
    title: "google-auth-library v11.4.0 source, src/auth/oauth2client.ts (verifyIdToken)"
    url: https://github.com/googleapis/google-cloud-node/blob/google-auth-library-v11.4.0/core/packages/google-auth-library-nodejs/src/auth/oauth2client.ts
    date: 2026-12-07
  - id: googleapis-191-0-0-oauth2
    title: "googleapis v191.0.0 source, src/apis/oauth2/v2.ts (Schema$Tokeninfo, Resource$Userinfo)"
    url: https://github.com/googleapis/google-api-nodejs-client/blob/googleapis-v191.0.0/src/apis/oauth2/v2.ts
    date: 2026-12-03
  - id: octokit-oauth-app-8-0-4
    title: "@octokit/oauth-app v8.0.4 source, src/methods/check-token.ts"
    url: https://github.com/octokit/oauth-app.js/blob/v8.0.4/src/methods/check-token.ts
    date: 2026-08-02
  - id: aws-jwt-verify-5-2-1
    title: "aws-jwt-verify v5.2.1 source, src/jwt-verifier.ts (verify, verifySync, getVerifyParameters)"
    url: https://github.com/awslabs/aws-jwt-verify/blob/v5.2.1/src/jwt-verifier.ts
    date: 2026-06-05
  - id: next-15-1-0-command
    title: "Next.js v15.1.0 source, packages/next/src/bin/next.ts (NODE_ENV default)"
    url: https://github.com/vercel/next.js/blob/v15.1.0/packages/next/src/bin/next.ts
    date: 2024-12-10
  - id: nitro-2-10-4-build-env
    title: "Nitro v2.10.4 source, src/rollup/config.ts (build-time environment variables)"
    url: https://github.com/nitrojs/nitro/blob/v2.10.4/src/rollup/config.ts
    date: 2024-11-08
  - id: next-15-1-0-define-env
    title: "Next.js v15.1.0 source, packages/next/src/build/webpack/plugins/define-env-plugin.ts (process.env.NODE_ENV)"
    url: https://github.com/vercel/next.js/blob/v15.1.0/packages/next/src/build/webpack/plugins/define-env-plugin.ts
    date: 2024-12-10
  - id: cookie-session-2-1-1
    title: "cookie-session v2.1.1, README.md (session data kept on the client in a cookie)"
    url: https://github.com/expressjs/cookie-session/blob/v2.1.1/README.md
    date: 2025-07-17
  - id: express-session-1-18-2
    title: "express-session v1.18.2, README.md (session data stored server-side)"
    url: https://github.com/expressjs/session/blob/v1.18.2/README.md
    date: 2025-07-17
  - id: rfc-7515
    title: "RFC 7515: JSON Web Signature (section 4.1.6, the x5c header)"
    url: https://www.rfc-editor.org/rfc/rfc7515.html
    date: 2015-05-15
  - id: rfc-9449
    title: "RFC 9449: OAuth 2.0 Demonstrating Proof of Possession (DPoP), September 2023"
    url: https://www.rfc-editor.org/rfc/rfc9449.html
    date: 2026-12-09
  - id: cognito-initiate-auth
    title: "Amazon Cognito user pools API reference, InitiateAuth (AuthenticationResult)"
    url: https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_InitiateAuth.html
    date: 2026-12-30
  - id: firebase-auth-rest
    title: "Firebase Auth REST API (sign in with email and password; exchange a refresh token for an ID token)"
    url: https://firebase.google.com/docs/reference/rest/auth
    date: 2026-12-18
  - id: supabase-js-2-121-0-auth
    title: "supabase-js v2.121.0 source, packages/core/auth-js/src/GoTrueClient.ts (signInWithPassword, getSession, getUser, getClaims)"
    url: https://github.com/supabase/supabase-js/blob/v2.121.0/packages/core/auth-js/src/GoTrueClient.ts
    date: 2026-12-21
  - id: aws-sdk-endpoints
    title: "AWS SDKs and Tools reference guide, Service-specific endpoints (AWS_ENDPOINT_URL, endpoint_url)"
    url: https://docs.aws.amazon.com/sdkref/latest/guide/feature-ss-endpoints.html
    date: 2026-12-30
  - id: openid-client-3-0-0-token-set
    title: "openid-client v3.0.0 source, lib/token_set.js (TokenSet.claims)"
    url: https://github.com/panva/openid-client/blob/v3.0.0/lib/token_set.js
    date: 2019-05-11
  - id: openid-client-2-5-0-token-set
    title: "openid-client v2.5.0 source, lib/token_set.js (the claims getter)"
    url: https://github.com/panva/openid-client/blob/v2.5.0/lib/token_set.js
    date: 2019-04-29
  - id: nestjs-jwt-11-0-0-service
    title: "@nestjs/jwt 11.0.0 source, lib/jwt.service.ts (JwtService.decode)"
    url: https://github.com/nestjs/jwt/blob/11.0.0/lib/jwt.service.ts
    date: 2025-01-17
  - id: jose-6-3-1-embedded-jwk
    title: "jose v6.3.1 source, src/jwk/embedded.ts (EmbeddedJWK)"
    url: https://github.com/panva/jose/blob/v6.3.1/src/jwk/embedded.ts
    date: 2026-12-08
  - id: openid4vci-1-0
    title: "OpenID for Verifiable Credential Issuance 1.0 (8.2, Credential Request; Appendix F.1, the jwt proof type)"
    url: https://openid.net/specs/openid-4-verifiable-credential-issuance-1_0.html
    date: 2025-09-16
  - id: cvss-3-1-user-guide
    title: "FIRST: Common Vulnerability Scoring System v3.1 User Guide (2.3.3, Assume Vulnerable Configurations)"
    url: https://www.first.org/cvss/v3-1/user-guide
    date: 2026-12-31
  - id: ghsa-r642-gv9p-2wjj
    title: "GHSA-r642-gv9p-2wjj (CVE-2022-29165): Argo CD will trust invalid JWT claims if anonymous access is enabled"
    url: https://github.com/argoproj/argo-cd/security/advisories/GHSA-r642-gv9p-2wjj
    date: 2022-05-18
  - id: ghsa-q926-c743-49qj
    title: "GHSA-q926-c743-49qj: Centrifugo's InsecureSkipTokenSignatureVerify flag silently disables JWT verification"
    url: https://github.com/centrifugal/centrifugo/security/advisories/GHSA-q926-c743-49qj
    date: 2026-03-12
  - id: aws-jwt-verify-5-2-1-cognito
    title: "aws-jwt-verify v5.2.1 source, src/cognito-verifier.ts (CognitoVerifyProperties.clientId, validateCognitoJwtFields)"
    url: https://github.com/awslabs/aws-jwt-verify/blob/v5.2.1/src/cognito-verifier.ts
    date: 2026-06-05
  - id: aws-jwt-verify-4-0-1-jwt-rsa
    title: "aws-jwt-verify v4.0.1 source, src/jwt-rsa.ts (JwtRsaVerifier)"
    url: https://github.com/awslabs/aws-jwt-verify/blob/v4.0.1/src/jwt-rsa.ts
    date: 2024-02-12
  - id: nestjs-jwt-11-0-2-service
    title: "@nestjs/jwt 11.0.2 source, lib/jwt.service.ts (verify, verifyAsync, mergeJwtOptions, getSecretKey)"
    url: https://github.com/nestjs/jwt/blob/11.0.2/lib/jwt.service.ts
    date: 2025-12-05
  - id: nestjs-jwt-10-2-0-service
    title: "@nestjs/jwt 10.2.0 source, lib/jwt.service.ts (verify, verifyAsync, mergeJwtOptions, getSecretKey)"
    url: https://github.com/nestjs/jwt/blob/10.2.0/lib/jwt.service.ts
    date: 2023-11-09
  - id: nestjs-jwt-12-0-6-service
    title: "@nestjs/jwt 12.0.6 source, lib/jwt.service.ts (mergeJwtOptions, getSecretKey)"
    url: https://github.com/nestjs/jwt/blob/12.0.6/lib/jwt.service.ts
    date: 2026-12-22
  - id: passport-jwt-4-0-1-strategy
    title: "passport-jwt v4.0.1 source, lib/strategy.js (JwtStrategy's verify options, authenticate)"
    url: https://github.com/mikenicholson/passport-jwt/blob/v4.0.1/lib/strategy.js
    date: 2022-12-24
  - id: passport-jwt-4-0-2-strategy
    title: "passport-jwt v4.0.2 source, lib/strategy.js (JwtStrategy's verify options)"
    url: https://github.com/mikenicholson/passport-jwt/blob/v4.0.2/lib/strategy.js
    date: 2026-12-31
  - id: nestjs-passport-11-0-5-strategy
    title: "@nestjs/passport 11.0.5 source, lib/passport/passport.strategy.ts (PassportStrategy)"
    url: https://github.com/nestjs/passport/blob/11.0.5/lib/passport/passport.strategy.ts
    date: 2025-01-23
  - id: nestjs-passport-11-0-5-auth-guard
    title: "@nestjs/passport 11.0.5 source, lib/auth.guard.ts (AuthGuard, handleRequest)"
    url: https://github.com/nestjs/passport/blob/11.0.5/lib/auth.guard.ts
    date: 2025-01-23
  - id: passport-0-7-0-authenticate
    title: "passport v0.7.0 source, lib/middleware/authenticate.js (allFailed)"
    url: https://github.com/jaredhanson/passport/blob/v0.7.0/lib/middleware/authenticate.js
    date: 2023-11-27
  - id: jsonwebtoken-8-5-1-verify-source
    title: "jsonwebtoken v8.5.1 source, verify.js (the unsigned-token branches and the signature check)"
    url: https://github.com/auth0/node-jsonwebtoken/blob/v8.5.1/verify.js
    date: 2019-03-18
  - id: jsonwebtoken-token-expired-error-source
    title: "jsonwebtoken v9.0.3 source, lib/TokenExpiredError.js"
    url: https://github.com/auth0/node-jsonwebtoken/blob/v9.0.3/lib/TokenExpiredError.js
    date: 2025-12-04
  - id: jwa-2-0-2-source
    title: "jwa v2.0.2 source, index.js (createNoneVerifier)"
    url: https://github.com/auth0/node-jwa/blob/v2.0.2/index.js
    date: 2026-12-21
  - id: jose-6-3-1-jwt-verify
    title: "jose v6.3.1 source, src/jwt/verify.ts (jwtVerify)"
    url: https://github.com/panva/jose/blob/v6.3.1/src/jwt/verify.ts
    date: 2026-12-08
  - id: jose-6-3-1-compact-verify
    title: "jose v6.3.1 source, src/jws/compact/verify.ts (compactVerify)"
    url: https://github.com/panva/jose/blob/v6.3.1/src/jws/compact/verify.ts
    date: 2026-12-08
  - id: jose-6-3-1-claims-set
    title: "jose v6.3.1 source, src/lib/jwt_claims_set.ts (validateClaimsSet)"
    url: https://github.com/panva/jose/blob/v6.3.1/src/lib/jwt_claims_set.ts
    date: 2026-12-08
  - id: jose-6-3-1-errors
    title: "jose v6.3.1 source, src/util/errors.ts (JWTExpired, JWTClaimValidationFailed)"
    url: https://github.com/panva/jose/blob/v6.3.1/src/util/errors.ts
    date: 2026-12-08
  - id: jose-5-4-0-errors
    title: "jose v5.4.0 source, src/util/errors.ts (JWTExpired's payload), and v5.3.0 for the error without it"
    url: https://github.com/panva/jose/blob/v5.4.0/src/util/errors.ts
    date: 2024-06-03
  - id: jose-6-3-1-unsecured
    title: "jose v6.3.1 source, src/jwt/unsecured.ts (UnsecuredJWT.decode)"
    url: https://github.com/panva/jose/blob/v6.3.1/src/jwt/unsecured.ts
    date: 2026-12-08
  - id: jose-6-3-1-jws-verify
    title: "jose v6.3.1 source, src/lib/jws_verify.ts (verifySignature, verifyCompact)"
    url: https://github.com/panva/jose/blob/v6.3.1/src/lib/jws_verify.ts
    date: 2026-12-08
  - id: jose-6-3-1-key
    title: "jose v6.3.1 source, src/lib/key.ts (prepareKey, checkCryptoKey)"
    url: https://github.com/panva/jose/blob/v6.3.1/src/lib/key.ts
    date: 2026-12-08
  - id: aws-jwt-verify-5-2-1-jwt
    title: "aws-jwt-verify v5.2.1 source, src/jwt.ts (validateJwtFields, the scope check)"
    url: https://github.com/awslabs/aws-jwt-verify/blob/v5.2.1/src/jwt.ts
    date: 2026-06-05
  - id: aws-jwt-verify-5-2-1-readme
    title: "aws-jwt-verify v5.2.1 README (CognitoJwtVerifier's parameters, Checking scope)"
    url: https://github.com/awslabs/aws-jwt-verify/blob/v5.2.1/README.md
    date: 2026-06-05
  - id: cognito-resource-servers
    title: "Amazon Cognito developer guide, Scopes, M2M, and resource servers (custom scopes and the app clients they are associated with)"
    url: https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-define-resource-servers.html
    date: 2026-12-31
  - id: cognito-token-endpoint
    title: "Amazon Cognito developer guide, The token endpoint (the scope parameter)"
    url: https://docs.aws.amazon.com/cognito/latest/developerguide/token-endpoint.html
    date: 2026-12-31
  - id: cognito-create-user-pool-client
    title: "Amazon Cognito user pools API reference, CreateUserPoolClient (AllowedOAuthScopes)"
    url: https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_CreateUserPoolClient.html
    date: 2026-12-31
  - id: cognito-pre-token-generation
    title: "Amazon Cognito developer guide, Pre token generation Lambda trigger (Claims and scopes reference, scopesToAdd)"
    url: https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-pre-token-generation.html
    date: 2026-12-31
  - id: supabase-jwts
    title: "Supabase documentation, JSON Web Token (the iss claim; verifying a token against the project's key set)"
    url: https://supabase.com/docs/guides/auth/jwts
    date: 2026-11-24
  - id: supabase-signing-keys
    title: "Supabase documentation, JWT Signing Keys (the project's key set; importing a private key)"
    url: https://supabase.com/docs/guides/auth/signing-keys
    date: 2026-12-23
  - id: supabase-jwt-fields
    title: "Supabase documentation, JWT Claims Reference (the aud and iss values)"
    url: https://supabase.com/docs/guides/auth/jwt-fields
    date: 2025-07-14
  - id: supabase-oauth-server
    title: "Supabase documentation, OAuth 2.1 Server (a project as an identity provider; dynamic client registration)"
    url: https://supabase.com/docs/guides/auth/oauth-server
    date: 2026-11-18
  - id: supabase-oauth-token-security
    title: "Supabase documentation, Token Security and Row Level Security (an OAuth client's access token, its aud and client_id)"
    url: https://supabase.com/docs/guides/auth/oauth-server/token-security
    date: 2026-12-02
  - id: supabase-auth-2-201-0-tokens
    title: "Supabase Auth v2.201.0 source, internal/tokens/service.go (GenerateAccessToken, GenerateIDToken, SignJWT)"
    url: https://github.com/supabase/auth/blob/v2.201.0/internal/tokens/service.go
    date: 2026-12-29
  - id: supabase-auth-2-201-0-auth
    title: "Supabase Auth v2.201.0 source, internal/api/auth.go (authenticateBearerToken, parseJWTClaims, maybeLoadUserOrSession)"
    url: https://github.com/supabase/auth/blob/v2.201.0/internal/api/auth.go
    date: 2026-12-29
  - id: supabase-auth-2-201-0-api
    title: "Supabase Auth v2.201.0 source, internal/api/api.go (the routes of /user, and what authenticates each)"
    url: https://github.com/supabase/auth/blob/v2.201.0/internal/api/api.go
    date: 2026-12-29
  - id: clerk-signing-keys
    title: "Clerk documentation, Signing keys and key rotation (each instance's own keys)"
    url: https://clerk.com/docs/guides/sessions/signing-keys
    date: 2026-12-18
  - id: clerk-manual-jwt
    title: "Clerk documentation, Manual JWT verification (the instance's public key; the azp step)"
    url: https://clerk.com/docs/guides/sessions/manual-jwt-verification
    date: 2026-12-18
  - id: clerk-session-tokens
    title: "Clerk documentation, Session tokens (the azp and iss claims)"
    url: https://clerk.com/docs/guides/sessions/session-tokens
    date: 2026-12-18
  - id: clerk-backend-3-41-0-verify
    title: "@clerk/backend 3.41.0 source (985ed9be), tokens/verify.ts (verifyToken); jwt/assertions.ts (the aud and azp checks) and tokens/jwtCategories.ts read beside it"
    url: https://github.com/clerk/javascript/blob/985ed9be05fb3d105bce9fd33563139ee0a60328/packages/backend/src/tokens/verify.ts
    date: 2026-12-18
  - id: clerk-single-sign-on
    title: "Clerk documentation, Use OAuth for Single Sign-On (Clerk as an identity provider; the ID token's key)"
    url: https://clerk.com/docs/guides/configure/auth-strategies/oauth/single-sign-on
    date: 2026-12-18
  - id: clerk-oauth-applications
    title: "Clerk documentation, How Clerk implements OAuth (dynamic client registration; access token format)"
    url: https://clerk.com/docs/guides/configure/auth-strategies/oauth/how-clerk-implements-oauth
    date: 2026-12-18
  - id: clerk-verify-oauth-tokens
    title: "Clerk documentation, Verify OAuth tokens (the instance's public key; the typ and aud checks)"
    url: https://clerk.com/docs/guides/configure/auth-strategies/oauth/verify-oauth-tokens
    date: 2026-12-18
  - id: clerk-backend-3-41-0-oauth-token
    title: "@clerk/backend 3.41.0 source (985ed9be), api/resources/IdPOAuthAccessToken.ts (fromJwtPayload, client_id)"
    url: https://github.com/clerk/javascript/blob/985ed9be05fb3d105bce9fd33563139ee0a60328/packages/backend/src/api/resources/IdPOAuthAccessToken.ts
    date: 2026-12-18
  - id: firebase-verify-id-tokens
    title: "Firebase documentation, Verify ID Tokens (the public keys, aud and iss of an ID token)"
    url: https://firebase.google.com/docs/auth/admin/verify-id-tokens
    date: 2026-12-18
  - id: cognito-app-clients
    title: "Amazon Cognito developer guide, Application-specific settings with app clients (several app clients in one user pool)"
    url: https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-client-apps.html
    date: 2026-12-31
  - id: auth0-json-web-key-sets
    title: "Auth0 documentation, JSON Web Key Sets (one key set for each tenant)"
    url: https://auth0.com/docs/secure/tokens/json-web-tokens/json-web-key-sets
    date: 2026-11-12
  - id: keycloak-26-8-4-realm-keys
    title: "Keycloak 26.8.4 server administration documentation, keys.adoc (Configuring realm keys)"
    url: https://github.com/keycloak/keycloak/blob/26.8.4/docs/documentation/server_admin/topics/realms/keys.adoc
    date: 2026-12-21
  - id: keycloak-26-8-4-concepts
    title: "Keycloak 26.8.4 server administration documentation, concepts.adoc (realms and clients)"
    url: https://github.com/keycloak/keycloak/blob/26.8.4/docs/documentation/server_admin/topics/overview/concepts.adoc
    date: 2026-12-21
  - id: entra-access-tokens
    title: "Microsoft identity platform, Access tokens (validating aud; the tenant-independent key endpoint)"
    url: https://learn.microsoft.com/en-us/entra/identity-platform/access-tokens
    date: 2026-12-17
  - id: entra-key-rollover
    title: "Microsoft identity platform, Signing key rollover (a key common across tenants)"
    url: https://learn.microsoft.com/en-us/entra/identity-platform/signing-key-rollover
    date: 2026-12-05
  - id: supabase-user-data
    title: "Supabase documentation, User Management (who can write user_metadata and app_metadata)"
    url: https://supabase.com/docs/guides/auth/managing-user-data
    date: 2026-12-02
  - id: supabase-auth-2-201-0-user
    title: "Supabase Auth v2.201.0 source, internal/api/user.go (UserGet; UserUpdate, and its refusal of app_metadata); helpers.go (requestAud) read beside it"
    url: https://github.com/supabase/auth/blob/v2.201.0/internal/api/user.go
    date: 2026-12-29
  - id: clerk-user-metadata
    title: "Clerk documentation, Extend User objects with metadata (public, private and unsafe metadata)"
    url: https://clerk.com/docs/guides/users/extending
    date: 2026-12-18
  - id: auth0-user-metadata
    title: "Auth0 documentation, Understand How Metadata Works in User Profiles (user_metadata and app_metadata)"
    url: https://auth0.com/docs/manage-users/user-accounts/metadata
    date: 2026-10-02
  - id: oidc-back-channel-logout
    title: "OpenID Connect Back-Channel Logout 1.0 incorporating errata set 1, sections 2.4 (Logout Token), 2.6 (Logout Token Validation), 2.7 (Back-Channel Logout Actions) and 4 (Security Considerations)"
    url: https://openid.net/specs/openid-connect-backchannel-1_0.html#LogoutToken
    date: 2023-12-15
  - id: saml-2-0-profiles
    title: "Profiles for the OASIS Security Assertion Markup Language (SAML) V2.0, sections 4.4.3.1, 4.4.3.3 and 4.4.4.1 (LogoutRequest)"
    url: https://docs.oasis-open.org/security/saml/v2.0/saml-profiles-2.0-os.pdf
    date: 2005-03-15
  - id: yandex-user-information
    title: "Yandex ID documentation, Exchanging the token for information about the user (format, jwt_secret; client_id in the standard response)"
    url: https://yandex.com/dev/id/doc/en/user-information#request-params
    date: 2027-01-01
  - id: graph-list-memberof
    title: "Microsoft Graph v1.0, List a user's direct memberships (GET /me/memberOf)"
    url: https://learn.microsoft.com/en-us/graph/api/user-list-memberof?view=graph-rest-1.0
    date: 2025-07-23
  - id: zitadel-58fb60c8-userinfo
    title: "ZITADEL source at 58fb60c8, internal/api/oidc/userinfo.go (setUserInfoRoleClaims, prepareRoles, assertRoles)"
    url: https://github.com/zitadel/zitadel/blob/58fb60c800e740100f22638ece630eafe2872ad7/internal/api/oidc/userinfo.go
    date: 2026-12-30
  - id: github-rest-getting-started
    title: "GitHub Docs, Getting started with the REST API (About the response code and headers, sample response)"
    url: https://docs.github.com/en/rest/using-the-rest-api/getting-started-with-the-rest-api#about-the-response-code-and-headers
    date: 2026-11-26
  - id: github-token-prefixes
    title: "GitHub Docs, About authentication to GitHub (GitHub's token formats)"
    url: https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-authentication-to-github#githubs-token-formats
    date: 2027-01-01
  - id: github-token-formats-post
    title: "The GitHub Blog, Behind GitHub's new authentication token formats"
    url: https://blog.github.com/engineering/platform-security/behind-githubs-new-authentication-token-formats/
    date: 2021-04-05
  - id: github-personal-access-tokens
    title: "GitHub Docs, Managing your personal access tokens"
    url: https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens
    date: 2027-01-01
  - id: github-authorizations-removal
    title: "GitHub Developer, Deprecating OAuth Authorization API (removal on November 13, 2020)"
    url: https://developer.github.com/changes/2020-02-14-deprecating-oauth-auth-endpoint/
    date: 2020-02-14
  - id: github-enterprise-server-authorizations
    title: "GitHub Enterprise Server 3.23 Docs, REST API endpoints for OAuth app authorizations (Create a new authorization)"
    url: https://docs.github.com/en/enterprise-server@3.23/rest/oauth-authorizations/oauth-authorizations
    date: 2027-01-01
  - id: hugging-face-user-access-tokens
    title: "Hugging Face Hub documentation, User access tokens (hf_ and hf_oauth_ tokens)"
    url: https://huggingface.co/docs/hub/security-tokens
    date: 2027-01-01
  - id: gitlab-token-prefixes
    title: "GitLab documentation, GitLab token overview (Impersonation tokens; Token prefixes)"
    url: https://docs.gitlab.com/security/tokens/
    date: 2027-01-01
  - id: azure-devops-personal-access-tokens
    title: "Azure DevOps documentation, Use personal access tokens (the PAT lifecycle management API)"
    url: https://learn.microsoft.com/en-us/azure/devops/organizations/accounts/use-personal-access-tokens-to-authenticate?view=azure-devops
    date: 2026-09-21
  - id: gitea-api-usage
    title: "Gitea documentation, API usage (personal access tokens, Token API; the latest release's page, 29.0.0 when read, and the 1.27 page at docs.gitea.com/1.27/development/api-usage)"
    url: https://docs.gitea.com/development/api-usage
    date: 2027-01-01
  - id: rfc-6750
    title: "RFC 6750: The OAuth 2.0 Authorization Framework: Bearer Token Usage, October 2012 (section 1.2, Terminology: Bearer Token)"
    url: https://www.rfc-editor.org/rfc/rfc6750.html#section-1.2
    date: 2027-01-01
  - id: github-list-user-installations
    title: "GitHub Docs, REST API endpoints for GitHub App installations (List app installations accessible to the user access token)"
    url: https://docs.github.com/en/rest/apps/installations#list-app-installations-accessible-to-the-user-access-token
    date: 2027-01-01
  - id: github-installation-schema
    title: "GitHub REST API description at f6e4f83c (the installation schema's app_id, client_id and app_slug)"
    url: https://github.com/github/rest-api-description/blob/f6e4f83cce295bae027f1e53bb6d36c97c945f5e/descriptions/api.github.com/api.github.com.yaml
    date: 2026-12-30
  - id: github-create-installation-token
    title: "GitHub Docs, REST API endpoints for GitHub Apps (Create an installation access token for an app)"
    url: https://docs.github.com/en/rest/apps/apps#create-an-installation-access-token-for-an-app
    date: 2027-01-01
  - id: github-app-user-access-token
    title: "GitHub Docs, Generating a user access token for a GitHub App"
    url: https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/generating-a-user-access-token-for-a-github-app
    date: 2027-01-01
  - id: github-app-setup-url
    title: "GitHub Docs, About the setup URL (the installation_id parameter)"
    url: https://docs.github.com/en/apps/creating-github-apps/registering-a-github-app/about-the-setup-url
    date: 2027-01-01
  - id: github-get-a-repository
    title: "GitHub Docs, REST API endpoints for repositories (Get a repository)"
    url: https://docs.github.com/en/rest/repos/repos#get-a-repository
    date: 2027-01-01
  - id: s3-presigned-urls
    title: "Amazon S3 User Guide, Download and upload objects with presigned URLs"
    url: https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html
    date: 2027-01-01
  - id: cloud-storage-signed-urls
    title: "Google Cloud documentation, Signed URLs (Cloud Storage)"
    url: https://docs.cloud.google.com/storage/docs/access-control/signed-urls
    date: 2026-12-28
  - id: aws-custom-identity-broker
    title: "AWS IAM User Guide, Enable custom identity broker access to the AWS console"
    url: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_enable-console-custom-url.html
    date: 2027-01-01
  - id: livekit-token-endpoint
    title: "LiveKit documentation, Endpoint token generation"
    url: https://docs.livekit.io/frontends/build/authentication/endpoint/
    date: 2027-01-01
  - id: stream-chat-tokens
    title: "Stream Chat documentation, Tokens & Authentication"
    url: https://getstream.io/chat/docs/javascript/tokens-and-authentication/
    date: 2027-01-01
  - id: firebase-custom-tokens
    title: "Firebase documentation, Create Custom Tokens"
    url: https://firebase.google.com/docs/auth/admin/create-custom-tokens
    date: 2026-12-18
  - id: supabase-generate-link
    title: "Supabase documentation, JavaScript: generateLink"
    url: https://supabase.com/docs/reference/javascript/auth-admin-generatelink
    date: 2027-01-01
findings:
  - id: math-random-is-not-for-secrets
    claim: >-
      `Math.random()` does not provide cryptographically secure random
      numbers and must not be used for anything related to security; the
      Web Crypto API's `getRandomValues()` is named instead. Nano ID names
      `Math.random()` as the unsafe approach its default avoids, and offers
      a non-secure variant only for environments without a secure source.
    confidence: strong
    sources: [mdn-math-random, nanoid-readme]
  - id: secrets-need-a-csprng
    claim: >-
      Node's `crypto.randomBytes` generates cryptographically strong
      pseudorandom data and `crypto.randomUUID` uses a cryptographic
      generator, and password reset tokens are to be generated with a
      cryptographically secure random number generator.
    confidence: strong
    sources: [node-crypto, owasp-forgot-password]
  - id: jwt-header-names-its-own-algorithm
    claim: >-
      A signed JWT carries its own algorithm in its header, an attacker can
      change it to `none` or from `RS256` to `HS256`, and some libraries
      trust it; the verifier must specify the algorithms it accepts, use
      no other, check that the header names the same one, and use each key
      with exactly one algorithm.
    confidence: strong
    sources: [rfc-8725]
  - id: jsonwebtoken-defaults-before-9
    claim: >-
      `jsonwebtoken` through 8.5.1 fell back to `none` when no `algorithms`
      were given and the key was falsy, and could verify a token signed
      with HMAC against an RSA public key through a key retrieval function;
      9.0.0 fixed both, refuses unsigned tokens unless `none` is listed,
      and derives the default list from the key's type.
    confidence: evidenced
    sources: [ghsa-qwph-4952-7xr6, ghsa-hjrf-2m68-5959, jsonwebtoken-v9-notes, jsonwebtoken-readme]
  - id: jose-defaults-to-the-key
    claim: >-
      `jose`'s verify defaults its accepted algorithms to those applicable
      to the key or secret and never accepts `alg: "none"`, so an absent
      `algorithms` there does not let the header choose a weaker check.
    confidence: evidenced
    sources: [jose-verify-options]
  - id: unverified-jwt-must-be-rejected
    claim: >-
      All cryptographic operations used in a JWT must be validated, and the
      entire JWT rejected if any of them fails to validate.
    confidence: strong
    sources: [rfc-8725]
  - id: received-jwt-claims-may-choose-the-key
    claim: >-
      RFC 8725 treats values received in a JWT as inputs to choosing its
      key: section 3.10 says the `kid` header is used to look the key up and
      asks that it be validated or sanitized against injection, and that a
      `jku` or `x5u` URL not be followed blindly; section 3.8, where the JWT
      holds an `iss` claim, requires the keys that verify it to belong to
      that issuer, and the JWT rejected if they do not, by a means of
      binding keys to issuers it leaves to the application. Neither section
      limits key selection to `kid` or `iss`, so a key chosen by another
      claim, such as a per-user or per-application key, is the same use,
      provided the token is rejected unless the verify with that key
      succeeds.
    confidence: strong
    sources: [rfc-8725]
  - id: jwt-decode-functions-do-not-verify
    claim: >-
      `jsonwebtoken`'s `decode` returns the payload without verifying the
      signature and is not to be used for untrusted messages, `verify`
      being named instead; `jose`'s `decodeJwt` validates neither the
      signature nor the claims' types and values, `jwtVerify` being named
      for signed tokens; and CodeQL's experimental JavaScript query reports
      a JWT only decoded, never verified, as CWE-347.
    confidence: strong
    sources: [jsonwebtoken-readme, jose-decode-jwt, codeql-js-decode-jwt]
  - id: jwt-simple-takes-the-algorithm-from-the-header
    claim: >-
      `jwt-simple`'s `decode(token, key, noVerify, algorithm)` verifies with
      `algorithm || header.alg`, and sets `algorithm` to `RS256` only when
      none was passed and the key is a public key, so a caller passing the
      header's `alg` lets the token choose, and a caller passing none with
      a key that is not a public key lets the header choose among its HMAC
      algorithms and `RS256`. Through 0.6.0 a public key is recognised only
      by a PEM `PUBLIC KEY` line; 0.6.1 also recognises a certificate and
      any key Node's `createPublicKey` accepts.
    confidence: evidenced
    sources: [jwt-simple-source]
  - id: jwt-simple-and-jwt-decode-skip-verification
    claim: >-
      `jwt-simple`'s `decode` skips the signature check when its third
      argument, `noVerify`, is truthy, and `jwt-decode`'s `jwtDecode` only
      splits the token on `.`, base64url-decodes one part and parses it as
      JSON, verifying nothing. CodeQL's experimental JavaScript JWT model
      lists four libraries as the sources of an unverified decode:
      `jsonwebtoken`'s `decode`, `jose`'s `decodeJwt`, `jwt-simple`'s
      `decode` with a literal `true` third argument, and a call of
      `jwt-decode`'s module.
    confidence: evidenced
    sources: [jwt-simple-source, jwt-decode-source, codeql-js-jwt-model]
  - id: node-verify-calls-answer-true-or-false
    claim: >-
      Node's `crypto.verify` returns `true` or `false` by whether the
      signature is valid for the data and key given, or passes that boolean to
      its callback, and Web Crypto's `subtle.verify` returns a promise that
      resolves with `true` or `false` the same way, for an HMAC key as for a
      public one. Each checks only the data it is handed, and its answer
      refuses nothing until the code acts on it.
    confidence: evidenced
    sources: [node-crypto-v24, node-webcrypto-v24]
  - id: jwt-expiry-must-be-enforced
    claim: >-
      A JWT must not be accepted for processing on or after the time its
      `exp` claim names, nor before the time its `nbf` claim names.
    confidence: strong
    sources: [rfc-7519]
  - id: jwt-time-claims-use-the-current-time
    claim: >-
      RFC 7519 sections 4.1.4 and 4.1.5 require the current date and time
      to be before `exp` and on or after `nbf`, and allow implementers some
      small leeway for clock skew, usually no more than a few minutes.
    confidence: strong
    sources: [rfc-7519]
  - id: jsonwebtoken-ignore-options-skip-the-check
    claim: >-
      `jsonwebtoken`'s `verify` checks `nbf` and `exp` whenever the token
      carries them, unless `ignoreNotBefore` or `ignoreExpiration` is set,
      which skips that check; the README defines `ignoreExpiration` as not
      validating the token's expiration.
    confidence: evidenced
    sources: [jsonwebtoken-readme, jsonwebtoken-verify-source]
  - id: verify-time-and-tolerance-options-move-the-check
    claim: >-
      `jose`'s `currentDate` is the date its verify compares the time
      claims with, defaulting to `new Date()`, and `jsonwebtoken`'s
      `clockTimestamp` is the time in seconds used as the current time for
      every comparison, falling back to `Date.now()` when unset or zero; each
      library's `clockTolerance`, in seconds or for `jose` also a duration
      string, widens the `nbf` and `exp` comparisons and the maximum-age
      one, `jose`'s `maxTokenAge` or `jsonwebtoken`'s `maxAge`.
    confidence: evidenced
    sources: [jose-verify-options, jsonwebtoken-readme, jsonwebtoken-verify-source]
  - id: audience-is-checked-only-when-named
    claim: >-
      `jsonwebtoken`'s `verify` checks the audience only when an `audience`
      option is given, the README saying to provide one to check `aud`;
      `jose`'s `audience` option names the expected value and requires the
      claim, and its verify options hold no audience check without it.
    confidence: evidenced
    sources: [jsonwebtoken-readme, jsonwebtoken-verify-source, jose-verify-options]
  - id: jwt-audience-must-be-validated
    claim: >-
      Where the same issuer can issue JWTs for more than one relying party,
      the JWT must carry an audience and the relying party must validate
      it; Google's server-side guide calls the `aud` check necessary, so
      that an ID token issued to a malicious app cannot be used to reach
      the same user's data on another app's backend.
    confidence: strong
    sources: [rfc-8725, google-verify-id-token]
  - id: oidc-token-endpoint-id-token-rests-on-tls
    claim: >-
      OpenID Connect Core 1.0 lets the TLS server validation of the
      channel stand in for the check of an ID token's signature, as the
      check of its issuer, only for a token the client receives by direct
      communication with the token endpoint (sections 3.1.3.7, step 6, and
      3.3.3.7); every other ID token, one from the authorization endpoint
      in the implicit or hybrid flow included (sections 3.2.2.11 and
      3.3.2.12), must have its signature validated. A refresh returns its
      ID token in the same token response (section 12.2), and a TLS client
      must check the server's certificate whenever TLS is used (section
      16.17), so a client that skips the check has no validation to stand
      in. The `aud` and `exp` steps of section 3.1.3.7 still apply.
    confidence: evidenced
    sources: [openid-connect-core]
  - id: oidc-userinfo-response-rests-on-tls
    claim: >-
      OpenID Connect Core 1.0 requires TLS for every call to the UserInfo
      endpoint (section 5.3), and the client's first step in validating any
      UserInfo response is a TLS server certificate check that the provider
      responding is the intended one (section 5.3.4); a signed response's
      signature the client only SHOULD validate, after that check. The
      response is a plain JSON object over that channel unless the client
      registered for a signed or encrypted one (section 5.3.2), and section
      5.3.4 lists no `aud` or `exp` check, though section 5.3.2 has a signed
      response's `aud` be or include the client's own id. So a client that
      fetched the response itself over a checked channel holds the tie to the
      issuer the default unsigned response rests on.
    confidence: evidenced
    sources: [openid-connect-core]
  - id: userinfo-names-whoever-its-access-token-was-issued-for
    claim: >-
      A UserInfo response names the user its access token was issued for,
      whichever client the token was issued to, so a server that signs a user in
      from the response to a token it was handed accepts one issued to any other
      client of the provider. OpenID Connect Core section 16.11 and RFC 6749
      section 10.16 describe the attack, and RFC 6819 section 4.4.2.6 notes that
      the provider's API accepts such a token because its audience, as to that
      API, is correct. RFC 8725 has a recipient refuse a JWT whose audience is
      not its own, and Core section 5.3.2 has a signed response's `aud` be or
      include the client's own id.
    confidence: strong
    sources: [openid-connect-core, rfc-6749, rfc-6819, rfc-8725]
  - id: a-jwt-access-token-names-its-client
    claim: >-
      RFC 9068 requires a JWT access token of its profile to carry the client it
      was issued to in `client_id`. Amazon Cognito's access tokens carry
      `client_id` too, and an `aud` only where the application asked for a
      resource binding, which names the API the token is for and not the
      application. So a comparison of `client_id` with the application's own
      client id shows whom such a token was issued to. The RFC's `aud` is a
      claim of its own, the resource the token is for (sections 2.2 and 3).
    confidence: strong
    sources: [rfc-9068, cognito-verify-jwt, cognito-access-token]
  - id: token-endpoint-channel-carries-the-access-token-too
    claim: >-
      OpenID Connect Core lets `at_hash` be left out of an ID token from the
      token endpoint because the TLS encryption of that response already binds
      the ID token to the access token beside it (section 3.3.3.6, on the hybrid
      flow; section 3.1.3.6 makes the claim optional in the code flow and gives
      no reason). So the channel that stands in for the ID token's signature
      also vouches for where the access token came from. That it may stand in
      for an access token's own signature is the module's reasoning, not a
      sentence of the specification, whose waiver names the ID token alone, and
      Amazon Cognito's guide asks for the signature of every access token to be
      verified with no exception for one the client fetched.
    confidence: directional
    sources: [openid-connect-core, cognito-access-token]
  - id: a-client-is-told-not-to-read-an-access-token
    claim: >-
      RFC 9068 section 6 forbids a client to inspect the content of an access
      token, because the authorization server and the API may change its format
      at any time. That is a warning that such code can break, not that the
      token could be forged.
    confidence: evidenced
    sources: [rfc-9068]
  - id: at-hash-ties-an-access-token-to-its-id-token
    claim: >-
      OpenID Connect Core lets a client validate an access token by hashing it
      and comparing the result with the `at_hash` of its ID token (sections
      3.1.3.8 and 3.2.2.9), and gives that claim as the defence against a
      substituted access token (section 16.11). The claim may be missing from an
      ID token the token endpoint returned (section 3.3.3.6), so a comparison
      that passes a missing one ties nothing.
    confidence: evidenced
    sources: [openid-connect-core]
  - id: openid-client-6-returns-the-token-its-own-request-fetched
    claim: >-
      `openid-client` 6's `authorizationCodeGrant` always sends a code exchange
      to the token endpoint and returns that response, so the `access_token` and
      `id_token` it returns are never ones the callback URL carries, unlike
      version 5's `callback`.
    confidence: evidenced
    sources: [openid-client-6-9-1, openid-client-5-7-1]
  - id: an-express-signed-cookie-does-not-sign-its-name
    claim: >-
      `cookie-signature`, which `cookie-parser` checks Express' signed cookies
      with, computes its HMAC over the cookie's value alone, and `cookie-parser`
      checks each cookie by its value. So a value signed for one cookie also
      passes when it is sent under another cookie's name.
    confidence: evidenced
    sources: [cookie-parser-1-4-7, cookie-signature-1-0-6]
  - id: only-a-secret-derived-key-is-one-clients-own
    claim: >-
      OpenID Connect Core section 10.2 has a provider encrypt to a public key
      the recipient publishes, or with a key derived from the client secret it
      shares with it. A provider must not give the same secret to two clients
      (OpenID Connect Dynamic Client Registration section 3.2, and RFC 7591
      section 3.2.1), so, by the module's reading, a response under a key
      derived from it was made for this client. A public key says less: RFC 7591
      section 5 has a server treat what a client registers, outside a software
      statement, as self-asserted, and Singpass documents that one key set can
      be reused across several integrations. That another application could
      register this one's published key is the module's reading. No page read
      says whether a provider refuses that, and none was tried.
    confidence: directional
    sources: [openid-connect-core, openid-connect-registration, rfc-7591, singpass-jwks]
  - id: openid-client-5-returns-a-querys-access-token
    claim: >-
      `openid-client` 5's `client.callback` returns the `access_token` of the
      callback's own parameters when they hold no `code` or `id_token`, unless
      the caller passes the `response_type` to check, a check its documentation
      recommends, so the token it returns is not always one it exchanged a code
      for.
    confidence: evidenced
    sources: [openid-client-5-7-1]
  - id: keycloak-account-audience-is-in-other-clients-tokens
    claim: >-
      Keycloak adds roles of its built-in `account` client to every realm's
      default roles, and the Audience Resolve mapper of its default `roles`
      client scope adds to an access token's `aud` each client the token holds a
      role of, except the one it was issued to, so `account` there does not say
      which application the token was issued to.
    confidence: evidenced
    sources: [keycloak-26-8-4-audience, keycloak-26-8-4-realm-manager]
  - id: a-client-id-in-aud-may-be-another-clients-token
    claim: >-
      An access token's `aud` can hold the id of a client it was not issued to.
      Keycloak's Audience Resolve mapper adds each client the token holds a role
      of and skips the one it was issued to. ZITADEL documents that all client
      ids and the project id are included by default, and its source adds the
      ids of the project's applications. So an application's own client id there
      does not show that the token was issued to it.
    confidence: evidenced
    sources: [keycloak-26-8-4-audience-resolve, zitadel-claims, zitadel-4-23-2-auth-request]
  - id: a-resource-server-must-validate-the-access-token
    claim: >-
      RFC 6749 section 7 requires a resource server to validate the access token
      it is sent, and OpenID Connect Core makes the UserInfo endpoint a resource
      that one protects (section 5.3), so a token a conforming provider's answer
      accepts is one it issued. An introspection endpoint answers a properly
      authorized query about an invalid token with `active` set to false and not
      with an error (RFC 7662 section 2.2), so its 200 status alone accepts
      nothing. A server asked to exchange a token must validate it too (RFC 8693
      section 2.1).
    confidence: strong
    sources: [rfc-6749, openid-connect-core, rfc-7662, rfc-8693]
  - id: node-tls-checks-certificates-unless-turned-off
    claim: >-
      Node's `tls.connect` verifies the server's certificate against the
      supplied CAs unless `rejectUnauthorized` is `false`, its default being
      `true`; `https.request` accepts that option, and undici's `Client`,
      whose options an `Agent` takes, passes every `tls.connect` option
      given in `connect`. Setting `NODE_TLS_REJECT_UNAUTHORIZED` to `0`
      turns certificate validation off for every TLS connection, HTTPS
      included.
    confidence: evidenced
    sources: [node-tls-v24, node-https-v24, node-cli-v24, undici-client-v8, undici-agent-v8]
  - id: node-tls-off-switch-is-read-per-connection
    claim: >-
      `NODE_TLS_REJECT_UNAUTHORIZED` equal to `'0'` is the one setting outside
      the code that turns Node's certificate check off. `tls.connect` reads it
      from `process.env` on every connection, not only at launch, so a value a
      `.env` file loads at run time takes effect, and it only sets the default
      of `rejectUnauthorized`: the caller's options are spread after it, so an
      explicit `rejectUnauthorized: true` on the connection keeps the check on.
      `NODE_EXTRA_CA_CERTS` extends the well-known roots and is read only at
      launch; `NODE_USE_SYSTEM_CA` and `--use-system-ca` add the system store;
      `SSL_CERT_FILE` and `SSL_CERT_DIR` replace OpenSSL's roots under
      `--use-openssl-ca` or `--use-system-ca`. Each of these chooses which roots
      are trusted, and the certificate is still checked against them.
    confidence: evidenced
    sources: [node-options-source-v24, node-tls-wrap-source-v24, node-cli-v24]
  - id: logout-hint-is-accepted-after-expiry
    claim: >-
      An OpenID Connect `id_token_hint` is an ID Token the provider issued,
      passed to its logout endpoint as a hint to the session to end; the
      provider must validate that it was the issuer, and should accept the
      hint even when its `exp` has passed, where the client its `aud` or
      `sid` names has a current or recent session.
    confidence: strong
    sources: [oidc-rp-initiated-logout]
  - id: plain-equality-is-not-timing-safe
    claim: >-
      Node names `crypto.timingSafeEqual` as suitable for comparing HMAC
      digests and secret values such as authentication cookies; GitHub's
      webhook guide says never to use a plain `==` for the signature and
      names `crypto.timingSafeEqual`; and Cloudflare's example says a `==`
      or `===` comparison ends at the first mismatched character.
    confidence: strong
    sources: [node-crypto, github-webhook-validation, cloudflare-timing-attacks]
  - id: membership-test-compares-by-plain-equality
    claim: >-
      `Array.prototype.indexOf` compares the value with each element by strict
      equality, and `includes` by an algorithm that works like it except on
      `NaN`; `some` and `find` call their callback on each element until it
      returns a truthy value, so the comparison is the callback's own.
    confidence: evidenced
    sources: [mdn-array-includes, mdn-array-indexof, mdn-array-some, mdn-array-find]
  - id: timing-safe-equal-covers-only-the-call
    claim: >-
      `crypto.timingSafeEqual` compares in constant time and throws when
      its inputs differ in byte length, and Node's documentation states
      that it does not make the surrounding code timing-safe, which must be
      kept from introducing timing vulnerabilities; it names HMAC digests
      as suitable inputs.
    confidence: evidenced
    sources: [node-crypto]
  - id: otp-must-be-refused-after-use
    claim: >-
      The TOTP verifier must not accept the second attempt of an OTP after
      the first has been validated, which is what makes it one-time.
    confidence: strong
    sources: [rfc-6238]
  - id: otp-libraries-are-stateless
    claim: >-
      `otplib` is stateless and does not track which tokens it has
      verified, so by default a TOTP code can be reused within its
      validity window; replay protection is the application's, by storing
      the time step of each successful verification and passing it back as
      `afterTimeStep`, or by advancing the HOTP counter.
    confidence: evidenced
    sources: [otplib-security, otplib-advanced]
  - id: reset-tokens-are-single-use
    claim: >-
      A password reset token is single use and is invalidated after it has
      been used.
    confidence: evidenced
    sources: [owasp-forgot-password]
  - id: recovery-codes-are-single-use
    claim: >-
      A saved recovery code is a look-up secret, and a look-up secret is to
      be used successfully only once; recovery codes given out at MFA setup
      are to be single use.
    confidence: strong
    sources: [nist-sp-800-63b-4, owasp-mfa]
  - id: entity-substitution-enables-xxe
    claim: >-
      Parsing untrusted XML with external entity handling enabled lets the
      document read files, cause denial of service or make server-side
      requests, even when the result is not returned; the remedy is to
      disable entity handling or DTDs, and `libxmljs` called with `noent`
      set true is the JavaScript case CodeQL reports.
    confidence: strong
    sources: [codeql-js-xxe, owasp-xxe]
  - id: libxmljs-substitutes-only-when-asked
    claim: >-
      `libxmljs` 1.x parses with no flags by default; `replaceEntities`, its
      deprecated alias `noent`, `validateEntities` and `validateAttributes`
      default to false and are documented to load DTDs when set, and the
      `XML_PARSE_NOENT` and `XML_PARSE_DTDLOAD` flags substitute entities
      and load the external subset. `parseXml` maps `replaceEntities` and
      `noent` to `XML_PARSE_NOENT`, `validateEntities` and `dtdvalid` to
      `XML_PARSE_DTDVALID`, and the deprecated `dtdattr` to
      `XML_PARSE_DTDATTR`. The mapping that names `validateAttributes`
      reads `preserveWhitespace`'s value instead, so `validateAttributes`
      sets no flag and `preserveWhitespace` given true sets
      `XML_PARSE_DTDATTR`. A given deprecated option decides over its
      replacement, so `preserveWhitespace` sets the flag only when no
      `dtdattr` is given. An option given the value that does not set its
      flag removes that flag from `flags`: `replaceEntities` or `noent`
      false removes `XML_PARSE_NOENT`, `validateEntities` or `dtdvalid`
      false `XML_PARSE_DTDVALID`, and `preserveWhitespace` or `dtdattr`
      false `XML_PARSE_DTDATTR`; `XML_PARSE_DTDLOAD` has no option and is
      never removed. `preserveWhitespace` is documented with a default of
      true, while the real default sets no flag, so a call restating the
      documented default turns on DTD loading. The libxml2 2.9.12 that
      `libxmljs` compiles is built with HTTP and FTP off, so a DTD it loads
      is read from local files, not fetched from a URL.
    confidence: evidenced
    sources: [libxmljs-types, libxmljs-parse, libxmljs-vendored-libxml2]
  - id: libxmljs2-sets-the-flags-only-when-asked
    claim: >-
      The `libxmljs2` fork declares `noent`, `dtdload`, `dtdattr` and
      `dtdvalid` among its parse options, and maps them to the same libxml2
      flags, `XML_PARSE_NOENT` to substitute entities, `XML_PARSE_DTDLOAD`
      to load the external subset, `XML_PARSE_DTDATTR` and
      `XML_PARSE_DTDVALID`, setting each only when the option is given
      true, so its default parse sets none of them.
    confidence: evidenced
    sources: [libxmljs2-types, libxmljs2-document]
  - id: dtd-validation-loads-external-content
    claim: >-
      Under `XML_PARSE_DTDVALID` libxml2 loads the external DTD a document
      names and external entities, general and parameter, and should never
      validate untrusted input; `XML_PARSE_DTDATTR` implies
      `XML_PARSE_DTDLOAD` and loads the external subset and external
      parameter entities. Only `XML_PARSE_NO_XXE`, added in 2.13.0, turns
      that loading off, and the libxml2 2.9.9 that `libxmljs2` compiles has
      no such switch; its `XML_PARSE_NONET` forbids network access only.
    confidence: strong
    sources: [libxml2-parser-header, libxmljs2-vendored-libxml2]
  - id: node-ecdh-curve-sets-the-offered-groups
    claim: >-
      Node's `ecdhCurve` option is a named curve, a TLS group or a list of
      them separated by `:`, and in TLS 1.3 sets the supported groups and
      key shares offered or accepted. It defaults to `tls.DEFAULT_ECDH_CURVE`,
      whose default is `auto`, and the context takes `tls.DEFAULT_ECDH_CURVE`
      or else `auto` when no option is given. Any value but `auto` is passed
      to OpenSSL's `SSL_CTX_set1_curves_list`, which replaces OpenSSL's default
      list, and a list it refuses throws; `auto` makes no call, so OpenSSL's own
      default list stands.
    confidence: evidenced
    sources: [node-tls-v24, node-secure-context-source-v24, node-crypto-context-source-v24]
  - id: node-tls-calls-take-the-ecdh-curve-option
    claim: >-
      `tls.connect`, `tls.createServer` and `new tls.TLSSocket` take every
      `tls.createSecureContext` option, `ecdhCurve` included; `https.request`
      lists `ecdhCurve` among the `tls.connect` options it accepts, and an
      `https.Agent` is given them; `http2.connect` accepts `tls.connect`
      options and `http2.createSecureServer` those of `tls.createServer`.
      got's `https` option lists `ecdhCurve` among the options it passes to
      the TLS context, and undici's `connect` accepts every `tls.connect`
      option, an `Agent` taking a `Client`'s options.
    confidence: evidenced
    sources: [node-tls-v24, node-https-v24, node-http2-v24, got-https-v16, undici-client-v8, undici-agent-v8]
  - id: openssl-3-5-offers-ml-kem-first-by-default
    claim: >-
      OpenSSL 3.5.10's default group list begins with the hybrid
      `X25519MLKEM768`, marked to send a key share, before `X25519` and the
      NIST curves. Node 24.24.0 bundles OpenSSL 3.5.10; Node 24.5.0 was the
      first 24.x release distributed with OpenSSL 3.5, and 22.20.0 the
      first 22.x release to bundle it, 22.19.0 carrying 3.0.17, while a
      third-party build that links an external OpenSSL keeps whatever that
      library offers.
    confidence: evidenced
    sources: [openssl-t1-lib-source, node-bundled-openssl-version-v24, node-changelog-v24, node-changelog-v22]
  - id: openssl-ml-kem-groups-are-tls-1-3-only
    claim: >-
      OpenSSL 3.5.10 registers six ML-KEM TLS groups, the pure `MLKEM512`,
      `MLKEM768` and `MLKEM1024` and the hybrids `X25519MLKEM768`,
      `SecP256r1MLKEM768` and `SecP384r1MLKEM1024`, each usable from TLS
      1.3 only.
    confidence: evidenced
    sources: [openssl-capabilities-source]
  - id: openssl-group-list-syntax
    claim: >-
      In OpenSSL 3.5's group list a `-` prefix removes a group named
      earlier, a `?` prefix ignores a group with no implementation, a `*`
      prefix sends a key share for it, `/` separates tuples that a client
      reads as plain separators, and `DEFAULT` selects the built-in list,
      which predicts a key share for `X25519MLKEM768`. With no `*`, a
      client sends one key share, for the leftmost valid group, and lists
      every group in its supported groups in the list's order, its order
      of preference.
    confidence: evidenced
    sources: [openssl-set1-curves-man]
  - id: node-sets-no-group-list-at-start
    claim: >-
      Node's command-line documentation names no flag or environment
      variable that sets the TLS groups; `--openssl-config` and `OPENSSL_CONF`
      load an OpenSSL configuration file at start, whose contents set
      what OpenSSL reads from it.
    confidence: evidenced
    sources: [node-cli-v24]
  - id: classical-key-exchange-is-quantum-vulnerable
    claim: >-
      NIST deprecates finite-field and elliptic-curve Diffie-Hellman and MQV
      and RSA key establishment after 2030 and disallows them after 2035,
      calls the threat of data harvested now and decrypted later pressing,
      and allows a composite key establishment whose other input comes from
      an unapproved or disallowed scheme, so a hybrid with ML-KEM is
      allowed.
    confidence: strong
    sources: [nist-ir-8547]
  - id: node-tls-version-cap-forms
    claim: >-
      Node caps a TLS context's version in five forms: the `maxVersion`
      option, one of `'TLSv1.3'`, `'TLSv1.2'`, `'TLSv1.1'` and `'TLSv1'`,
      which defaults to `tls.DEFAULT_MAX_VERSION`; the legacy `secureProtocol`
      option, which names an OpenSSL method and cannot be given with
      `maxVersion`; an assignment to `tls.DEFAULT_MAX_VERSION`, whose default is
      `'TLSv1.3'`; the `--tls-max-v1.2` start flag, which sets that default to
      `'TLSv1.2'` unless `--tls-max-v1.3` is also given, the highest maximum
      given winning; and `SSL_OP_NO_TLSv1_3` in the `secureOptions` bitmask,
      which turns TLS 1.3 off.
    confidence: evidenced
    sources: [node-tls-v24, node-cli-v24, node-crypto-v24]
  - id: node-version-caps-set-the-context-maximum
    claim: >-
      `maxVersion` and `secureProtocol` set the same maximum, through
      OpenSSL's `SSL_CTX_set_max_proto_version`. Of the `secureProtocol`
      values Node accepts, only `TLS_method`, `TLS_server_method` and
      `TLS_client_method` leave the maximum at TLS 1.3; the `TLSv1_2_*method`
      values and the `SSLv23_*method` values set it to TLS 1.2, and the
      `TLSv1_*method` and `TLSv1_1_*method` values lower, while the SSLv2
      and SSLv3 methods throw.
    confidence: evidenced
    sources: [node-crypto-context-source-v24]
  - id: openssl-offers-no-ml-kem-group-below-tls-1-3
    claim: >-
      OpenSSL 3.5.10 treats a group as valid for a connection only when the
      group's minimum TLS version is no higher than the connection's
      maximum, so with a maximum below TLS 1.3 no ML-KEM group is offered
      or accepted, whatever the group list names.
    confidence: evidenced
    sources: [openssl-t1-lib-source, openssl-capabilities-source]
  - id: tls-1-3-encrypts-the-handshake-and-drops-legacy-exchanges
    claim: >-
      TLS 1.3 removes the static RSA and Diffie-Hellman cipher suites, so
      every public-key exchange it uses gives forward secrecy, removes the
      legacy symmetric algorithms, leaving only AEAD ones, and encrypts
      every handshake message after the ServerHello.
    confidence: strong
    sources: [rfc-8446]
  - id: tls-version-caps-are-often-deliberate
    claim: >-
      In public TypeScript code, an active cap of `maxVersion: 'TLSv1.2'` is
      more often deliberate than incidental: most are scoped to a named
      peer or carry a stated reason, such as a peer that fails on TLS 1.3, a
      cipher family only TLS 1.2 carries, such as anonymous Diffie-Hellman,
      or one endpoint the agent serves, while the rest cap a server or a
      default client with no reason given. `secureProtocol:
      'TLSv1_2_method'` also appears recommended as a security improvement
      in a repository's best-practice document. Search returns best match
      first, not a random sample, so the shares are directional.
    confidence: directional
    sources: [github-code-search-tls-max-version]
  - id: nist-retires-every-classical-public-key-scheme-it-approves
    claim: >-
      NIST IR 8547, final in October 2026, deprecates after 2030 and disallows
      after 2035 every classical scheme its transition tables name, ECDSA, EdDSA
      and RSA signatures and finite-field and elliptic-curve Diffie-Hellman and
      MQV and RSA key establishment, at every strength they list. The 2024 draft
      gave those dates by strength; the final does not. Its tables name no DSA,
      X25519, X448, secp256k1 or PKCS#1 v1.5 encryption, which rest on the same
      mathematics.
    confidence: strong
    sources: [nist-ir-8547, nist-ir-8547-draft]
  - id: nist-orders-key-establishment-first-and-allows-hybrids
    claim: >-
      NIST IR 8547 tells organizations to begin with a cryptographic inventory,
      puts key establishment ahead of signatures because encrypted data can be
      harvested now and decrypted later while authentication holds as long as
      its algorithm does when it is used, and accommodates a composite key or a
      dual signature with one approved part. Offering a classical and a
      post-quantum algorithm where each session uses one is not a hybrid.
    confidence: strong
    sources: [nist-ir-8547]
  - id: typescript-calls-that-use-a-classical-key-pair
    claim: >-
      Node's `crypto` and Web Crypto sign, verify and generate key pairs through
      calls that take classical and post-quantum algorithms alike, as
      `crypto.encapsulate` does, so only the type, algorithm or key argument
      tells them apart, and `createSign` takes a name such as `RSA-SHA256` for
      its digest alone. Their key agreement and public-key encryption take
      classical keys alone, and so do `tweetnacl` and `@noble/curves`.
    confidence: evidenced
    sources: [node-crypto-v24, node-webcrypto-v24, tweetnacl-1-0-3-readme, noble-curves-2-5-2-readme]
  - id: typescript-jwt-libraries-name-an-algorithm-unless-the-key-does
    claim: >-
      `jsonwebtoken`, `jose` and `jwt-simple` select a signature by its JOSE
      name, and `jose` also takes ML-DSA; with no `algorithms` option,
      `jsonwebtoken` takes the accepted list from the key's type and `jose`
      accepts any algorithm that suits the key, so a verification on a loaded
      key or remote key set does not say which it depends on.
    confidence: evidenced
    sources: [jsonwebtoken-sign-source, jsonwebtoken-verify-source, jwt-simple-source, jose-6-3-1-jws-algorithms, jose-6-3-1-jwe-algorithms, jose-6-3-1-generate-key-pair, jose-6-3-1-remote-jwks, jose-verify-options]
  - id: one-kind-of-use-spans-several-typescript-calls
    claim: >-
      In eleven public TypeScript repositories read by hand, listing by call
      gave up to three times the entries of listing by kind of use and file,
      three of the eleven sign or verify outside a token, and five hold a
      verification whose algorithm the code never names. The sample was not
      random.
    confidence: directional
    sources: [typescript-public-key-use-sample]
  - id: providers-name-an-access-tokens-client-on-request
    claim: >-
      Several providers name the client an access token was issued to at an
      endpoint of their own: Google's tokeninfo in `aud` and `azp`, or in
      `audience` and `issued_to` in its v2 API; Facebook's `debug_token` in
      `app_id`; Kakao's `access_token_info` in `app_id`; LINE's verify endpoint
      and Twitch's validate endpoint in `client_id`; Discord's `/oauth2/@me` in
      `application`. Twitch's UserInfo answer carries the client in `aud`. An
      OAuth 2.0 introspection answer may carry `client_id`, which RFC 7662 makes
      optional.
    confidence: strong
    sources: [google-token-types, google-oauth2-v2-discovery, facebook-debug-token, kakao-login-rest-api, line-secure-login, twitch-validate, twitch-oidc, discord-oauth2, rfc-7662]
  - id: facebook-and-line-tell-a-server-to-check-the-tokens-application
    claim: >-
      Facebook's login security page says others can send an app's server tokens
      issued to completely different apps, and tells it to check a token with
      the debugging endpoint. LINE's says a successful verify answer is not
      enough: the server must also compare its `client_id` with its own
      channel's id.
    confidence: strong
    sources: [facebook-login-security, line-secure-login]
  - id: github-checks-a-token-against-one-application
    claim: >-
      GitHub's `POST /applications/{client_id}/token`, called with that
      application's id and secret, checks a token and answers 404 for an invalid
      one, and its answer holds the application's `client_id`. `go-github`
      documents the call as checking a token for a specific app. GitHub's page
      does not say what it answers for a valid token of another application, so
      that it refuses one is the module's reading of the call's path and
      credentials.
    confidence: evidenced
    sources: [github-check-token, go-github-v94-0-0-authorizations]
  - id: twitch-refuses-another-clients-token
    claim: >-
      Twitch's API reference lists, among the errors of its Get Users call, a
      `Client-Id` header that does not match the client ID of the access token,
      so a call made with this application's own client id fails for another's
      token.
    confidence: evidenced
    sources: [twitch-api-users]
  - id: an-active-token-need-not-be-this-applications
    claim: >-
      RFC 7662 leaves what `active` means to the authorization server, says it
      generally shows that the server issued the token, that it was not revoked
      and that it is within its lifetime, and carries the client in a separate,
      optional member. That a token found active may therefore be another
      application's is the module's reading.
    confidence: evidenced
    sources: [rfc-7662]
  - id: state-does-not-stop-an-injected-access-token
    claim: >-
      RFC 9700 section 4.6 says that `state` does not help where an attacker
      replaces the access token in an authorization response, that plain OAuth
      cannot detect it, and that OpenID Connect can, by an ID token's `at_hash`
      and `nonce`.
    confidence: evidenced
    sources: [rfc-9700]
  - id: some-providers-user-ids-are-unique-to-an-application
    claim: >-
      Facebook documents a user's `id` as unique to the app and unusable by
      others, Kakao its user number as unique for each app, Naver the `id` its
      profile API returns as differing between applications, and Microsoft Entra
      the `sub` claim as unique to an application ID. So another application's
      token brings a different id, and a sign-in that matches on that id alone
      finds no existing user by it; that last step is the module's reading.
    confidence: evidenced
    sources: [facebook-user, kakao-login-common, naver-profile-api, entra-id-token-claims]
  - id: other-user-ids-are-shared-between-applications
    claim: >-
      Google describes `sub` as unique among its accounts and supports only the
      public subject type, under which OpenID Connect gives every client the
      same value. Microsoft Entra's `oid` is the same for two applications and
      is what Microsoft Graph returns as `id`. LINE gives one user ID to all the
      channels of one provider. GitHub describes a user's `id` as durable and
      unique and names no application in it.
    confidence: evidenced
    sources: [google-openid-connect, google-openid-configuration, openid-connect-core, entra-id-token-claims, line-user-ids, github-user-ids]
  - id: appsecret-proof-is-not-documented-to-name-the-tokens-app
    claim: >-
      Facebook's `appsecret_proof` is an HMAC of the access token under the
      app's secret, documented as guarding a server's calls against a stolen
      token's reuse. The page does not say what becomes of a call whose proof is
      made with one app's secret and whose token belongs to another.
    confidence: evidenced
    sources: [facebook-secure-requests]
  - id: an-entra-userinfo-answer-names-no-client
    claim: >-
      Microsoft Entra's UserInfo page lists every claim the endpoint can return,
      none of which names the client the access token was issued to.
    confidence: evidenced
    sources: [entra-userinfo]
  - id: a-client-secret-signs-an-answer-to-one-clients-token
    claim: >-
      OpenID Connect Core section 10.1 makes the key of a MAC signature the
      client secret, and a provider signs its UserInfo response under the
      algorithm a client registered as `userinfo_signed_response_alg`. Where
      none is registered, the answer is a plain JSON object by default. Yandex
      signs the JWT form of its user information with the secret of the
      application, unless the request passes a `jwt_secret`, which signs it
      instead; its samples of that form name no client. A provider must not give
      one secret to two clients (OpenID Connect Dynamic Client Registration
      section 3.2), so, by the module's reading, an answer that verifies under
      this application's secret answered a token issued to it. No page read says
      so in those words.
    confidence: directional
    sources: [openid-connect-core, openid-connect-registration, yandex-user-information]
  - id: microsoft-graph-lists-the-signed-in-users-groups
    claim: >-
      Microsoft Graph's `GET /me/memberOf` returns the groups, directory roles
      and administrative units the signed-in user is a direct member of. Its
      page names no application the access token was issued to.
    confidence: evidenced
    sources: [graph-list-memberof]
  - id: zitadel-project-roles-belong-to-the-tokens-client
    claim: >-
      ZITADEL documents `urn:zitadel:iam:org:project:roles` as the user's roles
      on the current project, the one the application belongs to. In its source
      at `58fb60c8` a UserInfo response fills that claim from the project of the
      client the access token was issued to, and puts the roles of any other
      project under a claim that carries that project's id. So the claim tells
      what the user may do in the project of the token's client, and two clients
      of one project share it.
    confidence: evidenced
    sources: [zitadel-claims, zitadel-58fb60c8-userinfo]
  - id: github-shows-a-client-id-header-it-does-not-describe
    claim: >-
      GitHub's page on starting with its REST API shows an `X-OAuth-Client-Id`
      header in a sample response. No page read says what it holds. That it
      names the OAuth app the access token was issued to is the module's reading
      of its name.
    confidence: directional
    sources: [github-rest-getting-started]
  - id: openid-client-5-checks-a-userinfo-mac-with-the-client-secret
    claim: >-
      `openid-client` 5.7.1's `userinfo`, where the client sets
      `userinfo_signed_response_alg`, refuses an answer whose content type is
      not `application/jwt` and one whose header names another algorithm. For
      HS256, HS384 and HS512 it checks the signature with the client secret and
      refuses a failure. It requires no claim of that answer, and compares the
      `aud`, `iss` and `exp` only where they are there.
    confidence: evidenced
    sources: [openid-client-5-7-1-userinfo]
  - id: github-tells-hand-made-tokens-by-their-prefix
    claim: >-
      GitHub documents a prefix for each kind of token: `ghp_` and `github_pat_`
      for the personal access tokens a user creates in their settings, `gho_`
      for an OAuth app's and `ghu_` for a GitHub App's user access token. Many
      of its older tokens were 40 hex digits, which tell no kind. Its
      Authorizations API, through which an integration holding the user's
      password could create a personal access token, was announced to answer
      every call on GitHub.com with a 404 from 2020-11-13. The REST API
      reference of Enterprise Server 3.23 still lists it, under a notice that it
      is closing down.
    confidence: evidenced
    sources: [github-token-prefixes, github-token-formats-post, github-personal-access-tokens, github-authorizations-removal, github-enterprise-server-authorizations]
  - id: some-hand-made-prefixes-start-other-tokens-too
    claim: >-
      Hugging Face shows a user's own token as `hf_` and an OAuth access token
      as `hf_oauth_`, so a test for `hf_` passes both. GitLab lists `glpat-` for
      personal, impersonation, project and group access tokens alike, and an
      impersonation token can be created only by an administrator, for a user.
    confidence: evidenced
    sources: [hugging-face-user-access-tokens, gitlab-token-prefixes]
  - id: an-application-can-create-some-personal-tokens
    claim: >-
      Azure DevOps documents an API that creates a user's personal access token
      on a Microsoft Entra access token from a user-delegated flow with the
      `vso.pats` scope, which an application the user granted that scope can
      hold, by the module's reading. Gitea's current documentation describes a
      personal access token created with an OAuth2 access token; its page for
      1.27 still asks for the user's password there. So a token a provider calls
      personal is not always one its user made.
    confidence: evidenced
    sources: [azure-devops-personal-access-tokens, gitea-api-usage]
  - id: a-bearer-token-works-for-whoever-holds-it
    claim: >-
      RFC 6750 defines a bearer token as one that any party in possession of it
      can use in any way that any other party in possession of it can. So a
      session that only sends the caller's own token back to its provider gives
      that caller nothing they could not already do with it, by the module's
      reading.
    confidence: directional
    sources: [rfc-6750]
  - id: github-lists-the-installations-of-the-tokens-own-app
    claim: >-
      GitHub documents `GET /user/installations` as listing the installations of
      "your GitHub App" that the token's user may access, and says it works with
      a GitHub App's user access token. Its API description requires `app_id`
      and `app_slug` in each entry and allows a `client_id`. So an entry names
      the App the token was issued to, by the module's reading.
    confidence: directional
    sources: [github-list-user-installations, github-installation-schema]
  - id: an-installation-id-from-the-setup-url-can-be-made-up
    claim: >-
      GitHub warns that the `installation_id` its setup URL receives can be
      spoofed, and tells the App to check it with the user's own access token.
    confidence: evidenced
    sources: [github-app-setup-url]
  - id: an-installation-token-can-open-more-than-the-callers-token
    claim: >-
      A GitHub App gets an installation's token by authenticating as itself,
      with a JWT. The token lasts one hour and by default reaches every
      repository the installation can. A user access token of an App reaches
      only what both the user and that App may. So a token issued to another App
      can be allowed less than its user is and, by the module's reading, less
      than the installation's token.
    confidence: evidenced
    sources: [github-create-installation-token, github-app-user-access-token]
  - id: github-shows-permissions-in-a-repositorys-answer
    claim: >-
      GitHub's repository endpoint shows a `permissions` object in its example
      answer, with `admin`, `push` and `pull`. The page does not say whose they
      are. Reading them as what the token's user may do, and not what the token
      may, is this module's own.
    confidence: directional
    sources: [github-get-a-repository]
  - id: a-signed-storage-link-opens-one-object-to-its-holder
    claim: >-
      An S3 presigned URL and a Cloud Storage signed URL each let whoever holds
      them do one signed action on one named resource until they expire, or
      sooner if the signer's credential or key is withdrawn. They act with
      access the signer has, not the holder's.
    confidence: evidenced
    sources: [s3-presigned-urls, cloud-storage-signed-urls]
  - id: services-tell-a-server-to-authenticate-a-user-before-making-their-token
    claim: >-
      AWS, LiveKit and Stream each document a server that gives a user a
      credential it got or signed with a key of its own, and each tells that
      server to authenticate the user first. LiveKit's page also says to check
      the issuer and audience of an authentication provider's signed token. None
      of the three says how to tell which application an opaque access token was
      issued to.
    confidence: evidenced
    sources: [aws-custom-identity-broker, livekit-token-endpoint, stream-chat-tokens]
  - id: a-server-can-make-a-custom-token-or-a-magic-link
    claim: >-
      A server makes a Firebase custom token signed with a service account's
      key, and the client it is given to signs in with it. Supabase's admin
      `generateLink`, with the type `magiclink`, makes a magic link for the
      email it is given.
    confidence: evidenced
    sources: [firebase-custom-tokens, supabase-generate-link]
  - id: advisories-report-sign-ins-that-skip-the-tokens-client
    claim: >-
      Published advisories report this defect as a vulnerability: Open WebUI's
      token exchange validated a provider's token by its userinfo answer alone,
      Gauzy's social login checked only that the token was valid, and
      social-core's GitHub backend signed in whoever a supplied token named.
      Open WebUI's fix does nothing until its list of trusted clients is set. An
      earlier parse-server advisory reports a comparison that passed an
      application id found inside the configured one.
    confidence: strong
    sources: [open-webui-advisory, gauzy-advisory, social-core-advisory, parse-server-app-ids-advisory]
  - id: typescript-clients-send-a-given-token-and-compare-no-client
    claim: >-
      `google-auth-library`'s `getTokenInfo` returns the client in `aud` and
      `azp`, and `googleapis`' `tokeninfo` in `audience` and `issued_to`, and
      neither compares it. `@octokit/oauth-app`'s `checkToken` sends GitHub's
      token check with the app's own id and secret. `google-auth-library`'s
      `verifyIdToken` compares the audience the call gives, and from 11.4.1 on,
      where the call gives none, the client id its client was built with; at
      11.4.0 it compares none then.
    confidence: evidenced
    sources: [google-auth-library-11-4-1, google-auth-library-11-4-0, googleapis-191-0-0-oauth2, octokit-oauth-app-8-0-4]
  - id: openid-client-userinfo-compares-the-subject-alone
    claim: >-
      `openid-client` 6's `fetchUserInfo` requires an `expectedSubject`, refuses
      an answer whose `sub` differs and skips that under `skipSubjectCheck`;
      version 5's `userinfo` compares the `sub` only where it is given a token
      set that holds an ID token, whose payload it decodes without verifying it.
      Neither compares the client in a plain JSON answer, and each compares a
      signed answer's `aud` only where it carries one.
    confidence: evidenced
    sources: [openid-client-6-9-1, oauth4webapi-3-8-9, openid-client-5-7-1-userinfo]
  - id: the-token-endpoint-must-be-reached-over-tls
    claim: >-
      OpenID Connect Core requires TLS for communication with the token
      endpoint (section 3.1.3). RFC 6749 has the authorization server
      require TLS on requests to it (section 3.2) and has the client
      validate the server's certificate, to prevent a man in the middle
      (section 10.9). Neither passage makes an exception for an internal
      network.
    confidence: evidenced
    sources: [openid-connect-core, rfc-6749]
  - id: sign-in-apis-return-tokens-to-the-server-that-calls-them
    claim: >-
      Amazon Cognito's `InitiateAuth` returns the ID, access and refresh
      tokens in its own response, or a challenge where the user must pass
      one first. Firebase's `accounts:signInWithPassword` returns an ID
      token in its response, and its token exchange returns one for a
      refresh token. Supabase's `signInWithPassword` posts the password to
      the project's `/token` address and returns the session that answers
      it, while its `getSession` reads the session from the client's
      storage, and its documentation says that on a server the user in it
      must not be trusted where that storage is cookies or request
      headers.
    confidence: evidenced
    sources: [cognito-initiate-auth, firebase-auth-rest, supabase-js-2-121-0-auth]
  - id: sources-differ-on-verifying-a-sign-in-calls-token
    claim: >-
      Google's guide asks for every ID token to be validated on the server
      unless it is known to have come directly from Google. OpenID Connect
      Core waives the signature only for an ID token from the token
      endpoint (section 3.1.3.7), and Amazon Cognito's guide has an
      application verify tokens at each sign-in. So no source read says
      outright that a token in the answer of a provider's sign-in API may
      go unverified; the module reads it as it reads the token endpoint's,
      because the server opened the channel and no request writes the
      answer.
    confidence: directional
    sources: [google-openid-connect, openid-connect-core, cognito-verify-jwt]
  - id: an-aws-sdk-endpoint-can-be-replaced-from-outside-the-code
    claim: >-
      An AWS SDK that supports the setting, such as Go V2, JavaScript 3.x
      or Boto3 but not Go V1 or JavaScript 2.x, calls the service's own
      endpoint unless a client option, the `endpoint_url` setting of its
      shared configuration file or the `AWS_ENDPOINT_URL` or
      `AWS_ENDPOINT_URL_<SERVICE>` environment variables give another,
      which may be an `http://` address.
      `AWS_IGNORE_CONFIGURED_ENDPOINT_URLS` turns the file and environment
      settings off.
    confidence: evidenced
    sources: [aws-sdk-endpoints]
  - id: an-account-is-an-issuer-and-a-subject-together
    claim: >-
      OpenID Connect Core section 5.7 has a client identify an account by
      `iss` and `sub` together, since `sub` is unique only within its
      issuer.
    confidence: evidenced
    sources: [openid-connect-core]
  - id: a-key-a-token-carries-needs-its-own-proof
    claim: >-
      RFC 7515 lets a token carry its signer's certificate chain in the
      `x5c` header and requires the recipient to validate that chain and
      refuse one that fails (section 4.1.6). RFC 9449 has the server
      verify a DPoP proof with the public key in the proof's own `jwk`
      header and, beside an access token, confirm that the token is bound
      to that key (section 4.3). RFC 8725 requires that the keys belong to
      the token's issuer (section 3.8).
    confidence: evidenced
    sources: [rfc-7515, rfc-9449, rfc-8725]
  - id: next-start-runs-in-production-unless-told-otherwise
    claim: >-
      Next.js v15.1.0's command sets `NODE_ENV` to `production` for every
      command but `next dev`, unless the environment already gives it a
      value. Its build defines `process.env.NODE_ENV` in the code it
      compiles as `production`, unless it builds for `next dev` or the
      experimental `allowDevelopmentBuild` option is on. Nitro v2.10.4's
      build replaces it with `production` too, unless it builds for
      development or for prerendering.
    confidence: evidenced
    sources: [next-15-1-0-command, next-15-1-0-define-env, nitro-2-10-4-build-env]
  - id: node-asks-check-server-identity-for-the-name-match
    claim: >-
      Node v24.24.0's TLS client leaves the host name match to the
      connection's `checkServerIdentity` option, `tls.checkServerIdentity`
      unless one is given, and calls it once the chain has verified,
      except on a resumed session: an error it returns fails the
      connection under `rejectUnauthorized`, and a function that returns
      nothing passes any name. The default is read from the `tls` module
      at each connection.
    confidence: evidenced
    sources: [node-tls-wrap-source-v24, node-tls-v24]
  - id: openid-client-5-ties-a-querys-access-token-to-its-id-token
    claim: >-
      When an ID token arrives in the callback's parameters,
      `openid-client` 5.7.1's `callback` verifies it, unless the client's
      `id_token_signed_response_alg` is `none`, and refuses it where an
      access token came beside it and its `at_hash` is missing or does not
      match. With no ID token and no code, and no `response_type` given to
      check, it returns the parameters after checking only `state`, `iss`
      and `error`, so nothing ties the access token to this client, and
      the token set's `claims()` throws where the set holds no ID token.
    confidence: evidenced
    sources: [openid-client-5-7-1]
  - id: aws-jwt-verify-and-google-auth-library-verify-the-signature
    claim: >-
      `aws-jwt-verify`'s `verify` and `verifySync` return a token's
      payload only when it is valid and otherwise throw, checking its
      signature with a key from the issuer's key set, and
      `google-auth-library`'s `verifyIdToken` checks an ID token's
      signature against Google's certificates.
    confidence: evidenced
    sources: [aws-jwt-verify-5-2-1, google-auth-library-11-4-1]
  - id: cookie-session-keeps-the-session-on-the-client
    claim: >-
      `cookie-session` keeps the session's data on the client, in a
      cookie, while `express-session` keeps it on the server and only an
      id in the cookie.
    confidence: evidenced
    sources: [cookie-session-2-1-1, express-session-1-18-2]
  - id: openid-client-token-set-claims-only-decodes
    claim: >-
      `openid-client`'s `TokenSet.claims()`, in 3.0.0 and 5.7.1, splits
      the set's `id_token` on `.` and parses its payload, and the
      `claims` getter of 2.5.0 does the same. The constructor copies
      whatever values it is given, so a set the code builds holds a
      token no one verified.
    confidence: evidenced
    sources: [openid-client-5-7-1, openid-client-3-0-0-token-set, openid-client-2-5-0-token-set]
  - id: nestjs-jwt-decode-is-jsonwebtokens
    claim: >-
      `@nestjs/jwt`'s `JwtService.decode` returns what `jsonwebtoken`'s
      `decode` returns, with no signature check.
    confidence: evidenced
    sources: [nestjs-jwt-11-0-0-service]
  - id: jose-embedded-jwk-returns-the-tokens-own-key
    claim: >-
      `jose`'s `EmbeddedJWK`, passed as the key of a verify, returns the
      public key the token's own `jwk` header holds, after checking only
      that it is a public key for the algorithm the header names.
    confidence: evidenced
    sources: [jose-6-3-1-embedded-jwk]
  - id: a-jws-header-can-carry-or-point-at-its-own-key
    claim: >-
      RFC 7515 defines header parameters that carry the signer's public
      key (`jwk`, section 4.1.3) or its certificate chain (`x5c`,
      section 4.1.6), or give the address of either (`jku`, section
      4.1.2, and `x5u`, section 4.1.5). The signer writes the header, so
      a signature that verifies under such a key shows only that the
      signer holds it.
    confidence: evidenced
    sources: [rfc-7515]
  - id: a-credential-key-proof-carries-the-key-it-proves
    claim: >-
      OpenID for Verifiable Credential Issuance 1.0 has a wallet send a
      proof JWT whose own header carries, as `jwk` or `x5c`, the key the
      new credential is to be bound to, or names it by `kid`. The proof
      shows that its sender holds that key; its claims are the audience,
      a nonce and a time, and an optional issuer that is the client's
      id.
    confidence: evidenced
    sources: [openid4vci-1-0]
  - id: a-flaw-behind-a-setting-is-scored-as-if-it-is-set
    claim: >-
      CVSS 3.1 scores a vulnerability that needs a specific configuration as
      if the component is in it, provided the configuration is reasonable, and
      counts one that disables a security feature, or that the vendor's
      guidance says never to use, as unreasonable. Argo CD's advisory for
      forged claims trusted once anonymous access is enabled, which is off by
      default, is scored 10.0, and Centrifugo's for a flag named for skipping
      signature verification is scored 0.0.
    confidence: evidenced
    sources: [cvss-3-1-user-guide, ghsa-r642-gv9p-2wjj, ghsa-q926-c743-49qj]
  - id: aws-jwt-verify-compares-no-client-when-given-null
    claim: >-
      `aws-jwt-verify` requires the expected client or audience to be stated,
      when the verifier is created or at the call, and compares none where it is
      stated as `null`: `clientId` for `CognitoJwtVerifier`, which matches an ID
      token's `aud` or an access token's `client_id` and builds the key-set
      address from the user pool, and `audience` for `JwtVerifier`, exported as
      `JwtRsaVerifier` before v5 and under both names since, whose key set comes
      from the issuer it is given.
    confidence: evidenced
    sources: [aws-jwt-verify-5-2-1, aws-jwt-verify-5-2-1-cognito, aws-jwt-verify-4-0-1-jwt-rsa]
  - id: nestjs-jwt-verify-merges-the-modules-verify-options
    claim: >-
      `@nestjs/jwt`'s `JwtService.verify` and `verifyAsync` pass
      `jsonwebtoken`'s `verify` the module's `verifyOptions` spread first and
      the call's options after, without `secret` and `publicKey`, so an
      `audience`, `issuer` or `algorithms` set in `JwtModule`'s
      `verifyOptions` is checked at a call that names none. The call wins
      option by option, and one it gives as `undefined` removes the module's.
      The module's `signOptions` are read only when signing, so an `audience`
      or `issuer` set there is written into tokens and never checked. The
      merge is the same in 10.2.0, 11.0.2 and 12.0.6.
    confidence: evidenced
    sources: [nestjs-jwt-11-0-2-service, nestjs-jwt-10-2-0-service, nestjs-jwt-12-0-6-service]
  - id: nestjs-jwt-secret-provider-changes-only-the-key
    claim: >-
      `@nestjs/jwt`'s `secretOrKeyProvider` chooses only the key: it is called
      with the request type, the token and the call's options, and what it
      returns is the key handed to `jsonwebtoken`'s `verify`, beside the same
      merged options. Where it is set it wins over a `secret` or `publicKey`
      given at the call. Without it, 11.0.2 takes the call's `secret`, the
      module's `secret`, the call's `publicKey`, then the module's. The
      deprecated module option `secretOrPrivateKey`, where set, replaces the
      key either way.
    confidence: evidenced
    sources: [nestjs-jwt-11-0-2-service]
  - id: passport-jwt-4-0-1-drops-checks-named-in-json-web-token-options
    claim: >-
      `passport-jwt` 4.0.1's strategy copies `jsonWebTokenOptions` and then
      writes its own top-level `audience`, `issuer`, `algorithms` and
      `ignoreExpiration` over it, unset ones included. So the first three
      given only inside `jsonWebTokenOptions` reach `jsonwebtoken`'s `verify`
      as `undefined`: the audience and issuer are not checked, and the
      accepted algorithms fall back to those of the key's type.
      `ignoreExpiration` there has no effect. Any other option there, such as
      `maxAge`, `clockTolerance` or `ignoreNotBefore`, is passed on. 4.0.2
      overrides the first three only where the top-level option is set, and
      still ignores `ignoreExpiration` there.
    confidence: evidenced
    sources: [passport-jwt-4-0-1-strategy, passport-jwt-4-0-2-strategy, jsonwebtoken-verify-source]
  - id: passport-jwt-fails-the-request-when-verify-fails
    claim: >-
      `passport-jwt`'s strategy calls its verify callback only with the
      payload `jsonwebtoken`'s `verify` returned, and where that call errors
      it calls `fail`, which Passport answers with a 401 unless another
      strategy succeeds, `failureRedirect` is set or the application passed
      `authenticate` its own callback. `@nestjs/passport`'s `PassportStrategy`
      passes the constructor's arguments on unchanged, adding only a callback
      that runs `validate`, and its `AuthGuard` throws `UnauthorizedException`
      where no user results, unless `handleRequest` is overridden.
    confidence: evidenced
    sources: [passport-jwt-4-0-1-strategy, passport-0-7-0-authenticate, nestjs-passport-11-0-5-strategy, nestjs-passport-11-0-5-auth-guard]
  - id: jsonwebtoken-none-accepts-only-without-a-key
    claim: >-
      `jsonwebtoken`'s `verify`, given `algorithms: ['none']`, refuses every
      token where the key is truthy: one without a signature because a signature
      is required, and a signed one because its algorithm is not `none` or,
      where its header says `none`, because a signature is there. Where the key
      is `undefined` or `null`, it refuses a signed token and returns the
      payload of an unsigned one whose header says `none`, after the time and
      claim checks alone. An empty string counts as no key too, in 9.x where
      Node accepts a zero-length secret (16.18.0 and 18.8.0 on). So `none`
      beside other algorithms opens the call only where the key can be missing.
      8.5.1 does the same, and also falls back to `none` for an unsigned token
      where no `algorithms` and no key are given.
    confidence: evidenced
    sources: [jsonwebtoken-verify-source, jsonwebtoken-8-5-1-verify-source, jwa-2-0-2-source, node-crypto-v24]
  - id: jsonwebtoken-expired-error-follows-the-signature
    claim: >-
      `jsonwebtoken`'s `verify` raises `TokenExpiredError` only after the
      signature has matched, in 8.5.1 as in 9.0.3, so the error shows that the
      token was genuine and has expired, or is older than the `maxAge` asked
      for; only an unsigned token accepted under `none` without a key reaches
      it with nothing to match. For `exp` it is raised before the audience,
      issuer and subject are compared, so it says nothing about them, and it
      carries `expiredAt` but no payload.
    confidence: evidenced
    sources: [jsonwebtoken-verify-source, jsonwebtoken-8-5-1-verify-source, jsonwebtoken-token-expired-error-source]
  - id: jose-expired-error-carries-verified-claims
    claim: >-
      `jose`'s `jwtVerify` verifies the signature before it reads the claims,
      so the `JWTExpired` it throws follows a signature that matched, and the
      error's `payload`, present since 5.4.0, holds the token's claims. Its
      `exp` check comes after the `typ`, required-claim, issuer, subject,
      audience and `nbf` checks the options ask for, so those have passed too.
      The same error from `UnsecuredJWT.decode` follows no signature check.
    confidence: evidenced
    sources: [jose-6-3-1-jwt-verify, jose-6-3-1-claims-set, jose-6-3-1-errors, jose-5-4-0-errors, jose-6-3-1-unsecured]
  - id: jose-header-alg-checked-against-an-asymmetric-list-is-safe
    claim: >-
      `jose`'s `jwtVerify` and `compactVerify` compare the header's `alg` by
      exact match with the `algorithms` they are given, then look it up in a
      table that has no `none`. So code that refuses any header `alg` outside
      a list of asymmetric ones, and passes the one it accepted, cannot reach
      an HMAC or an unsigned token. An asymmetric `alg` is also refused a
      byte-array, `secret` or `oct` key, and an HMAC one a public key object,
      so the key type is checked apart from the list.
    confidence: evidenced
    sources: [jose-6-3-1-jwt-verify, jose-6-3-1-compact-verify, jose-6-3-1-jws-verify, jose-6-3-1-jws-algorithms, jose-6-3-1-key, jose-verify-options]
  - id: aws-jwt-verify-scope-and-groups-accept-any-one
    claim: >-
      `CognitoJwtVerifier`'s `scope` option splits the token's `scope` claim
      on spaces and requires at least one of the scopes given, by exact match,
      and refuses a token without the claim; `groups` asks the same of the
      names in the `cognito:groups` array. Neither is checked where it is
      unset or `null`, and each is checked whatever the token's use and
      whatever `clientId` is, `null` included, though the README calls `scope`
      of use only for access tokens, the ones Cognito gives the claim. An
      option at the call replaces the verifier's, so a `null` there turns the
      check off.
    confidence: evidenced
    sources: [aws-jwt-verify-5-2-1-jwt, aws-jwt-verify-5-2-1, aws-jwt-verify-5-2-1-cognito, aws-jwt-verify-5-2-1-readme, cognito-access-token]
  - id: cognito-custom-scopes-are-granted-per-app-client
    claim: >-
      Amazon Cognito grants a requested custom scope of a resource server only
      to an app client it has been associated with (`AllowedOAuthScopes`); the
      token endpoint rejects a request for one the client is not allowed. So,
      unless a pre token generation Lambda trigger adds the scope itself, a
      required custom scope limits an access token to the clients the pool's
      owner gave it, without comparing `client_id`, and does not tell two such
      clients apart. `aws.cognito.signin.user.admin` does not limit it the
      same way: every user pools API sign-in gets it.
    confidence: evidenced
    sources: [cognito-resource-servers, cognito-create-user-pool-client, cognito-token-endpoint, cognito-access-token, cognito-pre-token-generation]
  - id: a-supabase-projects-keys-sign-its-own-tokens
    claim: >-
      A Supabase project that uses asymmetric signing keys publishes its own key
      set, at an address under its own issuer; one still on a shared secret
      publishes none. The `aud` of a signed-in user's access token is
      `authenticated` by default in every project, unless a hook the project
      adds changes it, so it names no application. No page read says outright
      that two projects never share a key, and a project can be given an
      imported private key, so the project's own key set is what ties a token to
      it only where that key was not reused.
    confidence: evidenced
    sources: [supabase-jwts, supabase-signing-keys, supabase-jwt-fields, supabase-oauth-token-security]
  - id: a-supabase-project-can-issue-tokens-to-other-clients
    claim: >-
      Supabase's OAuth 2.1 server, a feature a project turns on, lets other
      applications use the project as their identity provider, and can let
      clients register themselves. Their access tokens are signed with the
      project's same key and carry the same `aud`, by default `authenticated`;
      only the `client_id` claim, which a direct user session's token does not
      carry, names the client. So with that feature on, and no hook that sets
      another `aud` for a client, a check of signature, `iss` and `aud` accepts
      another client's token.
    confidence: evidenced
    sources: [supabase-oauth-server, supabase-oauth-token-security, supabase-auth-2-201-0-tokens]
  - id: supabase-get-user-asks-the-projects-auth-server
    claim: >-
      `supabase-js`'s `auth.getUser(jwt)` sends the token to the project's Auth
      server at `/user`. That server verifies the signature with the project's
      own keys and a present `exp`, requires a `sub` that is a user in its
      database and any session the token names to exist, and refuses a banned
      user; it compares no `iss`, and the token's `aud`, which must be there,
      only with an `X-JWT-AUD` header the request may carry, so without that
      header any `aud` passes. So, by the module's reading, another project's
      token fails there on its signature. At v2.201.0 it still accepts an OAuth
      client's token, which its source calls temporary. Given no token, or an
      empty one, `getUser` sends the stored session's. `getClaims` checks `exp`,
      unless told to allow an expired token, and, for an asymmetric key, the
      signature against the project's key set, and compares no `aud`, `iss` or
      client.
    confidence: evidenced
    sources: [supabase-js-2-121-0-auth, supabase-auth-2-201-0-auth, supabase-auth-2-201-0-api, supabase-auth-2-201-0-user]
  - id: a-clerk-instances-keys-sign-its-own-tokens
    claim: >-
      Clerk gives each instance signing keys of its own, and an application's
      development and production instances have separate ones. A session token
      carries no `aud` by default; its `azp` is the `Origin` of the request that
      obtained it, not a client id, and may be missing. Clerk highly recommends
      comparing `azp` with the application's own origins, against cross-site
      request forgery, and its guide skips the check where the claim is missing,
      while `@clerk/backend` 3.41.0 refuses a missing one once
      `authorizedParties` is set.
    confidence: evidenced
    sources: [clerk-signing-keys, clerk-manual-jwt, clerk-session-tokens, clerk-backend-3-41-0-verify]
  - id: a-clerk-instance-can-issue-tokens-to-other-clients
    claim: >-
      Clerk can act as an OAuth and OpenID Connect provider for other parties'
      applications, which an administrator registers or, where turned on,
      register themselves. Their ID tokens, and their access tokens, JWTs by
      default, are signed with the instance's same keys. Such an access token
      names its client in `client_id`, has the header `typ` `at+jwt`, and
      carries an `aud` only where the instance includes one and the client asked
      for a resource. `verifyToken` in `@clerk/backend` 3.41.0 refuses both
      kinds, which a plain signature check accepts.
    confidence: evidenced
    sources: [clerk-single-sign-on, clerk-oauth-applications, clerk-verify-oauth-tokens, clerk-backend-3-41-0-verify, clerk-backend-3-41-0-oauth-token]
  - id: these-providers-key-sets-sign-for-many-applications
    claim: >-
      One key set signs for many applications at each of these. Google signs
      every client's ID tokens with the keys of one address and has the `aud`
      compared. Firebase publishes one set of ID token keys, at an address that
      names no project, and the project is in `aud` and `iss`. An Amazon Cognito
      user pool has one key set and can hold several app clients. Auth0 has one
      key set for each tenant, for all the tenant's JWTs. A Keycloak realm has
      one active key pair of its own, which signs all its new tokens, whichever
      of its clients they are for. Microsoft Entra has keys common across
      tenants, at a tenant-independent address too, and has an API accept only
      its own `aud`; an application with custom signing keys has its own.
    confidence: evidenced
    sources: [google-openid-connect, firebase-verify-id-tokens, cognito-verify-jwt, cognito-app-clients, auth0-json-web-key-sets, keycloak-26-8-4-realm-keys, keycloak-26-8-4-concepts, entra-access-tokens, entra-key-rollover]
  - id: some-metadata-claims-are-written-by-the-user
    claim: >-
      A signed token can carry values its own user wrote. Supabase documents
      that any signed-in user can change their `user_metadata`, unchecked, and
      that neither it nor its claim in the token belongs in authorization logic,
      while `app_metadata` is changed only from a trusted server. Clerk's
      `unsafeMetadata` can be written from the frontend, and its
      `publicMetadata` only from the backend. Auth0 says that its
      `user_metadata` can be edited by logged-in users, where the application
      builds a form for it, and is no secure data store, and that its
      `app_metadata` cannot be edited by users.
    confidence: evidenced
    sources: [supabase-user-data, supabase-auth-2-201-0-user, clerk-user-metadata, auth0-user-metadata]
  - id: a-logout-token-is-validated-before-a-session-ends
    claim: >-
      OpenID Connect Back-Channel Logout requires a logout token to be signed,
      and the application to validate its signature, refusing `alg` `none`, its
      `iss`, `aud`, `iat` and `exp`, a `sub` or `sid`, and its `events`, and to
      reject one holding a `nonce`, before it ends any session (sections 2.4,
      2.6 and 2.7). It gives the reason as denial of service: the signature
      shows that the request comes from a legitimate party (section 4). A token
      with no `sid` asks for every session of the user its `iss` and `sub` name
      to end. SAML 2.0 likewise has the sender of a `LogoutRequest`
      authenticated, by a signature or its binding. So, by the module's reading,
      ending a user's sessions on an unverified logout token is a decision taken
      on that token, and anyone who can send one could end another user's
      sessions.
    confidence: strong
    sources: [oidc-back-channel-logout, saml-2-0-profiles]
---

# Research: TypeScript security defaults

Read on 2026-11-26, at each source's own page: the platform documentation first
(MDN, Node.js v26.13.1, the RFCs), then each library's own documentation, source
and advisories, with OWASP's cheat sheets and CodeQL's query help as the
independent published guidance, and GitHub's, Cloudflare's and Google's guides
beside them. Each `date` is the reading date, except for the advisories, dated
as published; the sources cited at a release tag, dated as that release: the
`libxmljs` source at `v1.0.11`, `jsonwebtoken`'s `verify.js` at `v9.0.3` and the
`libxmljs2` source at `v0.37.0`, each the latest release on npm when read, and
libxml2's header at `v2.15.4`, its latest release when read; and Cloudflare's
example, dated as its page was last modified. The RFCs carry only a month, given
in their titles, so they are dated as read. The only dated blog posts are
GitHub's own two, on its older token formats and on the removal of its
Authorizations API, dated as published. The first checks added after the module
was published were drafted on 2026-11-26 from sources re-read that day; later
ones give their own dates. The expiry form's fixed verification time and large
clock tolerance were drafted on 2026-11-28, from RFC 7519, `jose`'s
`JWTVerifyOptions` page and the `jsonwebtoken` README re-read that day, and
`jsonwebtoken`'s `verify.js` at `v9.0.3`. The XML check's validation and
attribute-defaulting options were drafted on 2026-11-28, from libxml2's header
at `v2.15.4`, the libxml2 2.9.9 copy under `libxmljs2`'s `vendor/libxml` at
`v0.37.0`, and both libraries' option mappings re-read that day. The `libxmljs`
`preserveWhitespace` form and the exclusion of a flag an option removes were
drafted on 2026-11-30, from `libxmljs`'s `lib/parse.ts` and `lib/types.ts` at
`v1.0.11` and the libxml2 2.9.12 copy under its `vendor` at the same tag, read
that day.

The TLS check was read at Node's `v24.24.0` tag, the TLS, HTTPS, HTTP/2 and
command-line documentation, the source that sets a context's groups and the
OpenSSL version it bundles, with the 24.x and 22.x changelogs for the
releases that moved the bundled OpenSSL to 3.5; at OpenSSL's `openssl-3.5.10`
tag, the default group list, the ML-KEM groups and the group list syntax;
and at got's `v16.3.1` tag, its HTTPS options, beside the undici pages
the JWT checks already cite. NIST IR 8547's final text is the independent
guidance; like the RFCs, it carries its month in its title and is dated
as read, and so is every source at a tag that this check added.

The subject is a defect class that passes every functional test: each mistake
behaves like the secure version until someone attacks it. The five candidates
the module was scoped with were each kept, because each has a quotable call and
a reading rule that decides it. Other checks were added after the module was
published, or widened, each approved before it was drafted: a JWT decoded and
never verified, a JWT's expiry or audience left unchecked, plain equality on a
secret, a TLS group list that drops the post-quantum key exchange, the
`libxmljs2` fork and then both libraries' validation and attribute-defaulting
options added to the XML check, then `libxmljs`'s `preserveWhitespace` with an
exclusion for a flag an option removes, a fixed verification time and a large
clock tolerance added to the expiry form, `jwt-simple` added to both
forged-token checks, and `jwt-decode` and a hand-written decode added to the
signature check. A TLS version cap and the list of quantum-vulnerable algorithms
were added the same way. The one-time code check was later widened to stored
backup and recovery codes, also approved before it was drafted, and the
plain-equality check to membership tests, approved the same way. The one-time
code check was then corrected, also on its own approval, so that a check against
a record no longer passes a path that never writes it. The signature check's
hand-written decode was later narrowed, approved the same way, to count a
signature the code checks by hand as the verify, read at Node's `v24.24.0`
crypto and Web Crypto documentation. Both JWT checks were then corrected,
approved the same way, to pass a signed UserInfo response the server fetched
itself, read in OpenID Connect Core at the sections its title names, and
corrected again, approved the same way, to ask whose access token fetched that
response, read there, in RFC 6749, RFC 6819 and Keycloak's documentation and
source. Both were then corrected once more, approved the same way, to pass an
access token from the server's own token request as they pass the ID token
beside it, read in OpenID Connect Core, RFC 9068, Amazon Cognito's guide and the
source of the libraries the `evidence` names, and to say where such a token
stops being the server's own. A check of an access token whose client goes
unchecked before a sign-in was added last, the same way, read on 2026-12-30 at
RFC 6749, RFC 7662, RFC 9700 and OpenID Connect Core, each named provider's own
pages, the published advisories the findings cite and the source of the
libraries the `evidence` names. Both JWT checks were then corrected again,
approved the same way, to judge whose access token it is in the words of the
check of the token's client, read in OpenID Connect Core and its Dynamic Client
Registration, RFC 6749, RFC 7591, RFC 7662, RFC 8693, RFC 9068, Keycloak's and
ZITADEL's source, and ZITADEL's and Singpass's pages. Both JWT checks were then
corrected once more, approved the same way, to judge the address a token is
fetched from by the value the repository starts the service with, to pass a
token from the server's own sign-in call to a provider's API or its own, one it
signed itself and one already verified on the path, and to name more verifying
calls, read in OpenID Connect Core, RFC 6749, the providers' and SDKs' own pages
and the source of the libraries the `evidence` names. The unverified-decode
check was then corrected, approved the same way, to report a protection that
ships off and fails once it is turned on, read in the CVSS 3.1 user guide and
the two advisories the finding on such a setting cites, and to say which files
are a declared start. The long conditions of the three token checks then moved
to `token-rules.md`, approved the same way, with no verdict meant to change; a
condition there is part of the `evidence` that names it. The three JWT checks
were then corrected together, approved the same way, to pass uses shown safe and
to report forms they had missed, read on 2026-12-31 in the source of the
libraries the `evidence` names and in the documentation of Supabase, Clerk,
Firebase, Amazon Cognito, Auth0, Keycloak and Microsoft Entra, with OpenID
Connect Back-Channel Logout for a session ended. The check of the token's client
was then corrected, approved the same way, to pass a path that takes only
hand-made tokens and a session that gives nothing its caller's own token does
not, and to leave a product's own API in another repository unresolved, read on
2027-01-01 in the documentation of GitHub, Hugging Face, GitLab, Azure DevOps
and Gitea and in RFC 6750. It was then corrected again, approved the same way,
in three ways: to count as a sign-in the handing over of a credential another
service accepts, though not of a signed link, form or token for one stored file;
to read an endpoint that shows what the token's user may do; and to take an
entry of GitHub's list of installations as naming a token's App. These were read
on 2027-01-01 in the documentation of GitHub, Amazon S3, Google Cloud Storage,
AWS, LiveKit, Stream, Firebase and Supabase. A provider page that shows when it
was last updated is dated so, each library source and advisory as published, and
the rest as read. How each was narrowed is below.

The list of quantum-vulnerable algorithms was read at Node's `v24.24.0` crypto
and Web Crypto documentation, the sources of `jsonwebtoken` v9.0.3, `jose`
v6.3.1 and `jwt-simple` v0.6.1, the READMEs of `tweetnacl` 1.0.3 and
`@noble/curves` 2.5.2, NIST IR 8547's signature and hybrid sections, and eleven
public repositories.

## How each check was decided

- **A predictable random secret.** `Math.random()` is a quotable call, but
  it is also used legitimately everywhere, so the `evidence` requires the
  value to be followed to a use as a secret, and a variable's name alone
  does not decide it. A helper built on it counts only where its own source
  or documentation says so, as Nano ID's does for its non-secure variant.
- **A JWT algorithm taken from the token.** The literal defect, an `algorithms`
  list chosen from the unverified header or a key chosen by its `alg`, or by its
  `kid` from keys that do not each carry one algorithm, is reported unless each
  key it picks from is bound to one algorithm or family, or the code first
  refuses any `alg` outside the asymmetric ones it fixes. An absent `algorithms`
  is reported only for `jsonwebtoken` below 9.0.0: from 9.0.0 that library
  refuses `none` and binds the default list to the key's type, and `jose` has
  always defaulted to the key, so in both an absent list does not let the header
  choose. The version is read from the lockfile, and an unreadable one leaves
  the case unresolved. RFC 8725 still asks for each key to carry one algorithm;
  a module that reported every absent list would report the current libraries'
  documented safe default as a defect, so that is left to a reviewer.
- **A JWT decoded and never verified.** `jsonwebtoken`'s `decode` and `jose`'s
  `decodeJwt` are quotable calls, but reading any claim or header value to
  choose the key before a verify is legitimate, such as a user or client id
  whose record holds a per-user or per-application key: once the verify with
  that key succeeds, the claim that chose it is inside the signed payload, so it
  is tied to the issuer, which is what the `rationale` says is missing. The line
  the `evidence` draws is what happens before that verify: choosing the key and
  refusing the token are allowed, while a looked-up user returned, logged in,
  granted or written to before the verify succeeds, or on its failure path, is
  reported. A claim that chooses among keys an attacker may hold, such as a
  tenant that holds its own signing key, is RFC 8725 section 3.8's binding of
  key to issuer, which this check reads only where the token supplies the key or
  its address. So the `evidence` follows the claims to an identity or
  authorization decision and requires no verify of the same token on the path. A
  service behind a gateway that verified the token is the common legitimate case
  the code cannot confirm, so it is named unresolved, as the Python module's
  check of the same name does. **Severity `critical`**, matching that check and
  `jwt-algorithm-not-pinned`: a token the attacker wrote is accepted with any
  identity they chose, with no algorithm trick needed. The TypeScript
  type-safety module's check on untrusted data reads a type given to unchecked
  data, not whether a signature was checked, so the two may both report the same
  decode, each for its own defect.
- **Which JWT libraries the two forged-token checks name.** CodeQL's JWT model,
  the basis of the query the signature check already cites, lists four
  libraries, and the checks name the same four: `jsonwebtoken` and `jose`, the
  two most downloaded verifiers, and `jwt-simple` and `jwt-decode`. `jwt-decode`
  decodes in the browser by design, so its `jwtDecode` is reported only where
  its claims reach a decision, and a page reading its own user's session token
  passes by the rule on a decode in the user's own browser. `jwt-simple` is
  small, but its `decode` both verifies and skips verification, and lets the
  header choose the algorithm unless the caller pins one, so it reaches both
  checks. A call through any other library is not named as unresolved, as the Go
  module's checks name one: that would make every safe call through a library
  outside the four an entry a reader must settle.
- **A library that only decodes.** The named calls cannot be complete, so any
  other call counts where its source or documentation, read and quoted, shows it
  returns the claims with no signature check and no decryption with a symmetric
  key the server holds. A call that has the issuer check the token, or that
  returns the claims of a token it fetched itself from the issuer, is no such
  form, while one that takes the token from the request is. A private key's
  decryption is no proof of who wrote a token, since anyone may encrypt to its
  public half. `@nestjs/jwt` and `openid-client`'s `TokenSet` are named because
  real code reads identities through both. A library no one read is still not
  named as unresolved.
- **What the claims decide.** Something sold, such as paid access, a plan or
  credits, is named as a decision, given or taken away, since a signed store
  receipt is a JWT whose claims grant it: a forged one takes what is sold, and a
  forged refund notice ends another customer's plan. A statement kept only as a
  record grants nothing, but a stored row that another route reads to unlock
  access is the grant. Two reads of a genuine statement are left out because
  nobody else can write it: one the server fetches from its signer's own API, on
  the reasoning the token endpoint already has, and one inside a statement of
  the same signer that was verified. Telling an app that a plan is held gives
  it, whether or not a record was kept first, since the app unlocks what is sold
  on that answer; a page that shows a person their orders unlocks nothing. A
  posted statement read only to refuse it, to handle it once, or for the
  transaction to ask that API about, is left out too, since a forged one gives
  its sender no more than sending the id would. That holds of a transaction and
  never of a user, since letting the caller name the user is the defect, so the
  record the answer updates is found by that same id or by a value the answer
  repeats.
- **A verify whose key came from the token.** Such a verify was once only
  refused as a clearing verify, so where no decode stood beside it, as in a key
  function or a library's own option, no form named it. RFC 7515 defines four
  header parameters that carry the signer's key or its address, and requires the
  chain in `x5c` to be validated; a signature that matches a key its own sender
  chose shows only that the sender holds it. The form asks the key rule already
  written here, so a pinned fingerprint, a chain to a held root and a key that
  is itself the identity stay quiet, and the certificate whose key is used has
  to be the one the chain check read. The signature check owns the case, since
  pinning the algorithm repairs nothing where the key is the caller's, and
  `jwt-algorithm-not-pinned` keeps an `algorithms` list, or a key, that the
  header's `alg` chooses; the claims check leaves such a verify to it too, and
  still reads one whose key passes the rule. A proof of possession, whether of
  DPoP or of a credential request, carries its key by design and stays out where
  its claims only refuse, or are a nonce or an id marked used, and something
  other than the proof shows that the request may be granted. A client assertion
  verified with its own key is no such proof, since it is read to say which
  client is calling.
- **A hand-written decode.** A function that splits a token on `.` and parses
  its payload is the library-free form of `jwtDecode`, and the signature check
  reports it under the same trace: its claims must reach an identity or
  authorization decision with no verify of the same token on the path. That
  trace, and the exemption for claims only logged or displayed, or stored only
  to say who did something where another check let the request in, which grants
  nothing until code reads that name to give access, are what keep an ordinary
  base64 decode quiet; a parser used before a separate verify is traced to that
  verify and not reported. Such a function often checks the signature by hand
  first, an HMAC compared with `crypto.timingSafeEqual`, or a `crypto.verify` or
  Web Crypto `subtle.verify`, refusing a mismatch. A hand signature check over
  input holding the segment the claims are decoded from, or the bytes decoded
  from it, ties those claims to the key holder as a library verify does,
  provided the code refuses a token on a `false`, which is all `crypto.verify`
  and `subtle.verify` give for a bad signature, the second through a promise, so
  it counts as the verify, except on a branch that skips it, while a check over
  input without that segment ties nothing the decision reads.
- **A token-endpoint ID or access token.** One source exempts a token outright
  from both JWT checks, as the Go module reads it: OpenID Connect lets a
  validated TLS channel to the token endpoint stand in for the signature of an
  ID token the client fetched there itself, and for no other ID token, so a
  token traced to the server's own token request, a POST to the token URL, is
  not reported, while one a client posts after signing in elsewhere is. A hand
  split-and-decode is the usual way such a token is read. The channel is the
  condition: Node checks the server's certificate unless `rejectUnauthorized` is
  `false` on the request, its agent or an undici dispatcher's `connect`, or
  `NODE_TLS_REJECT_UNAUTHORIZED` is `0`, so either switch, or a token URL
  written `http://`, undoes the exemption. The access token in the same response
  is exempt with it, by the module's reasoning rather than a sentence of the
  specification: the defect is a token an attacker wrote, and the channel that
  vouches for one field of the response vouches for the field beside it. Core
  makes `at_hash` optional in a hybrid flow's token response for that reason,
  while its waiver names the ID token alone and Amazon Cognito's guide asks for
  every access token's signature to be checked, so the finding is marked
  directional. RFC 9068 tells a client not to read an access token at all, but
  because its format may change, which breaks such code without letting anyone
  forge a token, so the read is not reported as something milder either. A
  device or client credentials grant is the server's own request like the
  others, so any grant counts. The token may also reach the decode through a
  library that makes the request, such as `openid-client` 6, a field of a
  server-side store or of a checked cookie, and is still the server's own as
  long as nothing else is written to that field and, for a cookie, its key is
  not in the code, where anyone who reads it could sign their own, and signs no
  value the request supplies unless the signature covers the cookie's name,
  since such a value could be sent back as the token, so the trace follows the
  value and not the name of a field, a helper or a comment. Two things end it: a
  token the request can supply, on that path alone, and a channel that is not
  checked, a token URL whose host the request names, with no list to check it
  against, included, since whoever names it writes the response. A token the
  server fetched for a client the request named is another client's and not a
  forged one, so this check passes it as it passes the ID token, while the
  claims check asks for the client where the token's signature is verified.
  Claims the server signs into a session token of its own are judged by their
  source only where it verifies that token on reading it back, or anyone could
  write them there. A token got by exchanging the caller's access token, ID
  token or assertion is unresolved, as it is for a UserInfo response, while a
  refresh is the server's own request whoever holds the refresh token. A token
  of unchecked origin is exempt by one other route, a match with the `at_hash`
  of an ID token whose signature the code verified, since the issuer's signature
  then covers it, where a missing `at_hash` is refused. A switch or a token URL
  read from configuration is judged as the module judges a configured tolerance,
  by a value the code read gives it, but first by the one the repository starts
  the service with, a fallback written in its compose file included. An
  `http://` address found that way is reported, one that names another container
  included: OpenID Connect Core and RFC 6749 require TLS at the token endpoint
  and make no exception for an internal network, on which whoever can answer the
  request writes the token. Two things speak against it. A compose file is often
  for development, and code whose own default is `https://` is now reported for
  the address its compose file gives. The module takes the declared start
  because it is the one deployment the code read shows. A process manager's
  file, or a platform's file that names the code it runs, is one as a Procfile
  is, while a Makefile target or a package script other than `start` or one
  named for production is a developer's shortcut unless a declared start runs it
  or there is no other, and one for development, such as `dev`, counts only
  then, a README not being enough, and, where nothing runs it, never for a
  setting that says it skips a verify, so that a bypass it sets is not read as
  shipped. A Dockerfile a declared start builds is read as part of it, since
  that start picks the stage and the command. A placeholder or a loopback
  address read from configuration shows no deployment, so it is unresolved,
  while a loopback `http://` address the code writes, with nothing to replace
  it, is what runs, and fails. A start that gives only such an address says
  nothing against another start's, which decides. Two declared starts of one
  service that give different answers are unresolved too, since neither says
  which is deployed, and a Helm chart or Kubernetes manifest is not read as one,
  a limit kept rather than researched. A URL taken from a discovery document at
  run time leaves the case unresolved, since the code read does not show its
  scheme, and the address the document itself came from is not judged. A switch
  or URL the code shows to fail ends the exemption even where another of its
  conditions cannot be read, but not the case where a verify may sit in a step
  whose source cannot be read. A tenant or realm in a URL's path is judged as
  its host is, since where many tenants share a host, whoever runs the tenant
  the request names writes its tokens' claims. One the request names still
  passes where the code finds the account by that tenant together with the
  subject, or by the issuer the token names, the pair OpenID Connect ties an
  account to, and gives access only inside it. A host the request names has no
  such pass, since whoever runs it writes the token's issuer too. A sign-in,
  sign-up, challenge or refresh call the server sends to the provider's own API,
  or to the login route of the application's own API, is read as the token
  request is, since the server opened that channel too and no request writes its
  answer. The sources are split. Google's guide asks for an ID token to be
  validated unless it is known to have come directly from Google, while OpenID
  Connect Core waives the signature for the token endpoint alone and Amazon
  Cognito's guide has a token verified at each sign-in, so the finding is marked
  directional, and for the application's own API no source says more than that
  general rule. Such a call that exchanges a token the request supplies is
  unresolved, as any exchange is, and a session read back from the request, as
  Supabase's `getSession` does on a server, is the request's. An SDK that builds
  its own `https://` address passes for the region or project the configuration
  gives it, and not for one the request gives, which is a host by another name.
  A token the code signs itself passes with the source its claims came from
  where it is read back from a place only such tokens are written to, since no
  one else can write there. A session whose data the client holds, such as
  `cookie-session`'s, is a cookie and not such a store. A stored token that has
  since lapsed goes on working, and neither JWT check reports it, because no one
  presents it. An unverified decode of a token a verify on the same path has
  accepted reads claims the key holder signed, so it is not reported, a
  middleware's verify included, as long as both read the same value; a route the
  middleware skips, or a second token beside the first, has no such verify. A
  verify counts only with a key the token does not supply. One fetched from the
  address in the token's own `iss`, compared with no known issuer, is a key its
  writer chose: RFC 8725, section 3.8, requires the keys to belong to the issuer
  and, where the token names a subject, says that validating it may include
  confirming that the application trusts the issuer, and section 3.10, for a
  `jku` or `x5u` address and against request forgery, suggests matching it to a
  list of allowed locations. A key set kept by `kid` alone lets one issuer's key
  verify another's token, so a key is not kept where a token naming another
  address can pick it. The other ways a token may bring its key are this
  module's own reasoning, each a case where a token's writer gains nothing: a
  key equal to one already held is that key; one vouched for by a statement a
  held key signed is as good as the statement; and where the address is itself
  the identity taken from the token, as with a DID whose document gives the key,
  or belongs to an issuer the account is found by together with the subject,
  whoever holds the key can only name themself, as long as no other claim finds
  an account or gives access. A tenant in the address of a host the code gives,
  or a single label in front of a domain it gives, is judged as one in a token
  URL is, since the provider there holds every tenant's keys. A key in the
  token's own `x5c` header is trusted where its chain, which RFC 7515 has the
  recipient validate, ends at a root the code holds, each signer a certificate
  authority, or where the code holds that certificate itself, whole or by its
  fingerprint, and a DPoP proof is verified with the key it carries, as RFC 9449
  has it. A decode only a setting turns on, a verify a setting turns off and
  claims that decide only behind a setting are each judged by the value the
  repository runs with, as an insecure default is the weakness CWE-1188 names.
  That covers a value that takes the branch, and says nothing about a protection
  that ships off and fails once it is turned on. CVSS 3.1's user guide, section
  2.3.3, scores a flaw that needs a configuration as if that configuration is
  set, so long as it is reasonable, and calls one unreasonable that disables a
  security feature or that the vendor says never to use. So a setting that turns
  on a sign-in, a kind of access, a check of the caller, or a route that holds
  one of these or gives or takes away something sold, a choice between modes
  included, is judged as if turned on, as Argo CD's advisory for tokens trusted
  once anonymous access is enabled was rated 10.0 although that access ships
  off, and the entry says the service as shipped is not exposed. A setting that
  says it skips verification, or is for development or tests, by its name, a
  comment or the value that takes the branch, is the other kind: Centrifugo's
  advisory for its named skip flag is rated 0.0, so such a setting is judged by
  its value alone. Judging a setting as turned on only adds a report, since a
  check nobody has turned on protects no one, though it does protect a decode
  that runs only once it is on. A switch nothing sets is read as the code reads
  an unset one, while a key nothing sets leaves the case unresolved, unless it
  turns on a protection that then fails, or the code is sound with it and
  without it, since a deployment has to give one. A role name or a list of users
  nothing sets is judged as set, since anyone can write a token that carries
  whatever name a deployment gives it. An empty string or a null the code writes
  is its default, since a deployment that sets nothing runs with it, though it
  shows no address. A start that leaves a whole feature off says nothing of how
  the feature behaves where another start turns it on, so the second decides,
  while two starts that treat the same token in two ways stay unresolved, save
  where one of them turns on a sign-in or a kind of access and the decode runs
  only then, since that start ships it. A record kept in a database, such as an
  identity provider an operator adds, is data and not a setting, so a branch
  that waits for one is traced. `next build` writes `production` into the code
  it compiles wherever that code writes out `process.env.NODE_ENV`, unless
  `allowDevelopmentBuild` is on, as Nitro's build does, so a branch for any
  other value is not taken there. A value read through a schema or a
  destructuring is not replaced, and is the one the start or `next start` sets.
  `aws-jwt-verify` and `google-auth-library` are named with `jsonwebtoken`,
  `jose` and `jwt-simple` as calls that verify, and another library's call
  counts where its source, read, shows it verifies; an unverified read through
  one still goes unnamed, for the reason given above. A `checkServerIdentity`
  that returns nothing for a certificate that does not match is a switch,
  because Node leaves the host name match to it, and so is one assigned over
  `tls.checkServerIdentity`, the default every request without its own takes,
  while one that compares the certificate's fingerprint or key, or its whole
  name, with one the code, its configuration or a store holds ties the channel
  to that server at least as tightly as Node's own match does. `openid-client`
  5's `callback` verifies an ID token that comes beside a query's access token,
  unless the client is set to accept an unsigned one, and the `at_hash` that
  ties the two, so a path that refuses an answer with no ID token passes. The
  off switch counts where the code read or the environment the repository starts
  the service with sets it, its declared start, the Dockerfile that builds the
  image it runs or a `.env` file that start or the code loads, and an explicit
  `rejectUnauthorized: true` on the request overrides it; a variable the
  repository does not set is unset, so the default holds. A widened or replaced
  trust store, such as `NODE_EXTRA_CA_CERTS` gives, still performs the
  certificate check OpenID Connect asks for, so only a switch that turns the
  check off undoes the exemption, and a switch only a test run sets is read as a
  decode in a test is. A signed UserInfo response the server fetched itself is
  exempt by the same reasoning, though it is no ID token: OpenID Connect
  requires TLS for every call to the UserInfo endpoint, makes a certificate
  check of the responding provider the first step in validating any UserInfo
  response, and asks for a signed one's signature only as a recommended
  addition, while its default response is plain JSON trusted on that check
  alone. A response traced to the server's own request there is therefore tied
  to the issuer, and one traced to the request, such as one a browser posts, is
  still reported. Its conditions are named in `token-rules.md` by reference to
  the token-endpoint case's, so one list governs both channels, and a userinfo
  URL taken from a discovery document leaves the case unresolved, as a token URL
  does. The response's `sub` is not required to match the ID token's: that
  comparison guards against a response about another user, not a forged one. The
  exemption also asks whose access token fetched the response, since the channel
  shows who answered and not whom the token was issued to: a backend that
  forwards a token the caller sent accepts one issued to any other application
  of the provider. It holds where the token is the server's own, or where one of
  five checks shows, before a session or access is granted, that the provider
  issued it to this application, since requiring its own token alone would
  report code that makes the check, and requiring the check alone would report
  code that uses its own token, which OpenID Connect allows. The five are the
  provider's own word on the token's client, the response's `aud`, a call that
  answers only for this application's tokens, an ID token issued to it and
  either tied to the response or the token or the only source of the user, and a
  response encrypted under a key derived from its client secret. An `aud` on the
  access token is not among them, because it names an API, and Keycloak and
  ZITADEL put other clients' ids there; a match on it alone leaves a sign-in
  unresolved, unless it names the provider's own API, which is no match, or the
  provider documents that no other client's token carries that value, which
  counts. It counts too for an API that identifies its own caller and creates
  nothing. A response encrypted to a public key is not either, since another
  client could register that key. A response the code also reads as plain JSON
  is judged branch by branch, the plain one by the check of the token's client,
  so one flaw is reported once. An API that identifies its caller by a signed
  response, with none of the five and no `aud` match, is reported, though the
  same API reading a plain response is read by none of the three: the JWT checks
  start from a decode, and the check of the token's client from a sign-in. A
  framework is judged by the path the code uses, not by what else its package
  can do. A token whose origin, or whose check, cannot be read, one a gateway
  supplies, or one got by exchanging the caller's, leaves the case unresolved,
  since a check of the new token says nothing about the old one's client. An
  exchange counts where the caller's own token passed a check, or the provider
  documents that it refuses another client's. An unverified decode that only
  refuses an access token, or only picks one of the providers the server lists,
  passes whatever form the response takes, because the provider that is then
  sent the same token refuses a forged one. An ID token the provider's own
  endpoint checked has had its signature checked there, so its other claims pass
  too once the code compares its audience. An access token's other claims, a
  role or group included, pass once the provider has accepted the token and
  either its client is compared or the provider is the application's own login
  service, where no other client registers. A provider whose server was read,
  such as Supabase's, checks the signature before it answers, so the answer
  vouches for the claims, though not for whom the token was issued to. A claim
  the user can write, such as Supabase's `user_metadata`, passes on neither,
  since a genuine token carries whatever its user put there. `openid-client` 5's
  `callback` is a path that returns a token from the request unless told to
  check the `response_type`. The claims check reads the same condition, from the
  parts of `token-rules.md` that both checks name; where a response to a
  caller's token is decoded unverified, this check reports it at `critical`, and
  where it is verified, the claims check reports it at `high`, a split accepted
  as the price of leaving neither path unread.
- **A JWT's expiry or audience left unchecked.** Named as the Python module's
  claims check is, and at its severity, **`high`**, one below the forged-token
  checks: the attacker needs a token once validly issued, so the defect extends
  a captured credential's life or reach rather than minting one. It holds two
  kinds. The first, the expiry, has three forms, each on a token traced to the
  request, since a test or a refresh flow that reissues only after a separate
  check reads an expired token on purpose. The literal one is `jsonwebtoken`'s
  `ignoreExpiration` and `ignoreNotBefore`, which turn off a check RFC 7519 says
  must hold; `jose` has no such option. The fixed verification time is decided
  by the RFC's own rule, by the same inference: the RFC compares `exp` and `nbf`
  with the current time, and `jose`'s `currentDate` and `jsonwebtoken`'s
  `clockTimestamp` replace it, so a literal time or one the request supplies is
  not the current one. An injected clock, the common legitimate use, is
  unresolved until its source is read, and is then judged by what that shows: a
  time moved back by more than the tolerance allowed below widens the check as a
  tolerance does. The large clock tolerance is reported above 5 minutes, and
  that threshold is the module's judgement, reading the RFC's "usually no more
  than a few minutes", not a number any source gives: the RFC's leeway sits
  under a MAY, and no library, guide or scanner read states a limit. Both
  libraries' options are read by one rule, since their semantics are the same.
  Both stay `high`, because the module grades the expiry by the harm, a captured
  credential's life extended, not by how long. The second kind, the audience, is
  narrowed: RFC 8725 requires the check only where one issuer serves more than
  one relying party, which one repository rarely shows, so an absent `audience`
  is reported only on a verify against a third-party identity provider's key
  set. That issuer serves many applications by design, and Google's guide states
  the harm: a token issued to another, possibly malicious, app is accepted as
  the user it names. The audience is `high` like the expiry, not lower, because
  the harm is the same, a validly issued token accepted where it was not meant
  to be; it is not `critical`, because the attacker still needs a token the
  provider issued for that user. A token the repository's own service issues and
  verifies is excluded from the audience form only, since there the issuer
  serves only this one party. Each expiry form is cleared by a later check of
  the token's time claims before its other claims are used, a second verify
  given none of the expiry options, or `exp` compared by hand with the current
  time, and `nbf` too where the call leaves that unchecked, whoever issued the
  token, since a check that refuses a lapsed token answers the `rationale`; the
  expiry options leave the `audience` option alone, so clearing them opens no
  audience gap. A hand comparison may allow at most 5 minutes of skew, the same
  reading of the RFC's "few minutes" as the tolerance threshold, so a comparison
  never clears what a `clockTolerance` of the same width is reported under; a
  `maxAge` bounds `iat`, not `exp`, so it is not one. An own-issued token's
  unchecked expiry is still reported, because a leaked one then keeps working,
  and the only read passed for it is one whose claims only choose what to revoke
  or end, since that lets no lapsed token act as its user. A key-set URL read
  from configuration does not show whose provider it is, so it is unresolved. An
  OpenID Connect `id_token_hint` verified at the provider's logout endpoint with
  expiry off, by `ignoreExpiration` or a fixed clock, is excluded when its
  signature, issuer and audience are still checked: RP-Initiated Logout requires
  the provider to validate that it issued the hint and has it accept one whose
  `exp` has passed, and the hint's claims grant no identity or access, only
  choose the session to end. With its audience or issuer unchecked as well, it
  is reported. A token the server fetched itself from the token endpoint, over a
  validated TLS channel, is exempt under the audience form by the trace the
  signature check uses, as the Go module reads it: the rationale is a token
  someone presents, and no one presents that one, which was issued to this
  client at that moment. OpenID Connect still asks the client to check its `aud`
  and `exp`, so the exemption departs from the specification's letter where no
  attack is in reach, and keeps the two checks from disagreeing about one token.
  The access token of that response is read the same way as its ID token, from a
  library, a store or a checked cookie included, and one tied to an ID token by
  `at_hash` is exempt too, since the ID token's audience, which the code
  checked, then names the client both were issued to. The request must not name
  the client the token is fetched for, unless the server's own secret goes with
  the request, or a page that signed the user in to another client could pass
  its code here. The channel, a sign-in call to the provider's own API or the
  application's own, and a URL's tenant are judged as the signature check judges
  them, by the parts of `token-rules.md` that both checks name. The clients an
  ID token's audience is accepted for must stand in a list no user can add to,
  or anyone could add the client the token was issued to, and that ID token's
  own verify is still read by this check where only its `at_hash` is used. A
  signed UserInfo response the server fetched itself is exempt the same way and
  under the same conditions, as long as the access token that fetched it is the
  server's own or is shown to be issued for this application, the condition the
  signature check reads: no one presents such a response, or the code has
  refused any fetched with another application's token. A response to a token
  the caller sent is presented by that caller, so it is reported, the attack
  this check's audience form exists for. OpenID Connect lists no `aud` or `exp`
  check among the steps that validate a UserInfo response, but has a signed
  one's `aud` be or include the client's own id, so skipping that comparison
  departs from the specification's letter only where the server's own token
  leaves no attack in reach. The expiry forms need no such clause, since each
  already needs a token traced to the request. `google-auth-library` and
  `aws-jwt-verify` are named beside the audience form because their source
  settles what they compare. The first compares no audience below 11.4.1 when
  the call gives none, though the client was built with an id, and falls back to
  that id from 11.4.1 on, so the version decides. The second makes the caller
  write `null` to skip the comparison, and, unless it requires a scope of this
  service's own API, is reported even where every client of the pool may be the
  application's own, as the same pool read through `jose` is, since nothing in
  the code says so. An expected audience read from the token itself compares the
  token with itself, so it counts as none. So does one read from the request
  that brings a third-party provider's token and compared with no list of the
  application's own, since whoever sends the token writes it, and one naming
  only the provider's own API, such as Keycloak's `account`, which other
  clients' tokens carry. In both Google's and the Cognito library the call's own
  value replaces the id the client was built with. A setting that turns one of
  these checks off is read by the start the repository declares and then by the
  code's default, as the signature check reads a setting. An audience a setting
  may leave empty is outside the check, an option or a branch of the code that
  skips the audience only while it is empty included, though not a comparison
  the code writes itself, which counts only where a value that makes it run is
  shown, since one repository rarely shows what a deployment sets.
- **Safe algorithm choices, and a list of `none`.** A key chosen by the header
  is not the defect where each key is bound to one algorithm or family, nor is a
  list holding the header's `alg` once the code has refused any outside
  asymmetric ones it fixes, since `jose` compares the two by exact match and
  binds the key's type apart from the list. `none` is reported wherever the list
  holds it, alone included, because `jsonwebtoken` given `none` and no key
  returns the payload of an unsigned token.
- **A decode in the user's own browser.** A decode there reads the token that
  signs that same user in, so whoever forges it deceives no one but themself,
  and every request is still checked by the server. It is passed only where no
  claim read from it is sent to a server that decides by it without checking the
  token, and only in the browser's own code, a client component a server merely
  renders first included, so a helper both sides import is judged by its server
  side. Choosing which links to show the token's own user, on either side, is
  display: a forged token changes only what its sender sees, so a link that is
  itself the grant, such as a pre-signed download, is left out.
- **`@nestjs/jwt` and `passport-jwt`.** Both hand a token to `jsonwebtoken`'s
  `verify`, so each is read as the call it makes, with the options it gives it.
  `@nestjs/jwt` spreads the call's options over the module's `verifyOptions`,
  and never reads `signOptions` when verifying. `passport-jwt` takes its own
  top-level options, and before 4.0.2 wrote them, unset ones included, over an
  `audience` given in `jsonWebTokenOptions`, so that one is checked only from
  4.0.2 on. The algorithm check does not name them: one whose lockfile resolves
  `jsonwebtoken` below 9.0.0 would be reported for an absent `algorithms`, with
  no real risk shown.
- **A Cognito scope in place of a client.** Cognito grants a custom scope of a
  resource server only to an app client its pool's owner gave it, so a
  `CognitoJwtVerifier` that requires a scope of this service's own API refuses
  the other clients without naming one. A scope every client can ask for, such
  as `openid`, or that every sign-in gets, such as
  `aws.cognito.signin.user.admin`, limits nothing.
- **Going on after an expired-token error.** `jsonwebtoken` and `jose` raise an
  expiry error only once the signature has matched, so code that catches that
  one error and goes on with the claims accepts a lapsed token as surely as
  `ignoreExpiration` does. It is read as that option, whatever call reads the
  claims afterwards, and a refresh flow that reissues only after a separate
  valid record still clears it.
- **A key set that signs for one application.** The audience is asked for
  because one issuer serves many applications, so a key set that signs for this
  application's own project alone needs none. Supabase's documentation shows one
  for each project and Clerk's one for each instance, and with Supabase the
  `aud` is `authenticated` by default in every project, so comparing it would
  tell nothing apart. Both can issue tokens to other parties' clients once a
  feature is turned on, signed with the same keys, so the pass ends where the
  code read shows that, or shows the repository's own sign-in front handing such
  tokens to clients that register with it. Google's, Firebase's included, and a
  Cognito pool's, an Auth0 or Entra tenant's and a Keycloak realm's sign for
  many applications, by their own documentation, so those stay in the form.
- **Another user's session ended.** A session ended on a logout token nobody
  verified is named as a decision beside a session granted, since OpenID
  Connect's back-channel logout has the token validated before any session ends,
  and gives denial of service as the reason. That anyone who can post one could
  sign another user out is this module's reading. A logout that only lists the
  id of the token sent to it ends no one else's session, so it stays clear.
- **An access token no one checked the client of.** Both JWT checks start from a
  decode, so neither sees the commoner form of the same attack, where a userinfo
  or profile endpoint answers in plain JSON, the default OpenID Connect gives
  it. The flaw is in the sign-in and not in the request: the endpoint answers
  truthfully, about whoever the token names, and the code takes that for a proof
  that the token's holder came through this application. So the `evidence` asks
  for three things, a token the caller supplies, a request that sends it, and a
  session, a token, an account or a credential another service accepts given out
  on the answer. It covers plain OAuth profile endpoints as well as OpenID
  Connect's, and endpoints that show what the token's user may do, since RFC
  6749 describes the attack for OAuth itself. One thing that clears a case is
  the provider's own word on the token's client, compared with this
  application's; the providers that give it are named with their fields, since
  the endpoint that gives the word is often called and its client left unread.
  GitHub's check of a token is read as needing no comparison, because the
  application's id and secret choose the client it asks about; its page does not
  say so outright, and its answer holds a `client_id` a caller can compare. An
  ID token that was itself checked, its audience compared with this
  application's client id included, clears a case where the answer is tied to
  it, or where the user is taken from it and the answer supplies nothing that
  names the user, finds the account, marks its email verified or grants access.
  Among the things that look like a check and are not are a status or `active`
  read alone, save from an endpoint that answers only for the calling client's
  tokens, a client id configured and never used, and a comparison that an empty
  setting skips, as Open WebUI's fix does until its list is set.
  `appsecret_proof` is listed because no page read says it refuses another app's
  token, and `state` is named beside the redirect because RFC 9700 says it does
  not help against a replaced access token. A provider that names no client is
  reported all the same, unless an exemption below clears the case or leaves it
  unresolved, since the attack works there too, and the remedy is another flow.
  The user ids some providers document as unique to each application are exempt,
  since another application's token then brings an id that matches no one here,
  but only where nothing else is matched on and no role or credential is given
  by anything else: an email reaches the same account from any application.
  LINE's is not exempt, since the channels of one provider share it and LINE's
  own guide asks for the comparison. An API that asks the endpoint on each
  request, or reads its answer from a cache keyed by that same token, is left
  out where it creates no session, token or account from the answer and hands
  over no stored session or token and no credential another service accepts: it
  is a resource server, whose question is the audience of the token, and its
  remedy differs. Linking a provider account by a user already signed in is left
  out because it hands no session to the token's holder, unless the answer
  decides whose session is issued or which account here is changed or removed.
  Where the code decodes a signed answer itself in a form the JWT checks name,
  they read it, so no answer is reported twice, and one verified in a form they
  do not name is read here, so none is left unread. An `aud` match alone, on a
  JWT access token or an introspection answer, is unresolved, unless the `aud`
  names the provider's own API, which is no match at all, or the provider
  documents that no other client's token carries it. That claim names the API a
  token is for: Keycloak by default adds each client the token holds a role of
  except the one it was issued to, so this application's own id there can mark
  another client's token, and Open WebUI's fix leaves `aud` out because it names
  resource servers and not the client. An answer signed or encrypted with this
  application's own client secret is named as a check, because a provider must
  not give two clients the same secret. One encrypted to a public key this
  application publishes is not, because no page read says that such a key shows
  which client the token was issued to. `openid-client`'s own `sub` comparison
  is named with what it needs, since the subject it is given can be the answer's
  own or the request's, which proves nothing. A path that takes only a kind of
  token the user makes by hand, which no application is given or can create or
  renew, is exempt, since no other application was issued one. That GitHub's
  `ghp_` and `github_pat_` tokens are of that kind is this module's reading of
  pages that give each kind its own prefix; none says it in those words. A
  documented prefix has to tell the kind, because calling the value a personal
  access token checks nothing and because some prefixes also start a token the
  user did not make. The provider must also document no way for an application
  to create or renew one, because some providers let an application create one.
  For GitHub's two prefixes the words name GitHub.com alone, since Enterprise
  Server 3.23 still lists, as closing down, a call that creates such a token
  from the user's password. A session that gives nothing its caller's own token
  does not is exempt too, because whoever holds that token already has what the
  session gives, or could have it as anyone can; anything kept here that is
  found, opened or given by a user, email, group, role or tenant the answer
  names ends that. An API of the product's own that issues the caller's token
  itself, and whose source is in another repository, leaves the case unresolved
  unless something else clears it, because only that source shows whether
  another application can register a client there. One that people sign in to
  other products through, or that a general OAuth or OpenID Connect client
  reaches by a configured URL, is still reported unless something else clears
  it. A hand-made token, such a session and an API of the product's own change
  nothing for a decode the JWT checks read, where the claims may be ones the
  caller wrote. Handing over a credential another service accepts counts as a
  sign-in where the server stored it, made it or got it with access of its own,
  and the provider's answer decides who gets it, whom it names or what it opens.
  It does not where the credential is shown to open nothing the caller's own
  token does not, or came from an exchange of that token that the check accepts
  as the server's own. The defect is the same one: a token issued to another
  application gets what the server's own access opens. The service that accepts
  the credential cannot notice the mistake, because the credential itself is
  genuine. The pages read that describe such servers, those of AWS, LiveKit and
  Stream, leave authenticating the user to the server that hands it over. What
  the token's user may do proves nothing about the token, which may be allowed
  less. So a hand-over that rests on a permission or a membership read for that
  user is judged like one that rests on the user's name. An entry of GitHub's
  `GET /user/installations` counts as the provider naming the token's client,
  because the endpoint lists the installations of the token's own App. The code
  must still compare the entry's App with this one: a list that is not empty, or
  a match on an account or a repository, shows nothing. That a token of another
  App never gets an entry of this one is this module's reading of the page,
  which does not say it outright. An installation's id counts only where it is
  known to be this App's, since the request can carry any. A signed link, form
  or token that only downloads or uploads one stored file, or confirms that
  files are stored, is left out. It gives what the server would by sending or
  taking that file itself, and that is an API's answer and no sign-in. A link
  that opens a list, a folder or a whole store is not left out, and neither is a
  key that signs links. Nor is a credential left out because it soon expires, or
  opens one repository, one room or one document edited live. No published
  advisory read reports a server that hands over another service's credential in
  this way; those cited here are about sessions and accounts. **Severity
  `high`**, matching the claims check's audience form: the attacker needs a
  token the provider issued for the victim, which any other application of that
  provider holds once the victim signs in to it.
- **A secret compared by plain equality.** `===` on strings is everywhere,
  so the `evidence` traces each side, one to a secret the server holds and
  one to the request, and excludes a digest looked up by hash and a
  password-hashing library's own verify. Its wording is shared with the Go
  and Python modules' checks of the same name, with the calls changed, so
  the three read the defect the same way. **Severity `medium`**, matching
  `timing-safe-compare-undone` here and the two siblings: a timing attack over
  a network needs many requests, and no primary source read quantifies how
  exploitable a JavaScript string comparison is. A membership test that
  compares element by element applies the same equality to each stored secret,
  so it is reported with the same trace: `indexOf` and `includes` compare as
  `===` does, `NaN` aside, and `some` and `find` compare as their callback
  does.
- **A timing-safe comparison undone.** The early return is quotable in the
  same function. A length check before the call is common and Node's
  documentation explains why: the call throws on unequal lengths. It leaks
  only the secret's length, so it is reported only where that length is not
  fixed and public; comparing two digests of the same size, which Node names
  as a suitable input, needs no length check and is the good form.
- **A one-time code accepted twice.** The defect is an absence, a missing
  write, so the `evidence` reads the success path to its return. Where that
  path calls code the reading cannot follow, such as a store behind an
  interface, the case is unresolved rather than reported, since the
  consumption may sit there. A stored backup or recovery code is read the same
  way. No validity window ends its replay, so one left in the stored list
  works for as long as the list does. A check against a used mark or a stored
  step refuses nothing until something writes that record, so only the write
  clears a path. A code checked at one step and consumed at a later one that
  the grant depends on is cleared by that later write. A state the acceptance
  saves on the account, such as a verified flag, does not consume the code:
  the check's statement is a verifier that accepts a code again, and a replay
  that changes nothing while the state holds acts again once something clears
  it with the code still valid.
- **XML external entities.** Of Node's XML parsers, the sources read name
  `libxmljs`, whose defaults are safe and whose options and flags turn
  substitution on, and its `libxmljs2` fork, whose source maps its options
  to the same libxml2 flags and sets none by default. The fork's release
  0.37.0 is from 2025-06-01, and its repository was still pushed to in
  2026 and not archived when read. The check reads every option either
  library defines that loads external content: entity substitution, the
  external subset, and DTD validation and attribute defaulting, which
  libxml2's own header says load the external DTD, and for validation
  external entities too. The fork compiles its own libxml2 2.9.9, so what
  its options load is that copy's behaviour, not the host's, and that copy
  has no `XML_PARSE_NO_XXE` to turn the loading off. In `libxmljs`, the
  mapping meant for `validateAttributes` reads `preserveWhitespace`
  instead, in every published release, so the check reads
  `preserveWhitespace` set true with no `dtdattr` given, by the module's
  judgement: a whitespace option reported as XXE is surprising, but it
  loads the DTD, and its documented default of true makes it a call a
  careful caller writes. `validateAttributes` stays unread until a
  published release maps it, since reporting it now would report a call
  that loads nothing. The same mapping removes a flag from `flags` when
  the option for it is given false, so such a flag is not read, again by
  the module's judgement: a parse that sets no loading flag is not this
  defect, and one rule covers all three mapped flags. `libxmljs`'s own
  libxml2 is built with HTTP off, so its loads reach local files rather
  than the network; the statement's files or network still holds, and no
  form changes for it. The check reports nothing
  for another parser or fork whose options were not read, nor for either
  library's XInclude option, which this module did not research. It also
  requires the input to come from outside the program, since a document
  the repository ships cannot carry an attacker's entity.
- **A TLS group list that drops the post-quantum key exchange.** Node's
  `ecdhCurve` replaces OpenSSL's default group list, which in OpenSSL 3.5,
  bundled from Node 24.5.0 and 22.20.0, begins with the hybrid `X25519MLKEM768`,
  so a hand-set list without an ML-KEM group stops offering it; the
  check reads every call Node documents as taking the option,
  `tls.DEFAULT_ECDH_CURVE`, and a client library documented to pass
  it on. It reads no Node version and no linked OpenSSL: a version range in
  `engines` is not the runtime, and the linked library is in no file, while
  on an older runtime the list still keeps the hybrid off once the runtime
  offers it, so the code's choice is the defect either way. Position does
  not decide, since a client lists every group it names in its supported
  groups and a server preferring a later ML-KEM group can ask for its key
  share, and NIST approves ML-KEM alone as well as in a hybrid, so naming
  any of the six ML-KEM groups passes. A test of whether the runtime
  accepts a list, and the classical fallback set when that test fails, are
  exempt by the check's own rationale, since neither drops an exchange the
  runtime would offer; a list scoped to named hosts for a peer's sake stays
  reported, its scope and reason quoted, because the code cannot show that
  the peer lacks ML-KEM. The severity is medium: the harm is a loss of
  confidentiality that waits on a quantum computer able to break the
  classical exchange, where the module keeps high and critical for an
  attack possible today, and NIST calls the threat of recording now and
  decrypting later pressing, which keeps it above low.
- **A TLS version capped below 1.3.** Every ML-KEM group is TLS 1.3 only,
  and OpenSSL offers no group whose minimum version exceeds the connection's
  maximum, so a cap at TLS 1.2 drops the hybrid as surely as a group list
  without it, and gives up the rest of TLS 1.3 besides. It is a check of its own
  rather than a second form of the group-list check, which keeps that check's
  evidence on one value. Node caps a version in five forms, and `secureProtocol`
  is the one easily missed: every value but the three `TLS_*method` names sets a
  maximum of TLS 1.2 or lower, the `SSLv23_*method` names included, whose names
  do not say so. The version is not read, for the group-list check's reason. A
  search of public code found most caps deliberate, scoped to a named
  peer or given a reason, and `secureProtocol: 'TLSv1_2_method'` recommended as
  hardening; a deliberate cap is still reported, its scope and reason quoted,
  because the code cannot show that the peer lacks TLS 1.3, and a reader can set
  it aside. A cap a configuration switch sets is judged by its shipped default,
  as the group-list check leaves out a value the code does not hold. The
  severity is the group-list check's, for the same harm.
- **A quantum-vulnerable public-key algorithm: a list, not a defect.** Added
  after the module was published, on its own approval, as the module's one check
  of kind `inventory`, because using RSA or an elliptic curve is right today and
  a migration plan still has to find each use. It is one check for every kind of
  use, so a reader gets one list, and its unit is a kind of use in a file: by
  call, one use can repeat several times, and by algorithm a single configurable
  key repeats once per value. Agreement and encryption are kept apart from
  signatures because they move first. The anchor is the call and not the
  algorithm's name, since names also sit in metadata, tables and configuration
  checks that use nothing. It covers every signature and not only a JWT's,
  because NIST retires them on the same dates and a plan built on a list of JWTs
  alone would miss an HTTP signature or a raw Ed25519 one. The entry sits where
  the code calls the library, key service or program, because that is the line
  that changes, so the callers of a project function that makes that call add
  none. An algorithm the code never names is unresolved rather than left out,
  since it tells the reader whom to ask. DSA, X25519, X448, secp256k1 and PKCS#1
  v1.5 encryption are listed although NIST's tables name none of them: they rest
  on the same mathematics, so the two dates reach them by inference, and an
  entry should not quote NIST for them. TLS handshakes are left to the two TLS
  checks, which report the configurations that lose the hybrid.

## Reading, not running

The static phase runs nothing, so a scanner such as CodeQL, Semgrep or a
library's own audit is a reference and never the mechanism. Every check is
applied by reading the call, the code around it and, where a library's
behaviour changed with a version, the lockfile. For a diff the finding sits
in the changed lines, while the declarations, the success path and the
lockfile it rests on are read where they are.

## What this does not cover

- **An API that identifies its caller by asking a userinfo endpoint on each
  request**, creates no session, token or account, and hands over no stored
  session or token and no credential another service accepts. Its question is
  whether the token was meant for that API, which the client check named here
  does not answer. The JWT checks still read such an API where its own code
  decodes a signed answer.
- **An API that reads or changes things with access of its own on a provider's
  answer**, asked for on each request, and that creates no session, token or
  account and hands over no stored session or token and no credential another
  service accepts. Whether the token was meant for that API is a question of its
  audience, as above.
- **A signed link, form or token that only downloads or uploads one stored
  file**, or confirms that files are stored, handed out on a provider's answer.
  The client check named here counts it as the server sending or taking that
  file itself, which an API may do for its caller, so it is the same question of
  audience.
- **An ID token checked by a provider's token-information endpoint alone**, with
  its `aud` compared with nothing. The token is not an access token, and the
  code decodes nothing for the JWT checks to read.
- **A token fetched for a client the request names.** Neither JWT check reads
  one where the code decodes it unverified: the signature check passes it, as it
  passes any token the server's own request brought over a sound channel, and
  the claims check reads only a verify.
- **A token its user made by hand and then gave to someone else**, who can sign
  in with it here. The client check named here passes a path that takes only
  hand-made tokens, told by a documented prefix, since no application was issued
  one.
- **A caller who names their own identity**, by an id or email the server takes
  with no token checked at all, which is a different defect.
- **A hash or key derivation that ignores input past a length limit**, such
  as bcrypt's 72 bytes. The scoped candidates for this module did not
  include it; the library that has it in JavaScript is a dependency choice
  this module did not research.
- **An absent audience on a token from any other issuer.** RFC 8725 makes
  the check conditional on an issuer serving more than one relying party,
  which a single repository rarely shows, so only a third-party identity
  provider's key set is read.
- **`xml2js` and `@xmldom/xmldom`.** Neither resolves an external entity:
  `xml2js` parses with `sax`, which handles only the five predefined
  entities and does nothing with those a DTD defines
  ([sax README](https://github.com/isaacs/sax-js), read 2026-11-26), and
  `@xmldom/xmldom` fixes its entity map to the predefined XML or HTML
  entities and ignores the SAX entity resolver
  ([dom-parser.js](https://github.com/xmldom/xmldom/blob/master/lib/dom-parser.js),
  read 2026-11-26). An external-entity check on them would report nothing.
- **`fast-xml-parser`'s entity expansion.** Its `processEntities` defaults
  to `true`, and its *Entities* page recommends `false` for untrusted XML,
  but the same page says external entities are not supported and calls
  the default limits safe for trusted XML
  ([Entities](https://github.com/NaturalIntelligence/fast-xml-parser/blob/master/docs/v4%2C%20v5/5.Entities.md),
  v5.12.1, read 2026-11-26). The harm left is expansion within those
  limits, and the library's 2026 entity advisories, one for expansion with
  no limit and several bypassing the limits added since, are each fixed in
  a later release, which a dependency audit reports from the lockfile
  better than a reading of the call does. It was proposed as a check and
  declined for that reason.
- **A certificate or token a TLS or SSH library verifies inside its own
  handshake**, which the list of quantum-vulnerable algorithms leaves out.
- **Authorization**, which turns on how an application routes every
  request rather than on one call, and is the subject of a module of its
  own.
- **Data typed without validation**, covered by the TypeScript type-safety
  module's check on untrusted data, which this module does not repeat.
- **A TLS group list set outside the code**, in an OpenSSL configuration
  file that `--openssl-config` or `OPENSSL_CONF` loads at start. Node
  documents no start flag that sets the groups, and no `**/*.ts` trigger
  reads a configuration file, so the TLS check reads only a list the code
  holds.
- **Bun's own `fetch` `tls` option**, outside the calls Node documents, so
  a group list given there is not read.
- **JavaScript files.** The checks read JavaScript as well as TypeScript,
  but the module's language is TypeScript and its triggers match
  TypeScript sources only.
