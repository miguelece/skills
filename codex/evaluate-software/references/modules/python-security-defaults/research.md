---
sources:
  - id: python-random
    title: "Python 3.15.2 documentation: random, Generate pseudo-random numbers"
    url: https://docs.python.org/3/library/random.html
    date: 2026-11-26
  - id: python-secrets
    title: "Python 3.15.2 documentation: secrets, Generate secure random numbers for managing secrets"
    url: https://docs.python.org/3/library/secrets.html
    date: 2026-11-26
  - id: owasp-forgot-password
    title: "OWASP Cheat Sheet Series: Forgot Password Cheat Sheet"
    url: https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html
    date: 2026-11-26
  - id: rfc-8725
    title: "RFC 8725: JSON Web Token Best Current Practices (BCP 225), February 2020"
    url: https://www.rfc-editor.org/rfc/rfc8725.html
    date: 2026-11-26
  - id: pyjwt-api
    title: "PyJWT documentation: API Reference (jwt.decode, get_unverified_header)"
    url: https://pyjwt.readthedocs.io/en/stable/api.html
    date: 2026-11-26
  - id: pyjwt-changelog
    title: "PyJWT documentation: Changelog (v2.0.0, algorithms required; v2.6.0, a future iat refused)"
    url: https://pyjwt.readthedocs.io/en/stable/changelog.html
    date: 2026-11-26
  - id: pyjwt-jws-source
    title: "PyJWT source, jwt/api_jws.py (decode_complete, _verify_signature)"
    url: https://github.com/jpadilla/pyjwt/blob/master/jwt/api_jws.py
    date: 2026-11-26
  - id: pyjwt-1-7-1-jws-source
    title: "PyJWT 1.7.1 source, jwt/api_jws.py (algorithms optional, header selects)"
    url: https://github.com/jpadilla/pyjwt/blob/1.7.1/jwt/api_jws.py
    date: 2018-12-07
  - id: pyjwt-2-15-1-algorithms-source
    title: "PyJWT 2.15.1 source, jwt/algorithms.py (get_default_algorithms, prepare_key per algorithm, check_crypto_key_type, HMACAlgorithm.from_jwk)"
    url: https://github.com/jpadilla/pyjwt/blob/2.15.1/jwt/algorithms.py
    date: 2026-12-03
  - id: pyjwt-2-15-1-utils-source
    title: "PyJWT 2.15.1 source, jwt/utils.py (force_bytes)"
    url: https://github.com/jpadilla/pyjwt/blob/2.15.1/jwt/utils.py
    date: 2026-12-03
  - id: pyjwt-2-15-1-jwk-source
    title: "PyJWT 2.15.1 source, jwt/api_jwk.py (PyJWK algorithm and key per kty)"
    url: https://github.com/jpadilla/pyjwt/blob/2.15.1/jwt/api_jwk.py
    date: 2026-12-03
  - id: pyjwt-2-0-0-jws-source
    title: "PyJWT 2.0.0 source, jwt/api_jws.py (_verify_signature prepares the key with the header's algorithm)"
    url: https://github.com/jpadilla/pyjwt/blob/2.0.0/jwt/api_jws.py
    date: 2026-12-03
  - id: pyjwt-2-0-0-algorithms-source
    title: "PyJWT 2.0.0 source, jwt/algorithms.py (prepare_key per algorithm)"
    url: https://github.com/jpadilla/pyjwt/blob/2.0.0/jwt/algorithms.py
    date: 2026-12-03
  - id: pyjwt-2-0-0-utils-source
    title: "PyJWT 2.0.0 source, jwt/utils.py (force_bytes)"
    url: https://github.com/jpadilla/pyjwt/blob/2.0.0/jwt/utils.py
    date: 2026-12-03
  - id: ghsa-ffqj-6fqr-9h24
    title: "GHSA-ffqj-6fqr-9h24 (CVE-2022-29217): PyJWT key confusion through non-blocklisted public key formats"
    url: https://github.com/jpadilla/pyjwt/security/advisories/GHSA-ffqj-6fqr-9h24
    date: 2022-05-12
  - id: python-jose-jws-source
    title: "python-jose 3.5.0 source, jose/jws.py (verify, _verify_signature, _load, get_unverified_claims)"
    url: https://github.com/mpdavis/python-jose/blob/3.5.0/jose/jws.py
    date: 2025-05-28
  - id: python-jose-jwt-source
    title: "python-jose source, jose/jwt.py (decode passes algorithms through)"
    url: https://github.com/mpdavis/python-jose/blob/master/jose/jwt.py
    date: 2026-11-26
  - id: openid-connect-core
    title: "OpenID Connect Core 1.0 incorporating errata set 2 (3.1.3, 3.1.3.6, 3.1.3.7, 3.1.3.8, 3.2.2.9, 3.2.2.11, 3.3.2.12, 3.3.3.6, 3.3.3.7, 5.3, 5.3.2, 5.3.4, 5.7, 8, 10.1, 10.2, 12.2, 16.11, 16.17)"
    url: https://openid.net/specs/openid-connect-core-1_0.html
    date: 2023-12-15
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
  - id: cognito-access-token
    title: "Amazon Cognito developer guide, Understanding the access token (aud, client_id, and verifying the signature)"
    url: https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-using-the-access-token.html
    date: 2026-12-30
  - id: python-keycloak-7-1-1-openid
    title: "python-keycloak v7.1.1 source, src/keycloak/keycloak_openid.py (KeycloakOpenID, its verify default, and token)"
    url: https://github.com/marcospereirampj/python-keycloak/blob/v7.1.1/src/keycloak/keycloak_openid.py
    date: 2026-02-15
  - id: authlib-1-9-11-oauth2-client
    title: "Authlib v1.9.11 source, authlib/oauth2/client.py (OAuth2Client.fetch_token, token_from_fragment)"
    url: https://github.com/authlib/authlib/blob/v1.9.11/authlib/oauth2/client.py
    date: 2026-12-02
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
  - id: mozilla-django-oidc-5-0-2-drf
    title: "mozilla-django-oidc 5.0.2 source, contrib/drf.py (OIDCAuthentication.authenticate)"
    url: https://github.com/mozilla/mozilla-django-oidc/blob/5.0.2/mozilla_django_oidc/contrib/drf.py
    date: 2026-01-05
  - id: mozilla-django-oidc-5-0-2-auth
    title: "mozilla-django-oidc 5.0.2 source, auth.py (authenticate, get_token, get_userinfo, verify_token and _verify_jws)"
    url: https://github.com/mozilla/mozilla-django-oidc/blob/5.0.2/mozilla_django_oidc/auth.py
    date: 2026-01-05
  - id: mozilla-django-oidc-4-0-1-auth
    title: "mozilla-django-oidc 4.0.1 source, auth.py (_verify_jws, decoding with josepy)"
    url: https://github.com/mozilla/mozilla-django-oidc/blob/4.0.1/mozilla_django_oidc/auth.py
    date: 2026-12-29
  - id: dj-rest-auth-7-3-2-serializers
    title: "dj-rest-auth 7.3.2 source, registration/serializers.py (SocialLoginSerializer.validate)"
    url: https://github.com/iMerica/dj-rest-auth/blob/7.3.2/dj_rest_auth/registration/serializers.py
    date: 2026-12-27
  - id: drf-social-oauth2-3-5-1-grants
    title: "drf-social-oauth2 3.5.1 source, oauth2_grants.py (backend.do_auth with the request's token)"
    url: https://github.com/wagnerdelima/drf-social-oauth2/blob/3.5.1/drf_social_oauth2/oauth2_grants.py
    date: 2026-12-09
  - id: social-core-7-4-0-oauth
    title: "social-core 7.4.0 source, backends/oauth.py (BaseOAuth2.do_auth, which calls user_data)"
    url: https://github.com/python-social-auth/social-core/blob/7.4.0/social_core/backends/oauth.py
    date: 2026-12-10
  - id: oidc-rp-initiated-logout
    title: "OpenID Connect RP-Initiated Logout 1.0 (final, September 2022), section 2, id_token_hint"
    url: https://openid.net/specs/openid-connect-rpinitiated-1_0.html#RPLogout
    date: 2026-12-03
  - id: python-hmac
    title: "Python 3.15.2 documentation: hmac, Keyed-Hashing for Message Authentication (compare_digest)"
    url: https://docs.python.org/3/library/hmac.html
    date: 2026-11-26
  - id: python-membership
    title: "Python 3.15.2 documentation: Expressions, section 6.10.2, Membership test operations"
    url: https://docs.python.org/3/reference/expressions.html#membership-test-operations
    date: 2026-12-03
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
  - id: pyotp-docs
    title: "PyOTP documentation (verify is stateless, replay prevention)"
    url: https://pyauth.github.io/pyotp/
    date: 2026-11-26
  - id: codeql-py-xxe
    title: "CodeQL query help: XML external entity expansion (py/xxe)"
    url: https://codeql.github.com/codeql-query-help/python/py-xxe/
    date: 2026-11-26
  - id: owasp-xxe
    title: "OWASP Cheat Sheet Series: XML External Entity Prevention Cheat Sheet"
    url: https://cheatsheetseries.owasp.org/cheatsheets/XML_External_Entity_Prevention_Cheat_Sheet.html
    date: 2026-11-26
  - id: lxml-faq
    title: "lxml FAQ: How do I use lxml safely as a web-service endpoint?"
    url: https://lxml.de/FAQ.html
    date: 2026-11-26
  - id: lxml-changes
    title: "lxml CHANGES.txt (5.0.0, LP#1742885; 6.1.0, LP#2146291)"
    url: https://github.com/lxml/lxml/blob/master/CHANGES.txt
    date: 2026-11-26
  - id: python-xml
    title: "Python 3.15.2 documentation: XML Processing Modules, XML security"
    url: https://docs.python.org/3/library/xml.html
    date: 2026-11-26
  - id: python-sax-handler
    title: "Python 3.15.2 documentation: xml.sax.handler (feature_external_ges)"
    url: https://docs.python.org/3/library/xml.sax.handler.html
    date: 2026-11-26
  - id: pyjwt-jwt-source
    title: "PyJWT source, jwt/api_jwt.py (decode_complete, _merge_options, _validate_claims)"
    url: https://github.com/jpadilla/pyjwt/blob/master/jwt/api_jwt.py
    date: 2026-11-26
  - id: pyjwt-1-7-1-jwt-source
    title: "PyJWT 1.7.1 source, jwt/api_jwt.py (decode, verify=False)"
    url: https://github.com/jpadilla/pyjwt/blob/1.7.1/jwt/api_jwt.py
    date: 2018-12-07
  - id: authlib-jwt-docs
    title: "Authlib documentation: JSON Web Token (JWT), authlib.jose"
    url: https://docs.authlib.org/en/latest/jose/jwt.html
    date: 2026-11-26
  - id: authlib-jose-source
    title: "Authlib source, authlib/jose/__init__.py (the default jwt instance)"
    url: https://github.com/authlib/authlib/blob/master/authlib/jose/__init__.py
    date: 2026-11-26
  - id: ghsa-5357-c2jx-v7qh
    title: "GHSA-5357-c2jx-v7qh (CVE-2024-37568): Authlib algorithm confusion with asymmetric public keys"
    url: https://github.com/advisories/GHSA-5357-c2jx-v7qh
    date: 2024-06-09
  - id: joserfc-jwt-guide
    title: "joserfc documentation: JSON Web Token guide (decode, JWTClaimsRegistry)"
    url: https://jose.authlib.org/en/guide/jwt/
    date: 2026-11-26
  - id: rfc-7519
    title: "RFC 7519: JSON Web Token (JWT), May 2015"
    url: https://www.rfc-editor.org/rfc/rfc7519.html
    date: 2026-11-26
  - id: authlib-1-9-11-claims-source
    title: "Authlib v1.9.11 source, authlib/jose/rfc7519/claims.py (JWTClaims.validate, validate_aud)"
    url: https://github.com/authlib/authlib/blob/v1.9.11/authlib/jose/rfc7519/claims.py
    date: 2026-12-09
  - id: joserfc-1-8-0-claims-source
    title: "joserfc 1.8.0 source, src/joserfc/_rfc7519/claims.py (JWTClaimsRegistry.validate, validate_aud, check_value)"
    url: https://github.com/authlib/joserfc/blob/1.8.0/src/joserfc/_rfc7519/claims.py
    date: 2026-12-09
  - id: pyjwt-2-15-1-jwt-source
    title: "PyJWT 2.15.1 source, jwt/api_jwt.py (decode, decode_complete, _validate_claims, leeway)"
    url: https://github.com/jpadilla/pyjwt/blob/2.15.1/jwt/api_jwt.py
    date: 2026-12-09
  - id: python-jose-3-5-0-jwt-source
    title: "python-jose 3.5.0 source, jose/jwt.py (_validate_claims, _validate_nbf, _validate_exp, _validate_at_hash, leeway)"
    url: https://github.com/mpdavis/python-jose/blob/3.5.0/jose/jwt.py
    date: 2025-05-28
  - id: pyjwt-2-15-1-jws-source
    title: "PyJWT 2.15.1 source, jwt/api_jws.py (PyJWS._load, _verify_signature, _decode_base64url_segment)"
    url: https://github.com/jpadilla/pyjwt/blob/2.15.1/jwt/api_jws.py
    date: 2026-12-11
  - id: codeql-py-jwt-model
    title: "CodeQL experimental Python query py/jwt-missing-verification, JWTMissingSecretOrPublicKeyVerification.ql, and its JwtDecoding models in experimental/semmle/python/libraries/, at commit c3ac1512cf4c6580f68e5f71cd94612ceceb9d2f"
    url: https://github.com/github/codeql/blob/c3ac1512cf4c6580f68e5f71cd94612ceceb9d2f/python/ql/src/experimental/Security/CWE-347/JWTMissingSecretOrPublicKeyVerification.ql
    date: 2026-12-11
  - id: codeql-py-xml-bomb
    title: "CodeQL query help: XML internal entity expansion (py/xml-bomb)"
    url: https://codeql.github.com/codeql-query-help/python/py-xml-bomb/
    date: 2026-11-26
  - id: requests-2-34-2-sessions-source
    title: "requests v2.34.2 source, src/requests/sessions.py (Session.__init__ verify=True, merge_environment_settings reads REQUESTS_CA_BUNDLE and CURL_CA_BUNDLE)"
    url: https://github.com/psf/requests/blob/v2.34.2/src/requests/sessions.py
    date: 2026-05-14
  - id: requests-2-34-2-adapters-source
    title: "requests v2.34.2 source, src/requests/adapters.py (HTTPAdapter.cert_verify, _urllib3_request_context, init_poolmanager)"
    url: https://github.com/psf/requests/blob/v2.34.2/src/requests/adapters.py
    date: 2026-05-14
  - id: requests-2-27-1-sessions-source
    title: "requests v2.27.1 source, requests/sessions.py (merge_environment_settings replaces a verify of True or None with REQUESTS_CA_BUNDLE or CURL_CA_BUNDLE, with no fallback to verify)"
    url: https://github.com/psf/requests/blob/v2.27.1/requests/sessions.py
    date: 2022-01-05
  - id: requests-2-27-1-adapters-source
    title: "requests v2.27.1 source, requests/adapters.py (HTTPAdapter.cert_verify sets CERT_NONE for a false verify)"
    url: https://github.com/psf/requests/blob/v2.27.1/requests/adapters.py
    date: 2022-01-05
  - id: requests-2-34-2-history
    title: "requests v2.34.2 HISTORY.md (2.28.0, empty CURL_CA_BUNDLE; 2.32.0, verify=False reused across a Session)"
    url: https://github.com/psf/requests/blob/v2.34.2/HISTORY.md
    date: 2026-05-14
  - id: urllib3-2-8-0-connection-source
    title: "urllib3 2.8.0 source, src/urllib3/connection.py (_ssl_wrap_socket_and_match_hostname sets verify_mode from cert_reqs and matches the host name)"
    url: https://github.com/urllib3/urllib3/blob/2.8.0/src/urllib3/connection.py
    date: 2026-09-15
  - id: urllib3-2-8-0-poolmanager-source
    title: "urllib3 2.8.0 source, src/urllib3/poolmanager.py (_merge_pool_kwargs keeps every pool manager keyword a request does not override)"
    url: https://github.com/urllib3/urllib3/blob/2.8.0/src/urllib3/poolmanager.py
    date: 2026-09-15
  - id: urllib3-1-26-20-connection-source
    title: "urllib3 1.26.20 source, src/urllib3/connection.py (HTTPSConnection.connect matches the host name only while assert_hostname is not False)"
    url: https://github.com/urllib3/urllib3/blob/1.26.20/src/urllib3/connection.py
    date: 2024-08-29
  - id: httpx-0-29-0-config-source
    title: "httpx 0.29.0 source, httpx/_config.py (create_ssl_context per verify value, SSL_CERT_FILE and SSL_CERT_DIR)"
    url: https://github.com/encode/httpx/blob/0.29.0/httpx/_config.py
    date: 2026-11-26
  - id: aiohttp-3-14-5-client-reqrep-source
    title: "aiohttp v3.14.5 source, aiohttp/client_reqrep.py (_merge_ssl_params turns verify_ssl=False into ssl=False)"
    url: https://github.com/aio-libs/aiohttp/blob/v3.14.5/aiohttp/client_reqrep.py
    date: 2026-10-11
  - id: aiohttp-3-14-5-client-source
    title: "aiohttp v3.14.5 source, aiohttp/client.py (ClientSession._request takes ssl, verify_ssl and ssl_context)"
    url: https://github.com/aio-libs/aiohttp/blob/v3.14.5/aiohttp/client.py
    date: 2026-10-11
  - id: aiohttp-3-14-5-connector-source
    title: "aiohttp v3.14.5 source, aiohttp/connector.py (TCPConnector verify_ssl and ssl, _get_ssl_context, _make_ssl_context)"
    url: https://github.com/aio-libs/aiohttp/blob/v3.14.5/aiohttp/connector.py
    date: 2026-10-11
  - id: cpython-3-15-3-ssl-source
    title: "CPython v3.15.3 source, Lib/ssl.py (create_default_context, _create_unverified_context, _create_default_https_context)"
    url: https://github.com/python/cpython/blob/v3.15.3/Lib/ssl.py
    date: 2026-12-08
  - id: cpython-3-15-3-http-client-source
    title: "CPython v3.15.3 source, Lib/http/client.py (_create_https_context, HTTPSConnection's default context)"
    url: https://github.com/python/cpython/blob/v3.15.3/Lib/http/client.py
    date: 2026-12-08
  - id: cpython-3-15-3-urllib-request-source
    title: "CPython v3.15.3 source, Lib/urllib/request.py (urlopen context, HTTPSHandler context and check_hostname)"
    url: https://github.com/python/cpython/blob/v3.15.3/Lib/urllib/request.py
    date: 2026-12-08
  - id: pep-476
    title: "PEP 476: Enabling certificate verification by default for stdlib http clients (Opting out)"
    url: https://github.com/python/peps/blob/b39aefe6614b4e8a925d07c4b3ed47e147236dbe/peps/pep-0476.rst
    date: 2025-02-01
  - id: ghsa-9wx4-h78v-vm56
    title: "GHSA-9wx4-h78v-vm56 (CVE-2024-35195): requests Session does not verify requests after a first request with verify=False"
    url: https://github.com/psf/requests/security/advisories/GHSA-9wx4-h78v-vm56
    date: 2024-05-20
  - id: cpython-3-15-3-ssl-docs
    title: "CPython v3.15.3 source, Doc/library/ssl.rst (SSLContext.set_groups, get_groups, set_ecdh_curve, OPENSSL_VERSION_INFO, maximum_version, PROTOCOL_TLSv1_2, PROTOCOL_SSLv3, OP_NO_TLSv1_3)"
    url: https://github.com/python/cpython/blob/v3.15.3/Doc/library/ssl.rst
    date: 2026-12-08
  - id: cpython-3-15-3-ssl-module-source
    title: "CPython v3.15.3 source, Modules/_ssl.c (_ssl__SSLContext_set_groups_impl, get_groups_impl, set_ecdh_curve_impl, _ssl__SSLContext_impl, set_min_max_proto_version)"
    url: https://github.com/python/cpython/blob/v3.15.3/Modules/_ssl.c
    date: 2026-12-08
  - id: cpython-3-15-3-windows-externals
    title: "CPython v3.15.3 source, PCbuild/get_externals.bat (the OpenSSL the Windows build fetches)"
    url: https://github.com/python/cpython/blob/v3.15.3/PCbuild/get_externals.bat
    date: 2026-12-08
  - id: cpython-3-15-3-macos-installer-build
    title: "CPython v3.15.3 source, Mac/BuildScript/build-installer.py (the OpenSSL the macOS installer builds)"
    url: https://github.com/python/cpython/blob/v3.15.3/Mac/BuildScript/build-installer.py
    date: 2026-12-08
  - id: openssl-3-5-10-set1-curves-doc
    title: "OpenSSL openssl-3.5.10 source, doc/man3/SSL_CTX_set1_curves.pod (SSL_CTX_set1_groups, SSL_CTX_set1_groups_list, the group list syntax)"
    url: https://github.com/openssl/openssl/blob/openssl-3.5.10/doc/man3/SSL_CTX_set1_curves.pod
    date: 2026-12-01
  - id: openssl-3-5-10-t1-lib-source
    title: "OpenSSL openssl-3.5.10 source, ssl/t1_lib.c (TLS_DEFAULT_GROUP_LIST, nid_to_group, tls1_set_groups, tls_valid_group)"
    url: https://github.com/openssl/openssl/blob/openssl-3.5.10/ssl/t1_lib.c
    date: 2026-12-01
  - id: openssl-3-5-10-s3-lib-source
    title: "OpenSSL openssl-3.5.10 source, ssl/s3_lib.c (SSL_CTRL_SET_TMP_ECDH)"
    url: https://github.com/openssl/openssl/blob/openssl-3.5.10/ssl/s3_lib.c
    date: 2026-12-01
  - id: openssl-3-5-10-tls-depr-source
    title: "OpenSSL openssl-3.5.10 source, ssl/tls_depr.c (ssl_set_tmp_ecdh_groups)"
    url: https://github.com/openssl/openssl/blob/openssl-3.5.10/ssl/tls_depr.c
    date: 2026-12-01
  - id: openssl-3-5-10-capabilities-source
    title: "OpenSSL openssl-3.5.10 source, providers/common/capabilities.c (the TLS group names, ML-KEM groups included, and each group's minimum TLS version)"
    url: https://github.com/openssl/openssl/blob/openssl-3.5.10/providers/common/capabilities.c
    date: 2026-12-01
  - id: openssl-3-5-10-news
    title: "OpenSSL openssl-3.5.10 source, NEWS.md (OpenSSL 3.5.0's default TLS groups and key shares)"
    url: https://github.com/openssl/openssl/blob/openssl-3.5.10/NEWS.md
    date: 2026-12-01
  - id: openssl-3-5-10-ssl-conf-cmd-doc
    title: "OpenSSL openssl-3.5.10 source, doc/man3/SSL_CONF_cmd.pod (the Groups, Curves, MaxProtocol and Protocol commands)"
    url: https://github.com/openssl/openssl/blob/openssl-3.5.10/doc/man3/SSL_CONF_cmd.pod
    date: 2026-12-01
  - id: openssl-3-5-10-openssl-env-doc
    title: "OpenSSL openssl-3.5.10 source, doc/man7/openssl-env.pod (OPENSSL_CONF)"
    url: https://github.com/openssl/openssl/blob/openssl-3.5.10/doc/man7/openssl-env.pod
    date: 2026-12-01
  - id: pyopenssl-26-5-1-ssl-source
    title: "pyOpenSSL 26.5.1 source, src/OpenSSL/SSL.py (Context.set_tmp_ecdh, Context's methods, set_max_proto_version, set_options)"
    url: https://github.com/pyca/pyopenssl/blob/26.5.1/src/OpenSSL/SSL.py
    date: 2026-12-02
  - id: nist-ir-8547
    title: "NIST IR 8547: Transition to Post-Quantum Cryptography Standards, final, October 2026 (sections 1, 3.1.2, 3.2, 3.2.1, 3.2.2, 4.1.1 and 4.1.2, Tables 2, 4 and 5)"
    url: https://doi.org/10.6028/NIST.IR.8547
    date: 2026-12-11
  - id: nist-ir-8547-draft
    title: "NIST IR 8547, initial public draft, November 2024 (Tables 2 and 4, dates by security strength)"
    url: https://nvlpubs.nist.gov/nistpubs/ir/2024/NIST.IR.8547.ipd.pdf
    date: 2024-11-12
  - id: rfc-8446
    title: "RFC 8446: The Transport Layer Security (TLS) Protocol Version 1.3, August 2018 (section 1.2, major differences from TLS 1.2)"
    url: https://www.rfc-editor.org/rfc/rfc8446#section-1.2
    date: 2026-12-11
  - id: github-code-search-tls-maximum-version
    title: "GitHub code search for maximum_version = ssl.TLSVersion.TLSv1_2 in Python, read by the matched fragments, best match first"
    url: https://github.com/search?q=%22maximum_version+%3D+ssl.TLSVersion.TLSv1_2%22+language%3APython&type=code
    date: 2026-12-11
  - id: cryptography-51-0-1-asymmetric
    title: "pyca/cryptography 51.0.1 source, hazmat/primitives/asymmetric (rsa.py, dsa.py, ec.py, ed25519.py, ed448.py, x25519.py, x448.py, dh.py, mlkem.py and mldsa.py)"
    url: https://github.com/pyca/cryptography/tree/51.0.1/src/cryptography/hazmat/primitives/asymmetric
    date: 2026-12-04
  - id: cryptography-51-0-1-x509
    title: "pyca/cryptography 51.0.1 source, x509/base.py (sign of the certificate, request and revocation list builders)"
    url: https://github.com/pyca/cryptography/blob/51.0.1/src/cryptography/x509/base.py
    date: 2026-12-04
  - id: cryptography-51-0-1-hpke
    title: "pyca/cryptography 51.0.1 source, backend/hpke.rs (the KEM list)"
    url: https://github.com/pyca/cryptography/blob/51.0.1/src/rust/src/backend/hpke.rs
    date: 2026-12-04
  - id: pynacl-1-6-2-public
    title: "PyNaCl 1.6.2 source, nacl/public.py (PrivateKey, Box, SealedBox)"
    url: https://github.com/pyca/pynacl/blob/1.6.2/src/nacl/public.py
    date: 2026-01-01
  - id: pynacl-1-6-2-signing
    title: "PyNaCl 1.6.2 source, nacl/signing.py (SigningKey, VerifyKey)"
    url: https://github.com/pyca/pynacl/blob/1.6.2/src/nacl/signing.py
    date: 2026-01-01
  - id: pycryptodome-4-8-1-source
    title: "PyCryptodome 4.8.1 source, lib/Crypto (PublicKey, Signature, Cipher and Protocol)"
    url: https://github.com/Legrandin/pycryptodome/tree/v4.8.1/lib/Crypto
    date: 2026-12-26
  - id: python-jose-3-5-0-constants
    title: "python-jose 3.5.0 source, jose/constants.py (ALGORITHMS)"
    url: https://github.com/mpdavis/python-jose/blob/3.5.0/jose/constants.py
    date: 2025-05-28
  - id: authlib-1-9-11-jose
    title: "Authlib 1.9.11 source, authlib/jose/__init__.py (the default jwt instance's algorithms)"
    url: https://github.com/authlib/authlib/blob/v1.9.11/authlib/jose/__init__.py
    date: 2026-12-02
  - id: joserfc-1-8-0-jws-algs
    title: "joserfc 1.8.0 source, _rfc7518/jws_algs.py and _rfc9864/jws_eddsa.py (signature algorithms)"
    url: https://github.com/authlib/joserfc/blob/1.8.0/src/joserfc/_rfc7518/jws_algs.py
    date: 2026-11-03
  - id: python-public-key-use-sample
    title: "Ten public Python repositories read by hand, GSA/datagov-harvester 418cc05a, hypothesis/lms e2703664, sbomify/sbomify 2d8e08e1, HKUDS/nanobot 548a1524, PrefectHQ/fastmcp 18abde50, aliyun/aliyun-oss-python-sdk eb329ec9, zulip/zulip 7b04c749, paramiko/paramiko e9307326, cyzus/suzent e0111884 and dajiaji/pyseto ba405c21"
    url: https://github.com/dajiaji/pyseto/tree/ba405c21915f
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
  - id: google-api-python-client-v2-204-1-oauth2
    title: "google-api-python-client v2.204.1, discovery_cache/documents/oauth2.v2.json (tokeninfo, userinfo.get)"
    url: https://github.com/googleapis/google-api-python-client/blob/v2.204.1/googleapiclient/discovery_cache/documents/oauth2.v2.json
    date: 2026-12-10
  - id: authlib-1-10-0-sync-openid
    title: "Authlib v1.10.0 source, integrations/base_client/sync_openid.py (userinfo, _parse_json_userinfo, _validate_signed_userinfo)"
    url: https://github.com/authlib/authlib/blob/v1.10.0/authlib/integrations/base_client/sync_openid.py
    date: 2026-12-21
  - id: pygithub-2-11-0-mainclass
    title: "PyGithub v2.11.0 source, github/MainClass.py (Github.get_user)"
    url: https://github.com/PyGithub/PyGithub/blob/v2.11.0/github/MainClass.py
    date: 2026-12-04
  - id: social-core-7-4-0-google
    title: "social-core 7.4.0 source, backends/google.py (validate_token_audience)"
    url: https://github.com/python-social-auth/social-core/blob/7.4.0/social_core/backends/google.py
    date: 2026-12-10
  - id: social-core-7-4-0-github
    title: "social-core 7.4.0 source, backends/github.py (_validate_token_audience)"
    url: https://github.com/python-social-auth/social-core/blob/7.4.0/social_core/backends/github.py
    date: 2026-12-10
  - id: social-core-7-4-0-changelog
    title: "social-core 7.4.0 CHANGELOG.md (7.3.0 and 7.4.0)"
    url: https://github.com/python-social-auth/social-core/blob/7.4.0/CHANGELOG.md
    date: 2026-12-10
  - id: google-auth-2-63-7-id-token
    title: "google-auth v2.63.7 source, google/oauth2/id_token.py (verify_oauth2_token)"
    url: https://github.com/googleapis/google-cloud-python/blob/google-auth-v2.63.7/packages/google-auth/google/oauth2/id_token.py
    date: 2026-12-15
  - id: joserfc-1-8-0-jwt
    title: "joserfc 1.8.0 source, src/joserfc/jwt.py (decode)"
    url: https://github.com/authlib/joserfc/blob/1.8.0/src/joserfc/jwt.py
    date: 2026-11-03
  - id: authlib-1-9-11-jwt
    title: "Authlib v1.9.11 source, authlib/jose/rfc7519/jwt.py (JsonWebToken.decode)"
    url: https://github.com/authlib/authlib/blob/v1.9.11/authlib/jose/rfc7519/jwt.py
    date: 2026-12-02
  - id: python-jose-3-5-0-cryptography-backend
    title: "python-jose 3.5.0 source, jose/backends/cryptography_backend.py (CryptographyRSAKey.verify, CryptographyECKey.verify)"
    url: https://github.com/mpdavis/python-jose/blob/3.5.0/jose/backends/cryptography_backend.py
    date: 2025-05-28
  - id: flask-3-1-2-quickstart
    title: "Flask 3.1.2 documentation, docs/quickstart.rst (Sessions)"
    url: https://github.com/pallets/flask/blob/3.1.2/docs/quickstart.rst
    date: 2025-08-19
  - id: boto3-1-45-10-session
    title: "Boto3 1.45.10 documentation, Session.client (use_ssl, verify, endpoint_url)"
    url: https://boto3.amazonaws.com/v1/documentation/api/latest/reference/core/session.html
    date: 2026-12-30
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
    title: "supabase-js v2.121.0 source, packages/core/auth-js/src/GoTrueClient.ts (signInWithPassword, getSession)"
    url: https://github.com/supabase/supabase-js/blob/v2.121.0/packages/core/auth-js/src/GoTrueClient.ts
    date: 2026-12-21
  - id: aws-sdk-endpoints
    title: "AWS SDKs and Tools reference guide, Service-specific endpoints (AWS_ENDPOINT_URL, endpoint_url)"
    url: https://docs.aws.amazon.com/sdkref/latest/guide/feature-ss-endpoints.html
    date: 2026-12-30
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
  - id: urllib3-2-8-0-changes
    title: "urllib3 2.8.0 changelog, CHANGES.rst (1.25: require and validate certificates by default)"
    url: https://github.com/urllib3/urllib3/blob/2.8.0/CHANGES.rst
    date: 2026-09-15
  - id: google-auth-oauthlib-1-6-0-flow
    title: "google-auth-oauthlib 1.6.0 source, google_auth_oauthlib/flow.py (Flow.from_client_secrets_file, fetch_token, credentials)"
    url: https://github.com/googleapis/google-cloud-python/blob/google-auth-oauthlib-v1.6.0/packages/google-auth-oauthlib/google_auth_oauthlib/flow.py
    date: 2026-12-15
  - id: joserfc-1-8-0-jws
    title: "joserfc 1.8.0 source, src/joserfc/jws.py (deserialize_compact, validate_compact)"
    url: https://github.com/authlib/joserfc/blob/1.8.0/src/joserfc/jws.py
    date: 2026-11-03
  - id: authlib-1-10-0-jws
    title: "Authlib v1.10.0 source, authlib/jose/rfc7515/jws.py (JsonWebSignature.deserialize_compact)"
    url: https://github.com/authlib/authlib/blob/v1.10.0/authlib/jose/rfc7515/jws.py
    date: 2026-12-21
  - id: rfc-8417-security-event-token
    title: "RFC 8417, Security Event Token (SET), sections 2.2 (Core SET Claims) and 4.1 (Distinguishing SETs from ID Tokens)"
    url: https://www.rfc-editor.org/rfc/rfc8417.html#section-2.2
    date: 2018-07-01
  - id: apple-jws-transaction-decoded-payload
    title: "Apple Developer Documentation, App Store Server API: JWSTransactionDecodedPayload (bundleId, expiresDate, signedDate)"
    url: https://developer.apple.com/documentation/appstoreserverapi/jwstransactiondecodedpayload
    date: 2026-12-31
  - id: apple-jws-renewal-info-decoded-payload
    title: "Apple Developer Documentation, App Store Server API: JWSRenewalInfoDecodedPayload (names no app)"
    url: https://developer.apple.com/documentation/appstoreserverapi/jwsrenewalinfodecodedpayload
    date: 2026-12-31
  - id: apple-jws-decoded-header
    title: "Apple Developer Documentation, App Store Server API: JWSDecodedHeader (x5c, the certificate chain and its order)"
    url: https://developer.apple.com/documentation/appstoreserverapi/jwsdecodedheader
    date: 2026-12-31
  - id: apple-notification-v2-decoded-payload
    title: "Apple Developer Documentation, App Store Server Notifications: responseBodyV2DecodedPayload"
    url: https://developer.apple.com/documentation/appstoreservernotifications/responsebodyv2decodedpayload
    date: 2026-12-31
  - id: apple-notification-v2-data
    title: "Apple Developer Documentation, App Store Server Notifications: data (appAppleId, bundleId)"
    url: https://developer.apple.com/documentation/appstoreservernotifications/data
    date: 2026-12-31
  - id: apple-app-store-server-library-4-0-0-verifier
    title: "Apple app-store-server-library-python v4.0.0 source, appstoreserverlibrary/signed_data_verifier.py (SignedDataVerifier, _verify_notification, _ChainVerifier)"
    url: https://github.com/apple/app-store-server-library-python/blob/v4.0.0/appstoreserverlibrary/signed_data_verifier.py
    date: 2026-12-18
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
  - id: supabase-py-2-34-3-auth
    title: "supabase-py v2.34.3 source, src/auth/src/supabase_auth/_sync/gotrue_client.py (get_user, get_claims)"
    url: https://github.com/supabase/supabase-py/blob/v2.34.3/src/auth/src/supabase_auth/_sync/gotrue_client.py
    date: 2026-12-17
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
  - id: pyoidc-1-8-1-userinfo
    title: "pyoidc 1.8.1 source, src/oic/oic/__init__.py (do_user_info_request)"
    url: https://github.com/CZ-NIC/pyoidc/blob/8ff605671318be44e2c9d78efe32b5cb50651746/src/oic/oic/__init__.py
    date: 2026-12-07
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
  - id: random-is-not-for-secrets
    claim: >-
      The `random` module's generators are completely deterministic and
      must not be used for security purposes; Python's documentation names
      the `secrets` module for security and cryptographic uses, and says
      `randbytes` should not be used to generate security tokens.
    confidence: strong
    sources: [python-random, python-secrets]
  - id: secrets-need-a-csprng
    claim: >-
      `secrets` generates cryptographically strong random numbers for
      passwords, account authentication and security tokens, and is to be
      used in preference to `random`; password reset tokens are to be
      generated with a cryptographically secure random number generator.
    confidence: strong
    sources: [python-secrets, owasp-forgot-password]
  - id: jwt-header-names-its-own-algorithm
    claim: >-
      A signed JWT carries its own algorithm in its header, an attacker can
      change it to `none` or from `RS256` to `HS256`, and some libraries
      trust it; the verifier must be able to specify the algorithms it
      accepts, and each key is used with exactly one algorithm. PyJWT's
      documentation warns against computing `algorithms` from the token's
      own `alg`, and says the unverified header is not to be trusted
      before the signature is verified.
    confidence: strong
    sources: [rfc-8725, pyjwt-api]
  - id: pyjwt-requires-algorithms-from-2
    claim: >-
      PyJWT 1.x accepted a `decode` with no `algorithms`, warning only, and
      used the header's `alg` to choose the algorithm; 2.0.0, released
      2020-12-22, requires an explicit `algorithms` by default, and its
      current source refuses a verifying decode without one unless the key
      is a `PyJWK`, which binds the key's own algorithm. Before 2.4.0,
      passing every default algorithm let an HMAC algorithm verify against
      an asymmetric public key.
    confidence: evidenced
    sources: [pyjwt-changelog, pyjwt-jws-source, pyjwt-1-7-1-jws-source, ghsa-ffqj-6fqr-9h24]
  - id: pyjwt-key-object-confines-the-algorithm
    claim: >-
      From 2.0.0, PyJWT prepares a key that is not a `PyJWK` with the
      algorithm the header names, and that preparation confines the header
      to the key's own family: the HMAC algorithms pass the key through
      `force_bytes`, which raises `TypeError` for anything but `str` or
      `bytes`; `none` refuses any key but an empty one and never verifies;
      the RSA, RSA-PSS and EC algorithms return a key object of their own
      family and raise `TypeError` for any other non-text value; and the
      EdDSA algorithm refuses a key object of another family. A `PyJWK`
      built from an `oct` JWK selects `HS256` and holds the decoded `k` as
      raw bytes, which no asymmetric algorithm loads as a key.
    confidence: evidenced
    sources: [pyjwt-2-15-1-algorithms-source, pyjwt-2-15-1-utils-source, pyjwt-2-15-1-jwk-source, pyjwt-2-0-0-jws-source, pyjwt-2-0-0-algorithms-source, pyjwt-2-0-0-utils-source, pyjwt-jws-source]
  - id: python-jose-accepts-any-algorithm-by-default
    claim: >-
      python-jose's `jwt.decode` defaults `algorithms` to `None` and passes
      it through to `jws.verify`, whose allow-list check is skipped when it
      is `None`, so the token header's `alg` builds the key and selects the
      verification, as of 3.5.0, the latest release when read.
    confidence: evidenced
    sources: [python-jose-jws-source, python-jose-jwt-source]
  - id: authlib-default-instance-accepts-every-algorithm
    claim: >-
      Authlib's default `jwt` instance is built with every supported JWS
      algorithm, HMAC, RSA, ECDSA, RSA-PSS and EdDSA, without `none`, and
      its decode reads the token header's `alg`; the documentation says
      never to combine symmetric and asymmetric schemes, naming the
      signature bypass CVE-2016-10555, and below 1.3.1 an HMAC
      verification accepted any asymmetric public key as its secret when
      the call named no algorithm, as CVE-2024-37568. `authlib.jose` is
      deprecated since 1.7, for removal in 2.0, in favour of `joserfc`.
    confidence: evidenced
    sources: [authlib-jwt-docs, authlib-jose-source, ghsa-5357-c2jx-v7qh]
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
      provided the token is rejected unless the decode with that key
      succeeds.
    confidence: strong
    sources: [rfc-8725]
  - id: pyjwt-unverified-decode-skips-every-check
    claim: >-
      PyJWT's `decode` with `verify_signature` set false also defaults the
      expiry, not-before, issued-at, audience, issuer, subject and JWT id
      checks to off unless the caller sets them, and warns of nothing. In
      PyJWT 1.x `verify=False` skipped the signature and every claim check;
      from 2.0.0 the `verify` argument does nothing apart from a
      deprecation warning, and only the option turns verification off.
    confidence: evidenced
    sources: [pyjwt-jwt-source, pyjwt-1-7-1-jwt-source, pyjwt-changelog]
  - id: python-jose-decodes-unverified-when-asked
    claim: >-
      python-jose's `jwt.decode` passes its `verify_signature` option to
      `jws.verify` as the switch for signature checking, and
      `jwt.get_unverified_claims` and `jws.get_unverified_claims` return
      a token's claims without verification of any kind, the second as
      the payload's bytes.
    confidence: evidenced
    sources: [python-jose-jwt-source, python-jose-jws-source]
  - id: python-jwt-unverified-decode-is-a-split-and-base64-decode
    claim: >-
      PyJWT's `PyJWS._load` and python-jose's `jws._load`, which serve each
      library's unverified decode, split the token on `.` from the right
      for the signature and on `.` again for the header and payload,
      base64url-decode each segment, PyJWT skipping the payload only when
      the header sets `b64` to false, and parse the header with `json.loads`,
      verifying nothing; python-jose's `get_unverified_claims` returns
      that payload. CodeQL's experimental Python query for a JWT decoded
      without verification reports a decode only where a library model defines
      one, and its models cover four libraries, Authlib, PyJWT, python-jose
      and python_jwt, and no hand-written decode.
    confidence: evidenced
    sources: [pyjwt-2-15-1-jws-source, python-jose-jws-source, codeql-py-jwt-model]
  - id: jwt-audience-must-be-validated
    claim: >-
      Where the same issuer can issue JWTs for more than one relying party,
      the JWT must carry an audience and the relying party must validate
      that it is among the audiences it accepts.
    confidence: strong
    sources: [rfc-8725]
  - id: authlib-and-joserfc-decode-leaves-claims-unvalidated
    claim: >-
      Authlib's `jwt.decode` returns a `JWTClaims` whose values are
      validated only by a separate `JWTClaims.validate()` call, and
      `joserfc`'s `jwt.decode` checks only that the payload is base64
      JSON, expiry, not-before and other claims being checked by a
      `JWTClaimsRegistry`'s `validate` after the decode.
    confidence: evidenced
    sources: [authlib-jwt-docs, joserfc-jwt-guide]
  - id: jwt-time-claims-use-the-current-time
    claim: >-
      RFC 7519 sections 4.1.4 and 4.1.5 require the current date and time
      to be before `exp` and on or after `nbf`, and allow implementers some
      small leeway for clock skew, usually no more than a few minutes.
    confidence: strong
    sources: [rfc-7519]
  - id: authlib-and-joserfc-validate-checks-audience-only-when-named
    claim: >-
      Authlib's `JWTClaims.validate()` and `joserfc`'s `JWTClaimsRegistry`
      `validate` compare `exp` and `nbf` with the current time, but check
      `aud` only when an `aud` option naming an expected `value` or
      `values` was given, returning without a check when none was.
    confidence: evidenced
    sources: [authlib-1-9-11-claims-source, joserfc-1-8-0-claims-source]
  - id: pyjwt-checks-exp-only-when-present
    claim: >-
      PyJWT checks `exp` only when the token carries one and `verify_exp`
      is on, a missing `exp` being an error only when listed in `require`,
      and checks the audience whenever `verify_aud` is on.
    confidence: evidenced
    sources: [pyjwt-jwt-source, pyjwt-api]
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
      that passes a missing one ties nothing. python-jose's `jwt.decode`, given
      the `access_token`, refuses a mismatch but accepts an ID token with no
      `at_hash` unless its `require_at_hash` option is true, which it is not by
      default.
    confidence: evidenced
    sources: [openid-connect-core, python-jose-3-5-0-jwt-source]
  - id: python-clients-return-the-token-their-own-request-fetched
    claim: >-
      `python-keycloak`'s `KeycloakOpenID.token` returns the response of a token
      request it sends itself, on a connection that checks certificates unless
      it is built with `verify=False`. `mozilla-django-oidc`'s authentication
      backend redeems the code itself and hands `get_userinfo` the tokens of
      that response, checking certificates unless `OIDC_VERIFY_SSL` is false.
      Authlib's `fetch_token` sends a token request too, but given an
      `authorization_response` that holds a `#` it reads the token from that
      fragment, the implicit flow, whatever token URL it is given, and that
      token is the request's own. `google-auth-oauthlib`'s `Flow` sends its code
      exchange through a requests-oauthlib `OAuth2Session` to the `token_uri` of
      the client file it was loaded from, and its `credentials` hold the tokens
      of that response.
    confidence: evidenced
    sources: [python-keycloak-7-1-1-openid, mozilla-django-oidc-5-0-2-auth, authlib-1-9-11-oauth2-client, google-auth-oauthlib-1-6-0-flow]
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
  - id: python-packages-hand-a-login-callback-the-requests-token
    claim: >-
      `mozilla-django-oidc`'s Django REST framework class, `OIDCAuthentication`,
      signs a user in from the userinfo response to the request's own bearer
      token. `dj-rest-auth`'s social login gives the allauth adapter a view
      names an `access_token` the request posts, in place of one the package
      exchanged a code for, and `drf-social-oauth2`'s token conversion gives a
      social-core backend's `user_data` the token the request posts.
    confidence: evidenced
    sources: [mozilla-django-oidc-5-0-2-drf, mozilla-django-oidc-5-0-2-auth, dj-rest-auth-7-3-2-serializers, drf-social-oauth2-3-5-1-grants, social-core-7-4-0-oauth]
  - id: mozilla-django-oidc-verifies-userinfo-with-no-audience
    claim: >-
      From 5.0.0 on, `mozilla-django-oidc`'s `get_userinfo` verifies a response
      typed `application/jwt` through `verify_token`, whose PyJWT decode sets
      `verify_aud` false. Before it, `get_userinfo` reads plain JSON alone, and
      `verify_token`, which an override may call, reads the payload of a
      `josepy` signature check, which compares no audience.
    confidence: evidenced
    sources: [mozilla-django-oidc-5-0-2-auth, mozilla-django-oidc-4-0-1-auth]
  - id: python-http-clients-check-certificates-unless-turned-off
    claim: >-
      At the releases read, `requests`, `httpx`, `aiohttp` and `urllib.request`
      each check the server's certificate and host name unless the code turns
      the check off. `requests` defaults a `Session`'s `verify` to `True` and
      requires a certificate for an `https` URL whenever `verify` is true, a
      false value turning the check off; a context its transport adapter gives
      the pool manager does not, since urllib3 sets that context's verify
      mode from `verify` and matches the host name itself. An
      `assert_hostname=False` given to the pool manager a `requests`
      transport adapter builds, as through an `init_poolmanager` override,
      turns urllib3's host name match off while the chain is still checked,
      in urllib3 2.x and 1.26 alike: `requests` sets only the certificate and
      bundle keys per request, and urllib3 keeps every other key the pool
      manager was built with. An `assert_fingerprint` given the same way,
      with `verify` on, keeps the chain check and pins the certificate's
      digest in place of the host name match, and an `assert_hostname`
      naming a host matches the certificate against that fixed name, so
      neither turns the check off. `httpx` builds `ssl.create_default_context()`
      for its default `verify=True`, a context with `CERT_NONE` and
      `check_hostname` off for `False`, and uses an `ssl.SSLContext` passed as
      `verify` as given. `aiohttp` uses a verified context only while the
      request's and the connector's `ssl` are both `True`, their default, uses a
      context passed as `ssl` or the deprecated `ssl_context` as given, and uses
      an unverified one for `ssl=False` or the deprecated `verify_ssl=False`,
      which a request, a session's request and `TCPConnector` still accept; an
      `ssl=Fingerprint(...)` skips the chain but pins the certificate's
      digest. `urllib.request`, given no `context`, uses `http.client`'s
      `ssl._create_default_https_context()`, which is `create_default_context`
      with `CERT_REQUIRED` and `check_hostname` on, the default since PEP 476
      in Python 3.4.3; an `HTTPSHandler(check_hostname=False)` turns the host
      name check off, and PEP 476's documented process-wide opt-out, reassigning
      `ssl._create_default_https_context` to `ssl._create_unverified_context`,
      reaches `http.client` and `urllib.request` and none of the other
      three. A context with `CERT_NONE` or `check_hostname` false, such
      as `ssl._create_unverified_context()` returns, turns the check
      off wherever a client uses a context as given. No environment
      variable turns a check off at these releases: `requests` reads
      `REQUESTS_CA_BUNDLE` and `CURL_CA_BUNDLE`, `httpx` reads `SSL_CERT_FILE`
      and `SSL_CERT_DIR`, and the `ssl` module's default paths are OpenSSL's,
      each only choosing the trusted roots; before `requests` 2.28.0, an empty
      `CURL_CA_BUNDLE` turned its check off, a switch set outside the code.
      Below `requests` 2.32.0, a `Session` whose earlier request to an origin
      passed `verify=False` kept the check off on later requests to that origin
      that asked for it (GHSA-9wx4-h78v-vm56, CVE-2024-35195); 2.32.0 fixed it.
    confidence: evidenced
    sources: [requests-2-34-2-sessions-source, requests-2-34-2-adapters-source, requests-2-34-2-history, urllib3-2-8-0-connection-source, urllib3-2-8-0-poolmanager-source, urllib3-1-26-20-connection-source, httpx-0-29-0-config-source, aiohttp-3-14-5-client-reqrep-source, aiohttp-3-14-5-client-source, aiohttp-3-14-5-connector-source, cpython-3-15-3-ssl-source, cpython-3-15-3-http-client-source, cpython-3-15-3-urllib-request-source, pep-476, ghsa-9wx4-h78v-vm56]
  - id: requests-empty-curl-ca-bundle-turned-checks-off-below-2-28
    claim: >-
      Below `requests` 2.28.0, a `Session` that keeps `trust_env` on, its
      default, replaced a `verify` of `True` or `None` with `REQUESTS_CA_BUNDLE`
      or else `CURL_CA_BUNDLE`, with no fallback to the original value, so
      `CURL_CA_BUNDLE` set to an empty string, with `REQUESTS_CA_BUNDLE` unset
      or empty, made `verify` an empty string, and the transport adapter then
      set `CERT_NONE` for it: a switch set outside the code that turned the
      certificate check off. `requests` records the fix under 2.28.0, naming
      every earlier 2.x release as affected, and from then the expression falls
      back to `verify`. At the current releases of the four clients the
      environment only chooses the trusted roots: `REQUESTS_CA_BUNDLE` or
      `CURL_CA_BUNDLE` naming a bundle in `requests`, `SSL_CERT_FILE` and
      `SSL_CERT_DIR` in `httpx` under `trust_env`, and OpenSSL's default paths
      in the `ssl` module that `aiohttp` and `urllib.request` use; the
      certificate is still checked against them.
    confidence: evidenced
    sources: [requests-2-27-1-sessions-source, requests-2-27-1-adapters-source, requests-2-34-2-history, requests-2-34-2-sessions-source, httpx-0-29-0-config-source, aiohttp-3-14-5-connector-source, cpython-3-15-3-ssl-source]
  - id: logout-hint-is-accepted-after-expiry
    claim: >-
      An OpenID Connect `id_token_hint` is an ID Token the provider issued,
      passed to its logout endpoint as a hint to the session to end; the
      provider must validate that it was the issuer, and should accept the
      hint even when its `exp` has passed, where the client its `aud` or
      `sid` names has a current or recent session.
    confidence: strong
    sources: [oidc-rp-initiated-logout]
  - id: python-jwt-leeway-widens-the-time-claims
    claim: >-
      Each Python library's leeway widens the time claims' comparisons by
      adding or subtracting it, with no upper bound: PyJWT's `decode` and
      `decode_complete` take a `leeway`, seconds or a `timedelta`, applied
      to `exp`, `nbf` and `iat`, a keyword it also takes in 1.7.1; python-jose's
      `decode` reads an `options` `"leeway"`, seconds or a `timedelta`, applied
      to `exp` and `nbf`; Authlib's `JWTClaims.validate` takes a `leeway` in
      seconds, and `joserfc`'s `JWTClaimsRegistry` is constructed with one, each
      applied to `exp`, `nbf` and `iat`. An expired token is accepted for as
      long as the leeway after its `exp`.
    confidence: evidenced
    sources: [pyjwt-2-15-1-jwt-source, pyjwt-1-7-1-jwt-source, python-jose-3-5-0-jwt-source, authlib-1-9-11-claims-source, joserfc-1-8-0-claims-source]
  - id: authlib-and-joserfc-now-sets-the-compared-time
    claim: >-
      Authlib's `JWTClaims.validate` and `joserfc`'s `JWTClaimsRegistry`
      take a `now` that replaces the current time the `exp`, `nbf` and `iat`
      claims are compared with, the current time only when it is not given;
      `joserfc` also accepts a callable `now`, called for the time. PyJWT
      and python-jose always compare with the current time and take no
      clock. A `now` fixed at a time accepts a token whose `exp` has passed
      for as long as that time stays before it.
    confidence: evidenced
    sources: [authlib-1-9-11-claims-source, joserfc-1-8-0-claims-source, pyjwt-2-15-1-jwt-source, python-jose-3-5-0-jwt-source]
  - id: plain-equality-is-not-timing-safe
    claim: >-
      Python's `hmac` documentation names `compare_digest` in place of the
      `==` operator when comparing a digest with an externally supplied
      one, to reduce the vulnerability to timing attacks, and `secrets`
      offers the same constant-time comparison; `==` carries no such
      guarantee.
    confidence: evidenced
    sources: [python-hmac, python-secrets]
  - id: membership-test-compares-by-plain-equality
    claim: >-
      For a list or tuple, `x in y` is true when `x is e or x == e` holds for
      any element `e`.
    confidence: evidenced
    sources: [python-membership]
  - id: compare-digest-covers-only-the-call
    claim: >-
      `hmac.compare_digest` avoids content-based short-circuiting, and for
      inputs of different lengths may reveal their types and lengths but
      not their values; it is named in place of `==` for comparing a
      digest to an externally supplied one. It protects only the
      comparison it performs.
    confidence: evidenced
    sources: [python-hmac]
  - id: otp-must-be-refused-after-use
    claim: >-
      The TOTP verifier must not accept the second attempt of an OTP after
      the first has been validated, which is what makes it one-time.
    confidence: strong
    sources: [rfc-6238]
  - id: pyotp-verify-is-stateless
    claim: >-
      PyOTP's `verify` and `verify_and_get_timecode` are stateless and can
      accept the same code repeatedly while it remains valid; replay
      prevention is the application's, by persisting the last accepted
      time code or HOTP counter per credential, atomically, and rejecting
      one that is not later.
    confidence: evidenced
    sources: [pyotp-docs]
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
  - id: entity-resolution-enables-xxe
    claim: >-
      Parsing untrusted XML with external entity handling enabled can
      expose local files, cause server-side request forgery or exhaust
      resources; the remedy is to disable external entity handling, with
      `defusedxml` recommended for Python, and CodeQL reports an
      `lxml.etree` parse whose parser resolves external entities.
    confidence: strong
    sources: [codeql-py-xxe, owasp-xxe]
  - id: lxml-resolves-only-internal-entities-from-5
    claim: >-
      From lxml 5.0.0, released 2023-12-29, parsers no longer expand
      external entities by default, the default being
      `resolve_entities='internal'`, and `resolve_entities=True` enables
      them again; `iterparse` and `ETCompatXMLParser` still defaulted to
      `True` until 6.1.0, released 2026-04-17, as CVE-2026-41066.
    confidence: evidenced
    sources: [lxml-changes, lxml-faq]
  - id: stdlib-parsers-resolve-only-when-asked
    claim: >-
      Python's built-in XML parsers rely on Expat, which by default does
      not access local files or create network connections; enabling
      `xml.sax`'s `feature_external_ges` includes external general
      entities, which the documentation warns opens external entity
      attacks on user-provided XML.
    confidence: evidenced
    sources: [python-xml, python-sax-handler, owasp-xxe]
  - id: lxml-limits-stay-on-unless-huge-tree
    claim: >-
      libxml2, from 2.7, imposes hard limits on input documents against
      denial of service by forged input; every lxml version leaves them on
      by default, and the `huge_tree` parser option, from lxml 2.2.1,
      disables them, for really large trusted documents. CodeQL treats an
      lxml parse as safe from XML bombs unless `huge_tree` is set true.
    confidence: strong
    sources: [lxml-faq, codeql-py-xml-bomb]
  - id: python-ssl-context-keeps-the-openssl-default-groups
    claim: >-
      An `ssl.SSLContext` sets no key-exchange groups when it is built, so
      an untouched context offers the linked OpenSSL's default groups.
      `SSLContext.set_groups`, from Python 3.15, takes a string in the
      OpenSSL group list format and passes it to `SSL_CTX_set1_groups_list`
      unchanged, with no version guard; `get_groups`, also from 3.15, raises
      `NotImplementedError` below OpenSSL 3.5. `set_ecdh_curve`, from 3.3
      and not deprecated, resolves its one name with `OBJ_sn2nid` and, on
      OpenSSL 3, calls `SSL_CTX_set1_groups` with that one identifier, below
      3 `SSL_CTX_set_tmp_ecdh` with that one curve. Its documentation says
      the setting does not apply to client sockets, but the source sets the
      context's supported groups, which OpenSSL's manual page says a client
      sends in its supported groups extension, so it governs clients too.
    confidence: evidenced
    sources: [cpython-3-15-3-ssl-docs, cpython-3-15-3-ssl-module-source, openssl-3-5-10-set1-curves-doc]
  - id: openssl-3-5-offers-hybrid-ml-kem-by-default
    claim: >-
      From OpenSSL 3.5.0 the default TLS supported groups include and prefer
      hybrid post-quantum KEM groups: the built-in list names `X25519MLKEM768`
      first, with a predicted key share sent beside one for `X25519`. The
      ML-KEM groups OpenSSL names are `X25519MLKEM768`, `SecP256r1MLKEM768`,
      `SecP384r1MLKEM1024`, `MLKEM512`, `MLKEM768` and `MLKEM1024`,
      each holding `MLKEM` in its name.
    confidence: evidenced
    sources: [openssl-3-5-10-t1-lib-source, openssl-3-5-10-capabilities-source, openssl-3-5-10-news]
  - id: python-installers-link-openssl-3-5
    claim: >-
      CPython 3.15.3's Windows build fetches OpenSSL 3.5.10 and its macOS
      installer builds OpenSSL 3.5.10, so an interpreter from those
      installers offers the hybrid group by default; an interpreter a Linux
      distribution builds links that distribution's OpenSSL. The linked
      version is read at run time through `ssl.OPENSSL_VERSION_INFO`, and
      no source file, manifest or lockfile of a Python program records it.
    confidence: evidenced
    sources: [cpython-3-15-3-windows-externals, cpython-3-15-3-macos-installer-build, cpython-3-15-3-ssl-docs]
  - id: one-curve-setters-cannot-select-ml-kem
    claim: >-
      OpenSSL's `nid_to_group` table, which `SSL_CTX_set1_groups` reads to
      turn an identifier into a group, holds no ML-KEM group, so
      `set_ecdh_curve` cannot select one on any OpenSSL version.
      `SSL_CTX_set_tmp_ecdh` likewise sets the supported groups to the
      key's one curve, through `tls1_set_groups`. pyOpenSSL's
      `Context.set_tmp_ecdh` resolves one curve and calls `SSL_CTX_set_tmp_ecdh`
      with it, and pyOpenSSL has no setter that takes a group list.
      Either call leaves a context that offers one classical curve and
      no post-quantum group.
    confidence: evidenced
    sources: [openssl-3-5-10-t1-lib-source, openssl-3-5-10-s3-lib-source, openssl-3-5-10-tls-depr-source, pyopenssl-26-5-1-ssl-source, cpython-3-15-3-ssl-module-source]
  - id: openssl-group-list-keeps-any-group-it-names
    claim: >-
      In OpenSSL's group list, group names are case-insensitive from 3.5;
      `:` separates groups and `/` separates tuples, a `*` prefix asks a
      client to send a predicted key share, a `?` prefix ignores a group the
      library does not implement, a `-` prefix removes a group listed
      earlier, and the pseudo group `DEFAULT` expands to the built-in list.
      A client sends every listed group in its supported groups extension,
      in the order listed, so a group offered without a predicted key share
      is still negotiated after a retry; the manual page itself suggests
      prepending `?X25519MLKEM768:` without `*` to stop predicting its key
      share. A configuration file's `Groups` command, and `Curves`, its
      synonym, set the same supported groups, and `OPENSSL_CONF` names the
      configuration file OpenSSL loads.
    confidence: evidenced
    sources: [openssl-3-5-10-set1-curves-doc, openssl-3-5-10-ssl-conf-cmd-doc, openssl-3-5-10-openssl-env-doc]
  - id: classical-key-exchange-is-quantum-vulnerable
    claim: >-
      NIST deprecates finite-field and elliptic-curve Diffie-Hellman and MQV
      and RSA key establishment after 2030 and disallows them after 2035,
      names "harvest now, decrypt later" attacks on network communications
      as the reason key establishment may have to move sooner, allows a
      composite key establishment whose other inputs come from an unapproved
      source as long as one comes from an approved scheme, and lists
      ML-KEM as the approved post-quantum key-establishment scheme,
      with ML-KEM-768 its recommended default.
    confidence: strong
    sources: [nist-ir-8547]
  - id: python-tls-version-cap-forms
    claim: >-
      An `ssl.SSLContext`'s `maximum_version` defaults to
      `TLSVersion.MAXIMUM_SUPPORTED`, which its setter passes to
      `SSL_CTX_set_max_proto_version` as no limit; any other value is passed
      as that version's maximum, and `MINIMUM_SUPPORTED` as the lowest
      version available. A context built on `PROTOCOL_TLSv1_2`,
      `PROTOCOL_TLSv1_1`, `PROTOCOL_TLSv1` or `PROTOCOL_SSLv3`, each deprecated
      but still accepted, uses OpenSSL's method fixed to that one version, and
      its `maximum_version` is read-only; `PROTOCOL_SSLv3` exists only where the
      linked OpenSSL was built with SSLv3. `OP_NO_TLSv1_3` in `options`,
      deprecated but still honoured, prevents a TLS 1.3 connection, and the
      documentation says `maximum_version`, `minimum_version` and `options` all
      bound the versions a context supports.
    confidence: evidenced
    sources: [cpython-3-15-3-ssl-docs, cpython-3-15-3-ssl-module-source]
  - id: pyopenssl-version-cap-forms
    claim: >-
      pyOpenSSL's `Context` builds every TLS method on OpenSSL's `TLS_method`
      family and sets the version bounds itself: `TLSv1_2_METHOD`,
      `TLSv1_1_METHOD` and `TLSv1_METHOD` set both the minimum and the
      maximum to that one version, while `SSLv23_METHOD` and the `TLS_*`
      methods set no bound. `Context.set_max_proto_version` calls
      `SSL_CTX_set_max_proto_version` with the version given, zero meaning
      no limit, and `Context.set_options` and `Connection.set_options` add
      an option such as `OP_NO_TLSv1_3`, OpenSSL's own flag.
    confidence: evidenced
    sources: [pyopenssl-26-5-1-ssl-source]
  - id: openssl-configuration-file-caps-the-version
    claim: >-
      An OpenSSL configuration file's `MaxProtocol` command sets the maximum
      supported version, taking `TLSv1.2` and lower values as well as
      `TLSv1.3`, with `None` disabling the limit; its `Protocol` command,
      deprecated, disables a version written with a `-` prefix. The file
      OpenSSL loads is the one `OPENSSL_CONF` names.
    confidence: evidenced
    sources: [openssl-3-5-10-ssl-conf-cmd-doc, openssl-3-5-10-openssl-env-doc]
  - id: openssl-offers-no-ml-kem-group-below-tls-1-3
    claim: >-
      OpenSSL 3.5.10 gives each of its six ML-KEM TLS groups a minimum of TLS
      1.3, and treats a group as valid for a connection only when the
      group's minimum version is no higher than the connection's maximum, so
      with a maximum below TLS 1.3 no ML-KEM group is offered or accepted,
      whatever the group list names.
    confidence: evidenced
    sources: [openssl-3-5-10-t1-lib-source, openssl-3-5-10-capabilities-source]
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
      In public Python code, an active cap of `maximum_version =
      ssl.TLSVersion.TLSv1_2` is more often deliberate than incidental: most
      are scoped to a named peer or carry a stated reason, such as a cipher
      family only TLS 1.2 carries, such as PSK or GOST, a database server's
      channel binding, or a configuration switch, while the rest cap a
      server or a default client with no reason given. Search returns best
      match first, not a random sample, so the shares are directional.
    confidence: directional
    sources: [github-code-search-tls-maximum-version]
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
  - id: python-calls-that-use-a-classical-key-pair
    claim: >-
      `cryptography` generates RSA, DSA, elliptic-curve, Ed25519, Ed448, X25519,
      X448 and Diffie-Hellman keys, signs and verifies with the first five,
      signs certificates, requests and revocation lists, agrees keys through
      `exchange`, encrypts with RSA, and offers HPKE over classical,
      post-quantum and hybrid KEMs beside ML-KEM and ML-DSA. PyNaCl's `Box` and
      `SealedBox` run on Curve25519 and its `SigningKey` on Ed25519.
      PyCryptodome generates RSA, DSA and elliptic-curve keys, signs with them,
      encrypts with RSA and agrees keys.
    confidence: evidenced
    sources: [cryptography-51-0-1-asymmetric, cryptography-51-0-1-x509, cryptography-51-0-1-hpke, pynacl-1-6-2-public, pynacl-1-6-2-signing, pycryptodome-4-8-1-source]
  - id: python-jwt-libraries-name-an-algorithm-unless-the-key-does
    claim: >-
      PyJWT, python-jose, Authlib and joserfc name each signature algorithm as a
      string, but PyJWT takes a `PyJWK`'s own algorithm when `algorithms` is
      absent, and Authlib's default `jwt` instance accepts every HMAC, RSA,
      ECDSA and EdDSA algorithm it registers, so a key set held elsewhere can
      decide it.
    confidence: evidenced
    sources: [pyjwt-2-15-1-algorithms-source, pyjwt-2-15-1-jws-source, python-jose-3-5-0-constants, authlib-1-9-11-jose, joserfc-1-8-0-jws-algs]
  - id: one-kind-of-use-spans-several-python-calls
    claim: >-
      In ten public Python repositories read by hand, one use of an algorithm
      spanned several calls or strings of a file, 7 calls for 2 uses in one and
      about 40 algorithm strings for about 6 uses in another. At least three
      sign outside a JWT, and one runs its classical agreement alone where the
      peer offers no ML-KEM key. The sample was not random.
    confidence: directional
    sources: [python-public-key-use-sample]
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
  - id: python-userinfo-helpers-also-take-a-plain-answer
    claim: >-
      `mozilla-django-oidc` 5.0.2's `get_userinfo` verifies an answer typed
      `application/jwt`, with the client secret unless the configured algorithm
      is an RSA or elliptic-curve one, and reads any other answer as plain JSON.
      `pyoidc` 1.8.1's `do_user_info_request` verifies an `application/jwt`
      answer with keys it holds, the client secret among them, and takes an
      `application/json` one as it stands. So neither shows that the answer was
      signed.
    confidence: evidenced
    sources: [mozilla-django-oidc-5-0-2-auth, pyoidc-1-8-1-userinfo]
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
  - id: python-clients-send-a-given-token-and-compare-no-client
    claim: >-
      Authlib's `userinfo`, given a token, sends it to the userinfo endpoint and
      compares no client in a plain JSON answer. It requires a signed answer's
      `aud` to be its client id, and refuses a plain one where
      `userinfo_signed_response_alg` is configured. `google-api-python-client`'s
      `tokeninfo` returns the client in `audience` and `issued_to`, and its
      `userinfo().get()` names none. `PyGithub`'s `get_user()` compares nothing
      about the token's application.
    confidence: evidenced
    sources: [authlib-1-10-0-sync-openid, google-api-python-client-v2-204-1-oauth2, pygithub-2-11-0-mainclass]
  - id: social-core-compares-the-client-for-google-and-github
    claim: >-
      social-core's `do_auth` signs in from a token it is given. Its base class
      compares no client; its Google backend refuses a token whose tokeninfo
      `aud` is not an accepted client from 7.3.0 on, and its GitHub backend one
      whose application is not its own from 7.4.0 on.
    confidence: evidenced
    sources: [social-core-7-4-0-oauth, social-core-7-4-0-google, social-core-7-4-0-github, social-core-7-4-0-changelog]
  - id: google-auth-checks-an-id-tokens-audience-only-when-given
    claim: >-
      `google-auth`'s `verify_token`, `verify_oauth2_token` and
      `verify_firebase_token` check an ID token's `exp`, and its audience only
      where the caller passes one. The last two fix the address of Google's
      keys, and 2.63.7's `verify_firebase_token` refuses a token whose `iss` is
      not Firebase's issuer address followed by its own `aud`, a project's id,
      so comparing that `iss` compares the project. `verify_token` takes a
      `certs_url`, Google's by default, and where that serves a JWK set decodes
      through PyJWT, which refuses a token carrying `aud` when no audience is
      given.
    confidence: evidenced
    sources: [google-auth-2-63-7-id-token]
  - id: mozilla-django-oidc-creates-an-account-for-a-bearer-token
    claim: >-
      `mozilla-django-oidc`'s `OIDCAuthentication` hands the request's bearer
      token to its backend's `get_or_create_user`, which creates a user for
      claims that match none unless `OIDC_CREATE_USER` is false; its default is
      true.
    confidence: evidenced
    sources: [mozilla-django-oidc-5-0-2-drf, mozilla-django-oidc-5-0-2-auth]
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
  - id: a-python-jose-key-answers-false-on-a-bad-signature
    claim: >-
      The key object python-jose's `jwk.construct` returns has a `verify`
      that answers true for a signature that matches and false for one
      that does not, without raising.
    confidence: evidenced
    sources: [python-jose-3-5-0-cryptography-backend]
  - id: python-verifying-decodes-refuse-a-bad-signature
    claim: >-
      Each of these checks a signed token's signature with the key it is
      given and raises on a mismatch: PyJWT's and python-jose's
      `jwt.decode`, unless signature verification is turned off, Authlib's
      `jwt.decode`, `joserfc`'s `jwt.decode`, and
      `google.oauth2.id_token`'s `verify_token`, which
      `verify_oauth2_token` and `verify_firebase_token` call.
    confidence: evidenced
    sources: [pyjwt-2-15-1-jwt-source, python-jose-3-5-0-jwt-source, authlib-1-9-11-jwt, joserfc-1-8-0-jwt, google-auth-2-63-7-id-token]
  - id: flask-keeps-its-default-session-on-the-client
    claim: >-
      Flask's default session is held by the client, in a cookie signed
      with the application's secret key.
    confidence: evidenced
    sources: [flask-3-1-2-quickstart]
  - id: boto3-checks-certificates-unless-turned-off
    claim: >-
      A `boto3` client uses SSL and verifies certificates by default;
      `verify=False` turns the check off, `use_ssl=False` turns SSL off,
      and an `endpoint_url` replaces the address, its scheme included.
    confidence: evidenced
    sources: [boto3-1-45-10-session]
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
  - id: urllib3-checks-certificates-by-default-from-1-25
    claim: >-
      `urllib3` requires and checks a server's certificate by default from 1.25
      on. A `cert_reqs` of `CERT_NONE` or a context with `CERT_NONE` turns the
      check off, and `assert_hostname=False` turns the host name match off; a
      context whose `check_hostname` is false does not, since `urllib3` then
      matches the name itself.
    confidence: evidenced
    sources: [urllib3-2-8-0-changes, urllib3-1-26-20-connection-source, urllib3-2-8-0-connection-source]
  - id: dpop-proof-age-is-bounded-by-its-creation-time
    claim: >-
      A DPoP proof must carry `jti`, `htm`, `htu` and `iat`, and need carry
      neither `exp`, `nbf` nor `aud`; section 4.3 has the server check that its
      creation time, by `iat` or a server-managed nonce, is within an acceptable
      window, and section 11.1 has a proof accepted only for a brief period
      after it was created, on the order of seconds or minutes.
    confidence: strong
    sources: [rfc-9449]
  - id: python-jws-calls-check-the-signature-alone
    claim: >-
      python-jose's `jws.verify`, PyJWT's `PyJWS` `decode` and
      `decode_complete`, `joserfc`'s `jws.deserialize_compact` and Authlib's
      `JsonWebSignature.deserialize_compact` check a token's signature and
      read no claim, `exp`, `nbf` and `aud` included. The first two libraries
      return the payload's bytes, PyJWT's `decode_complete` beside the header
      and signature, and the other two an object that holds them, so a caller
      that parses them as claims must check each itself. `verify=False` in
      python-jose's, and the `verify_signature` option set false in PyJWT's,
      skip the signature too.
    confidence: evidenced
    sources: [python-jose-jws-source, pyjwt-2-15-1-jws-source, joserfc-1-8-0-jws, authlib-1-10-0-jws]
  - id: turning-off-exp-leaves-the-not-before-check-on
    claim: >-
      With `verify_exp` set false and signature verification left on, PyJWT
      2.15.1 and python-jose 3.5.0 still refuse a token whose `nbf` is in the
      future, each claim having its own option, on by default. PyJWT also
      refuses an `iat` in the future from 2.6.0, and at 1.7.1 only one that
      does not read as a number; python-jose checks only that `iat` reads as
      a number. Each claim is checked only when the token carries it.
    confidence: evidenced
    sources: [pyjwt-2-15-1-jwt-source, pyjwt-1-7-1-jwt-source, pyjwt-changelog, python-jose-3-5-0-jwt-source]
  - id: a-security-event-token-is-advised-against-an-expiry
    claim: >-
      RFC 8417 does not recommend an `exp` in a Security Event Token, since the
      token describes something that has already happened, and since leaving it
      out keeps the token from passing for an ID token. What happened is named
      in its `events` claim.
    confidence: strong
    sources: [rfc-8417-security-event-token]
  - id: a-stores-signed-transaction-names-its-app-and-no-expiry
    claim: >-
      Apple's documented fields for an App Store signed transaction and for a
      version 2 server notification hold no `exp` and no `aud`. The
      transaction names its app by `bundleId`, and the notification by the
      `bundleId` and, outside the sandbox, the `appAppleId` of the one object
      it carries, such as `data`; signed renewal information names no app. A
      subscription's `expiresDate` is when the subscription ends or renews,
      not when the signed data lapses. Apple's own server library, outside its
      Xcode and local-testing environments, checks the `x5c` certificate chain
      to a root the caller gives it, and the signature. It then refuses a
      transaction or notification that names another app, and any signed data
      of another environment.
    confidence: evidenced
    sources: [apple-jws-transaction-decoded-payload, apple-jws-renewal-info-decoded-payload, apple-jws-decoded-header, apple-notification-v2-decoded-payload, apple-notification-v2-data, apple-app-store-server-library-4-0-0-verifier]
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
      `supabase-py`'s `auth.get_user(jwt)` sends the token to the project's Auth
      server at `/user`. That server verifies the signature with the project's
      own keys and a present `exp`, requires a `sub` that is a user in its
      database and any session the token names to exist, and refuses a banned
      user; it compares no `iss`, and the token's `aud`, which must be there,
      only with an `X-JWT-AUD` header the request may carry, so without that
      header any `aud` passes. So, by the module's reading, another project's
      token fails there on its signature. At v2.201.0 it still accepts an OAuth
      client's token, which its source calls temporary. Given no token, or an
      empty one, `get_user` sends the stored session's, and returns `None` where
      there is none. `get_claims` checks `exp` and, for an asymmetric key, the
      signature against the project's key set, and compares no `aud`, `iss` or
      client.
    confidence: evidenced
    sources: [supabase-py-2-34-3-auth, supabase-auth-2-201-0-auth, supabase-auth-2-201-0-api, supabase-auth-2-201-0-user]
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

