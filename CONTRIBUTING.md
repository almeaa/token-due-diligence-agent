# Contributing to Token Due-Diligence Agent

Thanks for helping improve this tool. It is a small, stdlib-only Python
project — contributions should stay small, honest and verifiable.

## Ground rules

- **Python 3.10+ standard library only.** No new dependencies. If a feature
  needs a third-party package, it does not belong in this repo.
- **No API keys, secrets or wallet material** in code, tests, examples or
  pull requests. Use the free tier (no key) for development and testing.
- **No invented data.** Every figure the tool prints must come from a real
  API payload. Tests use synthetic fixtures only — never live API calls.
- **Not financial advice.** Do not add buy/sell recommendations, price
  predictions or "safe token" claims. The scoring rubric is a research
  heuristic; keep it that way.

## How to contribute

1. Fork the repo and create a branch: `git checkout -b fix/short-description`.
2. Make the change. Keep it focused — one issue, one pull request.
3. Run the checks from the repo root:
   ```bash
   python3 -m unittest discover -s tests -v
   python3 -m compileall dd_agent main.py
   ```
   Both must pass on Python 3.10+.
4. If you change behaviour, add or update a test in `tests/`.
5. Update `CHANGELOG.md` under `[Unreleased]`.
6. Open a pull request describing **what changed, why, and how you tested
   it**. Link the issue it closes, if any.

## Reporting bugs

Open an issue with:

- the command you ran (e.g. `python3 main.py JUP`),
- Python version (`python3 --version`),
- what you expected vs. what happened,
- the memo's data appendix / terminal output (redact any API key).

## Suggesting a new scoring factor

Open an issue first — do not send a PR that changes the rubric silently.
A new factor needs: a named data source (a real CoinGecko/GeckoTerminal
endpoint), the thresholds, and the reason it belongs in a due-diligence
memo. The rubric is published in the README, so changes to it are
user-facing.

## Maintainer

Primary maintainer: **Almer Maxmillian Ganis** ([@almeaa](https://github.com/almeaa)).
