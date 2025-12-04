import Link from 'next/link';

export function AppHeader() {
  return (
    <header className="mb-12 flex flex-wrap items-center justify-between gap-6">
      <Link href="/" className="group flex items-center gap-3">
        <div className="flex h-12 w-12 items-center justify-center rounded-2xl bg-gradient-to-br from-blossom-300 to-indigo-200 text-lg font-bold text-white shadow-lg shadow-blossom-200/50">
          VV
        </div>
        <div>
          <p className="text-sm uppercase tracking-[0.3em] text-slate-500">VemanaVerse</p>
          <p className="text-lg font-semibold text-slate-900">Quotes. Devotion. Infinite Creativity.</p>
        </div>
      </Link>
      <nav className="flex items-center gap-4 text-sm font-medium text-slate-600">
        <Link href="/quotes" className="rounded-full bg-white/70 px-4 py-2 shadow hover:bg-white">
          Quote Explorer
        </Link>
        <Link href="/generate" className="rounded-full bg-slate-900 px-4 py-2 text-white shadow-lg">
          Generate Quote
        </Link>
      </nav>
    </header>
  );
}

