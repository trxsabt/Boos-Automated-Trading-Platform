'use client';

import { useTranslations } from 'next-intl';

export default function DashboardPage() {
  const t = useTranslations('dashboard');
  const c = useTranslations('common');

  return (
    <div className="max-w-6xl mx-auto px-4 py-8">
      <h1 className="text-2xl font-bold mb-6">{c('dashboard')}</h1>

      {/* Balance Card */}
      <div className="bg-white rounded-2xl border border-slate-200 shadow-sm p-6 mb-6">
        <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
          <div>
            <p className="text-sm text-text-secondary mb-1">{t('balance')}</p>
            <p className="text-3xl font-bold text-background-dark">100.00</p>
            <p className="text-xs text-text-secondary mt-1">واحد مجازی</p>
          </div>
          <div className="flex gap-3">
            <button
              className="btn-primary"
              onClick={() => alert(t('adminOnly'))}
            >
              {t('deposit')}
            </button>
            <button
              className="btn-secondary"
              onClick={() => alert(t('adminOnly'))}
            >
              {t('withdraw')}
            </button>
          </div>
        </div>
      </div>

      {/* Summary cards */}
      <div className="grid sm:grid-cols-3 gap-4 mb-8">
        <div className="bg-white rounded-xl border border-slate-200 p-5">
          <p className="text-sm text-text-secondary">{t('totalPnl')}</p>
          <p className="text-xl font-semibold text-success mt-1">+0.00</p>
        </div>
        <div className="bg-white rounded-xl border border-slate-200 p-5">
          <p className="text-sm text-text-secondary">{t('openTrades')}</p>
          <p className="text-xl font-semibold mt-1">0</p>
        </div>
        <div className="bg-white rounded-xl border border-slate-200 p-5">
          <p className="text-sm text-text-secondary">{t('closedTrades')}</p>
          <p className="text-xl font-semibold mt-1">0</p>
        </div>
      </div>

      {/* Placeholder sections */}
      <div className="grid lg:grid-cols-2 gap-6">
        <div className="bg-white rounded-xl border border-slate-200 p-5">
          <h2 className="font-semibold mb-3">{t('recentActivity')}</h2>
          <p className="text-sm text-text-secondary">هنوز فعالیتی ثبت نشده است.</p>
        </div>
        <div className="bg-white rounded-xl border border-slate-200 p-5">
          <h2 className="font-semibold mb-3">{t('personalNotes')}</h2>
          <p className="text-sm text-text-secondary">یادداشتی وجود ندارد.</p>
        </div>
      </div>

      <div className="mt-8 text-center text-sm text-text-secondary">
        <span className="data-source">منبع داده: Paper Trading Simulation</span>
      </div>
    </div>
  );
}
