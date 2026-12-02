"""HTTP client for the CoinGecko API (and its onchain GeckoTerminal API).

Design rules for the hackathon MVP:

* No API key is required. With no key we use the public, free endpoints of
  ``api.coingecko.com`` plus the free GeckoTerminal API
  (``api.geckoterminal.com``), which is CoinGecko's onchain data product.
* If ``COINGECKO_API_KEY`` is set we attach it to CoinGecko calls
  (``COINGECKO_KEY_TYPE=demo`` -> header ``x-cg-demo-api-key`` on the public
  host; ``=pro`` -> header ``x-cg-pro-api-key`` on ``pro-api.coingecko.com``).
  An Analyst-plan key unlocks the onchain ``top_holders`` endpoint.
* Every request is retried with exponential backoff on HTTP 429 / 5xx
  (the free tier rate-limits aggressively) and every attempt is recorded in
  a provenance log so the memo's data appendix can cite, for every figure,
  the exact endpoint it came from and when it was fetched.
"""

from __future__ import annotations

import json
import os
import time
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from datetime import datetime, timezone

CG_PUBLIC = "https://api.coingecko.com/api/v3"
CG_PRO = "https://pro-api.coingecko.com/api/v3"
GT_BASE = "https://api.geckoterminal.com/api/v2"

USER_AGENT = "longtail-dd-agent/0.1 (+https://github.com/almeaa)"


@dataclass
class ProvenanceEntry:
    label: str            # human label, e.g. "coin_market_data"
    method: str           # GET
    url: str              # full URL (never contains the API key; keys go in headers)
    status: int | None    # HTTP status of the final attempt
    fetched_at: str       # ISO-8601 UTC
    ok: bool
    note: str = ""        # e.g. error message when not ok


