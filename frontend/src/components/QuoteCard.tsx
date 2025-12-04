"use client";

import { motion } from 'framer-motion';

type Props = {
  quote: string;
  author?: string;
  category?: string;
};

export function QuoteCard({ quote, author, category }: Props) {
  return (
    <motion.article
      layout
      className="flex h-full flex-col justify-between rounded-3xl border border-white/60 bg-white/80 p-6 shadow-lg shadow-blossom-100/30 backdrop-blur"
    >
      <div>
        <p className="text-sm uppercase tracking-[0.2em] text-slate-500">{category}</p>
        <p className="mt-4 text-lg font-medium leading-8 text-slate-800">{quote}</p>
      </div>
      {author ? (
        <p className="mt-4 text-right text-sm font-semibold text-slate-500">— {author}</p>
      ) : null}
    </motion.article>
  );
}