# Research: Python security defaults

Read on 2026-11-26, at each source's own page: the platform documentation first
(Python 3.15.2, the RFCs), then each library's own documentation, source,
changelog and advisories, with OWASP's cheat sheets and CodeQL's query help as
the independent published guidance. Each `date` is the reading date, except for
the advisories, dated as published, and the sources cited at a release tag,
PyJWT 1.7.1's two files and python-jose 3.5.0, dated as that release. The RFCs
carry only a month, given in their titles, so they are dated as read. The only
dated blog posts are GitHub's own two, on its older token formats and on the
removal of its Authorizations API, dated as published.

The subject is a defect class that passes every functional test: each mistake
behaves like the secure version until someone attacks it. The five candidates
the module was scoped with were each kept, because each has a quotable call and
a reading rule that decides it. Four checks were added after the module was
published, and one widened, each approved before it was drafted: plain equality
on a secret, a JWT decoded unverified, a JWT's claims left unvalidated, lxml's
size limits lifted, and Authlib added to the algorithm check. The one-time code
check was later widened to stored backup and recovery codes, also approved
before it was drafted, and the plain-equality check to membership tests,
approved the same way. The one-time code check was then corrected, also on its
own approval, so that a check against a record no longer passes a path that
never writes it. The unverified-decode check was later widened to a hand-written
decode that splits a token on `.`, approved the same way, and then given a rule
for a decode only a configuration value turns on, approved the same way too. Its
hand-written signature check was then reworded to name the signed input by the
segment the claims are decoded from rather than by a segment count, and then to
count one over the bytes decoded from that segment, each approved the same way.
The claims check was then corrected to read a leeway or `now` passed in as a
parameter by each caller's argument rather than by the parameter's default, and
to pass a decode no path can reach, each approved the same way. Both JWT checks
were then corrected, approved the same way, to ask whose access token fetched a
signed UserInfo response, read in OpenID Connect Core, RFC 6749, RFC 6819,
Keycloak's documentation and source, and the packages the `evidence` names. Both
were then corrected once more, approved the same way, to pass an access token
from the server's own token request as they pass the ID token beside it, read in
OpenID Connect Core, RFC 9068, Amazon Cognito's guide and the source of the
libraries the `evidence` names, and to say where such a token stops being the
server's own. A tenth check, a TLS context's key-exchange groups set by hand to
a list with no post-quantum group, was added after publication on its own
approval, and an eleventh, a TLS version capped below 1.3, the same way, later
corrected on its own approval to name `PROTOCOL_SSLv3`. The list of
quantum-vulnerable algorithms was added after it, the same way. A check of an
access token whose client goes unchecked before a sign-in was added last, the
same way, read on 2026-12-30 at RFC 6749, RFC 7662, RFC 9700 and OpenID Connect
Core, each named provider's own pages, the published advisories the findings
cite and the source of the libraries the `evidence` names. Both JWT checks were
then corrected again, approved the same way, to judge whose access token it is
in the words of the check of the token's client, read in OpenID Connect Core and
its Dynamic Client Registration, RFC 6749, RFC 7591, RFC 7662, RFC 8693, RFC
9068, Keycloak's and ZITADEL's source, and ZITADEL's and Singpass's pages. Both
JWT checks were then corrected once more, approved the same way, to judge the
address a token is fetched from by the value the repository starts the service
with, to pass a token from the server's own sign-in call to a provider's API or
its own, one it signed itself and one already verified on the path, and to name
more verifying calls, read in OpenID Connect Core, RFC 6749, the providers' and
SDKs' own pages and the source of the libraries the `evidence` names. The
unverified-decode check was then corrected, approved the same way, to report a
protection that ships off and fails once it is turned on, read in the CVSS 3.1
user guide and the two advisories the finding on such a setting cites, and to
say which files are a declared start. The long conditions of the three token
checks then moved to `token-rules.md`, approved the same way, with no verdict
meant to change; a condition there is part of the `evidence` that names it. The
three JWT checks were then corrected together, approved the same way, to pass
uses shown safe and to report forms they had missed, read on 2026-12-31 in the
source of the libraries the `evidence` names and in the documentation of
Supabase, Clerk, Firebase, Amazon Cognito, Auth0, Keycloak and Microsoft Entra,
with OpenID Connect Back-Channel Logout for a session ended. The check of the
token's client was then corrected, approved the same way, to pass a path that
takes only hand-made tokens and a session that gives nothing its caller's own
token does not, and to leave a product's own API in another repository
unresolved, read on 2027-01-01 in the documentation of GitHub, Hugging Face,
GitLab, Azure DevOps and Gitea and in RFC 6750. It was then corrected again,
approved the same way, in three ways: to count as a sign-in the handing over of
a credential another service accepts, though not of a signed link, form or token
for one stored file; to read an endpoint that shows what the token's user may
do; and to take an entry of GitHub's list of installations as naming a token's
App. These were read on 2027-01-01 in the documentation of GitHub, Amazon S3,
Google Cloud Storage, AWS, LiveKit, Stream, Firebase and Supabase. A provider
page that shows when it was last updated is dated so, each library source and
advisory as published, and the rest as read. How each was narrowed is below.

