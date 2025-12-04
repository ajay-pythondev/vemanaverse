"use client";

import { LANGUAGE_OPTIONS } from '@/lib/constants';
import { useState } from 'react';

type Props = {
  onChange?: (value: string) => void;
};

export function LanguageToggle({ onChange }: Props) {
  const [value, setValue] = useState('en');

  const handleChange = (lang: string) => {
    setValue(lang);
    onChange?.(lang);
  };

  return (
    <div className="inline-flex gap-2 rounded-full bg-white/70 p-1 shadow-md shadow-slate-200/60 backdrop-blur">
      {LANGUAGE_OPTIONS.map((option) => (
        <button
          key={option.value}
          type="button"
          onClick={() => handleChange(option.value)}
          className={`rounded-full px-4 py-1.5 text-sm font-medium transition ${
            option.value === value
              ? 'bg-slate-900 text-white'
              : 'text-slate-600 hover:bg-white'
          }`}
        >
          {option.label}
        </button>
      ))}
    </div>
  );
}

