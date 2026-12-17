# راهنمای توسعه Boos

این اسکلت مطابق سند مشخصات کامل (گزارش ادغام‌شده نهایی) ساخته شده است.

## وضعیت فعلی اسکلت

### Backend (FastAPI)
- [x] ساختار پوشه‌ها طبق سند صفحه ۱۳
- [x] Config با INITIAL_BALANCE=100, COMMISSION_RATE=0.10, SAFETY_MARGIN=0.03
- [x] Security (JWT + bcrypt + رمز ۸ رقمی)
- [x] مدل‌های کامل دیتابیس (User, Wallet, Asset, Strategy, Trade, Transaction, UserNote, UserActivityLog, KYCDocument, AuditLog)
- [x] WalletService با تخصیص اولیه ۱۰۰ واحد و کسر ۱۰٪ کارمزد از سود خالص
- [x] TradingEngine اسکلت (Range Trading + SL/TP + Breakout behavior + حاشیه ایمنی ۳٪)
- [x] PriceFeed (mock + آماده برای CCXT و GoldAPI)
- [x] EmailService (console mode + آماده برای Resend/SMTP)
- [x] ActivityLogger
- [x] Auth router (register/login + تخصیص موجودی + ایمیل به ادمین)
- [ ] Routers کامل strategies, trades, wallet, notes, assets, admin
- [ ] Scheduler واقعی (APScheduler)
- [ ] Alembic migrations
- [ ] تست‌های precision و race-condition

### Frontend (Next.js 14)
- [x] next-intl سه‌زبانه (fa / ar / en) + RTL/LTR
- [x] سیستم رنگی حرفه‌ای طبق سند ۸.۱
- [x] دکمه‌های انیمیشنی (Button component)
- [x] HelpTooltip (?)
- [x] صفحات: Landing, Login, Register, Dashboard (اسکلت)
- [ ] صفحات کامل (استراتژی، بازارها، تاریخچه، یادداشت، پنل ادمین، ...)
- [ ] اتصال واقعی به API
- [ ] Lightweight Charts
- [ ] Navigation tabs حرفه‌ای

## گام‌های بعدی پیشنهادی (طبق سند صفحه ۱۶ و ۱۸)

1. تکمیل routers بک‌اند (strategies CRUD + activate)
2. اتصال موتور معاملات به scheduler
3. تکمیل داشبورد شخصی
4. فرم استراتژی با پیش‌نمایش نمودار و خطوط SL/TP
5. پنل ادمین (تخصیص موجودی، KYC، Audit Log)
6. تست کامل precision و race-condition
7. استقرار با Docker روی VPS

## نکات مهم اجرایی

- تمام محاسبات پولی **فقط** با `decimal.Decimal`
- قفل ردیف کیف هنگام به‌روزرسانی موجودی (جلوگیری از race condition)
- کارمزد فقط از سود خالص مثبت
- در نسخه اول هیچ سفارش واقعی به صرافی ارسال نمی‌شود

© 2026 Boos Automated Trading Platform