The TLS check was read at CPython's v3.15.3 source, the `ssl` module's
documentation and C implementation and the build scripts that choose the
OpenSSL its installers link, at OpenSSL's openssl-3.5.10 source and manual
pages, and at pyOpenSSL 26.5.1's source, each dated as its release, with
NIST IR 8547 as the independent guidance; like the RFCs, the report carries
its month in its title and is dated as read. The version-cap check was read
at the same releases, the `ssl` documentation's version attributes, the
C setter and protocol methods, pyOpenSSL's `Context`, OpenSSL's configuration
commands and its group version table, with RFC 8446 for what TLS 1.3 adds and a
search of public code for how often a cap is deliberate.

The list of quantum-vulnerable algorithms was read at the sources of
`cryptography` 51.0.1, PyNaCl 1.6.2, PyCryptodome 4.8.1 and the four JWT
libraries, NIST IR 8547's signature and hybrid sections, and ten public
repositories.

## How each check was decided

- **A predictable random secret.** Every function of `random` is a quotable
  call, but the module is used legitimately everywhere, so the `evidence`
  requires the value to be followed to a use as a secret, and a variable's
  name alone does not decide it. `random.SystemRandom` draws from the
  operating system's source, the one `secrets` uses, so it is excluded.
- **A JWT algorithm taken from the token.** The literal defect, an `algorithms`
  list chosen from the unverified header or a key chosen by its `alg`, or by its
  `kid` from keys that do not each carry one algorithm, is reported unless each
  key it picks from is bound to one algorithm or family, and a list that admits
  `none` or every algorithm always is. An absent `algorithms` turns on the
  library. python-jose's source skips the allow-list when none is given, in the
  latest release, so it is reported in any version. PyJWT refuses such a call
  from 2.0.0, so it is reported only below that version, read from the lockfile;
  an unreadable version leaves the case unresolved. A PyJWT 2 key read as a
  `PyJWK`, a `cryptography` key object or a `PyJWK`'s loaded `key` is exempt
  even when the header picks the algorithm: the library's own key preparation
  leaves the header only algorithms that key already allows, so neither `none`
  nor a public key used as an HMAC secret can occur. A key passed as text is
  still read, since that is the form the confusion needs. A decode that turns
  signature verification off is a different defect, an unverified token, read by
  its own check. Authlib's default `jwt` instance accepts every algorithm it
  supports and takes the header's `alg`, so a decode by it, or by an instance
  whose list mixes HMAC with an asymmetric algorithm, given one static key, is
  the same defect; it is reported only below 1.3.1, where the advisory shows a
  public key verifying as an HMAC secret, read from the lockfile. Whether a
  mixed list is still exploitable from 1.3.1 no source read states, so that case
  is not reported. `joserfc`, which replaces `authlib.jose`, allows only its
  recommended algorithms by default, and is not read.
