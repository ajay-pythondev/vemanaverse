import { Suspense } from 'react';
import { CategoryCard } from '@/components/CategoryCard';
import { QuoteCard } from '@/components/QuoteCard';
import { FEATURED_CATEGORIES } from '@/lib/constants';
import { fetchFeaturedQuote } from '@/lib/api';
import { HeroSection } from '@/components/HeroSection';

async function FeaturedQuote() {
  try {
    const quote = await fetchFeaturedQuote();

    if (!quote) {
      return (
        <div className="rounded-3xl border border-white/40 bg-white/80 p-6 shadow-inner">
          <p className="text-sm uppercase tracking-[0.3em] text-slate-400">Daily Mantra</p>
          <p className="mt-4 text-lg leading-8 text-slate-600">
            Whisper your devotion into the dawn. Even a single breath of faith can move the universe.
          </p>
        </div>
      );
    }

    return <QuoteCard quote={quote.text} author={quote.author} category={quote.category} />;
  } catch (error) {
    if (process.env.NODE_ENV !== 'production') {
      console.warn('Rendering fallback featured quote due to error:', (error as Error).message);
    }
    return (
      <div className="rounded-3xl border border-white/40 bg-white/80 p-6 shadow-inner">
        <p className="text-sm uppercase tracking-[0.3em] text-slate-400">Daily Mantra</p>
        <p className="mt-4 text-lg leading-8 text-slate-600">
          Whisper your devotion into the dawn. Even a single breath of faith can move the universe.
        </p>
      </div>
    );
  }
}

export default function HomePage() {
  return (
    <main className="flex flex-1 flex-col gap-16 pb-20">
      <section className="grid gap-10 lg:grid-cols-[1.4fr_1fr]">
        <HeroSection />

        <Suspense fallback={<div className="h-full animate-pulse rounded-3xl bg-white/60" />}>
          <FeaturedQuote />
        </Suspense>
      </section>

      <section>
        <div className="mb-6 flex items-center justify-between">
          <div>
            <p className="text-sm uppercase tracking-[0.3em] text-slate-400">Categories</p>
            <h2 className="mt-2 text-3xl font-semibold text-slate-900">Explore the cosmic library</h2>
          </div>
        </div>
        <div className="grid gap-6 md:grid-cols-2">
          {FEATURED_CATEGORIES.map((category) => (
            <CategoryCard key={category.slug} category={category} />
          ))}
        </div>
      </section>

      <section className="rounded-3xl bg-gradient-to-br from-indigo-100 via-white to-rose-100 p-10 shadow-xl">
        <div className="grid gap-6 md:grid-cols-[1.5fr_1fr] md:items-center">
          <div>
            <h3 className="text-3xl font-semibold text-slate-900">Generate your own verse</h3>
            <p className="mt-4 max-w-xl text-base leading-7 text-slate-600">
              Compose a personalized quote with OpenAI, infused with the energy of your chosen deity, emotion, and
              language. Save, share, and add it to your private altar.
            </p>
          </div>
          <div className="flex justify-start md:justify-end">
            <a
              href="/generate"
              className="inline-flex items-center rounded-full bg-slate-900 px-6 py-3 text-white shadow-lg shadow-slate-500/30 transition hover:scale-105"
            >
              Start creating →
            </a>
          </div>
        </div>
      </section>
    </main>
  );
}

