"""Derive memo figures and a transparent risk score from raw API payloads.

Nothing here invents data: every figure is computed from a payload the
collector fetched, and the report cites the source endpoint for each one.
The score is a published rubric (see README) — a research heuristic, not
financial advice.
"""

from __future__ import annotations

import math
import statistics
from dataclasses import dataclass, field

from .collect import Bundle


def _f(value) -> float | None:
    try:
        if value is None:
            return None
        return float(value)
    except (TypeError, ValueError):
        return None


@dataclass
class ScoreFactor:
    name: str
    points: float
    max_points: float
    basis: str           # the figure(s) the points were derived from


@dataclass
class Analysis:
    price_usd: float | None = None
    market_cap_usd: float | None = None
    fdv_usd: float | None = None
    market_cap_rank: int | None = None
    volume_24h_usd: float | None = None
    change_24h_pct: float | None = None
    change_7d_pct: float | None = None
    change_30d_pct: float | None = None
    ath_usd: float | None = None
    ath_change_pct: float | None = None
    circulating_supply: float | None = None
    total_supply: float | None = None
    max_supply: float | None = None
    # price history (30d, from market_chart)
    hist_days: int = 0
    hist_change_pct: float | None = None
    daily_volatility_pct: float | None = None
    max_drawdown_pct: float | None = None
    # onchain liquidity
    dex_reserve_usd: float | None = None        # total reserve across pools (GT)
    dex_volume_24h_usd: float | None = None
    liquidity_to_mcap_pct: float | None = None
    pools: list[dict] = field(default_factory=list)   # normalised pool rows
    top_pool_share_pct: float | None = None
    # holders
    holders_count: int | None = None
    top10_holder_pct: float | None = None
    # scoring
    factors: list[ScoreFactor] = field(default_factory=list)
    score: float | None = None                  # normalised 0-100
    score_max_raw: float = 0.0
    verdict: str = "Insufficient data"
    risks: list[str] = field(default_factory=list)


def _pool_rows(bundle: Bundle) -> list[dict]:
    rows: list[dict] = []
    data = (bundle.gt_pools or {}).get("data") or []
    included = {(i.get("id")): i for i in (bundle.gt_pools or {}).get("included") or []}
    for pool in data:
        attrs = pool.get("attributes", {})
        dex_id = None
        rel = (pool.get("relationships") or {}).get("dex", {}).get("data", {})
        if rel.get("id") in included:
            dex_id = included[rel["id"]].get("attributes", {}).get("name")
        txns = (attrs.get("transactions") or {}).get("h24") or {}
        rows.append({
            "name": attrs.get("name"),
            "dex": dex_id,
            "address": attrs.get("address"),
            "reserve_usd": _f(attrs.get("reserve_in_usd")),
            "volume_24h_usd": _f((attrs.get("volume_usd") or {}).get("h24")),
            "change_24h_pct": _f((attrs.get("price_change_percentage") or {}).get("h24")),
            "buys_24h": txns.get("buys"),
            "sells_24h": txns.get("sells"),
            "created_at": attrs.get("pool_created_at"),
        })
    rows.sort(key=lambda r: r["reserve_usd"] or 0, reverse=True)
    return rows


