"use client";

import Link from 'next/link';
import { motion } from 'framer-motion';
import type { QuoteCategory } from '@/lib/constants';

type Props = {
  category: QuoteCategory;
};

const themeStyles: Record<QuoteCategory['theme'], string> = {
  devotional: 'from-blossom-200 to-blossom-400 text-purple-900',
  philosophical: 'from-blue-100 to-indigo-200 text-indigo-900',
  life: 'from-emerald-100 to-emerald-300 text-emerald-900',
  cultural: 'from-amber-100 to-orange-200 text-amber-900'
};

export function CategoryCard({ category }: Props) {
  return (
    <motion.div
      whileHover={{ y: -6 }}
      transition={{ type: 'spring', stiffness: 300, damping: 20 }}
      className="h-full"
    >
      <Link
        href={`/category/${category.slug}`}
        className={`flex h-full flex-col justify-between rounded-3xl bg-gradient-to-br p-6 shadow-lg shadow-blossom-100/50 transition` +
          ` ${themeStyles[category.theme]}`}
      >
        <div>
          <p className="uppercase tracking-wide text-sm font-semibold opacity-70">
            {category.theme}
          </p>
          <h3 className="mt-2 text-2xl font-bold">{category.title}</h3>
          <p className="mt-4 text-sm leading-6 opacity-80">{category.description}</p>
        </div>
        <span className="mt-6 inline-flex items-center text-sm font-semibold">
          Explore →
        </span>
      </Link>
    </motion.div>
  );
}

