# Changelog

All notable changes to this project are documented here. Format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [1.1.0] — 2026-12-15 (planned)

### Added

- `tests/` — stdlib `unittest` suite (no network, no API key):
  `test_analyze.py` covers the scoring rubric (full-score fixture,
  normalisation when the holder factor is unavailable, risk flags) and
  `test_cli.py` covers the output slug and CLI help.
- `.github/workflows/ci.yml` — CI on Python 3.10, 3.11 and 3.12:
  byte-compile check plus the full test suite on every push and pull request.
- `CONTRIBUTING.md` — contribution rules (stdlib-only, no secrets, no
  invented data, rubric changes need an issue first).
- `SECURITY.md` — how to report a vulnerability; no secrets policy.
- `README.md` — Roadmap section and Contributing section; badges
  (MIT, Python 3.10+, stdlib-only, no API key required).

### Fixed

- README sample score: the free-tier JUP run scores **49/100** (5 factors,
  holder factor unavailable) while the Analyst-key re-run in
  `examples/jup-memo.md` scores **44/100** (6 factors, top-10 holders
  64.6%). The README now states both runs instead of implying one score.
- `dd_agent/analyze.py` — replaced deprecated `datetime.utcfromtimestamp`
  with timezone-aware `datetime.fromtimestamp(..., tz=timezone.utc)`
  (removes the Python 3.12 `DeprecationWarning`).
- Repository layout section in the README now lists all modules
  (`__init__.py`, `__main__.py`) and the BONK example.

### Removed

- `push-retry.log` — one-off operational log from the first push
  (2 Dec 2026); not part of the project. `*.log` added to `.gitignore`.
- `COINGECKO_FORM_PACK.md` — internal hackathon form notes; the form was
  submitted 3 Dec 2026 and the deadline has passed.

### Changed

- `BUILD_NOTES.md` moved to `docs/BUILD_NOTES.md` (maintainer notes, not
  user-facing docs).

## [0.1.0] — 2026-12-02

- Initial release (Superteam Long Tail hackathon, AI Agents track).
- Solana token due-diligence memos (Markdown + HTML dashboard) from live
  CoinGecko / GeckoTerminal data; transparent 6-factor scoring rubric;
  full provenance appendix; stdlib-only, free tier needs no API key.
