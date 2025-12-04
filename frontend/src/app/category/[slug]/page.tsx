import { notFound } from 'next/navigation';
import { QuoteCard } from '@/components/QuoteCard';
import { FEATURED_CATEGORIES } from '@/lib/constants';
import { fetchQuotes } from '@/lib/api';

type Props = {
  params: { slug: string };
};

export default async function CategoryPage({ params }: Props) {
  const category = FEATURED_CATEGORIES.find((item) => item.slug === params.slug);

  if (!category) {
    return notFound();
  }

  const quotes = await fetchQuotes({ category: category.slug });

  return (
    <main className="flex flex-1 flex-col gap-10">
      <header className="rounded-3xl bg-white/80 p-10 shadow-xl">
        <p className="text-sm uppercase tracking-[0.3em] text-slate-400">Category</p>
        <h1 className="mt-2 text-4xl font-semibold text-slate-900">{category.title}</h1>
        <p className="mt-4 max-w-2xl text-base leading-7 text-slate-600">{category.description}</p>
      </header>

      <section className="grid gap-6 md:grid-cols-2">
        {quotes.length ? (
          quotes.map((quote) => (
            <QuoteCard key={quote.id} quote={quote.text} author={quote.author} category={quote.category} />
          ))
        ) : (
          <div className="rounded-3xl border border-dashed border-slate-300 p-10 text-center text-slate-500">
            Quotes for this category will blossom soon.
          </div>
        )}
      </section>
    </main>
  );
}

