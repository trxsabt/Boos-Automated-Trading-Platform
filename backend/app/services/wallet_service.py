from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.models.wallet import Wallet, WalletType
from app.models.transaction import Transaction, TransactionType
from app.models.user import User
from app.utils.precision import calculate_commission


class WalletService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_or_create_user_wallet(self, user_id: int) -> Wallet:
        result = await self.db.execute(
            select(Wallet).where(Wallet.user_id == user_id, Wallet.type == WalletType.USER.value)
        )
        wallet = result.scalar_one_or_none()
        if wallet:
            return wallet

        wallet = Wallet(user_id=user_id, balance=Decimal("0"), type=WalletType.USER.value)
        self.db.add(wallet)
        await self.db.flush()
        return wallet

    async def get_mother_wallet(self) -> Wallet:
        result = await self.db.execute(
            select(Wallet).where(Wallet.type == WalletType.MOTHER.value)
        )
        wallet = result.scalar_one_or_none()
        if wallet:
            return wallet

        # Create the single mother wallet if it does not exist
        wallet = Wallet(user_id=None, balance=Decimal("0"), type=WalletType.MOTHER.value)
        self.db.add(wallet)
        await self.db.flush()
        return wallet

    async def allocate_initial_balance(self, user_id: int) -> Wallet:
        """Allocate INITIAL_BALANCE (100) to a new user. Called after successful registration."""
        wallet = await self.get_or_create_user_wallet(user_id)
        if wallet.balance > 0:
            return wallet  # already allocated

        amount = settings.INITIAL_BALANCE
        wallet.balance = amount

        tx = Transaction(
            wallet_id=wallet.id,
            type=TransactionType.DEPOSIT.value,
            amount=amount,
            description="Initial virtual balance allocation (100 units)",
            created_by="system",
        )
        self.db.add(tx)
        await self.db.flush()
        return wallet

    async def admin_allocate(
        self, user_id: int, amount: Decimal, admin_id: int, description: str = "Admin allocation"
    ) -> Wallet:
        """Only admin can increase user virtual balance."""
        wallet = await self.get_or_create_user_wallet(user_id)
        wallet.balance += amount

        tx = Transaction(
            wallet_id=wallet.id,
            type=TransactionType.DEPOSIT.value,
            amount=amount,
            description=description,
            created_by=str(admin_id),
        )
        self.db.add(tx)
        await self.db.flush()
        return wallet

    async def apply_trade_result(
        self,
        user_id: int,
        pnl: Decimal,
        trade_id: int,
    ) -> tuple[Decimal, Decimal]:
        """
        Apply profit/loss and take 10% commission from net profit to mother wallet.
        Returns (new_user_balance, commission_taken)
        """
        user_wallet = await self.get_or_create_user_wallet(user_id)
        mother_wallet = await self.get_mother_wallet()

        commission = calculate_commission(pnl, settings.COMMISSION_RATE)

        if pnl > 0:
            # User receives net profit minus commission
            user_net = pnl - commission
            user_wallet.balance += user_net
            mother_wallet.balance += commission

            # Record profit for user
            self.db.add(
                Transaction(
                    wallet_id=user_wallet.id,
                    type=TransactionType.PROFIT.value,
                    amount=user_net,
                    related_trade_id=trade_id,
                    description=f"Net profit after {settings.COMMISSION_RATE*100}% commission",
                    created_by="system",
                )
            )
            # Record commission for mother
            if commission > 0:
                self.db.add(
                    Transaction(
                        wallet_id=mother_wallet.id,
                        type=TransactionType.COMMISSION.value,
                        amount=commission,
                        related_trade_id=trade_id,
                        description="Platform commission 10% of net profit",
                        created_by="system",
                    )
                )
        else:
            # Loss: deduct full loss, no commission
            user_wallet.balance += pnl  # pnl is negative
            self.db.add(
                Transaction(
                    wallet_id=user_wallet.id,
                    type=TransactionType.LOSS.value,
                    amount=pnl,
                    related_trade_id=trade_id,
                    description="Trade loss",
                    created_by="system",
                )
            )

        await self.db.flush()
        return user_wallet.balance, commission
