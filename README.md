# Plato Vivo App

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

## Puesta en marcha

```bash
cp .env.example .env.local   # rellena la clave publicable de Supabase
npm install
npm run dev                  # http://localhost:3000
```

Otros comandos: `npm run build`, `npm run lint`, `npm run typecheck` y `npm run db:types` (regenera `src/types/database.ts`; requiere la CLI de Supabase con sesión iniciada).

En Supabase > Authentication > URL Configuration, añade `https://<tu-dominio>/auth/confirm` como URL de redirección.
