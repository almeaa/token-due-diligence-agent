"""Tests for dd_agent.analyze — scoring rubric and risk flags.

Stdlib unittest only. No network, no API key: every fixture is a synthetic
payload shaped like the real CoinGecko / GeckoTerminal responses.

Run from the repository root:
    python3 -m unittest discover -s tests -v
"""

import datetime as dt
import unittest

from dd_agent.analyze import analyze
from dd_agent.collect import Bundle
from dd_agent.resolve import TokenIdentity


def _prices(start_price=0.24, days=31, daily_growth=0.001):
    """One price point per UTC day, gently rising (low volatility)."""
    base = dt.datetime(2026, 12, 1, tzinfo=dt.timezone.utc)
    return [[int((base + dt.timedelta(days=i)).timestamp() * 1000),
             start_price * (1 + daily_growth) ** i] for i in range(days)]


def _pools(reserves=(30_000_000, 30_000_000, 30_000_000)):
    """Three equal pools on two DEXes; largest pool = 33.3% of reserves."""
    data, included = [], []
    for i, reserve in enumerate(reserves):
        dex_id = f"dex-{i % 2}"
        data.append({
            "id": f"pool-{i}",
            "attributes": {
                "name": f"JUP / SOL {i}",
                "address": f"pool-address-{i}",
                "reserve_in_usd": str(reserve),
                "volume_usd": {"h24": str(reserve // 10)},
                "price_change_percentage": {"h24": "-1.0"},
                "transactions": {"h24": {"buys": 100, "sells": 90}},
                "pool_created_at": "2024-01-01T00:00:00Z",
            },
            "relationships": {"dex": {"data": {"id": dex_id}}},
        })
        included.append({"id": dex_id, "attributes": {"name": f"DEX-{i % 2}"}})
    return {"data": data, "included": included}


def _bundle(top10_holder_pct=25.0, dex_reserve_usd=120_000_000,
            market_cap_usd=2_000_000_000, fdv_usd=2_200_000_000):
    """A strong-token fixture: every factor should score at/near maximum."""
    identity = TokenIdentity(
        query="JUP",
        address="JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN",
        coin_id="jupiter-exchange-solana", name="Jupiter", symbol="JUP")
    coin = {"market_data": {
        "current_price": {"usd": 0.24},
        "market_cap": {"usd": market_cap_usd},
        "fully_diluted_valuation": {"usd": fdv_usd},
        "total_volume": {"usd": 50_000_000},
        "price_change_percentage_24h": -1.0,
        "price_change_percentage_7d": 2.0,
        "price_change_percentage_30d": 3.0,
        "ath": {"usd": 2.00},
        "ath_change_percentage": {"usd": -88.0},
        "circulating_supply": 3_000_000_000,
        "total_supply": 7_000_000_000,
        "max_supply": 10_000_000_000,
    }, "market_cap_rank": 76}
    gt_token = {"data": {"attributes": {
        "total_reserve_in_usd": str(dex_reserve_usd),
        "volume_usd": {"h24": "5000000"},
        "price_usd": "0.24",
        "market_cap_usd": str(market_cap_usd),
        "fdv_usd": str(fdv_usd),
    }}}
    top_holders = None
    if top10_holder_pct is not None:
        top_holders = {"data": {"attributes": {
            "holders_count": 500_000,
            "distribution_percentage": {"top_10": top10_holder_pct},
        }}}
    return Bundle(identity=identity, coin=coin,
                  market_chart={"prices": _prices()},
                  gt_token=gt_token, gt_pools=_pools(),
                  gt_info={"data": {"attributes": {"gt_score": 80}}},
                  top_holders=top_holders)


class TestFullScore(unittest.TestCase):
    def test_strong_token_scores_100(self):
        a = analyze(_bundle())
        self.assertEqual(a.score, 100.0)
        self.assertEqual(a.verdict, "Lower relative risk")
        self.assertEqual(len(a.factors), 6)
        by_name = {f.name: f.points for f in a.factors}
        self.assertEqual(by_name["Market-cap tier"], 20)          # $2B
        self.assertEqual(by_name["DEX liquidity depth"], 20)       # 6% of mcap
        self.assertEqual(by_name["Pool diversification"], 10)      # top 33.3%
        self.assertEqual(by_name["Supply overhang (FDV / market cap)"], 15)  # 1.1x
        self.assertEqual(by_name["30d volatility"], 15)            # ~0.1%/day
        self.assertEqual(by_name["Holder concentration"], 20)      # top-10 25%

    def test_holder_factor_missing_normalises_score(self):
        """Free-tier run: no holder data, so 5 factors normalise to 100."""
        a = analyze(_bundle(top10_holder_pct=None))
        self.assertEqual(len(a.factors), 5)
        self.assertEqual(a.score_max_raw, 80.0)
        self.assertEqual(a.score, 100.0)
        self.assertTrue(any("UNVERIFIED" in r for r in a.risks))


class TestRiskFlags(unittest.TestCase):
    def test_thin_liquidity_and_overhang_flagged(self):
        a = analyze(_bundle(dex_reserve_usd=4_000_000,   # 0.2% of $2B
                            fdv_usd=5_000_000_000,      # 2.5x mcap
                            top10_holder_pct=64.6))      # whale-heavy: 5 pts
        self.assertTrue(any("Thin DEX liquidity" in r for r in a.risks))
        self.assertTrue(any("Supply overhang" in r for r in a.risks))
        self.assertEqual(a.verdict, "Moderate — proceed with caution")

    def test_whale_concentration_flagged(self):
        a = analyze(_bundle(top10_holder_pct=64.6))
        self.assertTrue(any("Holder concentration" in r for r in a.risks))
        by_name = {f.name: f.points for f in a.factors}
        self.assertEqual(by_name["Holder concentration"], 5)  # 50–70% band

    def test_empty_bundle_scores_nothing(self):
        identity = TokenIdentity(query="???", address=None, coin_id=None)
        a = analyze(Bundle(identity=identity))
        self.assertIsNone(a.score)
        self.assertEqual(a.verdict, "Insufficient data")
        self.assertEqual(a.factors, [])


class TestReportFormatting(unittest.TestCase):
    def test_money_formatting(self):
        from dd_agent.report import big_money, money, pct
        self.assertEqual(money(0.241941), "$0.241941")
        self.assertEqual(money(1234.5), "$1,234")
        self.assertEqual(money(None), "n/a")
        self.assertEqual(big_money(803_110_000), "$803.11M")
        self.assertEqual(big_money(1_660_000_000), "$1.66B")
        self.assertEqual(pct(-2.92), "-2.92%")
        self.assertEqual(pct(None), "n/a")


if __name__ == "__main__":
    unittest.main()
