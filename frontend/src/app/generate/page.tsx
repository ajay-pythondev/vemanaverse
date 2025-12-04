"use client";

import { useState } from 'react';
import { motion } from 'framer-motion';
import { generateCustomQuote } from '@/lib/api';

type FormState = {
  prompt: string;
  deity: string;
  tone: string;
  language: 'en' | 'te';
};

const initialState: FormState = {
  prompt: '',
  deity: 'Shiva',
  tone: 'calm',
  language: 'en'
};

export default function GeneratePage() {
  const [form, setForm] = useState<FormState>(initialState);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [result, setResult] = useState<string | null>(null);

  const handleSubmit = async (event: React.FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    setIsLoading(true);
    setError(null);
    setResult(null);

    try {
      const { prompt, deity, tone, language } = form;
      const response = await generateCustomQuote({ prompt, deity, tone, language });
      setResult(response.text);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Something went wrong');
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <main className="flex flex-1 flex-col gap-10">
      <section className="rounded-3xl bg-white/80 p-10 shadow-xl">
        <h1 className="text-4xl font-semibold text-slate-900">Generate my quote</h1>
        <p className="mt-4 max-w-2xl text-base leading-7 text-slate-600">
        Compose a personalized quote infused with the essence of your chosen deity, emotion, and language. Save it, share it, and add it to your private altar.
        </p>

        <form onSubmit={handleSubmit} className="mt-8 grid gap-6 md:grid-cols-2">
          <label className="flex flex-col gap-2 text-sm text-slate-500">
            Emotion or theme
            <input
              required
              value={form.prompt}
              onChange={(e) => setForm((prev) => ({ ...prev, prompt: e.target.value }))}
              placeholder="E.g. Hope rising after a storm"
              className="rounded-2xl border border-slate-200 bg-white/80 px-4 py-3 text-base text-slate-800 shadow-inner focus:border-slate-400 focus:outline-none"
            />
          </label>

          <label className="flex flex-col gap-2 text-sm text-slate-500">
            Deity or inspiration
            <input
              value={form.deity}
              onChange={(e) => setForm((prev) => ({ ...prev, deity: e.target.value }))}
              placeholder="Shiva, Krishna, Saraswati..."
              className="rounded-2xl border border-slate-200 bg-white/80 px-4 py-3 text-base text-slate-800 shadow-inner focus:border-slate-400 focus:outline-none"
            />
          </label>

          <label className="flex flex-col gap-2 text-sm text-slate-500">
            Tone
            <select
              value={form.tone}
              onChange={(e) => setForm((prev) => ({ ...prev, tone: e.target.value }))}
              className="rounded-2xl border border-slate-200 bg-white/80 px-4 py-3 text-base text-slate-800 shadow-inner focus:border-slate-400 focus:outline-none"
            >
              <option value="calm">Calm</option>
              <option value="motivational">Motivational</option>
              <option value="devotional">Devotional</option>
              <option value="poetic">Poetic</option>
              <option value="fierce">Fierce</option>
            </select>
          </label>

          <label className="flex flex-col gap-2 text-sm text-slate-500">
            Language
            <select
              value={form.language}
              onChange={(e) => setForm((prev) => ({ ...prev, language: e.target.value as 'en' | 'te' }))}
              className="rounded-2xl border border-slate-200 bg-white/80 px-4 py-3 text-base text-slate-800 shadow-inner focus:border-slate-400 focus:outline-none"
            >
              <option value="en">English</option>
              <option value="te">తెలుగు</option>
            </select>
          </label>

          <div className="md:col-span-2">
            <button
              type="submit"
              disabled={isLoading}
              className="inline-flex items-center rounded-full bg-slate-900 px-8 py-3 text-white shadow-lg shadow-slate-500/40 transition hover:scale-105 disabled:cursor-not-allowed disabled:opacity-60"
            >
              {isLoading ? 'Composing...' : 'Generate quote'}
            </button>
          </div>
        </form>

        {error ? <p className="mt-6 text-sm text-rose-600">{error}</p> : null}

        {result ? (
          <motion.div
            initial={{ opacity: 0, y: 16 }}
            animate={{ opacity: 1, y: 0 }}
            className="mt-8 rounded-3xl border border-white/40 bg-white/90 p-8 text-lg leading-8 text-slate-800 shadow-lg"
          >
            {result}
          </motion.div>
        ) : null}
      </section>
    </main>
  );
}

