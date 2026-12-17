from datetime import datetime
from decimal import Decimal
from enum import Enum

from sqlalchemy import Boolean, DateTime, ForeignKey, Numeric, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class BreakoutBehavior(str, Enum):
    KEEP = "keep"      # Keep strategy active until SL/TP or sell range
    CANCEL = "cancel"  # Cancel on range break (Breakout Cancel)


class Strategy(Base):
    __tablename__ = "strategies"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True, nullable=False)
    asset_id: Mapped[int] = mapped_column(ForeignKey("assets.id"), index=True, nullable=False)

    name: Mapped[str | None] = mapped_column(String(100))

    # Buy range
    buy_range_low: Mapped[Decimal] = mapped_column(Numeric(28, 10), nullable=False)
    buy_range_high: Mapped[Decimal] = mapped_column(Numeric(28, 10), nullable=False)

    # Sell range (optional depending on exit mode)
    sell_range_low: Mapped[Decimal | None] = mapped_column(Numeric(28, 10))
    sell_range_high: Mapped[Decimal | None] = mapped_column(Numeric(28, 10))

    volume: Mapped[Decimal] = mapped_column(Numeric(28, 10), nullable=False)

    # Optional SL / TP
    stop_loss: Mapped[Decimal | None] = mapped_column(Numeric(28, 10))
    take_profit: Mapped[Decimal | None] = mapped_column(Numeric(28, 10))

    # Behavior when price breaks the defined range
    breakout_behavior: Mapped[str] = mapped_column(
        String(20), default=BreakoutBehavior.KEEP.value
    )

    # Advanced options (from specification 4.6)
    allow_edit_with_open: Mapped[bool] = mapped_column(Boolean, default=False)
    allow_multi_on_symbol: Mapped[bool] = mapped_column(Boolean, default=True)

    is_active: Mapped[bool] = mapped_column(Boolean, default=False, index=True)
    notes: Mapped[str | None] = mapped_column(Text)

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    user = relationship("User", back_populates="strategies")
    asset = relationship("Asset")
    trades = relationship("Trade", back_populates="strategy")
