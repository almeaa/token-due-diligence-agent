# Security Policy

## Supported versions

| Version | Supported |
|---|---|
| 1.x (latest `main`) | Yes |
| 0.1.0 | No — please upgrade |

## Reporting a vulnerability

**Do not open a public issue for a security problem.** Instead, open a
[private security advisory](https://github.com/almeaa/token-due-diligence-agent/security/advisories/new)
on this repo, or email the maintainer via the address on the
[GitHub profile](https://github.com/almeaa).

Please include: what the issue is, where it is (file / endpoint), and how
it could be triggered. You will get an acknowledgement, and a fix (or a
decision not to fix, with the reason) before any public disclosure.

## Scope and guarantees

- This tool is **read-only**: it makes no wallet connections, signs
  nothing and submits no transactions. It only calls public CoinGecko /
  GeckoTerminal read endpoints.
- It never asks for, stores or transmits a private key, seed phrase or
  wallet password. If anything in this repo ever asks for one, treat it
  as compromised and report it.
- `COINGECKO_API_KEY` is sent **only in a request header** and never
  appears in URLs, memos, dashboards or logs. Never commit a real key:
  `.env` is git-ignored and `.env.example` is the only template.
- Dependencies: none — Python 3.10+ standard library only — so there is
  no third-party supply chain to audit in this repo.

## Out of scope

- The accuracy of CoinGecko / GeckoTerminal data itself (verify figures
  against the memo's data appendix).
- Investment outcomes. This is a research tool, not financial advice.
