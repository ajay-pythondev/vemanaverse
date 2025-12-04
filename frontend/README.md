# VemanaVerse Frontend

Next.js 14 (App Router) experience for exploring and generating devotional quotes.

## Setup

```bash
cd frontend
npm install
npm run dev
```

Create `frontend/.env.local` and configure:

```
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
```

## Pages

- `/` – Landing page with featured quote and category grid.
- `/quotes` – Explorer with infinite-ready layout for browsing quotes.
- `/generate` – Client-side custom quote generation form.
- `/category/[slug]` – Dynamic category detail with curated quotes.

## Design System

- TailwindCSS for utility-first styling with a pastel spiritual palette.
- Framer Motion for subtle interactions.
- Component library in `src/components` ready for expansion (share buttons, galleries, etc.).

