# BUILD_NOTES — for the maintainer (parent review)

Status as of **2 Dec 2026**: MVP complete and verified end-to-end on the
free tier. Submission itself happens later, from the user's phone.

## What works (verified live, 2 Dec 2026)

* CLI runs from a clean checkout with **Python 3.10+ stdlib only** —
  no installs, no keys, no wallet.
* Both input modes tested against real tokens:
  * Ticker: `python3 main.py JUP` → resolved to Jupiter
    (`jupiter-exchange-solana`, mint `JUPyiwr…DvCN`), full memo + dashboard.
  * Address: `python3 main.py DezXAZ8z7PnrnRJjz3wXBoRgixCa6xjnB7YaB1pPB263`
    → Bonk, full memo + dashboard (score 66/100).
* All free endpoints answer without a key: CoinGecko search, coin detail,
  market_chart, categories list, markets-by-category, and the GeckoTerminal
  token / pools / info endpoints (network `solana`).
* Memo sections all populated in the JUP sample (`examples/jup-memo.md`):
  verdict + factor table, snapshot, 30d price action (31 daily closes,
  volatility 5.08%, max drawdown −18.53%), top-8 pool table with DEX names,
  comparables (DEX category: HYPE, UNI, ASTER, PUMP, JUP, LIT), risks, and a
  provenance appendix — **zero failed requests** in the final sample run.
* Screenshots in `docs/screenshots/` are from the same real JUP run that
  produced `examples/` (terminal log kept at `docs/terminal-run.txt`), plus
  a BONK dashboard shot.

## What needs the Analyst key (claim via the hackathon access form by 12 Dec 23:59 UTC — handled separately)

* **Holder concentration** — `GET /onchain/networks/solana/tokens/{address}/top_holders`
  returns **HTTP 401 without a key** (verified 2026-12-02: “Requests without
  API key are not allowed for this endpoint”). With `COINGECKO_API_KEY` set
  the client already attempts it and the memo/score pick it up automatically
  (6th scoring factor, 20 pts; `COINGECKO_KEY_TYPE=pro` for an Analyst key).
* Higher rate limits — with a key the client drops its pacing from 6 s to
  1.5 s between calls, so a run takes ~20 s instead of ~60–90 s.
* Not yet attempted with a key: the wider CoinGecko onchain family
  (e.g. token OHLCV) — unnecessary for the MVP.

## Free-tier limits actually hit

* No-key CoinGecko REST is rate-limited hard; an unpaced burst earned 429s
  during prototyping. The shipped client paces (6 s) + exponential backoff
  (up to ~60 s) and a full run uses ~9 calls.
* `/coins/markets?category=` needs a category **id**, not the display name
  returned by coin detail — first implementation 404'd; fixed by mapping via
  `/coins/categories/list`.
* GeckoTerminal free API worked without a key at our cadence; its token
  payload's `total_reserve_in_usd` is the aggregate across pools (we also
  show the top-10 pools individually).

## Known gaps / honest limitations

* Mint/freeze authority and other token-program security flags are **not**
  in the CoinGecko API; the memo says so instead of guessing. A Solana RPC
  `getAccountInfo` check is the natural next feature.
* DEX liquidity is Solana-DEX only; CEX volume appears only as CoinGecko's
  aggregate 24h volume. Tokens whose liquidity is mostly on CEXes (like JUP)
  score low on that one factor — the memo explains why.
* Score is a heuristic rubric, not a safety guarantee; disclaimer included
  in every output.

## Remaining for submission (deadline 15 Dec 2026)

- [ ] Claim the complimentary CoinGecko Analyst key via the hackathon
      access form **by 12 Dec, 23:59 UTC** (handled separately), then re-run
      `examples/` with the key so the sample memo includes holder data.
- [ ] **Demo video ≤ 3 minutes**: suggested script — (0:00) problem: DYOR on
      Solana tokens is tab-hell; (0:20) run `python3 main.py JUP` live;
      (0:50) walk the memo: verdict → liquidity → risks; (1:40) open the
      dashboard; (2:10) show the data appendix / provenance idea;
      (2:40) roadmap: holder data with Analyst key, RPC authority checks.
- [ ] Superteam submission form fields (from the track listing): live
      app/demo link **or** repo (this repo; optionally publish
      `examples/jup-dashboard.html` via GitHub Pages as the demo link),
      public GitHub repo ✅, demo video (above), README with setup steps ✅,
      `.env.example` ✅, “How CoinGecko API is used” section ✅, API
      attribution ✅.
- [ ] Submit from the user's phone (the site blocks this VM's browser).

## Run book

```bash
python3 main.py <TICKER|ADDRESS> [--out DIR]
# optional: cp .env.example .env and set COINGECKO_API_KEY / COINGECKO_KEY_TYPE
```
