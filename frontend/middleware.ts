import createMiddleware from 'next-intl/middleware';
import { locales } from './i18n';

export default createMiddleware({
  locales,
  defaultLocale: 'fa',
  localePrefix: 'always',
});

export const config = {
  matcher: ['/', '/(fa|ar|en)/:path*'],
};
