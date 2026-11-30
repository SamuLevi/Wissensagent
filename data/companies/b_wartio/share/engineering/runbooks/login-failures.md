# Runbook: Login failures / SSO broken

Alert: `AuthProxyUpstreamErrors`, or customer reports "cannot log in".

1. Is it password login, OIDC, or SAML? One tenant or all?
2. **Certificates**: `auth-proxy` verifies the IdP chain in `deploy/auth-proxy/certs/idp-chain.pem`. An expired
   intermediate/issuing CA breaks *all* SSO (INC-2023-12). Check `CertificateExpiresSoon`; verify with
   `echo | openssl s_client -connect idp.wartio.internal:8443 -showcerts`.
3. OIDC: check the tenant's issuer discovery is reachable and the client secret is current.
4. Password login 5xx: usually a DB/pool problem → `api-errors.md`.

Fix for an expired CA: update `idp-chain.pem`, `kubectl create configmap auth-proxy-certs ... | apply`,
`rollout restart deploy/auth-proxy`.
