import { useTranslations } from 'next-intl';
import Link from 'next/link';

export default function LandingPage({
  params: { locale },
}: {
  params: { locale: string };
}) {
  const t = useTranslations('landing');
  const c = useTranslations('common');

  return (
    <div className="bg-gradient-to-b from-slate-50 to-white">
      {/* Hero */}
      <section className="max-w-5xl mx-auto px-4 pt-20 pb-16 text-center">
        <div className="inline-flex items-center gap-2 bg-primary/10 text-primary px-3 py-1 rounded-full text-sm font-medium mb-6">
          Paper Trading · بدون ریسک واقعی
        </div>
        <h1 className="text-4xl md:text-5xl font-bold text-background-dark leading-tight mb-4">
          {t('title')}
        </h1>
        <p className="text-lg text-text-secondary max-w-2xl mx-auto mb-10">
          {t('subtitle')}
        </p>
        <div className="flex flex-col sm:flex-row gap-4 justify-center">
          <Link href={`/${locale}/register`} className="btn-primary text-lg px-8">
            {t('ctaRegister')}
          </Link>
          <Link href={`/${locale}/login`} className="btn-secondary text-lg px-8">
            {t('ctaLogin')}
          </Link>
        </div>
      </section>

      {/* Features */}
      <section className="max-w-5xl mx-auto px-4 py-16 grid md:grid-cols-2 lg:grid-cols-4 gap-6">
        {[
          t('feature1'),
          t('feature2'),
          t('feature3'),
          t('feature4'),
        ].map((feature, i) => (
          <div
            key={i}
            className="bg-white rounded-xl border border-slate-200 p-6 shadow-sm hover:shadow-md transition-shadow"
          >
            <div className="w-10 h-10 rounded-lg bg-primary/10 text-primary flex items-center justify-center font-bold mb-4">
              {i + 1}
            </div>
            <h3 className="font-semibold text-background-dark">{feature}</h3>
          </div>
        ))}
      </section>

      {/* Important note */}
      <section className="max-w-3xl mx-auto px-4 pb-20">
        <div className="bg-amber-50 border border-amber-200 rounded-xl p-6 text-center">
          <p className="text-amber-900 font-medium">
            هر کاربر جدید با <strong>۱۰۰ واحد پول مجازی</strong> شروع می‌کند تا بتواند بدون هیچ ریسک واقعی، ساختار ضرر، سود، کارمزد و مدیریت ریسک را به طور کامل یاد بگیرد.
          </p>
        </div>
      </section>
    </div>
  );
}
