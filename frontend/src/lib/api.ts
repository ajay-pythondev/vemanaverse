const API_BASE = process.env.NEXT_PUBLIC_API_URL ?? 'http://localhost:8000/api/v1';

export type Quote = {
  id: string;
  text: string;
  author?: string;
  category: string;
  language: 'en' | 'te';
  imageUrl?: string;
  createdAt: string;
};

export async function fetchFeaturedQuote(): Promise<Quote | null> {
  try {
    const response = await fetch(`${API_BASE}/quotes/featured`, { next: { revalidate: 60 } });
    if (!response.ok) return null;
    return (await response.json()) as Quote;
  } catch (error) {
    if (process.env.NODE_ENV !== 'production') {
      console.warn('Failed to reach featured quote endpoint:', (error as Error).message);
    }
    return null;
  }
}

export async function fetchQuotes(params: { category?: string; language?: string } = {}): Promise<Quote[]> {
  const query = new URLSearchParams(params as Record<string, string>).toString();
  const url = query ? `${API_BASE}/quotes?${query}` : `${API_BASE}/quotes`;
  const response = await fetch(url, { cache: 'no-store' });
  if (!response.ok) throw new Error('Failed to load quotes');
  return (await response.json()) as Quote[];
}

export async function generateCustomQuote(payload: {
  prompt: string;
  deity?: string;
  tone?: string;
  language?: string;
}): Promise<Quote> {
  const response = await fetch(`${API_BASE}/generate/custom`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload)
  });

  if (!response.ok) {
    const message = await response.text();
    throw new Error(message || 'Failed to generate quote');
  }

  return (await response.json()) as Quote;
}