- **A JWT decoded unverified.** A decode with signature verification off is a
  quotable option or call, but reading any claim or header value to choose the
  key before a verifying decode is legitimate, such as a user or client id whose
  record holds a per-user or per-application key: once the decode with that key
  succeeds, the claim that chose it is inside the signed payload, so it is tied
  to the issuer, which is what the `rationale` says is missing. The line the
  `evidence` draws is what happens before that decode: choosing the key and
  refusing the token are allowed, while a looked-up user returned, logged in,
  granted or written to before the verify succeeds, or on its failure path, is
  reported. A claim that chooses among keys an attacker may hold, such as a
  tenant that holds its own signing key, is RFC 8725 section 3.8's binding of
  key to issuer, which this check reads only where the token supplies the key or
  its address. So the `evidence` follows the claims to an identity or
  authorization decision. A service behind a gateway that verified the token is
  the common legitimate case the code cannot confirm, since whether every route
  passes the gateway is deployment, so it is named unresolved rather than
  reported or excused. PyJWT's `verify=False` did something only in 1.x, so that
  form is gated on the lockfile. A function that splits a token on `.` and
  base64-decodes its payload is the library-free form of the decodes already
  named, since each library's own unverified decode is that split and decode,
  and no published analyser's model reads it, so the check reports it under the
  same trace. The trace, and the exemption for claims only logged or displayed,
  or stored only to say who did something where another check let the request
  in, which grants nothing until code reads that name to give access, keep an
  ordinary base64 decode quiet. Such a function often checks the signature by
  hand first, an HMAC compared with `hmac.compare_digest` or a public key's
  `verify`, refusing a mismatch; that ties the claims to the issuer, which is
  what the `rationale` says is missing, so it counts as the verifying decode,
  except on a branch that skips it. What ties them is that the signed input
  holds the segment the claims are decoded from, or the bytes decoded from it,
  which are the ones the claims are then loaded from, whatever the token's other
  segments, so a hand token with no header, or with a fixed prefix left
  unsigned, is read the same way, and a check over input without that segment
  ties nothing the decision reads. One source exempts a token outright, as the
  Go module's check of the same name reads it: OpenID Connect lets a validated
  TLS channel to the token endpoint stand in for the signature of an ID token
  the client fetched there itself, and for no other ID token, so a token traced
  to the server's own token request, through an OAuth client's `fetch_token` or
  `refresh_token` or a POST to the token URL, is not reported, while one a
  client posts after signing in elsewhere is. The channel is the condition, so a
  request that turns certificate checks off undoes the exemption, as does a
  token URL written `http://`: `verify=False`; `ssl=False` or `verify_ssl=False`
  in `aiohttp`; a context with `CERT_NONE` or `check_hostname` false given to
  `httpx`, `aiohttp` or `urllib.request`; `HTTPSHandler(check_hostname=False)`;
  for `urllib.request`, `ssl._create_default_https_context` reassigned to an
  unverified context; and, below `requests` 2.32.0, an earlier `verify=False`
  through the same `Session` to the token URL's origin. A context a `requests`
  transport adapter passes is not one, since `requests` sets its verify mode
  from `verify`, but an `assert_hostname=False` given to that adapter's pool
  manager is, as through an `init_poolmanager` override, on the `Session` that
  sends the token request or an Authlib or requests-oauthlib `OAuth2Session`,
  both of which subclass it: urllib3 then skips the host name match while still
  checking the chain, in 2.x and 1.26 alike, so no version gates it. An
  `assert_fingerprint` given the same way, with `verify` on, pins the
  certificate's digest in place of the name match, and an `assert_hostname`
  naming a host matches against that fixed name, so neither is a switch.
  `urllib3` called directly checks certificates by default from 1.25, of 2019,
  and the check does not read its version, so a request given no `cert_reqs`, CA
  bundle or context is passed even below 1.25, a limit accepted because such
  versions are rare. `google_auth_oauthlib`'s `Flow` reads its token URL from
  the client file Google issues, or the same mapping, a secret rightly kept out
  of the repository, so its absence does not leave the case unresolved. The
  access token in the same response is exempt with it, by the module's reasoning
  rather than a sentence of the specification: the defect is a token an attacker
  wrote, and the channel that vouches for one field of the response vouches for
  the field beside it. Core makes `at_hash` optional in a hybrid flow's token
  response for that reason, while its waiver names the ID token alone and Amazon
  Cognito's guide asks for every access token's signature to be checked, so the
  finding is marked directional. RFC 9068 tells a client not to read an access
  token at all, but because its format may change, which breaks such code
  without letting anyone forge a token, so the read is not reported as something
  milder either. A device or client credentials grant is the server's own
  request like the others, so any grant counts. The token may also reach the
  decode through a library that makes the request, such as `python-keycloak` or
  `mozilla-django-oidc`, a field of a server-side store or of a checked cookie,
  and is still the server's own as long as nothing else is written to that field
  and, for a cookie, its key is not in the code, where anyone who reads it could
  sign their own, and signs no value the request supplies unless the signature
  covers the cookie's name, since such a value could be sent back as the token,
  so the trace follows the value and not the name of a field, a helper or a
  comment. Two things end it: a token the request can supply, on that path
  alone, and a channel that is not checked, a token URL whose host the request
  names, with no list to check it against, included, since whoever names it
  writes the response. A token the server fetched for a client the request named
  is another client's and not a forged one, so this check passes it as it passes
  the ID token, while the claims check asks for the client where the token's
  signature is verified. Claims the server signs into a session token of its own
  are judged by their source only where it verifies that token on reading it
  back, or anyone could write them there. A token got by exchanging the caller's
  access token, ID token or assertion is unresolved, as it is for a UserInfo
  response, while a refresh is the server's own request whoever holds the
  refresh token. A token of unchecked origin is exempt by one other route, a
  match with the `at_hash` of an ID token whose signature the code verified,
  since the issuer's signature then covers it; python-jose accepts a missing
  `at_hash` by default, so the `evidence` names the option that refuses it. A
  switch or a token URL read from configuration is judged as the module judges a
  configured allowance, by a value the code read gives it, but first by the one
  the repository starts the service with, a fallback written in its compose file
  included. An `http://` address found that way is reported, one that names
  another container included: OpenID Connect Core and RFC 6749 require TLS at
  the token endpoint and make no exception for an internal network, on which
  whoever can answer the request writes the token. Two things speak against it.
  A compose file is often for development, and code whose own default is
  `https://` is now reported for the address its compose file gives. The module
  takes the declared start because it is the one deployment the code read shows.
  A process manager's file, or a platform's file that names the code it runs, is
  one as a Procfile is, while a Makefile target or a package script other than
  `start` or one named for production is a developer's shortcut unless a
  declared start runs it or there is no other, and one for development, such as
  `dev`, counts only then, a README not being enough, and, where nothing runs
  it, never for a setting that says it skips a verify, so that a bypass it sets
  is not read as shipped. A Dockerfile a declared start builds is read as part
  of it, since that start picks the stage and the command. A placeholder or a
  loopback address read from configuration shows no deployment, so it is
  unresolved, while a loopback `http://` address the code writes, with nothing
  to replace it, is what runs, and fails. A start that gives only such an
  address says nothing against another start's, which decides. Two declared
  starts of one service that give different answers are unresolved too, since
  neither says which is deployed, and a Helm chart or Kubernetes manifest is not
  read as one, a limit kept rather than researched. A URL taken from a discovery
  document at run time leaves the case unresolved, since the code read does not
  show its scheme, and the address the document itself came from is not judged.
  A switch or URL the code shows to fail ends the exemption even where another
  of its conditions cannot be read, but not the case where a verify may sit in a
  step whose source cannot be read. A tenant or realm in a URL's path is judged
  as its host is, since where many tenants share a host, whoever runs the tenant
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
  Flask's default one, is a cookie and not such a store. An unverified read of a
  stored one that has since lapsed is reported by neither JWT check, since the
  signature check asks only who wrote the token and the claims check reads only
  a verify; a verify of it with its expiry unchecked is still the claims
  check's. An unverified decode of a token a verifying decode on the same path
  has accepted reads claims the key holder signed, so it is not reported, a
  middleware's verifying decode included, as long as both read the same value; a
  route the middleware skips, or a second token beside the first, has no such
  verifying decode. A verifying decode counts only with a key the token does not
  supply. One fetched from the address in the token's own `iss`, compared with
  no known issuer, is a key its writer chose: RFC 8725, section 3.8, requires
  the keys to belong to the issuer and, where the token names a subject, says
  that validating it may include confirming that the application trusts the
  issuer, and section 3.10, for a `jku` or `x5u` address and against request
  forgery, suggests matching it to a list of allowed locations. A key set kept
  by `kid` alone lets one issuer's key verify another's token, so a key is not
  kept where a token naming another address can pick it. The other ways a token
  may bring its key are this module's own reasoning, each a case where a token's
  writer gains nothing: a key equal to one already held is that key; one vouched
  for by a statement a held key signed is as good as the statement; and where
  the address is itself the identity taken from the token, as with a DID whose
  document gives the key, or belongs to an issuer the account is found by
  together with the subject, whoever holds the key can only name themself, as
  long as no other claim finds an account or gives access. A tenant in the
  address of a host the code gives, or a single label in front of a domain it
  gives, is judged as one in a token URL is, since the provider there holds
  every tenant's keys. A key in the token's own `x5c` header is trusted where
  its chain, which RFC 7515 has the recipient validate, ends at a root the code
  holds, each signer a certificate authority, or where the code holds that
  certificate itself, whole or by its fingerprint, and a DPoP proof is verified
  with the key it carries, as RFC 9449 has it. The verifying decodes the
  `evidence` names are those of the four JWT libraries and
  `google.oauth2.id_token`, read at their source; another library's call counts
  where its source, read, shows the same. A decode of any form reached only on a
  branch a configuration value selects is judged by that value the same way: a
  deployment that sets nothing runs the default, so a decode the default reaches
  is exposed, as an insecure default is the weakness CWE-1188 names, and one the
  default never reaches is not, since no token an attacker writes arrives there,
  which is what the `rationale` turns on. The value is read in the code read, a
  shipped default configuration file included, and in the environment the
  repository starts the service with, as the exemption's switches are read
  below, so a start that sets it decides the branch, and a value with no default
  that nothing the repository starts sets leaves the case unresolved. A verify a
  setting turns off, and claims that decide only behind a setting, are read the
  same way; where the value keeps the claims from every decision, that value is
  not exposed. That covers a value that takes the branch, and says nothing about
  a protection that ships off and fails once it is turned on. CVSS 3.1's user
  guide, section 2.3.3, scores a flaw that needs a configuration as if that
  configuration is set, so long as it is reasonable, and calls one unreasonable
  that disables a security feature or that the vendor says never to use. So a
  setting that turns on a sign-in, a kind of access, a check of the caller, or a
  route that holds one of these or gives or takes away something sold, a choice
  between modes included, is judged as if turned on, as Argo CD's advisory for
  tokens trusted once anonymous access is enabled was rated 10.0 although that
  access ships off, and the entry says the service as shipped is not exposed. A
  setting that says it skips verification, or is for development or tests, by
  its name, a comment or the value that takes the branch, is the other kind:
  Centrifugo's advisory for its named skip flag is rated 0.0, so such a setting
  is judged by its value alone. Judging a setting as turned on only adds a
  report, since a check nobody has turned on protects no one, though it does
  protect a decode that runs only once it is on. A switch nothing sets is read
  as the code reads an unset one, while a key nothing sets still leaves the case
  unresolved, unless it turns on a protection that then fails, or the code is
  sound with it and without it, since a deployment has to give one. A role name
  or a list of users nothing sets is judged as set, since anyone can write a
  token that carries whatever name a deployment gives it. An empty string or a
  null the code writes is its default, since a deployment that sets nothing runs
  with it, though it shows no address. A record kept in a database, such as an
  identity provider an operator adds, is data and not a setting, so a branch
  that waits for one is traced. A start that leaves a whole feature off says
  nothing of how the feature behaves where another start turns it on, so the
  second decides, while two starts that treat the same token in two ways stay
  unresolved, save where one of them turns on a sign-in or a kind of access and
  the decode runs only then, since that start ships it. Each HTTP client named,
  `urllib3` from 1.25 on, checks certificates unless told not to, so a request
  that names no switch is read as keeping the check on. Outside the code, only
  `requests` below 2.28.0 has a switch that turns the check off, an empty
  `CURL_CA_BUNDLE` with `REQUESTS_CA_BUNDLE` unset or empty, gated on the
  lockfile as PyJWT's `verify=False` is; it counts where the code read or the
  environment the repository starts the service with sets it, its declared
  start, the Dockerfile that builds the image it runs or a `.env` file that
  start or the code loads, and a variable the repository does not set is unset,
  so the default holds. A widened or replaced trust store, such as
  `REQUESTS_CA_BUNDLE` naming a bundle gives, still performs the certificate
  check OpenID Connect asks for, so only a switch that turns the check off
  undoes the exemption, and a switch only a test run sets is read as a decode in
  a test is. A signed UserInfo response the server fetched itself is exempt by
  the same reasoning, though it is no ID token: OpenID Connect requires TLS for
  every call to the UserInfo endpoint, makes a certificate check of the
  responding provider the first step in validating any UserInfo response, and
  asks for a signed one's signature only as a recommended addition, while its
  default response is plain JSON trusted on that check alone. A response traced
  to the server's own request to the userinfo endpoint is therefore tied to the
  issuer, which is what the `rationale` says is missing, and one traced to the
  request, such as one a browser posts, is still reported. Its conditions are
  named in `token-rules.md` by reference to the token-endpoint case's, read with
  the userinfo request and URL in their place, so one list governs both channels
  and a later change to it reaches both. A userinfo URL taken from a discovery
  document leaves the case unresolved, as a token URL does. The response's `sub`
  is not required to match the ID token's: that comparison guards against a
  response about another user, not a forged one, and the check of the token's
  client reads it where it ties the answer to an ID token. The exemption also
  asks whose access token fetched the response, since the channel shows who
  answered and not whom the token was issued to: a backend that forwards a token
  the caller sent accepts one issued to any other application of the provider.
  It holds where the token is the server's own, or where one of five checks
  shows, before a session or access is granted, that the provider issued it to
  this application, since requiring its own token alone would report code that
  makes the check, and requiring the check alone would report code that uses its
  own token, which OpenID Connect allows. The five are the provider's own word
  on the token's client, the response's `aud`, a call that answers only for this
  application's tokens, an ID token issued to it and either tied to the response
  or the token or the only source of the user, and a response encrypted under a
  key derived from its client secret. An `aud` on the access token is not among
  them, because it names an API, and Keycloak and ZITADEL put other clients' ids
  there; a match on it alone leaves a sign-in unresolved, unless it names the
  provider's own API, which is no match, or the provider documents that no other
  client's token carries that value, which counts. It counts too for an API that
  identifies its own caller and creates nothing. A response encrypted to a
  public key is not either, since another client could register that key. A
  response the code also reads as plain JSON is judged branch by branch, the
  plain one by the check of the token's client, so one flaw is reported once. An
  API that identifies its caller by a signed response, with none of the five and
  no `aud` match, is reported, though the same API reading a plain response is
  read by none of the three: the JWT checks start from a decode, and the check
  of the token's client from a sign-in. A framework is judged by the path the
  code uses, not by what else its package can do. A token whose origin, or whose
  check, cannot be read, one a gateway supplies, or one got by exchanging the
  caller's, leaves the case unresolved, since a check of the new token says
  nothing about the old one's client. An exchange counts where the caller's own
  token passed a check, or the provider documents that it refuses another
  client's. An unverified decode that only refuses an access token, or only
  picks one of the providers the server lists, passes whatever form the response
  takes, because the provider that is then sent the same token refuses a forged
  one. An ID token the provider's own endpoint checked has had its signature
  checked there, so its other claims pass too once the code compares its
  audience. An access token's other claims, a role or group included, pass once
  the provider has accepted the token and either its client is compared or the
  provider is the application's own login service, where no other client
  registers. A provider whose server was read, such as Supabase's, checks the
  signature before it answers, so the answer vouches for the claims, though not
  for whom the token was issued to. A claim the user can write, such as
  Supabase's `user_metadata`, passes on neither, since a genuine token carries
  whatever its user put there. The claims check reads the same condition, from
  the parts of `token-rules.md` that both checks name; where a response to a
  caller's token is decoded unverified, this check reports it at `critical`, and
  where it is verified, the claims check reports it at `high`, a split accepted
  as the price of leaving neither path unread. Some packages feed the request's
  token into a callback that looks like a framework's own, `mozilla-django-oidc`
  through its Django REST framework class, `dj-rest-auth` through a posted
  `access_token` and `drf-social-oauth2` through a posted `token`, so the
  `evidence` names those read and says there may be others, or a reader of the
  callback alone would take the token for the server's. The first of them, from
  5.0.0 on, takes a signed or a plain response alike, so its own call is left to
  the check of the token's client, as `go-oidc`'s is in the Go module, and a
  project's override that verifies a signed one is reported. **Severity
  `critical`**, matching `jwt-algorithm-not-pinned` here and in the TypeScript
  and Go modules: the consequence is the same, a token the attacker wrote
  accepted with any identity they chose, and needs less of them, no algorithm
  trick at all.