@dataclass
class CoinGeckoClient:
    api_key: str | None = None
    key_type: str = "demo"          # "demo" or "pro"
    min_interval: float = 6.0       # seconds between calls on the free tier
    max_retries: int = 4
    provenance: list[ProvenanceEntry] = field(default_factory=list)
    _last_call: float = 0.0

    @classmethod
    def from_env(cls) -> "CoinGeckoClient":
        key = os.environ.get("COINGECKO_API_KEY") or None
        key_type = (os.environ.get("COINGECKO_KEY_TYPE") or "demo").lower()
        # With any key attached the service tolerates a faster cadence.
        interval = 1.5 if key else 6.0
        return cls(api_key=key, key_type=key_type, min_interval=interval)

    # -- internals ---------------------------------------------------------

    def _cg_base(self) -> str:
        if self.api_key and self.key_type == "pro":
            return CG_PRO
        return CG_PUBLIC

    def _headers(self, for_coingecko: bool) -> dict[str, str]:
        headers = {"accept": "application/json", "User-Agent": USER_AGENT}
        if for_coingecko and self.api_key:
            if self.key_type == "pro":
                headers["x-cg-pro-api-key"] = self.api_key
            else:
                headers["x-cg-demo-api-key"] = self.api_key
        return headers

    def _get(self, label: str, url: str, for_coingecko: bool) -> dict | list | None:
        """GET JSON with pacing + backoff. Returns parsed JSON or None.

        Failures are recorded in the provenance log (with the server's own
        error message when available) instead of raising, so the memo can
        state honestly which sections could not be fetched.
        """
        wait = self.min_interval - (time.monotonic() - self._last_call)
        if wait > 0:
            time.sleep(wait)

        status: int | None = None
        note = ""
        for attempt in range(self.max_retries + 1):
            req = urllib.request.Request(url, headers=self._headers(for_coingecko))
            try:
                with urllib.request.urlopen(req, timeout=30) as resp:
                    status = resp.status
                    body = resp.read().decode("utf-8")
                self._last_call = time.monotonic()
                self.provenance.append(ProvenanceEntry(
                    label=label, method="GET", url=url, status=status,
                    fetched_at=datetime.now(timezone.utc).isoformat(),
                    ok=True))
                return json.loads(body)
            except urllib.error.HTTPError as exc:
                status = exc.code
                try:
                    err_body = exc.read().decode("utf-8")
                    parsed = json.loads(err_body)
                    note = (parsed.get("status", {}) or {}).get("error_message") \
                        or parsed.get("error") or err_body[:200]
                except Exception:
                    note = f"HTTP {exc.code}"
                self._last_call = time.monotonic()
                if exc.code == 429 or exc.code >= 500:
                    if attempt < self.max_retries:
                        time.sleep(min(2 ** attempt * 5, 60))
                        continue
                break
            except Exception as exc:  # network error, timeout, bad JSON...
                status = None
                note = f"{type(exc).__name__}: {exc}"
                self._last_call = time.monotonic()
                if attempt < self.max_retries:
                    time.sleep(min(2 ** attempt * 5, 60))
                    continue
                break

        self.provenance.append(ProvenanceEntry(
            label=label, method="GET", url=url, status=status,
            fetched_at=datetime.now(timezone.utc).isoformat(),
            ok=False, note=str(note)))
        return None

    # -- CoinGecko (coins) --------------------------------------------------

    def search(self, query: str) -> dict | None:
        from urllib.parse import quote
        return self._get("search", f"{self._cg_base()}/search?query={quote(query)}",
                         for_coingecko=True)

    def coin(self, coin_id: str) -> dict | None:
        url = (f"{self._cg_base()}/coins/{coin_id}"
               "?localization=false&tickers=false&market_data=true"
               "&community_data=false&developer_data=false&sparkline=false")
        return self._get("coin_detail", url, for_coingecko=True)

    def market_chart(self, coin_id: str, days: int = 30) -> dict | None:
        url = (f"{self._cg_base()}/coins/{coin_id}/market_chart"
               f"?vs_currency=usd&days={days}")
        return self._get("market_chart_30d", url, for_coingecko=True)

    def categories_list(self) -> list | None:
        """All CoinGecko category ids + display names (for name -> id mapping)."""
        return self._get("categories_list", f"{self._cg_base()}/coins/categories/list",
                         for_coingecko=True)

    def markets_by_category(self, category: str, per_page: int = 6) -> list | None:
        from urllib.parse import quote
        url = (f"{self._cg_base()}/coins/markets?vs_currency=usd"
               f"&category={quote(category)}&order=market_cap_desc"
               f"&per_page={per_page}&page=1&price_change_percentage=7d,30d")
        return self._get("category_comparables", url, for_coingecko=True)

    def markets_by_ids(self, ids: list[str]) -> list | None:
        url = (f"{self._cg_base()}/coins/markets?vs_currency=usd"
               f"&ids={','.join(ids)}&price_change_percentage=7d,30d")
        return self._get("comparable_markets", url, for_coingecko=True)

    # -- CoinGecko onchain (requires an API key; Analyst/Pro tier) ---------

    def top_holders(self, network: str, address: str) -> dict | None:
        """Holder concentration. Returns None (with provenance) when the
        endpoint refuses us — on the free/no-key tier it answers HTTP 401."""
        url = (f"{self._cg_base()}/onchain/networks/{network}"
               f"/tokens/{address}/top_holders")
        return self._get("onchain_top_holders", url, for_coingecko=True)

    # -- GeckoTerminal (CoinGecko onchain data, free tier) ------------------

    def gt_token(self, network: str, address: str) -> dict | None:
        url = f"{GT_BASE}/networks/{network}/tokens/{address}"
        return self._get("onchain_token", url, for_coingecko=False)

    def gt_token_pools(self, network: str, address: str) -> dict | None:
        url = (f"{GT_BASE}/networks/{network}/tokens/{address}/pools"
               "?include=dex&page=1")
        return self._get("onchain_top_pools", url, for_coingecko=False)

    def gt_token_info(self, network: str, address: str) -> dict | None:
        url = f"{GT_BASE}/networks/{network}/tokens/{address}/info"
        return self._get("onchain_token_info", url, for_coingecko=False)
