"""Fetch every data section the memo needs, tolerating missing pieces.

Each section is stored raw (exactly as the API returned it) inside a
``Bundle``; the analysis step derives figures from the raw payloads only,
and the report's data appendix cites the client's provenance log.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from .client import CoinGeckoClient
from .resolve import NETWORK, TokenIdentity


@dataclass
class Bundle:
    identity: TokenIdentity
    coin: dict | None = None                 # CoinGecko /coins/{id}
    market_chart: dict | None = None         # CoinGecko /coins/{id}/market_chart
    gt_token: dict | None = None             # GeckoTerminal token (onchain)
    gt_pools: dict | None = None             # GeckoTerminal top pools (onchain)
    gt_info: dict | None = None              # GeckoTerminal token info (onchain)
    top_holders: dict | None = None          # CoinGecko onchain top_holders (key-gated)
    comparables: list | None = None          # CoinGecko /coins/markets rows
    comparable_category: str | None = None
    notes: list[str] = field(default_factory=list)


def collect(client: CoinGeckoClient, identity: TokenIdentity) -> Bundle:
    bundle = Bundle(identity=identity)

    if identity.coin_id:
        bundle.coin = client.coin(identity.coin_id)
        if bundle.coin:
            identity.name = identity.name or bundle.coin.get("name")
            identity.symbol = identity.symbol or (bundle.coin.get("symbol") or "").upper()
            platforms = bundle.coin.get("platforms") or {}
            if not identity.address and platforms.get("solana"):
                identity.address = platforms["solana"]
        bundle.market_chart = client.market_chart(identity.coin_id, days=30)
    else:
        bundle.notes.append("No CoinGecko coin id could be resolved for this query.")

    if identity.address:
        bundle.gt_token = client.gt_token(NETWORK, identity.address)
        bundle.gt_pools = client.gt_token_pools(NETWORK, identity.address)
        bundle.gt_info = client.gt_token_info(NETWORK, identity.address)
        # Holder concentration lives behind CoinGecko's key-gated onchain
        # endpoint. Attempt it only when a key is configured; the attempt's
        # outcome is recorded in the provenance log either way.
        if client.api_key:
            bundle.top_holders = client.top_holders(NETWORK, identity.address)
        else:
            bundle.notes.append(
                "Holder concentration not fetched: CoinGecko's onchain "
                "top_holders endpoint requires an API key (HTTP 401 without "
                "one, verified 2026-12-02). Set COINGECKO_API_KEY to enable.")
    else:
        bundle.notes.append("No Solana address known; onchain sections skipped.")

    # Same-category comparables. Coin detail returns category *display
    # names*, while /coins/markets wants a category *id* — map name -> id
    # via /coins/categories/list and use the first category that maps.
    if bundle.coin and bundle.coin.get("categories"):
        cats = [c for c in bundle.coin["categories"] if c]
        if cats:
            cat_list = client.categories_list() or []
            id_by_name = {c.get("name"): c.get("category_id") for c in cat_list}
            for name in cats:
                cat_id = id_by_name.get(name)
                if cat_id:
                    rows = client.markets_by_category(cat_id, per_page=6)
                    if rows:
                        bundle.comparable_category = name
                        bundle.comparables = rows
                    break

    return bundle
