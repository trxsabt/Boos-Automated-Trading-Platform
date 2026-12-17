"""
Range Trading Engine (Paper Trading / Simulation)

This is the heart of the system (section 4 of the specification).

Flow:
1. Poll live prices every PRICE_POLL_INTERVAL seconds (3-5s)
2. For each active strategy:
   - If price enters buy range → Market Buy (virtual)
   - After entry, monitor sell range / SL / TP according to user settings
   - On exit → calculate PnL, take 10% commission from net profit, update wallets
3. Support multiple simultaneous open positions (limited only by balance + 3% safety margin)
4. Breakout behavior: keep | cancel (user choice)
"""

from decimal import Decimal
from datetime import datetime, timezone
import logging

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.models.strategy import Strategy, BreakoutBehavior
from app.models.trade import Trade, TradeStatus, TradeSide
from app.models.asset import Asset
from app.services.wallet_service import WalletService
from app.utils.precision import quantize_price, quantize_amount, has_sufficient_balance

logger = logging.getLogger(__name__)


class TradingEngine:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.wallet_service = WalletService(db)

    async def process_tick(self, asset_id: int, current_price: Decimal) -> None:
        """
        Called by the price feed scheduler for every price update.
        Checks all active strategies for this asset.
        """
        result = await self.db.execute(
            select(Strategy)
            .where(Strategy.asset_id == asset_id, Strategy.is_active == True)
            .execution_options(populate_existing=True)
        )
        strategies = result.scalars().all()

        for strategy in strategies:
            try:
                await self._evaluate_strategy(strategy, current_price)
            except Exception as e:
                logger.exception(
                    "Error evaluating strategy %s: %s", strategy.id, e
                )

    async def _evaluate_strategy(self, strategy: Strategy, price: Decimal) -> None:
        # 1. Check open positions for this strategy
        open_trades_result = await self.db.execute(
            select(Trade).where(
                Trade.strategy_id == strategy.id,
                Trade.status == TradeStatus.OPEN.value,
            )
        )
        open_trades = open_trades_result.scalars().all()

        # 2. Exit logic for open trades
        for trade in open_trades:
            await self._check_exit(trade, strategy, price)

        # 3. Entry logic (only if no open trade or multi allowed)
        if not open_trades or strategy.allow_multi_on_symbol:
            await self._check_entry(strategy, price)

    async def _check_entry(self, strategy: Strategy, price: Decimal) -> None:
        """Entry: price enters buy range → Market Buy"""
        if not (strategy.buy_range_low <= price <= strategy.buy_range_high):
            return

        # Balance check with safety margin
        wallet = await self.wallet_service.get_or_create_user_wallet(strategy.user_id)
        estimated_cost = strategy.volume * price  # simplified for paper trading

        if not has_sufficient_balance(
            wallet.balance, estimated_cost, settings.SAFETY_MARGIN
        ):
            logger.info(
                "Strategy %s locked: insufficient balance (need ~%s including 3%% margin)",
                strategy.id,
                estimated_cost * (1 + settings.SAFETY_MARGIN),
            )
            # In real implementation we would also notify the user / set a flag
            return

        # Create virtual buy trade
        asset = await self.db.get(Asset, strategy.asset_id)
        entry_price = quantize_price(price, asset.price_precision if asset else 2)
        volume = quantize_amount(strategy.volume, asset.amount_precision if asset else 4)

        trade = Trade(
            strategy_id=strategy.id,
            user_id=strategy.user_id,
            asset_id=strategy.asset_id,
            side=TradeSide.BUY.value,
            entry_price=entry_price,
            volume=volume,
            status=TradeStatus.OPEN.value,
        )
        self.db.add(trade)
        await self.db.flush()

        logger.info(
            "Paper BUY executed | strategy=%s user=%s price=%s volume=%s",
            strategy.id,
            strategy.user_id,
            entry_price,
            volume,
        )
        # TODO: send email notification to user + admin

    async def _check_exit(
        self, trade: Trade, strategy: Strategy, price: Decimal
    ) -> None:
        """
        Exit conditions (user chooses combination):
        - Sell range
        - Stop Loss
        - Take Profit
        - All three simultaneously
        """
        should_exit = False
        reason = ""

        # Take Profit
        if strategy.take_profit is not None and price >= strategy.take_profit:
            should_exit = True
            reason = "take_profit"

        # Stop Loss
        if strategy.stop_loss is not None and price <= strategy.stop_loss:
            should_exit = True
            reason = "stop_loss"

        # Sell Range
        if (
            strategy.sell_range_low is not None
            and strategy.sell_range_high is not None
            and strategy.sell_range_low <= price <= strategy.sell_range_high
        ):
            should_exit = True
            reason = "sell_range"

        # Breakout Cancel option
        if strategy.breakout_behavior == BreakoutBehavior.CANCEL.value:
            # If price left the original buy range and we have no open exit condition yet
            if not (strategy.buy_range_low <= price <= strategy.buy_range_high):
                # For simplicity we cancel open position on range break
                # (more advanced logic can be added later)
                should_exit = True
                reason = "breakout_cancel"

        if not should_exit:
            return

        # Close the trade
        asset = await self.db.get(Asset, strategy.asset_id)
        exit_price = quantize_price(price, asset.price_precision if asset else 2)

        trade.exit_price = exit_price
        trade.exit_time = datetime.now(timezone.utc)
        trade.status = TradeStatus.CLOSED.value

        # PnL calculation (simplified for long-only paper trading)
        pnl = (exit_price - trade.entry_price) * trade.volume
        trade.pnl = pnl

        # Apply to wallet (commission only on positive net profit)
        new_balance, commission = await self.wallet_service.apply_trade_result(
            user_id=trade.user_id,
            pnl=pnl,
            trade_id=trade.id,
        )
        trade.commission = commission

        await self.db.flush()

        logger.info(
            "Paper SELL executed | trade=%s reason=%s pnl=%s commission=%s new_balance=%s",
            trade.id,
            reason,
            pnl,
            commission,
            new_balance,
        )
        # TODO: send email notification
