# Token Due-Diligence Agent

An AI-agent research tool that writes a **due-diligence memo for any Solana
token** from live CoinGecko data. Give it a Solana mint address or a ticker,
and it gathers market data, 30 days of price history, onchain DEX liquidity
and pool structure, holder concentration (with an API key), token info and
same-category comparables — then scores the token against a transparent,
published rubric and writes a memo in which **every figure is traceable to
the exact API response it came from** (see the memo's *Data appendix*).

Built from scratch during the **Superteam Long Tail hackathon** build window
(1–15 December 2026), **AI Agents track** (CoinGecko API × Superteam).
Project work began on 1 Dec 2026; nothing here predates the hackathon.

> Research tool only — not financial advice. A high score is not a
> recommendation to buy anything.

## Quick start

Requirements: **Python 3.10+** (standard library only — no dependencies to
install).

```bash
git clone https://github.com/almeaa/token-due-diligence-agent.git
cd token-due-diligence-agent

# by ticker
python3 main.py JUP

# by Solana mint address
python3 main.py JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN

# choose the output directory
python3 main.py BONK --out reports
```

Each run writes two files into the output directory (default `./output`):

* `<symbol>-memo.md` — the due-diligence memo (Markdown)
* `<symbol>-dashboard.html` — a single-file static dashboard (no build step,
  open it in any browser)

A full free-tier run takes ~1 minute: the client deliberately paces requests
(6 s apart) and retries with backoff, because the free CoinGecko tier
rate-limits aggressively.

### Optional: API key

The agent works **without any key**. With a key it runs faster and unlocks
the holder-concentration section:

```bash
cp .env.example .env   # then fill in COINGECKO_API_KEY
```

* `COINGECKO_KEY_TYPE=demo` — free Demo key, sent as `x-cg-demo-api-key`
  to `api.coingecko.com`.
* `COINGECKO_KEY_TYPE=pro` — Pro / **Analyst** key, sent as
  `x-cg-pro-api-key` to `pro-api.coingecko.com`.

Never commit a real key — `.env` is git-ignored.

## Sample output

Live run against Jupiter (JUP) on 2 Dec 2026 — full memo in
[`examples/jup-memo.md`](examples/jup-memo.md):

![Terminal run](docs/screenshots/terminal-run.png)

![Dashboard for JUP](docs/screenshots/dashboard.png)

![Dashboard for BONK](docs/screenshots/dashboard-bonk.png)

Verdict for that run: **“Moderate — proceed with caution”, 49/100** —
JUP scored well on market-cap tier and volatility, poorly on DEX liquidity
depth (tracked DEX reserves were only 0.43% of market cap — most JUP volume
is on centralised exchanges, which this agent does not measure) and on
FDV/market-cap overhang (2.07×).

## How CoinGecko API is used

All data comes from the CoinGecko API family. Exact endpoints:

| Purpose | Endpoint |
|---|---|
| Ticker/name resolution | `GET https://api.coingecko.com/api/v3/search?query={q}` |
| Market data, supply, ATH, categories, description, Solana platform address | `GET https://api.coingecko.com/api/v3/coins/{id}?localization=false&tickers=false&market_data=true&community_data=false&developer_data=false&sparkline=false` |
| 30d price history → change, volatility, max drawdown | `GET https://api.coingecko.com/api/v3/coins/{id}/market_chart?vs_currency=usd&days=30` |
| Category name → id mapping | `GET https://api.coingecko.com/api/v3/coins/categories/list` |
| Same-category comparables | `GET https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&category={id}&order=market_cap_desc&price_change_percentage=7d,30d` |
| Onchain token: price, FDV, market cap, total DEX reserves, 24h DEX volume | `GET https://api.geckoterminal.com/api/v2/networks/solana/tokens/{address}` (GeckoTerminal is CoinGecko's onchain API) |
| Top liquidity pools (DEX, reserves, volume, buys/sells) | `GET https://api.geckoterminal.com/api/v2/networks/solana/tokens/{address}/pools?include=dex` |
| Token info / trust score | `GET https://api.geckoterminal.com/api/v2/networks/solana/tokens/{address}/info` |
| Holder concentration — **requires an API key** (Analyst tier; HTTP 401 without one) | `GET https://api.coingecko.com/api/v3/onchain/networks/solana/tokens/{address}/top_holders` |

Key handling: the key is read from `COINGECKO_API_KEY` (see `.env.example`)
and sent **only in a request header** — it never appears in URLs, output
files or the provenance log. Failed requests are not hidden: the memo's data
appendix records every call, its timestamp and its HTTP status, and the memo
states plainly which sections could not be fetched (e.g. holder
concentration on the free tier).

## How Solana is used

* The unit of analysis is a **Solana mint address**. Tickers are resolved to
  the mint via the coin's `platforms.solana` field; address queries are used
  directly.
* All onchain queries use CoinGecko's network id **`solana`**: DEX reserves,
  pool structure (Meteora, Orca, Raydium, …), pool creation dates and
  buy/sell flow for that mint.
* The agent is **read-only**: it makes no wallet connections, signs nothing
  and submits no transactions. Solana is the data plane, not a settlement
  layer, for this tool.
* Known gap (documented, not guessed): mint/freeze authority is not exposed
  by the CoinGecko API. Verifying it needs a Solana RPC `getAccountInfo`
  call on the mint — on the roadmap in `BUILD_NOTES.md`.

## Scoring rubric (transparent, 100 pts, normalised over available factors)

| Factor | Max | What earns points |
|---|---|---|
| Market-cap tier | 20 | ≥$1B → 20; ≥$250M → 15; ≥$50M → 10; ≥$10M → 5 |
| DEX liquidity depth | 20 | DEX reserves ≥5% of market cap → 20; ≥2% → 15; ≥0.5% → 8 |
| Pool diversification | 10 | Largest pool ≤40% of reserves → 10; ≤70% → 6 |
| Supply overhang | 15 | FDV/market cap ≤1.2× → 15; ≤2× → 10; ≤4× → 5 |
| 30d volatility | 15 | Daily-return stdev ≤3% → 15; ≤6% → 10; ≤10% → 5 |
| Holder concentration | 20 | Top-10 holders ≤30% of supply → 20; ≤50% → 12 (key-gated) |

If a factor cannot be scored from fetched data it is excluded and the rest
are normalised to 100 — the memo always says how many factors were scored.

## Repository layout

```
main.py                  entry point
dd_agent/
  client.py              CoinGecko/GeckoTerminal client: pacing, backoff, provenance log
  resolve.py             address/ticker/name -> token identity
  collect.py             fetches all sections, tolerates missing pieces
  analyze.py             derived metrics + scoring rubric + risk flags
  report.py              Markdown memo + static HTML dashboard renderers
  cli.py                 argument parsing and run summary
examples/                real sample outputs (JUP memo + dashboard)
docs/screenshots/        screenshots of real runs
BUILD_NOTES.md           build status, free-tier limits, submission checklist
```

## Attribution

Data provided by the [CoinGecko API](https://www.coingecko.com/en/api) and
[GeckoTerminal](https://www.geckoterminal.com/) (CoinGecko's onchain data
product). This project is not affiliated with or endorsed by CoinGecko.

## License

MIT — see [LICENSE](LICENSE).
