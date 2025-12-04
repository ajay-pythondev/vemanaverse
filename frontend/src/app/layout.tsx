import type { Metadata } from 'next';
import './globals.css';
import { AppHeader } from '@/components/AppHeader';

export const metadata: Metadata = {
  title: 'VemanaVerse.io',
  description:
    'Generative quotes and wisdom inspired by devotion, philosophy, and culture. Crafted with AI for daily inspiration.'
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body className="min-h-screen bg-aurora text-slate-800 antialiased">
        <div className="mx-auto flex min-h-screen w-full max-w-6xl flex-col px-6 py-10">
          <AppHeader />
          {children}
        </div>
      </body>
    </html>
  );
}

