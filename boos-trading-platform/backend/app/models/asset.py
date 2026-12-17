from datetime import datetime
from decimal import Decimal

from sqlalchemy import Boolean, DateTime, Integer, Numeric, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Asset(Base):
    __tablename__ = "assets"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    symbol: Mapped[str] = mapped_column(String(30), unique=True, index=True, nullable=False)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    base_currency: Mapped[str] = mapped_column(String(20), nullable=False)
    quote_currency: Mapped[str] = mapped_column(String(20), nullable=False)
    price_precision: Mapped[int] = mapped_column(Integer, default=2)
    amount_precision: Mapped[int] = mapped_column(Integer, default=4)
    min_amount: Mapped[Decimal] = mapped_column(Numeric(28, 10), default=Decimal("0.0001"))
    source: Mapped[str] = mapped_column(String(30), default="ccxt")  # ccxt | goldapi
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
