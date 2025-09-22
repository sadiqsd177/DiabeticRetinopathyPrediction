/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./src/**/*.{js,jsx,ts,tsx}", // scan all your React files
  ],
  theme: {
    extend: {
      colors: {
        primary: '#7e3af2',
        secondary: '#6b7280',
        accent: '#f3f4f6',
      },
      borderRadius: {
        xl: '1rem',
        '2xl': '1.5rem',
        '3xl': '2rem',
      },
      boxShadow: {
        card: '0 10px 15px rgba(0, 0, 0, 0.1)',
      }
    },
  },
  plugins: [],
};
