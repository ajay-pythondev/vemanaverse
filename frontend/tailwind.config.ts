import type { Config } from 'tailwindcss';

const config: Config = {
  content: [
    './src/app/**/*.{ts,tsx}',
    './src/components/**/*.{ts,tsx}',
    './src/lib/**/*.{ts,tsx}',
    './src/styles/**/*.{ts,tsx}'
  ],
  theme: {
    extend: {
      colors: {
        blossom: {
          50: '#fdf2fb',
          100: '#fbe6f7',
          200: '#f4c6eb',
          300: '#eba4de',
          400: '#d46cc6',
          500: '#b943ab',
          600: '#9e2b8f',
          700: '#862179',
          800: '#6d1b62',
          900: '#4c1243'
        }
      },
      backgroundImage: {
        aurora: 'radial-gradient(circle at 20% 20%, #fbe6f7 0, rgba(255,255,255,0) 70%), radial-gradient(circle at 80% 20%, #dbeafe 0, rgba(255,255,255,0) 60%), radial-gradient(circle at 50% 80%, #fef3c7 0, rgba(255,255,255,0) 70%)'
      }
    }
  },
  plugins: []
};

export default config;

