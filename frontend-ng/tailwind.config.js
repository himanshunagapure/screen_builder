/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    './src/**/*.{html,ts}',
  ],
  theme: {
    extend: {
      colors: {
        primary: '#2563EB',
        accent: '#14B8A6',
        background: '#F8FAFC',
      },
      borderRadius: {
        xl: '8px',
      },
      boxShadow: {
        soft: '0 1px 2px rgba(0,0,0,0.04), 0 4px 10px rgba(0,0,0,0.06)'
      }
    },
  },
  plugins: [],
}

