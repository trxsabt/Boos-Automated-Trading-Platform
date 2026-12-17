import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Boos – Automated Trading Platform",
  description: "Paper Trading platform for Gold & Crypto with Range Trading strategies",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return children;
}
