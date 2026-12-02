"""Resolve a user query (Solana address, ticker or name) to a token identity.

A query that looks like a base58 Solana address (32-44 chars) is treated as
an address: GeckoTerminal gives us the token and its CoinGecko coin id.
Anything else is treated as a ticker/name and resolved through CoinGecko
``/search``; among the candidates we prefer the one whose CoinGecko coin
detail lists a Solana platform address, because this agent only writes
due-diligence memos for Solana tokens.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from .client import CoinGeckoClient

BASE58_RE = re.compile(r"^[1-9A-HJ-NP-Za-km-z]{32,44}$")
NETWORK = "solana"


@dataclass
class TokenIdentity:
    query: str
    address: str | None          # Solana mint address, when known
    coin_id: str | None          # CoinGecko coin id, when known
    name: str | None = None
    symbol: str | None = None

    @property
    def is_address_query(self) -> bool:
        return bool(BASE58_RE.match(self.query.strip()))


def resolve(client: CoinGeckoClient, query: str) -> TokenIdentity:
    query = query.strip()
    identity = TokenIdentity(query=query, address=None, coin_id=None)

    if identity.is_address_query:
        identity.address = query
        gt = client.gt_token(NETWORK, query)
        if gt and gt.get("data"):
            attrs = gt["data"].get("attributes", {})
            identity.coin_id = attrs.get("coingecko_coin_id")
            identity.name = attrs.get("name")
            identity.symbol = (attrs.get("symbol") or "").upper() or None
        return identity

    # Ticker / name path.
    results = client.search(query)
    candidates = (results or {}).get("coins", []) if results else []
    if not candidates:
        return identity

    upper = query.upper()
    # Prefer an exact symbol match, then fall back to the top search result.
    exact = [c for c in candidates if (c.get("symbol") or "").upper() == upper]
    ordered = exact + [c for c in candidates if c not in exact]

    for cand in ordered[:5]:
        detail = client.coin(cand["id"])
        if not detail:
            continue
        platforms = detail.get("platforms") or {}
        sol_addr = platforms.get("solana")
        if sol_addr:
            identity.coin_id = cand["id"]
            identity.address = sol_addr
            identity.name = detail.get("name") or cand.get("name")
            identity.symbol = (detail.get("symbol") or cand.get("symbol") or "").upper()
            return identity

    # No Solana platform found among the top candidates: keep the best
    # candidate's coin id; the collector will note the missing Solana link.
    best = ordered[0]
    identity.coin_id = best["id"]
    identity.name = best.get("name")
    identity.symbol = (best.get("symbol") or "").upper()
    return identity
