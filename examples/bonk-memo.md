# Due-Diligence Memo — Bonk (BONK)

*Generated 2026-12-02 11:59 UTC by the Token Due-Diligence Agent (Superteam Long Tail hackathon, AI Agents track). Data: CoinGecko API.*

- **Solana mint address:** `DezXAZ8z7PnrnRJjz3wXBoRgixCa6xjnB7YaB1pPB263`
- **CoinGecko id:** `bonk`
- **Categories:** BNB Chain Ecosystem, Solana Ecosystem, Polygon Ecosystem, Meme, Arbitrum Ecosystem, Ethereum Ecosystem, Aptos Ecosystem, Dog-Themed, Solana Meme, Neon Ecosystem, GMCI Meme Index, GMCI Index, Made in USA, Unichain Ecosystem, Coinbase 50 Index, 4chan-Themed
- **Project description (CoinGecko):** Bonk is a dog-themed memecoin on the Solana blockchain, launched on Christmas Day 2022 to revitalize the Solana community following the FTX collapse. Created by an anonymous team of 22 Solana developers and builders, Bonk distributed 50% of its total 100 trillion token supply via airdrop to community members including NFT collectors, developers, and artists. The project positions itself as "the fi…

## Verdict

**Moderate — proceed with caution — score 66/100** (normalised over the 5 factors that could be scored from fetched data; raw 53/80).

| Factor | Points | Basis |
|---|---|---|
| Market-cap tier | 10/20 | market cap $192,315,007 |
| DEX liquidity depth | 8/20 | DEX reserves = 0.74% of market cap |
| Pool diversification | 10/10 | largest pool holds 32.0% of tracked reserves |
| Supply overhang (FDV / market cap) | 15/15 | FDV/market cap = 1.00x |
| 30d volatility | 10/15 | daily-return stdev = 4.92% |

*Research tool built for the Superteam Long Tail hackathon. Not financial advice; a high score is not a recommendation to buy.*

## Snapshot

