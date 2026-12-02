"""Command-line entry point.

Usage:
    python main.py <solana-address | ticker | name> [--out DIR] [--days 30]

Writes <name>-memo.md and <name>-dashboard.html into the output directory
(default: ./output) and prints a short summary to the terminal.
"""

from __future__ import annotations

import argparse
import os
import re
import sys

from .analyze import analyze
from .client import CoinGeckoClient
from .collect import collect
from .report import big_money, money, pct, render_html, render_markdown
from .resolve import resolve


def _slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-") or "token"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="dd-agent",
        description="Token Due-Diligence Agent — Solana tokens, CoinGecko data.")
    parser.add_argument("query", help="Solana mint address, ticker (e.g. JUP) or name")
    parser.add_argument("--out", default="output", help="output directory (default: output)")
    args = parser.parse_args(argv)

    # Load .env if present (stdlib only; KEY=VALUE lines).
    if os.path.exists(".env"):
        with open(".env", encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    key, _, value = line.partition("=")
                    os.environ.setdefault(key.strip(), value.strip())

    client = CoinGeckoClient.from_env()
    mode = "with API key" if client.api_key else "free tier (no API key)"
    print(f"[dd-agent] resolving '{args.query}' … ({mode})")

    identity = resolve(client, args.query)
    if not identity.coin_id and not identity.address:
        print("[dd-agent] ERROR: could not resolve that query to a token. "
              "Try a Solana mint address or a listed ticker.", file=sys.stderr)
        return 2

    print(f"[dd-agent] token: {identity.name} ({identity.symbol}) "
          f"address={identity.address} coingecko_id={identity.coin_id}")
    print("[dd-agent] fetching market data, price history, onchain liquidity, comparables …")
    bundle = collect(client, identity)
    a = analyze(bundle)

    os.makedirs(args.out, exist_ok=True)
    base = _slug(identity.symbol or identity.name or args.query)
    md_path = os.path.join(args.out, f"{base}-memo.md")
    html_path = os.path.join(args.out, f"{base}-dashboard.html")
    with open(md_path, "w", encoding="utf-8") as fh:
        fh.write(render_markdown(bundle, a, client))
    with open(html_path, "w", encoding="utf-8") as fh:
        fh.write(render_html(bundle, a, client))

    print("")
    print(f"  {identity.name} ({identity.symbol}) — {a.verdict}"
          + (f" — score {a.score:.0f}/100" if a.score is not None else ""))
    print(f"  price {money(a.price_usd)} · market cap {big_money(a.market_cap_usd)} · "
          f"24h {pct(a.change_24h_pct)} · DEX reserves {big_money(a.dex_reserve_usd)}")
    print(f"  memo:      {md_path}")
    print(f"  dashboard: {html_path}")
    failed = [e for e in client.provenance if not e.ok]
    if failed:
        print(f"  note: {len(failed)} request(s) failed and are documented in the memo appendix:")
        for e in failed:
            print(f"    - {e.label}: HTTP {e.status} {e.note}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
