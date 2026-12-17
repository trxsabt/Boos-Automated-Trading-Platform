from datetime import datetime
from decimal import Decimal
from enum import Enum

from sqlalchemy import DateTime, ForeignKey, Numeric, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class TradeStatus(str, Enum):
    OPEN = "open"
    CLOSED = "closed"
    CANCELLED = "cancelled"


class TradeSide(str, Enum):
    BUY = "buy"
    SELL = "sell"


class Trade(Base):
    __tablename__ = "trades"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    strategy_id: Mapped[int | None] = mapped_column(ForeignKey("strategies.id"), index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True, nullable=False)
    asset_id: Mapped[int] = mapped_column(ForeignKey("assets.id"), index=True, nullable=False)

    side: Mapped[str] = mapped_column(String(10), nullable=False)  # buy / sell
    entry_price: Mapped[Decimal] = mapped_column(Numeric(28, 10), nullable=False)
    exit_price: Mapped[Decimal | None] = mapped_column(Numeric(28, 10))
    volume: Mapped[Decimal] = mapped_column(Numeric(28, 10), nullable=False)

    pnl: Mapped[Decimal | None] = mapped_column(Numeric(28, 10))  # net profit/loss before commission
    commission: Mapped[Decimal] = mapped_column(Numeric(28, 10), default=Decimal("0"))
    status: Mapped[str] = mapped_column(String(20), default=TradeStatus.OPEN.value, index=True)

    entry_time: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    exit_time: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    user = relationship("User", back_populates="trades")
    strategy = relationship("Strategy", back_populates="trades")
    asset = relationship("Asset")