| Metric | Value |
|---|---|
| Price | $0.00000219 |
| Market cap | $192.32M (rank #157) |
| Fully diluted valuation | $192.32M |
| 24h volume (CoinGecko aggregate) | $26.36M |
| Price change 24h / 7d / 30d | -0.01% / +6.80% / -23.37% |
| All-time high | $0.00005825 (-96.25% from ATH) |
| Circulating / total / max supply | 87,994,264,218,296 / 87,994,264,218,578 / 87,995,282,867,001 |

## Price action — last 30 days

- Daily closes analysed: **31**
- Change over window: **-21.70%**
- Daily volatility (stdev of log returns): **4.92%**
- Worst peak-to-trough drawdown: **-34.06%**

## Liquidity & markets (Solana DEXes, onchain)

- Total tracked DEX reserves: **$1.42M** (0.74% of market cap)
- 24h DEX volume (GeckoTerminal): **$8.61M**

| Pool | DEX | Reserves | 24h volume | 24h change | Buys/Sells 24h |
|---|---|---|---|---|---|
| Bonk / SOL | Orca | $217.67K | $2.18M | -0.37% | 32445/27910 |
| Bonk / USDC | Meteora | $207.53K | $2.86M | -0.46% | 29219/28380 |
| Bonk / USDC | ZeroFi | $65.40K | $42.93K | -0.39% | 798/779 |
| Bonk / SOL | Orca | $55.86K | $4.60K | +0.35% | 265/255 |
| Bonk / SOL | Meteora | $50.79K | $22.10K | -1.13% | 170/170 |
| Bonk / SOL 0.25% | Raydium (CLMM) | $22.08K | $16.52K | -0.12% | 576/581 |
| BaoBao / Bonk | letsbonk.fun | $12.17K | $55.21K | +0.16% | 551/962 |
| Conk / Bonk | letsbonk.fun | $6.22K | $74.57K | +2.31% | 762/1019 |

Largest pool share of tracked reserves: **32.0%**

## Holders & security

- Holder concentration: **not available on the free tier.** CoinGecko's onchain `top_holders` endpoint requires an API key (HTTP 401 without one). Re-run with `COINGECKO_API_KEY` set (Analyst plan) to fill this section.
- Mint/freeze authority and token-program security flags are **not exposed by the CoinGecko API**; verifying them needs a Solana RPC call (`getAccountInfo` on the mint) — listed as an open item in BUILD_NOTES.md rather than guessed here.
- GeckoTerminal trust score (gt_score): **62/100**

## Comparables (same category, by market cap)

Category: **BNB Chain Ecosystem**

| Token | Market cap | Price | 7d | 30d |
|---|---|---|---|---|
| BNB (BNB) | $74.33B | $565.19 | +4.19% | -20.38% |
| Binance Bridged USDT (BNB Smart Chain) (BSC-USD) | $9.18B | $0.999075 | +0.01% | +0.01% |
| Wrapped Bitcoin (WBTC) | $7.04B | $60,004 | +0.93% | -23.54% |
| Chainlink (LINK) | $6.89B | $8.98 | +2.82% | -21.17% |
| Wrapped Beacon ETH (WBETH) | $6.53B | $1,867 | +1.47% | -26.97% |
| Ethena USDe (USDE) | $4.83B | $0.999485 | -0.03% | +0.10% |

## Risks & open questions

- Recent drawdown: price fell 34% from its 30d peak at the worst point.
- Far below all-time high: 96% under the ATH — either deep value or a token the market has left behind; the memo data alone cannot tell which.
- Holder concentration is UNVERIFIED in this run: CoinGecko's onchain top_holders endpoint needs an API key, so whale concentration could not be checked. Treat as an open question.

## Data appendix — provenance

Every figure above derives from one of these responses:

- **Snapshot, supply, ATH, categories, description:** `https://api.coingecko.com/api/v3/coins/bonk?localization=false&tickers=false&market_data=true&community_data=false&developer_data=false&sparkline=false` — fetched 2026-12-02T11:58:50.012036+00:00, ok
- **30d price history, volatility, drawdown:** `https://api.coingecko.com/api/v3/coins/bonk/market_chart?vs_currency=usd&days=30` — fetched 2026-12-02T11:58:56.593417+00:00, ok
- **DEX reserves, DEX volume, onchain price/FDV:** `https://api.geckoterminal.com/api/v2/networks/solana/tokens/DezXAZ8z7PnrnRJjz3wXBoRgixCa6xjnB7YaB1pPB263` — fetched 2026-12-02T11:58:43.580339+00:00, ok
- **Pool table and pool concentration:** `https://api.geckoterminal.com/api/v2/networks/solana/tokens/DezXAZ8z7PnrnRJjz3wXBoRgixCa6xjnB7YaB1pPB263/pools?include=dex&page=1` — fetched 2026-12-02T11:59:09.513572+00:00, ok
- **Token info / trust score:** `https://api.geckoterminal.com/api/v2/networks/solana/tokens/DezXAZ8z7PnrnRJjz3wXBoRgixCa6xjnB7YaB1pPB263/info` — fetched 2026-12-02T11:59:15.893338+00:00, ok
- **Holder concentration (key-gated):** not requested
- **Category name -> id mapping for comparables:** `https://api.coingecko.com/api/v3/coins/categories/list` — fetched 2026-12-02T11:59:22.408621+00:00, ok
- **Same-category comparables table:** `https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&category=binance-smart-chain&order=market_cap_desc&per_page=6&page=1&price_change_percentage=7d,30d` — fetched 2026-12-02T11:59:29.013149+00:00, ok
- **Ticker/name resolution:** not requested
- Note: Holder concentration not fetched: CoinGecko's onchain top_holders endpoint requires an API key (HTTP 401 without one, verified 2026-12-02). Set COINGECKO_API_KEY to enable.

---
*Data provided by CoinGecko API. This memo was generated automatically; verify figures against the appendix endpoints before acting on them.*
