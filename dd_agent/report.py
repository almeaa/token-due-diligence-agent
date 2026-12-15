"""Render the due-diligence memo (Markdown) and a static HTML dashboard.

Every number printed here comes from the Analysis object, which is derived
only from fetched payloads; the data appendix lists, per figure group, the
exact CoinGecko endpoint it came from (from the client's provenance log).
"""

from __future__ import annotations

import html
from datetime import datetime, timezone

from .analyze import Analysis
from .client import CoinGeckoClient
from .collect import Bundle

DISCLAIMER = ("Research tool built for the Superteam Long Tail hackathon. "
              "Not financial advice; a high score is not a recommendation to buy.")


def money(v: float | None) -> str:
    if v is None:
        return "n/a"
    if abs(v) >= 1:
        return f"${v:,.2f}" if v < 1000 else f"${v:,.0f}"
    # Sub-dollar prices (memecoins!): keep up to 10 decimals, trimmed, so a
    # $0.0000025 token does not display as $0.000002.
    return "$" + f"{v:.10f}".rstrip("0").rstrip(".")


def big_money(v: float | None) -> str:
    if v is None:
        return "n/a"
    for unit, div in (("B", 1e9), ("M", 1e6), ("K", 1e3)):
        if abs(v) >= div:
            return f"${v / div:,.2f}{unit}"
    return f"${v:,.2f}"


def pct(v: float | None, digits: int = 2) -> str:
    return "n/a" if v is None else f"{v:+.{digits}f}%"


def plain_pct(v: float | None, digits: int = 2) -> str:
    return "n/a" if v is None else f"{v:.{digits}f}%"


def _prov(client: CoinGeckoClient, label: str) -> str:
    for entry in client.provenance:
        if entry.label == label:
            state = "ok" if entry.ok else f"FAILED (HTTP {entry.status}: {entry.note})"
            return f"`{entry.url}` — fetched {entry.fetched_at}, {state}"
    return "not requested"


