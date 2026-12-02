# Due-Diligence Memo — Jupiter (JUP)

*Generated 2026-12-02 11:58 UTC by the Token Due-Diligence Agent (Superteam Long Tail hackathon, AI Agents track). Data: CoinGecko API.*

- **Solana mint address:** `JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN`
- **CoinGecko id:** `jupiter-exchange-solana`
- **Categories:** Decentralized Exchange (DEX), Exchange-based Tokens, Decentralized Finance (DeFi), Perpetuals, Solana Ecosystem, Launchpad, GMCI DeFi Index, Dex Aggregator, GMCI Index, Made in USA, Unichain Ecosystem
- **Project description (CoinGecko):** Jupiter is a cryptocurrency exchange platform on the Solana blockchain, offering features such as token swapping, limit orders, dollar-cost averaging, and a bridge for asset transfers to Solana. It provides users with tools to find the best trading prices and includes a beta version for perpetual futures trading. Jupiter finds the best price route for your swap by aggregating all the major liquidi…

## Verdict

**Moderate — proceed with caution — score 49/100** (normalised over the 5 factors that could be scored from fetched data; raw 39/80).

| Factor | Points | Basis |
|---|---|---|
| Market-cap tier | 15/20 | market cap $803,113,285 |
| DEX liquidity depth | 3/20 | DEX reserves = 0.43% of market cap |
| Pool diversification | 6/10 | largest pool holds 43.7% of tracked reserves |
| Supply overhang (FDV / market cap) | 5/15 | FDV/market cap = 2.07x |
| 30d volatility | 10/15 | daily-return stdev = 5.08% |

*Research tool built for the Superteam Long Tail hackathon. Not financial advice; a high score is not a recommendation to buy.*

## Snapshot

| Metric | Value |
|---|---|
| Price | $0.241941 |
| Market cap | $803.11M (rank #76) |
| Fully diluted valuation | $1.66B |
| 24h volume (CoinGecko aggregate) | $48.13M |
| Price change 24h / 7d / 30d | -2.92% / +11.58% / -4.46% |
| All-time high | $2.00 (-87.90% from ATH) |
| Circulating / total / max supply | 3,319,369,204 / 6,861,485,487 / 10,000,000,000 |

## Price action — last 30 days

- Daily closes analysed: **31**
- Change over window: **-0.20%**
- Daily volatility (stdev of log returns): **5.08%**
- Worst peak-to-trough drawdown: **-18.53%**

## Liquidity & markets (Solana DEXes, onchain)

- Total tracked DEX reserves: **$3.49M** (0.43% of market cap)
- 24h DEX volume (GeckoTerminal): **$3.89M**

| Pool | DEX | Reserves | 24h volume | 24h change | Buys/Sells 24h |
|---|---|---|---|---|---|
| JUP / SOL | Meteora | $1.65M | $1.08M | -2.89% | 727/783 |
| JUP / SOL | Orca | $499.39K | $971.68K | -3.10% | 5476/4893 |
| JUP / JitoSOL | Meteora | $361.72K | $58.28K | -0.43% | 192/371 |
| JUP / USDC | Meteora | $218.52K | $168.28K | -3.25% | 334/389 |
| JUP / bSOL | Meteora | $191.65K | $44.48K | -3.13% | 147/365 |
| JUP / SOL | Meteora | $190.65K | $46.55K | -2.95% | 216/250 |
| MET / JUP | Meteora | $120.38K | $16.16K | -3.52% | 23/141 |
| JUP / USDC | Meteora | $97.56K | $21.11K | -3.30% | 647/683 |

Largest pool share of tracked reserves: **43.7%**

## Holders & security

- Holder concentration: **not available on the free tier.** CoinGecko's onchain `top_holders` endpoint requires an API key (HTTP 401 without one). Re-run with `COINGECKO_API_KEY` set (Analyst plan) to fill this section.
- Mint/freeze authority and token-program security flags are **not exposed by the CoinGecko API**; verifying them needs a Solana RPC call (`getAccountInfo` on the mint) — listed as an open item in BUILD_NOTES.md rather than guessed here.
- GeckoTerminal trust score (gt_score): **90/100**

## Comparables (same category, by market cap)

Category: **Decentralized Exchange (DEX)**

| Token | Market cap | Price | 7d | 30d |
|---|---|---|---|---|
| Hyperliquid (HYPE) | $15.89B | $66.86 | +14.46% | -22.74% |
| Uniswap (UNI) | $2.97B | $4.90 | +6.61% | -33.07% |
| Aster (ASTER) | $1.23B | $0.47838 | -0.39% | -31.81% |
| Pump.fun (PUMP) | $1.03B | $0.00292771 | +22.86% | -29.12% |
| Jupiter (JUP) | $803.08M | $0.241936 | +12.00% | -5.13% |
| Lighter (LIT) | $711.98M | $2.85 | +23.26% | -9.29% |

## Risks & open questions

- Supply overhang: FDV is 2.1x the market cap — future unlocks/emissions can dilute holders.
- Thin DEX liquidity: tracked reserves are only 0.43% of market cap — large exits would move the price.
- Far below all-time high: 88% under the ATH — either deep value or a token the market has left behind; the memo data alone cannot tell which.
- Holder concentration is UNVERIFIED in this run: CoinGecko's onchain top_holders endpoint needs an API key, so whale concentration could not be checked. Treat as an open question.

## Data appendix — provenance

Every figure above derives from one of these responses:

- **Snapshot, supply, ATH, categories, description:** `https://api.coingecko.com/api/v3/coins/jupiter-exchange-solana?localization=false&tickers=false&market_data=true&community_data=false&developer_data=false&sparkline=false` — fetched 2026-12-02T11:57:56.392352+00:00, ok
- **30d price history, volatility, drawdown:** `https://api.coingecko.com/api/v3/coins/jupiter-exchange-solana/market_chart?vs_currency=usd&days=30` — fetched 2026-12-02T11:58:09.536567+00:00, ok
- **DEX reserves, DEX volume, onchain price/FDV:** `https://api.geckoterminal.com/api/v2/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` — fetched 2026-12-02T11:58:16.378857+00:00, ok
- **Pool table and pool concentration:** `https://api.geckoterminal.com/api/v2/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools?include=dex&page=1` — fetched 2026-12-02T11:58:23.310118+00:00, ok
- **Token info / trust score:** `https://api.geckoterminal.com/api/v2/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` — fetched 2026-12-02T11:58:29.845861+00:00, ok
- **Holder concentration (key-gated):** not requested
- **Category name -> id mapping for comparables:** `https://api.coingecko.com/api/v3/coins/categories/list` — fetched 2026-12-02T11:58:36.555669+00:00, ok
- **Same-category comparables table:** `https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&category=decentralized-exchange&order=market_cap_desc&per_page=6&page=1&price_change_percentage=7d,30d` — fetched 2026-12-02T11:58:43.063045+00:00, ok
- **Ticker/name resolution:** `https://api.coingecko.com/api/v3/search?query=JUP` — fetched 2026-12-02T11:57:49.659020+00:00, ok
- Note: Holder concentration not fetched: CoinGecko's onchain top_holders endpoint requires an API key (HTTP 401 without one, verified 2026-12-02). Set COINGECKO_API_KEY to enable.

---
*Data provided by CoinGecko API. This memo was generated automatically; verify figures against the appendix endpoints before acting on them.*
