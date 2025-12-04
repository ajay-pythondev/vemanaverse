export type QuoteCategory = {
  slug: string;
  title: string;
  description: string;
  theme: 'devotional' | 'philosophical' | 'life' | 'cultural';
  deity?: string;
};

export const FEATURED_CATEGORIES: QuoteCategory[] = [
  {
    slug: 'shiva',
    title: 'Lord Shiva',
    description: 'Ascend into meditative stillness, grace, and cosmic rhythm.',
    theme: 'devotional',
    deity: 'Shiva'
  },
  {
    slug: 'love',
    title: 'Love',
    description: 'Verses of affection, compassion, and soul-deep connections.',
    theme: 'life'
  },
  {
    slug: 'truth',
    title: 'Truth',
    description: 'Wisdom for seekers walking the path of authenticity.',
    theme: 'philosophical'
  },
  {
    slug: 'krishna',
    title: 'Lord Krishna',
    description: 'Playful melodies of dharma, devotion, and divine love.',
    theme: 'devotional',
    deity: 'Krishna'
  }
];

export const LANGUAGE_OPTIONS = [
  { value: 'en', label: 'English' },
  { value: 'te', label: 'తెలుగు' }
];

