"""
Email Service

- New user registration → email to ADMIN_EMAIL with user details
- Every executed trade → email to the user
"""

import logging
from app.core.config import settings

logger = logging.getLogger(__name__)


class EmailService:
    async def send_new_user_notification(
        self,
        full_name: str | None,
        email: str,
        mobile: str | None,
        national_id: str | None,
        registered_at: str,
    ) -> None:
        subject = f"[Boos] New user registered: {email}"
        body = f"""
New user registered on Boos Automated Trading Platform

Name: {full_name or '-'}
Email: {email}
Mobile: {mobile or '-'}
National ID: {national_id or '-'}
Registered at: {registered_at}

Please review in the admin panel.
"""
        await self._send(settings.ADMIN_EMAIL, subject, body)

    async def send_trade_notification(
        self,
        user_email: str,
        symbol: str,
        side: str,
        entry_price: str,
        exit_price: str | None,
        volume: str,
        pnl: str | None,
        commission: str | None,
    ) -> None:
        subject = f"[Boos] Trade executed: {side.upper()} {symbol}"
        body = f"""
Trade Notification – Boos Paper Trading

Symbol: {symbol}
Side: {side}
Entry Price: {entry_price}
Exit Price: {exit_price or '-'}
Volume: {volume}
PnL: {pnl or '-'}
Commission: {commission or '0'}

This is a simulated (paper) trade. No real money was moved.
"""
        await self._send(user_email, subject, body)

    async def _send(self, to: str, subject: str, body: str) -> None:
        if settings.EMAIL_PROVIDER == "console" or settings.APP_ENV == "development":
            logger.info("=== EMAIL (console) ===\nTo: %s\nSubject: %s\n%s\n=======================", to, subject, body)
            return

        # TODO: implement Resend or SMTP
        logger.warning("Email provider %s not fully implemented yet", settings.EMAIL_PROVIDER)
