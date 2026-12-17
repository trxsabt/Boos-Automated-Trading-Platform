'use client';

import { useTranslations } from 'next-intl';
import Link from 'next/link';
import { useParams } from 'next/navigation';

export default function LoginPage() {
  const t = useTranslations('auth');
  const c = useTranslations('common');
  const params = useParams();
  const locale = params.locale as string;

  return (
    <div className="min-h-[70vh] flex items-center justify-center px-4">
      <div className="w-full max-w-md bg-white rounded-2xl shadow-lg border border-slate-200 p-8">
        <h1 className="text-2xl font-bold text-center mb-6">{t('loginTitle')}</h1>
        <form className="space-y-4" onSubmit={(e) => e.preventDefault()}>
          <div>
            <label className="block text-sm font-medium mb-1">{t('email')}</label>
            <input
              type="email"
              className="w-full rounded-lg border border-slate-300 px-3 py-2.5 focus:outline-none focus:ring-2 focus:ring-primary"
              placeholder="you@example.com"
            />
          </div>
          <div>
            <label className="block text-sm font-medium mb-1">{t('password')}</label>
            <input
              type="password"
              maxLength={8}
              pattern="\d{8}"
              className="w-full rounded-lg border border-slate-300 px-3 py-2.5 focus:outline-none focus:ring-2 focus:ring-primary"
              placeholder="12345678"
            />
          </div>
          <button type="submit" className="btn-primary w-full">
            {c('login')}
          </button>
        </form>
        <p className="mt-6 text-center text-sm text-text-secondary">
          <Link href={`/${locale}/register`} className="text-primary hover:underline">
            {c('register')}
          </Link>
        </p>
      </div>
    </div>
  );
}
