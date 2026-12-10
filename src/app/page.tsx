import Link from "next/link";
import { Camera, ChevronRight, CookingPot, ScanBarcode, Search } from "lucide-react";

import { RecipeCard } from "@/components/recipe-card";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { createClient } from "@/lib/supabase/server";

export const revalidate = 60;

export default async function HomePage() {
  const supabase = await createClient();
  const { data: recipes, error } = await supabase
    .from("recipes")
    .select(
      "slug, title, description, image_path, total_minutes, servings, kcal_per_serving, protein_per_serving, carbs_per_serving, fat_per_serving, cost_per_serving, processing_level",
    )
    .eq("status", "published")
    .eq("is_public", true)
    .order("published_at", { ascending: false })
    .limit(24);

  return (
    <div className="space-y-6">
      <section className="space-y-1">
        <h1 className="text-2xl font-bold tracking-tight">
          Recetas de comida real
        </h1>
        <p className="text-muted-foreground">
          Platos sencillos con materia prima, AOVE y cero azúcares añadidos.
          Macros y coste por ración calculados al momento.
        </p>
      </section>

      <form action="/recetas" method="get" role="search" className="flex gap-2">
        <div className="relative flex-1">
          <Search
            className="pointer-events-none absolute left-3 top-1/2 size-4 -translate-y-1/2 text-muted-foreground"
            aria-hidden
          />
          <Input
            type="search"
            name="q"
            placeholder="¿Qué te apetece? Garbanzos, salmón, avena…"
            aria-label="Buscar recetas"
            className="pl-9"
          />
        </div>
        <Button type="submit">Buscar</Button>
      </form>

      <Link
        href="/recetas-de-la-abuela"
        className="flex items-center gap-3 rounded-xl border border-primary/30 bg-primary/5 p-4 transition-colors hover:bg-primary/10"
      >
        <span className="flex size-10 shrink-0 items-center justify-center rounded-full bg-primary text-primary-foreground">
          <CookingPot className="size-5" aria-hidden />
        </span>
        <span className="flex-1">
          <span className="block font-medium">Recetas de la abuela</span>
          <span className="block text-sm text-muted-foreground">
            Los platos tradicionales de cada comunidad: fabada, marmitako, papas arrugadas… en versión comida real.
          </span>
        </span>
        <ChevronRight className="size-4 text-muted-foreground" aria-hidden />
      </Link>

      <Link
        href="/receta-con-fotos"
        className="flex items-center gap-3 rounded-xl border border-primary/30 bg-primary/5 p-4 transition-colors hover:bg-primary/10"
      >
        <span className="flex size-10 shrink-0 items-center justify-center rounded-full bg-primary text-primary-foreground">
          <Camera className="size-5" aria-hidden />
        </span>
        <span className="flex-1">
          <span className="block font-medium">¿No sabes qué cocinar?</span>
          <span className="block text-sm text-muted-foreground">
            Haz 3 fotos de tu nevera y te proponemos una receta con lo que tienes.
          </span>
        </span>
        <ChevronRight className="size-4 text-muted-foreground" aria-hidden />
      </Link>

      <Link
        href="/escaner"
        className="flex items-center gap-3 rounded-xl border border-primary/30 bg-primary/5 p-4 transition-colors hover:bg-primary/10"
      >
        <span className="flex size-10 shrink-0 items-center justify-center rounded-full bg-primary text-primary-foreground">
          <ScanBarcode className="size-5" aria-hidden />
        </span>
        <span className="flex-1">
          <span className="block font-medium">Escanea lo que compras</span>
          <span className="block text-sm text-muted-foreground">
            Apunta al código de barras y te decimos si es comida real, qué aditivos lleva y qué alternativa es mejor.
          </span>
        </span>
        <ChevronRight className="size-4 text-muted-foreground" aria-hidden />
      </Link>

      <div className="flex items-baseline justify-between">
        <h2 className="text-lg font-semibold">Últimas recetas</h2>
        <Link
          href="/recetas"
          className="text-sm text-primary underline-offset-4 hover:underline"
        >
          Ver todas y filtrar
        </Link>
      </div>

      {error ? (
        <p className="rounded-md border border-destructive/40 bg-destructive/10 p-4 text-sm">
          No hemos podido cargar las recetas. Inténtalo de nuevo en unos
          segundos.
        </p>
      ) : recipes && recipes.length > 0 ? (
        <ul className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {recipes.map((recipe, i) => (
            <li key={recipe.slug}>
              <RecipeCard recipe={recipe} priority={i < 3} />
            </li>
          ))}
        </ul>
      ) : (
        <p className="text-muted-foreground">
          Todavía no hay recetas publicadas.
        </p>
      )}
    </div>
  );
}
