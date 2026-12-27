<p align="center"><img src="assets/banner.svg" alt="InboxShield DNS by Mawlii Digital" width="100%"></p>

# InboxShield DNS

InboxShield DNS by Mawlii Digital audits a domain's public email authentication records, including MX, SPF, DKIM, DMARC, MTA-STS, and BIMI, and suggests DNS fixes for the detected mail provider.

Web version: [https://inboxshield.mawlii.com/](https://inboxshield.mawlii.com/)

## Components

- `skills/inboxshield-dns/SKILL.md` explains how to run and interpret an audit.
- `skills/inboxshield-dns/audit.py` is a small Python 3 script using only the standard library. No packages need to be installed.

## Usage

Example request: "Use InboxShield to check the email DNS records for example.com."

From a checkout of this repository, run:

```bash
python3 skills/inboxshield-dns/audit.py example.com
```

The script prints JSON with the score, grade, detected mail provider, individual checks, and recommended DNS fixes. The audit does not change DNS records.

A separate local command-line auditor is available at [inboxshield-dns-cli](https://github.com/JAMiller-Mawlii/inboxshield-dns-cli). It is not bundled with or executed by this plugin.

## Network endpoints and credentials

- `GET https://inboxshield.mawlii.com/api/check?domain=<domain>`: the only network request made by this plugin. It sends the requested public domain and returns the audit. The public service allows 60 requests per minute.

This plugin contains **zero secrets** and requires **no credentials**. It does not read local files, environment variables, or tokens.

## Permissions

The plugin runs only when the user requests an audit or analysis. It installs no hooks, runs no install scripts, downloads no executable code, and collects no separate telemetry.

## Support

Maintained by J.A. Miller / Mawlii Digital. Contact: [contact@mawlii.com](mailto:contact@mawlii.com).

- Follow [@mawliidigital on X](https://x.com/mawliidigital)
- Subscribe on [YouTube](https://www.youtube.com/@mawliidigital?sub_confirmation=1)

## License

[MIT](LICENSE), copyright 2026 J.A. Miller / Mawlii Digital.