def analyze(bundle: Bundle) -> Analysis:
    a = Analysis()
    coin = bundle.coin or {}
    md = coin.get("market_data") or {}

    def md_val(key, sub="usd"):
        node = md.get(key) or {}
        return _f(node.get(sub)) if isinstance(node, dict) else _f(node)

    a.price_usd = md_val("current_price")
    a.market_cap_usd = md_val("market_cap")
    a.fdv_usd = md_val("fully_diluted_valuation")
    a.volume_24h_usd = md_val("total_volume")
    a.market_cap_rank = coin.get("market_cap_rank") or md.get("market_cap_rank")
    a.change_24h_pct = _f(md.get("price_change_percentage_24h"))
    a.change_7d_pct = _f(md.get("price_change_percentage_7d"))
    a.change_30d_pct = _f(md.get("price_change_percentage_30d"))
    a.ath_usd = md_val("ath")
    a.ath_change_pct = md_val("ath_change_percentage")
    a.circulating_supply = _f(md.get("circulating_supply"))
    a.total_supply = _f(md.get("total_supply"))
    a.max_supply = _f(md.get("max_supply"))

    # --- 30d price history -------------------------------------------------
    prices = (bundle.market_chart or {}).get("prices") or []
    closes: list[float] = []
    # market_chart for days=30 returns intraday points; sample daily closes
    # by taking the last point of each UTC day.
    by_day: dict[str, float] = {}
    import datetime as _dt
    for ts_ms, price in prices:
        day = _dt.datetime.fromtimestamp(
            ts_ms / 1000, tz=_dt.timezone.utc).strftime("%Y-%m-%d")
        by_day[day] = float(price)
    closes = [by_day[d] for d in sorted(by_day)]
    a.hist_days = len(closes)
    if len(closes) >= 2:
        a.hist_change_pct = (closes[-1] / closes[0] - 1) * 100
        returns = [math.log(closes[i] / closes[i - 1])
                   for i in range(1, len(closes)) if closes[i - 1] > 0]
        if len(returns) >= 5:
            a.daily_volatility_pct = statistics.pstdev(returns) * 100
        peak = closes[0]
        max_dd = 0.0
        for price in closes:
            peak = max(peak, price)
            max_dd = min(max_dd, (price / peak - 1) * 100)
        a.max_drawdown_pct = max_dd

    # --- Onchain liquidity ---------------------------------------------------
    gt_attrs = ((bundle.gt_token or {}).get("data") or {}).get("attributes") or {}
    a.dex_reserve_usd = _f(gt_attrs.get("total_reserve_in_usd"))
    a.dex_volume_24h_usd = _f((gt_attrs.get("volume_usd") or {}).get("h24"))
    if a.price_usd is None:
        a.price_usd = _f(gt_attrs.get("price_usd"))
    if a.market_cap_usd is None:
        a.market_cap_usd = _f(gt_attrs.get("market_cap_usd"))
    if a.fdv_usd is None:
        a.fdv_usd = _f(gt_attrs.get("fdv_usd"))

    a.pools = _pool_rows(bundle)
    pool_reserve_total = sum(p["reserve_usd"] or 0 for p in a.pools) or None
    if a.pools and pool_reserve_total:
        a.top_pool_share_pct = (a.pools[0]["reserve_usd"] or 0) / pool_reserve_total * 100
    if a.dex_reserve_usd and a.market_cap_usd:
        a.liquidity_to_mcap_pct = a.dex_reserve_usd / a.market_cap_usd * 100

    # --- Holders (only when the key-gated endpoint answered) -----------------
    holders_data = (bundle.top_holders or {}).get("data") or {}
    holders_attrs = holders_data.get("attributes") or {}
    if holders_attrs:
        a.holders_count = holders_attrs.get("holders_count")
        dist = holders_attrs.get("distribution_percentage") or {}
        a.top10_holder_pct = _f(dist.get("top_10"))
        if a.top10_holder_pct is None:
            # Live Pro API shape (verified 2026-12-03): attributes carry a
            # `holders` list (top 10, each with a `percentage` string) and no
            # distribution summary — sum the listed percentages.
            holders_list = holders_attrs.get("holders") or []
            pcts = [_f(h.get("percentage")) for h in holders_list[:10]]
            pcts = [p for p in pcts if p is not None]
            if pcts:
                a.top10_holder_pct = sum(pcts)

    # --- Score (transparent rubric, normalised over available factors) -------
    factors: list[ScoreFactor] = []

    if a.market_cap_usd:
        pts = 20 if a.market_cap_usd >= 1e9 else 15 if a.market_cap_usd >= 2.5e8 \
            else 10 if a.market_cap_usd >= 5e7 else 5 if a.market_cap_usd >= 1e7 else 2
        factors.append(ScoreFactor("Market-cap tier", pts, 20,
                                   f"market cap ${a.market_cap_usd:,.0f}"))
    if a.liquidity_to_mcap_pct is not None:
        r = a.liquidity_to_mcap_pct
        pts = 20 if r >= 5 else 15 if r >= 2 else 8 if r >= 0.5 else 3
        factors.append(ScoreFactor("DEX liquidity depth", pts, 20,
                                   f"DEX reserves = {r:.2f}% of market cap"))
    if a.top_pool_share_pct is not None:
        s = a.top_pool_share_pct
        pts = 10 if s <= 40 else 6 if s <= 70 else 2
        factors.append(ScoreFactor("Pool diversification", pts, 10,
                                   f"largest pool holds {s:.1f}% of tracked reserves"))
    if a.fdv_usd and a.market_cap_usd:
        ratio = a.fdv_usd / a.market_cap_usd
        pts = 15 if ratio <= 1.2 else 10 if ratio <= 2 else 5 if ratio <= 4 else 2
        factors.append(ScoreFactor("Supply overhang (FDV / market cap)", pts, 15,
                                   f"FDV/market cap = {ratio:.2f}x"))
    if a.daily_volatility_pct is not None:
        v = a.daily_volatility_pct
        pts = 15 if v <= 3 else 10 if v <= 6 else 5 if v <= 10 else 2
        factors.append(ScoreFactor("30d volatility", pts, 15,
                                   f"daily-return stdev = {v:.2f}%"))
    if a.top10_holder_pct is not None:
        h = a.top10_holder_pct
        pts = 20 if h <= 30 else 12 if h <= 50 else 5 if h <= 70 else 1
        factors.append(ScoreFactor("Holder concentration", pts, 20,
                                   f"top 10 holders own {h:.1f}% of supply"))

    a.factors = factors
    if factors:
        raw = sum(f.points for f in factors)
        a.score_max_raw = sum(f.max_points for f in factors)
        a.score = raw / a.score_max_raw * 100
        a.verdict = ("Lower relative risk" if a.score >= 70 else
                     "Moderate — proceed with caution" if a.score >= 45 else
                     "High risk / speculative")

    # --- Auto-generated risks, each citing its figure -------------------------
    risks: list[str] = []
    if a.fdv_usd and a.market_cap_usd and a.fdv_usd / a.market_cap_usd > 2:
        risks.append(f"Supply overhang: FDV is {a.fdv_usd / a.market_cap_usd:.1f}x the "
                     "market cap — future unlocks/emissions can dilute holders.")
    if a.liquidity_to_mcap_pct is not None and a.liquidity_to_mcap_pct < 0.5:
        risks.append(f"Thin DEX liquidity: tracked reserves are only "
                     f"{a.liquidity_to_mcap_pct:.2f}% of market cap — large exits "
                     "would move the price.")
    if a.top_pool_share_pct is not None and a.top_pool_share_pct > 70:
        risks.append(f"Pool concentration: one pool holds {a.top_pool_share_pct:.0f}% "
                     "of tracked reserves — a liquidity pull there is a single "
                     "point of failure.")
    if a.daily_volatility_pct is not None and a.daily_volatility_pct > 6:
        risks.append(f"High volatility: 30d daily-return stdev is "
                     f"{a.daily_volatility_pct:.1f}% — position sizing matters.")
    if a.max_drawdown_pct is not None and a.max_drawdown_pct < -25:
        risks.append(f"Recent drawdown: price fell {abs(a.max_drawdown_pct):.0f}% from "
                     "its 30d peak at the worst point.")
    if a.ath_change_pct is not None and a.ath_change_pct < -80:
        risks.append(f"Far below all-time high: {abs(a.ath_change_pct):.0f}% under the "
                     "ATH — either deep value or a token the market has left behind; "
                     "the memo data alone cannot tell which.")
    if a.top10_holder_pct is not None and a.top10_holder_pct > 50:
        risks.append(f"Holder concentration: top 10 wallets own "
                     f"{a.top10_holder_pct:.0f}% of supply.")
    if a.top10_holder_pct is None:
        risks.append("Holder concentration is UNVERIFIED in this run: CoinGecko's "
                     "onchain top_holders endpoint needs an API key, so whale "
                     "concentration could not be checked. Treat as an open question.")
    a.risks = risks
    return a
