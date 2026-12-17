"""
Price Feed Adapter

- Crypto: CCXT (Binance by default)
- Gold (XAU): GoldAPI or Metals-API with fallback

In development / paper mode we can also use mock prices.
"""

from decimal import Decimal
import logging
from typing import Optional

import httpx

from app.core.config import settings

logger = logging.getLogger(__name__)


class PriceFeedService:
    def __init__(self):
        self._cache: dict[str, Decimal] = {}

    async def get_price(self, symbol: str, source: str = "ccxt") -> Optional[Decimal]:
        try:
            if source == "goldapi" or symbol.upper() in ("XAU", "XAUUSD", "GOLD"):
                return await self._fetch_gold()
            return await self._fetch_ccxt(symbol)
        except Exception as e:
            logger.error("Price feed error for %s: %s", symbol, e)
            return self._cache.get(symbol)

    async def _fetch_ccxt(self, symbol: str) -> Decimal:
        """
        Lightweight implementation without full CCXT dependency in skeleton.
        In production replace with real ccxt async call.
        """
        # Placeholder: in real code use ccxt.async_support
        # For skeleton we return a mock or last cached value
        mock_prices = {
            "BTC/USDT": Decimal("97500.50"),
            "ETH/USDT": Decimal("3650.25"),
            "BNB/USDT": Decimal("715.80"),
            "TRX/USDT": Decimal("0.2450"),
            "SHIB/USDT": Decimal("0.00002450"),
        }
        price = mock_prices.get(symbol.upper(), Decimal("100.00"))
        self._cache[symbol] = price
        return price

    async def _fetch_gold(self) -> Decimal:
        if settings.GOLDAPI_KEY:
            async with httpx.AsyncClient(timeout=10) as client:
                resp = await client.get(
                    "https://www.goldapi.io/api/XAU/USD",
                    headers={"x-access-token": settings.GOLDAPI_KEY},
                )
                if resp.status_code == 200:
                    data = resp.json()
                    price = Decimal(str(data.get("price", 0)))
                    self._cache["XAU"] = price
                    return price

        # Fallback mock
        price = Decimal("2650.75")
        self._cache["XAU"] = price
        return price
