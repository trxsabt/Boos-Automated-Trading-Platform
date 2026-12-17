# Boos – Automated Trading Platform

**نسخه اول: پول مجازی | طلا + رمزارز**  
سه‌زبانه: فارسی · عربی · انگلیسی

---

## معرفی

Boos یک سامانه معاملات خودکار تحت وب است که به کاربران امکان تعریف استراتژی‌های **Range Trading** برای طلا و رمزارز را می‌دهد. سیستم معاملات را به صورت خودکار بر اساس قوانین تعریف‌شده کاربر اجرا کرده و نتیجه را در کیف پول مجازی ثبت می‌کند.

نسخه اول کاملاً **Paper Trading** است (فقط نمایشی و تحت کنترل ادمین). هیچ پول واقعی جابه‌جا نمی‌شود.

### ویژگی‌های کلیدی نسخه اول

- تجربه معاملاتی خودکار واقعی با پول مجازی برای یادگیری بدون ریسک
- داشبورد شخصی کامل (موجودی، واریز/برداشت، تاریخچه، یادداشت شخصی، لاگ فعالیت)
- تعریف استراتژی شخصی با کنترل کامل (محدوده خرید/فروش، SL، TP، رفتار شکست محدوده)
- کسر دقیق ۱۰٪ کارمزد فقط از سود خالص به کیف مادر
- نمودارهای تعاملی با نمایش واضح منبع داده
- رابط کاربری بسیار حرفه‌ای، سه‌زبانه، با دکمه‌های ناوبری برجسته و انیمیشنی
- راهنمای درون‌برنامه‌ای (?) کنار هر کنترل مهم
- اعلان ایمیلی هر معامله + ایمیل مشخصات کاربر جدید به ادمین
- تخصیص خودکار ۱۰۰ واحد آزمایشی به هر کاربر جدید
- ساختار ماژولار و قابل ارتقا برای فارکس، کالاهای بیشتر و پول واقعی

### نکته بسیار مهم برای کاربران

هر کاربر جدید با **۱۰۰ واحد پول مجازی** شروع می‌کند تا بتواند بدون هیچ ریسک واقعی، ساختار ضرر، سود، کارمزد و مدیریت ریسک را به طور کامل یاد بگیرد.

---

## تکنولوژی‌ها

| لایه       | تکنولوژی                          |
|------------|-----------------------------------|
| بک‌اند     | Python + FastAPI                  |
| فرانت‌اند  | Next.js 14+ (App Router) + React + Tailwind + next-intl |
| دیتابیس    | PostgreSQL (با Decimal)           |
| نمودار     | Lightweight Charts                |
| احراز هویت | JWT + bcrypt (رمز ۸ رقمی)         |
| زمان‌بندی  | APScheduler (قابل ارتقا به Celery+Redis) |
| قیمت رمزارز| CCXT (Binance)                    |
| قیمت طلا   | GoldAPI / Metals-API (با Fallback) |
| ایمیل      | Resend یا SMTP                    |
| استقرار    | Docker + VPS + Nginx              |

---

## ساختار پروژه

```
boos-trading-platform/
├── backend/                          # FastAPI
│   ├── app/
│   │   ├── main.py
│   │   ├── core/                     # config, security, deps
│   │   ├── api/routers/              # auth, users, strategies, trades, wallet, notes, admin, assets
│   │   ├── models/                   # SQLAlchemy
│   │   ├── schemas/
│   │   ├── services/                 # trading_engine, wallet, email, price_feed, activity_logger
│   │   ├── engines/                  # range trading engine, scheduler
│   │   └── utils/                    # precision helpers, decimal utils
│   ├── alembic/
│   ├── tests/
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/                         # Next.js 14+ App Router
│   ├── app/[locale]/                # (fa|ar|en)
│   │   ├── (auth)/                   # login, register, welcome
│   │   ├── (dashboard)/              # dashboard, wallet, strategies, notes, history, markets...
│   │   └── admin/
│   ├── components/                   # Button (animated), HelpTooltip, Charts, NotesEditor...
│   ├── lib/
│   ├── messages/                     # fa.json, ar.json, en.json
│   └── package.json
├── docker-compose.yml
├── .env.example
├── README.md
└── docs/                             # این سند و مستندات فنی
```

---

## راه‌اندازی سریع (Development)

### پیش‌نیازها
- Docker & Docker Compose
- یا: Python 3.11+ و Node.js 20+

### با Docker (توصیه‌شده)

```bash
cp .env.example .env
# فایل .env را ویرایش کنید (حداقل SECRET_KEY و ADMIN_EMAIL)

docker-compose up --build
```

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

### بدون Docker

**Backend:**
```bash
cd backend
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev
```

---

## متغیرهای محیطی مهم

| متغیر                  | مقدار پیش‌فرض     | توضیح                          |
|------------------------|-------------------|--------------------------------|
| INITIAL_BALANCE        | 100               | موجودی اولیه هر کاربر جدید     |
| COMMISSION_RATE        | 0.10              | ۱۰٪ کارمزد از سود خالص         |
| SAFETY_MARGIN          | 0.03              | حاشیه ایمنی ۳٪                 |
| PRICE_POLL_INTERVAL    | 4                 | فاصله polling قیمت (ثانیه)     |
| ADMIN_EMAIL            | -                 | ایمیل دریافت اعلان‌های ادمین   |

---

## فازبندی توسعه (نقشه راه)

| فاز | عنوان                    | اولویت |
|-----|--------------------------|--------|
| 0   | آماده‌سازی               | فوری   |
| 1   | اسکلت و کاربران          | بالا   |
| 2   | موتور معاملات            | بالا   |
| 3   | داشبورد شخصی کامل        | بالا   |
| 4   | اعلان و آموزش            | بالا   |
| 5   | تحلیل و پیشنهاد          | متوسط  |
| 6   | پنل ادمین                | متوسط  |
| 7   | آماده‌سازی واقعی         | بعدی   |
| 8   | فارکس و مقیاس            | آینده  |

---

## قوانین مهم نسخه اول

- **پول مجازی**: هیچ پول واقعی جابه‌جا نمی‌شود. فقط اعداد داخل دیتابیس تغییر می‌کنند.
- **کارمزد**: دقیقاً ۱۰٪ از سود خالص (قیمت فروش − قیمت خرید) به کیف مادر واریز می‌شود. روی معاملات زیان‌ده هیچ کارمزدی کسر نمی‌شود.
- **حاشیه ایمنی ۳٪**: اگر موجودی کمتر از حجم مورد نیاز + ۳٪ باشد، قابلیت معامله قفل می‌شود.
- **تخصیص موجودی**: فقط ادمین می‌تواند موجودی مجازی تخصیص دهد یا تغییر دهد.
- **رمز عبور**: دقیقاً ۸ رقم عددی.
- **Precision**: تمام محاسبات پولی با `decimal.Decimal` و طبق precision هر نماد.

---

## کپی‌رایت

© 2026 Boos Automated Trading Platform – All Rights Reserved

این سند مبنای مشترک نهایی طراحی و توسعه پلتفرم Boos است.
