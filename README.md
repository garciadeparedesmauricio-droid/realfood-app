# Realfood App

App de recetas de comida real, planificación nutricional semanal y lista de la compra inteligente.

- **Frontend:** Next.js (App Router), React, TypeScript, Tailwind CSS y shadcn/ui. Mobile-first / PWA.
- **Backend:** Supabase (PostgreSQL, Auth, Storage, Edge Functions).
- **Despliegue:** Vercel.

## Estructura

- `supabase/migrations/`: esquema de base de datos, RLS y triggers.
- `supabase/seed.sql`: datos de referencia y recetas de ejemplo.
- `supabase/tests/`: pruebas de humo de RLS sobre un Postgres local.
- `docs/`: documentación por fases.

Ver [docs/fase-1-modelo-de-datos.md](docs/fase-1-modelo-de-datos.md).