- **A library that only decodes.** The named calls cannot be complete, so any
  other call counts where its source or documentation, read and quoted, shows it
  returns the claims with no signature check and no decryption with a symmetric
  key the server holds. A call that has the issuer check the token, or that
  returns the claims of a token it fetched itself from the issuer, is no such
  form, while one that takes the token from the request is. A private key's
  decryption is no proof of who wrote a token, since anyone may encrypt to its
  public half. A library no one read is not named as unresolved, since that
  would list every safe call through one.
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
- **A JWT's claims left unvalidated.** Narrowed to forms the code states:
  Authlib and `joserfc` leave claim validation to a separate call, so its
  absence before the claims are used is quotable, and PyJWT and python-jose
  expiry and audience checks are on until an option turns them off. A PyJWT call
  that omits `require=["exp"]` is left out: PyJWT checks `exp` whenever the
  token carries one, and whether the issuer always sets it is not in the code.
  **Severity `high`**, one below the forged-token checks: the attacker needs a
  token once validly issued, expired or meant for another service, so the defect
  extends a captured credential's life or reach rather than minting one, the
  same harm as `one-time-code-accepted-twice`, which is `high`. The TypeScript
  module's check of the same name reads the same defect at the same severity,
  and its exclusions are carried here so the two do not disagree: a refresh flow
  that reissues only after a separate valid record, a decode in a test, which
  serves no caller, and an `aud` compared by hand with the application's own
  client id, which is the audience check itself. The audience form here reads
  any `verify_aud` set false, whatever the key's source, because PyJWT refuses a
  token carrying `aud` when no audience is passed, so the option is the explicit
  opt-out. A token the repository's own service issues and verifies is excluded
  from that form only, since there the issuer serves only this one party: RFC
  8725 asks for the audience where one issuer serves more than one relying
  party, and where the code read fixes which of the issuer's parties' tokens are
  accepted, such as by looking the token up among the providers this one trusts,
  it has already made the decision `aud` would make. Both expiry forms, an
  Authlib or `joserfc` decode with no `validate()` call and `verify_exp` set
  false, are cleared by a later check of the token's time claims before its
  other claims are used, a validation call or `exp` and `nbf` compared by hand
  with the current time, whoever issued the token, since a check that refuses a
  lapsed token answers the `rationale`. A hand comparison may allow at most 5
  minutes of skew: RFC 7519 compares `exp` and `nbf` with the current time and
  allows "usually no more than a few minutes" of leeway, and 5 minutes is the
  module's reading of that, the threshold the TypeScript module reports a
  `clockTolerance` above, not a number any source gives. A library's leeway is
  the same allowance given at the call, so it is bounded by the same 5 minutes:
  a PyJWT or python-jose leeway, an Authlib `validate` leeway or a `joserfc`
  registry's leeway of more than 5 minutes is folded into the first and second
  forms rather than made a third, and every exemption keyed to those forms
  reaches it as it reaches an unchecked expiry. A `now` fixed to a literal time
  or the request, which only Authlib and `joserfc` take, is folded in beside it,
  since it holds the compared time still; a callable `now` leaves the case
  unresolved only until its source is read, as the TypeScript and Go modules
  read an injected clock, and is then judged by what that shows: a time moved
  back by more than the 5 minutes widens the check as a leeway does. An
  allowance read from configuration, a library's leeway included, is read by the
  default the code read gives it. A leeway or `now` passed in as a parameter is
  read by each caller's argument instead, followed to where it is set: a
  parameter's default is the value only for a call that omits it, so the decode
  runs with what each caller passes, and a library whose callers are outside the
  code read gives its default to every caller that omits it, as the module
  already reads a library's pass-through of a groups or curve option. Clearing
  `verify_exp` opens no audience gap, because PyJWT and python-jose still refuse
  a token carrying `aud` when no audience is passed. Clearing the first form
  does need an audience branch: Authlib's `JWTClaims.validate()` and `joserfc`'s
  `JWTClaimsRegistry` `validate` compare `exp` and `nbf` with the current time
  but check no audience unless an `aud` option names an expected value, so a
  bare `validate()` on a third-party identity provider's token leaves the gap
  RFC 8725 names open. That branch is read as the TypeScript module's audience
  form is, on a key set whose URL in the code read names a provider the
  repository does not run, a URL read from configuration leaving the case
  unresolved, and it covers a decode with no `validate()` call too, which names
  no audience either. An own-issued token's expiry turned off is still reported,
  because a leaked one then keeps working, and the only read passed for it is
  one whose claims only choose what to revoke or end, since that lets no lapsed
  token act as its user; with Authlib or `joserfc` it is passed only where the
  issuer's parties are bounded as for the audience form, since the audience is
  unchecked there too. An OpenID Connect `id_token_hint` decoded at the
  provider's logout endpoint with expiry off is excluded when its signature,
  issuer and audience are still checked: RP-Initiated Logout requires the
  provider to validate that it issued the hint and has it accept one whose `exp`
  has passed, and the hint's claims grant no identity or access, only choose the
  session to end. With its audience or issuer off as well, it is reported. A
  token the server fetched itself from the token endpoint, over a validated TLS
  channel, is exempt under every form, a leeway, a fixed clock and the audience
  branch included, by the trace the signature check uses, as the Go module reads
  it: the rationale is a token someone presents, and no one presents that one,
  which was issued to this client at that moment. OpenID Connect still asks the
  client to check its `aud` and `exp`, so the exemption departs from the
  specification's letter where no attack is in reach, and keeps the two checks
  from disagreeing about one token. The access token of that response is read
  the same way as its ID token, and one kept in a store or checked cookie is
  exempt only under the audience form, since a token kept and read later can
  have lapsed. One tied to an ID token by `at_hash` is exempt under that form
  too, since the ID token's audience, which the code checked, then names the
  client both were issued to. The request must not name the client the token is
  fetched for, unless the server's own secret goes with the request, or a page
  that signed the user in to another client could pass its code here. The
  channel, a sign-in call to the provider's own API or the application's own,
  and a URL's tenant are judged as the signature check judges them, by the parts
  of `token-rules.md` that both checks name. The clients an ID token's audience
  is accepted for must stand in a list no user can add to, or anyone could add
  the client the token was issued to, and that ID token's own verify is still
  read by this check where only its `at_hash` is used. A signed UserInfo
  response the server fetched itself from the userinfo endpoint is exempt the
  same way, under every form and the same conditions, as long as the access
  token that fetched it is the server's own or is shown to be issued for this
  application, the condition the signature check reads: no one presents such a
  response, or the code has refused any fetched with another application's
  token. A response to a token the caller sent is presented by that caller, so
  it is reported, the attack this check's audience form exists for. OpenID
  Connect lists no `aud` or `exp` check among the steps that validate a UserInfo
  response, but has a signed one's `aud` be or include the client's own id, so
  skipping that comparison departs from the specification's letter only where
  the server's own token leaves no attack in reach. Exempting its unverified
  decode while reporting a verifying one with the audience off would be the
  disagreement the two checks avoid. A decode no path can reach, because every
  one before it in its function returns or raises, accepts no token, so nothing
  the `rationale` names can happen there and it is not reported; dead code is a
  maintainability question, not this defect. `google.oauth2.id_token` is named
  beside the audience branch because its source settles it: the verify fixes
  Google's keys, so no key-set URL has to be shown, and compares an audience
  only when given one, except that `verify_token` with a JWK set refuses a token
  that carries `aud`. An expected audience read from the token itself compares
  the token with itself, so it counts as none given. So does one read from the
  request that brings a third-party provider's token and compared with no list
  of the application's own, since whoever sends the token writes it, and one
  naming only the provider's own API, such as Keycloak's `account`, which other
  clients' tokens carry. A DPoP proof whose creation time is held to 5 minutes
  is exempt under every form, as in the Go module: RFC 9449 bounds a proof's age
  by `iat` or a nonce the server issued, asks for neither `exp` nor `aud`, and a
  proof shows, for one request, that the client holds a key. A setting that
  turns one of these checks off is read by the start the repository declares and
  then by the code's default, as the signature check reads a setting. An
  audience a setting may leave empty is outside the check, an option or a branch
  of the code that skips the audience only while it is empty included, though
  not a comparison the code writes itself, which counts only where a value that
  makes it run is shown, since one repository rarely shows what a deployment
  sets. The line is what the function's own statements show: a function nothing
  in the code read calls may be called from outside it, and a branch a
  configuration value turns off runs once the value changes, so neither is
  unreachable in this sense.
