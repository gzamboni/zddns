# Security Policy

## Supported Versions

Currently, we provide security updates for the following versions of ZDDNS:

| Version | Supported          |
| ------- | ------------------ |
| 0.1.x   | :white_check_mark: |

## Reporting a Vulnerability

We take the security of ZDDNS seriously. If you believe you've found a security vulnerability, please follow these steps:

1. **Do not disclose the vulnerability publicly**
2. **Email the maintainer directly at** [your-email@example.com] - please replace with your actual email
3. **Include the following information**:
   - A description of the vulnerability
   - Steps to reproduce the issue
   - Potential impact of the vulnerability
   - Any potential solutions you may have identified

## What to Expect

- We will acknowledge receipt of your vulnerability report within 48 hours
- We will provide a more detailed response within 7 days, indicating the next steps in handling your report
- We will keep you informed of our progress towards resolving the issue
- After the vulnerability is fixed, we will publish a security advisory

## Security Best Practices for Users

When using ZDDNS, we recommend the following security best practices:

1. **Keep ZDDNS updated** to the latest version
2. **Use a dedicated Cloudflare API token** with minimal permissions (DNS Edit only for the specific zone)
3. **Do not share your configuration file** containing API tokens
4. **Run ZDDNS in a container** with minimal privileges when possible

Thank you for helping keep ZDDNS and its users safe!