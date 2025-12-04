"use client";

import { motion } from "framer-motion";
import { LanguageToggle } from "@/components/LanguageToggle";

export function HeroSection() {
  return (
    <motion.section
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.6 }}
      className="flex h-full flex-col justify-between rounded-3xl bg-white/80 p-10 shadow-xl shadow-blossom-100/40 backdrop-blur"
    >
      <div>
        <LanguageToggle />
        <h1 className="mt-8 max-w-xl text-5xl font-semibold leading-[1.1] text-slate-900">
          Daily wisdom woven from devotion, philosophy, and imagination.
        </h1>
        <p className="mt-6 max-w-lg text-base leading-7 text-slate-600">
          VemanaVerse curates AI-born slokas, quotes, and mantras across cultures, while empowering you to craft your own
          voice of devotion.
        </p>
      </div>
    </motion.section>
  );
}