- **Keys bound to one algorithm.** A key chosen by the header's `kid` or `alg`
  is not the defect where each key is bound to one algorithm or family, as an
  HMAC secret used only for `HS256` and the issuer's public keys for the rest,
  since the header then never pairs public key material with an HMAC algorithm.
- **A verify that checks a signature alone, in Python.** python-jose's
  `jws.verify` returns the payload and reads no claim, and PyJWT's, `joserfc`'s
  and Authlib's own JWS calls do the same, so such a call is read as a decode
  with `verify_exp` and `verify_aud` both off. Only a payload used as a token's
  claims counts, since a signed value that is one bare id has no claims to
  check. Where the issuer writes the end time under a name of its own, no
  library compares it, so the code must.
- **A signed record of something that happened.** A store's transaction carries
  no `exp`, by Apple's documentation, and RFC 8417 advises against one in a
  Security Event Token. So its expiry or audience may go unchecked where its
  signature, any issuer it names and its audience or the app it names are still
  compared, a missing one refused. Without that comparison a genuine record of
  another application counts as this one's, so a `jwt.decode` with its expiry or
  audience check off that does not refuse a record naming another app, or none,
  is reported.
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
  which client the token was issued to. `mozilla-django-oidc`'s `get_userinfo`
  verifies a signed answer from 5.0.0 on and reads a plain one, and the code
  does not show which came, so this check reads it and the claims check no
  longer names it as unresolved. A login package is judged by the version
  installed, since social-core added the comparison to one backend at a time. A
  path that takes only a kind of token the user makes by hand, which no
  application is given or can create or renew, is exempt, since no other
  application was issued one. That GitHub's `ghp_` and `github_pat_` tokens are
  of that kind is this module's reading of pages that give each kind its own
  prefix; none says it in those words. A documented prefix has to tell the kind,
  because calling the value a personal access token checks nothing and because
  some prefixes also start a token the user did not make. The provider must also
  document no way for an application to create or renew one, because some
  providers let an application create one. For GitHub's two prefixes the words
  name GitHub.com alone, since Enterprise Server 3.23 still lists, as closing
  down, a call that creates such a token from the user's password. A session
  that gives nothing its caller's own token does not is exempt too, because
  whoever holds that token already has what the session gives, or could have it
  as anyone can; anything kept here that is found, opened or given by a user,
  email, group, role or tenant the answer names ends that. An API of the
  product's own that issues the caller's token itself, and whose source is in
  another repository, leaves the case unresolved unless something else clears
  it, because only that source shows whether another application can register a
  client there. One that people sign in to other products through, or that a
  general OAuth or OpenID Connect client reaches by a configured URL, is still
  reported unless something else clears it. A hand-made token, such a session
  and an API of the product's own change nothing for a decode the JWT checks
  read, where the claims may be ones the caller wrote. Handing over a credential
  another service accepts counts as a sign-in where the server stored it, made
  it or got it with access of its own, and the provider's answer decides who
  gets it, whom it names or what it opens. It does not where the credential is
  shown to open nothing the caller's own token does not, or came from an
  exchange of that token that the check accepts as the server's own. The defect
  is the same one: a token issued to another application gets what the server's
  own access opens. The service that accepts the credential cannot notice the
  mistake, because the credential itself is genuine. The pages read that
  describe such servers, those of AWS, LiveKit and Stream, leave authenticating
  the user to the server that hands it over. What the token's user may do proves
  nothing about the token, which may be allowed less. So a hand-over that rests
  on a permission or a membership read for that user is judged like one that
  rests on the user's name. An entry of GitHub's `GET /user/installations`
  counts as the provider naming the token's client, because the endpoint lists
  the installations of the token's own App. The code must still compare the
  entry's App with this one: a list that is not empty, or a match on an account
  or a repository, shows nothing. That a token of another App never gets an
  entry of this one is this module's reading of the page, which does not say it
  outright. An installation's id counts only where it is known to be this App's,
  since the request can carry any. A signed link, form or token that only
  downloads or uploads one stored file, or confirms that files are stored, is
  left out. It gives what the server would by sending or taking that file
  itself, and that is an API's answer and no sign-in. A link that opens a list,
  a folder or a whole store is not left out, and neither is a key that signs
  links. Nor is a credential left out because it soon expires, or opens one
  repository, one room or one document edited live. No published advisory read
  reports a server that hands over another service's credential in this way;
  those cited here are about sessions and accounts. **Severity `high`**,
  matching the claims check's audience form: the attacker needs a token the
  provider issued for the victim, which any other application of that provider
  holds once the victim signs in to it.
