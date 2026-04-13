/** @type {import('tailwindcss').Config} */
export default {
  darkMode: ["class"],
  content: ["./index.html", "./src/**/*.{js,jsx}"],
  theme: {
    extend: {
      fontFamily: {
        sans: ["Space Grotesk", "sans-serif"],
        heading: ["Syne", "sans-serif"],
      },
      colors: {
        border: "hsl(160 22% 84%)",
        input: "hsl(160 22% 84%)",
        ring: "hsl(170 68% 34%)",
        background: "hsl(120 30% 97%)",
        foreground: "hsl(158 45% 10%)",
        primary: {
          DEFAULT: "hsl(170 68% 34%)",
          foreground: "hsl(0 0% 100%)",
        },
        muted: {
          DEFAULT: "hsl(150 20% 94%)",
          foreground: "hsl(158 28% 30%)",
        },
      },
      borderRadius: {
        lg: "0.75rem",
        md: "0.625rem",
        sm: "0.5rem",
      },
    },
  },
  plugins: [],
};