def render_markdown(bundle: Bundle, a: Analysis, client: CoinGeckoClient) -> str:
    ident = bundle.identity
    coin = bundle.coin or {}
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    name = ident.name or coin.get("name") or ident.query
    symbol = (ident.symbol or coin.get("symbol") or "").upper()
    cats = ", ".join(c for c in (coin.get("categories") or []) if c) or "n/a"
    desc = (coin.get("description") or {}).get("en") or ""
    desc = " ".join(desc.split())[:400]

    lines: list[str] = []
    lines.append(f"# Due-Diligence Memo — {name} ({symbol})")
    lines.append("")
    lines.append(f"*Generated {now} by the Token Due-Diligence Agent "
                 f"(Superteam Long Tail hackathon, AI Agents track). "
                 f"Data: CoinGecko API.*")
    lines.append("")
    lines.append(f"- **Solana mint address:** `{ident.address or 'unknown'}`")
    lines.append(f"- **CoinGecko id:** `{ident.coin_id or 'unknown'}`")
    lines.append(f"- **Categories:** {cats}")
    if desc:
        lines.append(f"- **Project description (CoinGecko):** {desc}…")
    lines.append("")

    lines.append("## Verdict")
    lines.append("")
    if a.score is not None:
        lines.append(f"**{a.verdict} — score {a.score:.0f}/100** "
                     f"(normalised over the {len(a.factors)} factors that could be "
                     f"scored from fetched data; raw {sum(f.points for f in a.factors):.0f}"
                     f"/{a.score_max_raw:.0f}).")
        lines.append("")
        lines.append("| Factor | Points | Basis |")
        lines.append("|---|---|---|")
        for f in a.factors:
            lines.append(f"| {f.name} | {f.points:.0f}/{f.max_points:.0f} | {f.basis} |")
    else:
        lines.append("**Insufficient data** — too few sections could be fetched to score.")
    lines.append("")
    lines.append(f"*{DISCLAIMER}*")
    lines.append("")

    lines.append("## Snapshot")
    lines.append("")
    lines.append("| Metric | Value |")
    lines.append("|---|---|")
    lines.append(f"| Price | {money(a.price_usd)} |")
    lines.append(f"| Market cap | {big_money(a.market_cap_usd)} (rank #{a.market_cap_rank or 'n/a'}) |")
    lines.append(f"| Fully diluted valuation | {big_money(a.fdv_usd)} |")
    lines.append(f"| 24h volume (CoinGecko aggregate) | {big_money(a.volume_24h_usd)} |")
    lines.append(f"| Price change 24h / 7d / 30d | {pct(a.change_24h_pct)} / {pct(a.change_7d_pct)} / {pct(a.change_30d_pct)} |")
    lines.append(f"| All-time high | {money(a.ath_usd)} ({pct(a.ath_change_pct)} from ATH) |")
    if a.circulating_supply and a.total_supply:
        max_txt = f"{a.max_supply:,.0f}" if a.max_supply else "no cap"
        lines.append(f"| Circulating / total / max supply | "
                     f"{a.circulating_supply:,.0f} / {a.total_supply:,.0f} / {max_txt} |")
    else:
        lines.append("| Circulating / total supply | n/a |")
    lines.append("")

    lines.append("## Price action — last 30 days")
    lines.append("")
    if a.hist_days:
        lines.append(f"- Daily closes analysed: **{a.hist_days}**")
        lines.append(f"- Change over window: **{pct(a.hist_change_pct)}**")
        lines.append(f"- Daily volatility (stdev of log returns): **{plain_pct(a.daily_volatility_pct)}**")
        lines.append(f"- Worst peak-to-trough drawdown: **{plain_pct(a.max_drawdown_pct)}**")
    else:
        lines.append("Price history could not be fetched in this run.")
    lines.append("")

    lines.append("## Liquidity & markets (Solana DEXes, onchain)")
    lines.append("")
    lines.append(f"- Total tracked DEX reserves: **{big_money(a.dex_reserve_usd)}** "
                 f"({plain_pct(a.liquidity_to_mcap_pct)} of market cap)")
    lines.append(f"- 24h DEX volume (GeckoTerminal): **{big_money(a.dex_volume_24h_usd)}**")
    if a.pools:
        lines.append("")
        lines.append("| Pool | DEX | Reserves | 24h volume | 24h change | Buys/Sells 24h |")
        lines.append("|---|---|---|---|---|---|")
        for p in a.pools[:8]:
            bs = f"{p['buys_24h']}/{p['sells_24h']}" if p["buys_24h"] is not None else "n/a"
            lines.append(f"| {p['name']} | {p['dex'] or 'n/a'} | {big_money(p['reserve_usd'])} | "
                         f"{big_money(p['volume_24h_usd'])} | {pct(p['change_24h_pct'])} | {bs} |")
        if a.top_pool_share_pct is not None:
            lines.append("")
            lines.append(f"Largest pool share of tracked reserves: **{plain_pct(a.top_pool_share_pct, 1)}**")
    lines.append("")

    lines.append("## Holders & security")
    lines.append("")
    if a.top10_holder_pct is not None:
        lines.append(f"- Holders: **{a.holders_count or 'n/a'}**; top 10 wallets hold "
                     f"**{plain_pct(a.top10_holder_pct, 1)}** of supply (CoinGecko onchain).")
    else:
        lines.append("- Holder concentration: **not available on the free tier.** "
                     "CoinGecko's onchain `top_holders` endpoint requires an API key "
                     "(HTTP 401 without one). Re-run with `COINGECKO_API_KEY` set "
                     "(Analyst plan) to fill this section.")
    lines.append("- Mint/freeze authority and token-program security flags are **not "
                 "exposed by the CoinGecko API**; verifying them needs a Solana RPC "
                 "call (`getAccountInfo` on the mint) — listed as an open item in "
                 "docs/BUILD_NOTES.md rather than guessed here.")
    gt_info = ((bundle.gt_info or {}).get("data") or {}).get("attributes") or {}
    if gt_info.get("gt_score"):
        lines.append(f"- GeckoTerminal trust score (gt_score): **{float(gt_info['gt_score']):.0f}/100**")
    lines.append("")

    lines.append("## Comparables (same category, by market cap)")
    lines.append("")
    if bundle.comparables:
        lines.append(f"Category: **{bundle.comparable_category}**")
        lines.append("")
        lines.append("| Token | Market cap | Price | 7d | 30d |")
        lines.append("|---|---|---|---|---|")
        for row in bundle.comparables:
            lines.append(f"| {row.get('name')} ({(row.get('symbol') or '').upper()}) | "
                         f"{big_money(row.get('market_cap'))} | {money(row.get('current_price'))} | "
                         f"{pct(row.get('price_change_percentage_7d_in_currency'))} | "
                         f"{pct(row.get('price_change_percentage_30d_in_currency'))} |")
    else:
        lines.append("No category comparables could be fetched in this run.")
    lines.append("")

    lines.append("## Risks & open questions")
    lines.append("")
    for risk in a.risks:
        lines.append(f"- {risk}")
    lines.append("")

    lines.append("## Data appendix — provenance")
    lines.append("")
    lines.append("Every figure above derives from one of these responses:")
    lines.append("")
    for label, what in (
        ("coin_detail", "Snapshot, supply, ATH, categories, description"),
        ("market_chart_30d", "30d price history, volatility, drawdown"),
        ("onchain_token", "DEX reserves, DEX volume, onchain price/FDV"),
        ("onchain_top_pools", "Pool table and pool concentration"),
        ("onchain_token_info", "Token info / trust score"),
        ("onchain_top_holders", "Holder concentration (key-gated)"),
        ("categories_list", "Category name -> id mapping for comparables"),
        ("category_comparables", "Same-category comparables table"),
        ("search", "Ticker/name resolution"),
    ):
        lines.append(f"- **{what}:** {_prov(client, label)}")
    for note in bundle.notes:
        lines.append(f"- Note: {note}")
    lines.append("")
    lines.append("---")
    lines.append("*Data provided by CoinGecko API. This memo was generated "
                 "automatically; verify figures against the appendix endpoints "
                 "before acting on them.*")
    return "\n".join(lines) + "\n"