- **A secret compared by plain equality.** `==` on strings is everywhere,
  so the `evidence` traces each side, one to a secret the server holds and
  one to the request, and excludes a digest looked up by hash and a
  password-hashing library's own verify. Its wording is shared with the Go
  and TypeScript modules' checks of the same name, with the calls changed, so
  that the three read the defect the same way. **Severity `medium`**, matching
  `timing-safe-compare-undone` and the two siblings: a timing attack over a
  network needs many requests, and no primary source read quantifies how
  exploitable it is. A membership test that compares element by element
  applies the same equality to each stored secret, so it is reported with the
  same trace: `in` on a list or tuple is defined as `is` or `==` on an
  element.
- **A timing-safe comparison undone.** The early return is quotable in the
  same function. Unlike Node's equivalent, `compare_digest` does not throw
  on inputs of different lengths, and its documentation says that it may
  reveal their lengths but not their values, so a length check before it
  discloses nothing the call does not, and is not reported.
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
- **XML external entities.** The scoped candidate named the standard
  library and `lxml`. The standard library's parsers rely on Expat, which
  does not load files or the network by default, so only an explicit
  `feature_external_ges` on an `xml.sax` parser is reported. `lxml`'s
  default changed with its version, and differently for `iterparse` and
  `ETCompatXMLParser`, so an unset `resolve_entities` is reported only on a
  version the lockfile shows to be below the fix, and an explicit
  `resolve_entities=True` on any. CodeQL's example still describes the
  default parser as resolving local entities; lxml's own changelog, the
  primary source, governs for 5.0 and later. The input must come from
  outside the program, since a document the repository ships cannot carry
  an attacker's entity.
