/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  darkMode: 'class',
  theme: {
    extend: {
      fontFamily: {
        sans: ['"Plus Jakarta Sans"', 'Manrope', 'system-ui', '-apple-system', 'BlinkMacSystemFont', '"Segoe UI"', 'sans-serif'],
      },
      colors: {
        pulsecare: {
          50: '#edf7f4',
          100: '#d7efe8',
          500: '#14b8a6',
          600: '#0d7a70',
          700: '#0a665d',
          800: '#115e59',
          900: '#103f3b',
        },
        coral: {
          50: '#fff4f2',
          100: '#ffe4df',
          500: '#f46a5c',
          600: '#e35749',
          700: '#b83c30',
        },
      }
    },
  },
  plugins: [],
}