def render_html(bundle: Bundle, a: Analysis, client: CoinGeckoClient) -> str:
    ident = bundle.identity
    name = html.escape(ident.name or ident.query)
    symbol = html.escape((ident.symbol or "").upper())
    score = a.score if a.score is not None else 0
    score_txt = f"{a.score:.0f}/100" if a.score is not None else "n/a"
    color = "#16a34a" if score >= 70 else "#d97706" if score >= 45 else "#dc2626"

    def card(label: str, value: str, sub: str = "") -> str:
        return (f'<div class="card"><div class="label">{label}</div>'
                f'<div class="value">{value}</div><div class="sub">{sub}</div></div>')

    cards = "".join([
        card("Price", money(a.price_usd), f"24h {pct(a.change_24h_pct)}"),
        card("Market cap", big_money(a.market_cap_usd), f"rank #{a.market_cap_rank or 'n/a'}"),
        card("FDV", big_money(a.fdv_usd)),
        card("DEX reserves", big_money(a.dex_reserve_usd),
             f"{plain_pct(a.liquidity_to_mcap_pct)} of market cap"),
        card("30d volatility", plain_pct(a.daily_volatility_pct), "daily-return stdev"),
        card("30d drawdown", plain_pct(a.max_drawdown_pct), "worst peak-to-trough"),
    ])
    pool_rows = "".join(
        f"<tr><td>{html.escape(p['name'] or '')}</td><td>{html.escape(p['dex'] or 'n/a')}</td>"
        f"<td>{big_money(p['reserve_usd'])}</td><td>{big_money(p['volume_24h_usd'])}</td>"
        f"<td>{pct(p['change_24h_pct'])}</td></tr>" for p in a.pools[:8])
    factor_rows = "".join(
        f"<tr><td>{html.escape(f.name)}</td><td>{f.points:.0f}/{f.max_points:.0f}</td>"
        f"<td>{html.escape(f.basis)}</td></tr>" for f in a.factors)
    comp_rows = "".join(
        f"<tr><td>{html.escape(r.get('name') or '')} ({html.escape((r.get('symbol') or '').upper())})</td>"
        f"<td>{big_money(r.get('market_cap'))}</td><td>{money(r.get('current_price'))}</td>"
        f"<td>{pct(r.get('price_change_percentage_7d_in_currency'))}</td>"
        f"<td>{pct(r.get('price_change_percentage_30d_in_currency'))}</td></tr>"
        for r in (bundle.comparables or []))
    risk_items = "".join(f"<li>{html.escape(r)}</li>" for r in a.risks)
    prov_items = "".join(
        f"<li><code>{html.escape(e.label)}</code> — {html.escape(e.url)} "
        f"({html.escape(e.fetched_at)}, {'ok' if e.ok else 'FAILED: ' + html.escape(e.note)})</li>"
        for e in client.provenance)

    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Due Diligence — {name} ({symbol})</title>
