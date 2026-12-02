# Due-Diligence Memo — Jupiter (JUP)

*Generated 2026-12-02 20:28 UTC by the Token Due-Diligence Agent (Superteam Long Tail hackathon, AI Agents track). Data: CoinGecko API.*

- **Solana mint address:** `JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN`
- **CoinGecko id:** `jupiter-exchange-solana`
- **Categories:** Decentralized Exchange (DEX), Exchange-based Tokens, Decentralized Finance (DeFi), Perpetuals, Solana Ecosystem, Launchpad, GMCI DeFi Index, Dex Aggregator, GMCI Index, Made in USA, Unichain Ecosystem
- **Project description (CoinGecko):** Jupiter is a cryptocurrency exchange platform on the Solana blockchain, offering features such as token swapping, limit orders, dollar-cost averaging, and a bridge for asset transfers to Solana. It provides users with tools to find the best trading prices and includes a beta version for perpetual futures trading. Jupiter finds the best price route for your swap by aggregating all the major liquidi…

## Verdict

**High risk / speculative — score 44/100** (normalised over the 6 factors that could be scored from fetched data; raw 44/100).

| Factor | Points | Basis |
|---|---|---|
| Market-cap tier | 15/20 | market cap $791,994,115 |
| DEX liquidity depth | 3/20 | DEX reserves = 0.45% of market cap |
| Pool diversification | 6/10 | largest pool holds 43.7% of tracked reserves |
| Supply overhang (FDV / market cap) | 5/15 | FDV/market cap = 2.07x |
| 30d volatility | 10/15 | daily-return stdev = 5.07% |
| Holder concentration | 5/20 | top 10 holders own 64.6% of supply |

*Research tool built for the Superteam Long Tail hackathon. Not financial advice; a high score is not a recommendation to buy.*

## Snapshot

| Metric | Value |
|---|---|
| Price | $0.238517 |
| Market cap | $791.99M (rank #76) |
| Fully diluted valuation | $1.64B |
| 24h volume (CoinGecko aggregate) | $38.80M |
| Price change 24h / 7d / 30d | -3.34% / +5.16% / -1.89% |
| All-time high | $2.00 (-88.07% from ATH) |
| Circulating / total / max supply | 3,319,369,204 / 6,861,485,487 / 10,000,000,000 |

## Price action — last 30 days

- Daily closes analysed: **31**
- Change over window: **-1.62%**
- Daily volatility (stdev of log returns): **5.07%**
- Worst peak-to-trough drawdown: **-18.53%**

## Liquidity & markets (Solana DEXes, onchain)

- Total tracked DEX reserves: **$3.54M** (0.45% of market cap)
- 24h DEX volume (GeckoTerminal): **$3.16M**

| Pool | DEX | Reserves | 24h volume | 24h change | Buys/Sells 24h |
|---|---|---|---|---|---|
| JUP / SOL | Meteora | $1.65M | $789.94K | -3.14% | 622/600 |
| JUP / SOL | Orca | $497.46K | $693.86K | -3.40% | 4277/3986 |
| JUP / JitoSOL | Meteora | $360.50K | $56.73K | -3.22% | 251/357 |
| JUP / USDC | Meteora | $216.49K | $127.30K | -2.98% | 246/318 |
| JUP / bSOL | Meteora | $190.84K | $23.95K | -4.78% | 26/348 |
| JUP / SOL | Meteora | $189.63K | $30.77K | -3.21% | 141/234 |
| MET / JUP | Meteora | $120.07K | $14.41K | -4.70% | 21/84 |
| JUP / USDC | Meteora | $97.19K | $96.28K | -3.57% | 594/648 |

Largest pool share of tracked reserves: **43.7%**

## Holders & security

- Holders: **n/a**; top 10 wallets hold **64.6%** of supply (CoinGecko onchain).
- Mint/freeze authority and token-program security flags are **not exposed by the CoinGecko API**; verifying them needs a Solana RPC call (`getAccountInfo` on the mint) — listed as an open item in BUILD_NOTES.md rather than guessed here.
- GeckoTerminal trust score (gt_score): **90/100**

## Comparables (same category, by market cap)

Category: **Decentralized Exchange (DEX)**

| Token | Market cap | Price | 7d | 30d |
|---|---|---|---|---|
| Hyperliquid (HYPE) | $15.98B | $67.23 | +11.23% | -19.70% |
| Uniswap (UNI) | $2.97B | $4.89 | +4.62% | -31.34% |
| Aster (ASTER) | $1.23B | $0.476423 | -3.86% | -30.92% |
| Pump.fun (PUMP) | $1.03B | $0.00293787 | +18.53% | -26.16% |
| Jupiter (JUP) | $791.99M | $0.238517 | +6.24% | -2.88% |
| Lighter (LIT) | $700.57M | $2.80 | +18.09% | -9.13% |

## Risks & open questions

- Supply overhang: FDV is 2.1x the market cap — future unlocks/emissions can dilute holders.
- Thin DEX liquidity: tracked reserves are only 0.45% of market cap — large exits would move the price.
- Far below all-time high: 88% under the ATH — either deep value or a token the market has left behind; the memo data alone cannot tell which.
- Holder concentration: top 10 wallets own 65% of supply.

## Data appendix — provenance

Every figure above derives from one of these responses:

- **Snapshot, supply, ATH, categories, description:** `https://pro-api.coingecko.com/api/v3/coins/jupiter-exchange-solana?localization=false&tickers=false&market_data=true&community_data=false&developer_data=false&sparkline=false` — fetched 2026-12-02T20:28:02.383653+00:00, ok
- **30d price history, volatility, drawdown:** `https://pro-api.coingecko.com/api/v3/coins/jupiter-exchange-solana/market_chart?vs_currency=usd&days=30` — fetched 2026-12-02T20:28:06.800388+00:00, ok
- **DEX reserves, DEX volume, onchain price/FDV:** `https://api.geckoterminal.com/api/v2/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN` — fetched 2026-12-02T20:28:08.698715+00:00, ok
- **Pool table and pool concentration:** `https://api.geckoterminal.com/api/v2/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/pools?include=dex&page=1` — fetched 2026-12-02T20:28:10.706490+00:00, ok
- **Token info / trust score:** `https://api.geckoterminal.com/api/v2/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/info` — fetched 2026-12-02T20:28:12.660523+00:00, ok
- **Holder concentration (key-gated):** `https://pro-api.coingecko.com/api/v3/onchain/networks/solana/tokens/JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN/top_holders` — fetched 2026-12-02T20:28:14.630333+00:00, ok
- **Category name -> id mapping for comparables:** `https://pro-api.coingecko.com/api/v3/coins/categories/list` — fetched 2026-12-02T20:28:16.699855+00:00, ok
- **Same-category comparables table:** `https://pro-api.coingecko.com/api/v3/coins/markets?vs_currency=usd&category=decentralized-exchange&order=market_cap_desc&per_page=6&page=1&price_change_percentage=7d,30d` — fetched 2026-12-02T20:28:18.892362+00:00, ok
- **Ticker/name resolution:** `https://pro-api.coingecko.com/api/v3/search?query=JUP` — fetched 2026-12-02T20:28:00.290003+00:00, ok

---
*Data provided by CoinGecko API. This memo was generated automatically; verify figures against the appendix endpoints before acting on them.*
