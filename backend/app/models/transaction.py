from datetime import datetime
from decimal import Decimal
from enum import Enum

from sqlalchemy import DateTime, ForeignKey, Numeric, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class TransactionType(str, Enum):
    DEPOSIT = "deposit"           # Admin allocation
    PROFIT = "profit"
    COMMISSION = "commission"     # To mother wallet
    LOSS = "loss"
    ADJUSTMENT = "adjustment"     # Admin manual adjustment
    WITHDRAWAL = "withdrawal"     # In virtual version only message


class Transaction(Base):
    __tablename__ = "transactions"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    wallet_id: Mapped[int] = mapped_column(ForeignKey("wallets.id"), index=True, nullable=False)
    type: Mapped[str] = mapped_column(String(30), nullable=False, index=True)
    amount: Mapped[Decimal] = mapped_column(Numeric(28, 10), nullable=False)
    related_trade_id: Mapped[int | None] = mapped_column(ForeignKey("trades.id"))
    description: Mapped[str | None] = mapped_column(Text)
    created_by: Mapped[str] = mapped_column(String(50), default="system")  # system | admin_id
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    wallet = relationship("Wallet", back_populates="transactions")