<style>
body{{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;margin:0;background:#0b1020;color:#e5e7eb}}
.wrap{{max-width:960px;margin:0 auto;padding:24px}}
h1{{font-size:26px;margin:0 0 4px}} h2{{font-size:18px;margin:28px 0 10px;color:#93c5fd}}
.mono{{font-family:ui-monospace,Menlo,monospace;font-size:12px;color:#9ca3af;word-break:break-all}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin-top:16px}}
.card{{background:#111827;border:1px solid #1f2937;border-radius:12px;padding:14px}}
.label{{font-size:12px;text-transform:uppercase;letter-spacing:.06em;color:#9ca3af}}
.value{{font-size:22px;font-weight:700;margin:4px 0}}
.sub{{font-size:12px;color:#9ca3af}}
.scorebar{{height:14px;background:#1f2937;border-radius:7px;overflow:hidden;margin:8px 0}}
.scorefill{{height:100%;width:{score:.0f}%;background:{color}}}
table{{width:100%;border-collapse:collapse;font-size:14px}}
th,td{{text-align:left;padding:7px 8px;border-bottom:1px solid #1f2937}}
th{{color:#9ca3af;font-weight:600}}
li{{margin:5px 0}} .fine{{font-size:12px;color:#9ca3af}}
</style></head><body><div class="wrap">
<h1>Due-Diligence Dashboard — {name} ({symbol})</h1>
<div class="mono">Solana mint: {html.escape(ident.address or 'unknown')} · CoinGecko id: {html.escape(ident.coin_id or 'unknown')}</div>
<h2>Verdict — {html.escape(a.verdict)} ({score_txt})</h2>
<div class="scorebar"><div class="scorefill"></div></div>
<table><tr><th>Factor</th><th>Points</th><th>Basis</th></tr>{factor_rows}</table>
<div class="grid">{cards}</div>
<h2>Top Solana DEX pools</h2>
<table><tr><th>Pool</th><th>DEX</th><th>Reserves</th><th>24h volume</th><th>24h change</th></tr>{pool_rows}</table>
<h2>Comparables — {html.escape(bundle.comparable_category or 'same category')}</h2>
<table><tr><th>Token</th><th>Market cap</th><th>Price</th><th>7d</th><th>30d</th></tr>{comp_rows}</table>
<h2>Risks &amp; open questions</h2><ul>{risk_items}</ul>
<h2>Data appendix</h2><ul class="fine">{prov_items}</ul>
<p class="fine">{html.escape(DISCLAIMER)} Data provided by CoinGecko API.</p>
</div></body></html>
"""
