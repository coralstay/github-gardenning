# Security Policy

## Supported Versions

| Branch / Release | Supported |
| :--- | :---: |
| `main` (latest commit) | Yes |
| Historical commits / archived snapshots | No |

## Reporting a Vulnerability

Please **do not** report security vulnerabilities (such as leaked credentials, workflow injection, ReDoS, or unsafe XML/URL handling) through public GitHub issues.

Instead, report vulnerabilities privately through GitHub Private Vulnerability Reporting:

- Private advisory form: <https://github.com/coralstay/github-gardenning/security/advisories/new>
- Security advisories index: <https://github.com/coralstay/github-gardenning/security/advisories>
- Repository security posture & Code Scanning: <https://github.com/coralstay/github-gardenning/security>

## Disclosure & Remediation Policy

1. **Acknowledgment**: Initial triage within 72 hours of a private report.
2. **Containment**: Confirmed secret leaks are revoked/rotated immediately, followed by history remediation.
3. **Closed-Loop Fix**: Every confirmed vulnerability fix must ship with a deterministic regression test under `tests/` and pass all CI/CD security gates (`ruff S`, `zizmor`, `gitleaks`, `CodeQL`, `OpenSSF Scorecard`).
4. **Coordinated Disclosure**: Public advisory details are published only after the fix is verified green on `main`.
