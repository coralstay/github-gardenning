# Security Policy

## Supported Versions

Only the `main` branch of `coralstay/github-gardenning` is actively maintained and receives security updates.

## Reporting a Vulnerability

Please **do not** report security vulnerabilities (such as leaked credentials, workflow injection, or unsafe file/XML handling) through public GitHub issues.

Instead, report vulnerabilities privately via GitHub Private Vulnerability Reporting (**Security** -> **Advisories** -> **Report a vulnerability**) on `coralstay/github-gardenning`.

- Include affected file paths, reproduction steps, and expected vs. actual behavior.
- Confirmed secret leaks are revoked/rotated immediately, followed by commit history remediation and a regression test in `tests/`.