- **lxml's size limits lifted.** libxml2's limits against forged input
  are on in every lxml version unless the code passes `huge_tree=True`, so
  the option is the quotable defect, and the input trace the XXE check
  reads excludes the legitimate use, a large document the program trusts.
  **Severity `medium`**, one below the XXE check: the harm is availability
  alone, a request that exhausts the worker, without the file read or
  request forgery that puts external entities at `high`.
- **Post-quantum key exchange dropped.** The defect is the code's own
  list, so it is reported whatever OpenSSL the interpreter links: a list
  with no ML-KEM group keeps the exchange classical before and after an
  upgrade to OpenSSL 3.5, and a single-curve setter cannot name an ML-KEM
  group on any version. Unlike the Expat case below, where the defect
  exists only below a version, nothing here turns on one, and since no
  Python file records the linked OpenSSL, a check that waited for it would
  never report. A list that keeps any ML-KEM group or `DEFAULT`, in any
  position or with any prefix, still offers the hybrid, so it is not
  reported; a call guarded to run only below OpenSSL 3.5 drops nothing. A
  configuration file is read only where the code in scope applies it
  through `OPENSSL_CONF`. **Severity `medium`**, as for lxml's limits: the
  harm needs a later step, a quantum computer able to break the recorded
  exchange, below the `high` of an attack that works today.
- **A TLS version capped below 1.3.** Every ML-KEM group is TLS 1.3 only,
  and OpenSSL offers no group whose minimum version exceeds the connection's
  maximum, so a cap at TLS 1.2 drops the hybrid as surely as a group list
  without it, and gives up the rest of TLS 1.3 besides. It is a check of its own
  rather than a second form of the group-list check, which keeps that check's
  evidence on one value. The `ssl` module caps a version in three forms,
  `maximum_version`, a version-specific protocol and `OP_NO_TLSv1_3`, and the
  two the group-list check already reads beside it are named too: pyOpenSSL,
  whose version-specific methods set both bounds and whose
  `set_max_proto_version` and `set_options` reach the same OpenSSL calls, and an
  OpenSSL configuration file, whose `MaxProtocol` line, or a `Protocol` line
  disabling TLS 1.3, is read only where the code applies the file through
  `OPENSSL_CONF`, as for `Groups`. `PROTOCOL_SSLv3` is named beside the TLS
  protocols, though the `ssl` module has it only when the linked OpenSSL was
  built with SSLv3: a context built on it is fixed below TLS 1.3 like the
  others. `PROTOCOL_SSLv2` is not, because the source read builds no context on
  it, nor is pyOpenSSL's `SSLv3_METHOD`, which the release read no longer has.
  The linked OpenSSL's version is not read, for the group-list check's reason. A
  search of public code found most caps deliberate, scoped to a named peer or
  given a reason such as a PSK or GOST cipher suite; a deliberate cap is still
  reported, its scope and reason quoted, because the code cannot show that the
  peer lacks TLS 1.3, and a reader can set it aside. A cap a configuration
  switch sets is judged by its shipped default, as the group-list check leaves
  out a setting whose shipped default sets none. A cap only a test or a version
  probe sets sends none of the program's own traffic, so nothing it carries is
  recorded for later. The severity is the group-list check's, for the same harm.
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
  alone would miss a webhook's Ed25519 check or a PASETO token. The entry sits
  where the code calls the library, key service or program, because that is the
  line that changes, so the callers of a project function that makes that call
  add none. An algorithm the code never names is unresolved rather than left
  out, since it tells the reader whom to ask. DSA, X25519, X448, secp256k1 and
  PKCS#1 v1.5 encryption are listed although NIST's tables name none of them:
  they rest on the same mathematics, so the two dates reach them by inference,
  and an entry should not quote NIST for them. TLS handshakes are left to the
  two TLS checks, which report the configurations that lose the hybrid.

## Reading, not running

The static phase runs nothing, so a scanner such as CodeQL, Bandit or a
dependency audit is a reference and never the mechanism. Every check is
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
- **A PyJWT decode that only omits `require=["exp"]`.** PyJWT checks `exp`
  whenever the token carries one, so the call is wrong only if the issuer
  can omit it, which the code does not show.
- **An Authlib decode mixing HMAC and asymmetric algorithms from 1.3.1.**
  The documentation still calls it insecure, but no source read shows it
  exploitable once the advisory's fix is in.
- **Entity expansion in the standard library's parsers**, such as the
  billion laughs. The Python 3.15.2 *XML security* section ties it to the
  Expat version, below 2.7.2, and says whether the interpreter uses its
  bundled or the system's Expat depends on how it was built, to be checked
  at run time through `pyexpat.EXPAT_VERSION`
  (<https://docs.python.org/3/library/xml.html>). No code, manifest or
  lockfile records either, so a reading has nothing to quote. CodeQL's
  `py/xml-bomb` reports `xml.etree` regardless of version; the Python
  documentation, the primary source, governs, as it does for lxml's
  default above. lxml's own limits are the decidable case, and are checked.
- **`xmlrpc`'s decompression bomb.** The server decodes gzip under a
  20 MiB default `max_decode` in CPython's `xmlrpc.client.gzip_decode`,
  read in the 3.14 standard library's source
  (<https://github.com/python/cpython/blob/3.14/Lib/xmlrpc/client.py>), so
  the defect there would be an explicit unbounded limit, a form no source
  shows in use. The client's gzip response path sets no limit, but its
  exposure turns on whether the remote server is trusted, which a reading
  cannot decide. Bandit's B411 flags the import itself
  (<https://bandit.readthedocs.io/en/latest/blacklists/blacklist_imports.html>),
  a lint over module choice rather than a default the code gets wrong.
- **`xmltodict` and `untangle`.** Neither has a default a reading would
  report. `xmltodict.parse` defaults `disable_entities=True` and raises on
  an entity declaration (<https://github.com/martinblech/xmltodict>), so an
  explicit `disable_entities=False` exposes only internal expansion, which
  turns on the Expat version as above. `untangle` turns external general
  entities off in 1.2.0 and parses through `defusedxml` from 1.2.1
  (<https://github.com/stchris/untangle>); below that, its plain `xml.sax`
  parser processes no external general entities by default on Python
  3.7.1 and later, so the only defect would be an explicit
  `feature_external_ges=True`, which was not added.
- **An OpenSSL configuration applied only at deployment**, through the
  system's configuration file or an `OPENSSL_CONF` the environment sets,
  whose `Groups` line can drop the post-quantum groups as a hand-set list
  does. No Python file records it, so a reading has nothing to quote.
- **The default groups of an interpreter linked below OpenSSL 3.5**, which
  offer no post-quantum group at all. The linked version is read only at
  run time, through `ssl.OPENSSL_VERSION_INFO`, so the code cannot show it.
- **A certificate or token a TLS or SSH library verifies inside its own
  handshake**, which the list of quantum-vulnerable algorithms leaves out.
- **Authorization**, which turns on how an application routes every
  request rather than on one call, and is the subject of a module of its
  own.
