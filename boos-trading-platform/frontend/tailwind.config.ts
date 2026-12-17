import type { Config } from "tailwindcss";

const config: Config = {
  content: [
    "./pages/**/*.{js,ts,jsx,tsx,mdx}",
    "./components/**/*.{js,ts,jsx,tsx,mdx}",
    "./app/**/*.{js,ts,jsx,tsx,mdx}",
  ],
  theme: {
    extend: {
      colors: {
        // From specification 8.1
        primary: {
          DEFAULT: "#0B5FFF",
          dark: "#0747A6",
        },
        background: {
          dark: "#0F172A",
        },
        text: {
          primary: "#0F172A",
          secondary: "#475569",
        },
        success: "#059669",
        danger: "#DC2626",
        warning: "#D97706",
        surface: {
          DEFAULT: "#F1F5F9",
          white: "#FFFFFF",
        },
      },
      animation: {
        "fade-in": "fadeIn 0.2s ease-in-out",
        "scale-in": "scaleIn 0.15s ease-out",
      },
      keyframes: {
        fadeIn: {
          "0%": { opacity: "0" },
          "100%": { opacity: "1" },
        },
        scaleIn: {
          "0%": { transform: "scale(0.95)", opacity: "0" },
          "100%": { transform: "scale(1)", opacity: "1" },
        },
      },
    },
  },
  plugins: [],
};

export default config;
