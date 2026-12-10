import type { Metadata } from "next";
import Link from "next/link";

import { RecipeCard, type RecipeCardData } from "@/components/recipe-card";
import { createClient } from "@/lib/supabase/server";
import { cn } from "@/lib/utils";

export const revalidate = 300;

export const metadata: Metadata = {
  title: "Recetas de la abuela por región",
  description: "Platos tradicionales de cada comunidad autónoma en versión de comida real.",
};

type SearchParams = Promise<{ region?: string }>;

type RegionalRecipe = RecipeCardData & { region_code: string | null };

export default async function GrandmaRecipesPage({ searchParams }: { searchParams: SearchParams }) {
  const { region } = await searchParams;
  const supabase = await createClient();

  const [{ data: regions }, { data: recipes, error }] = await Promise.all([
    supabase.from("regions").select("code, name_es, sort_order").order("sort_order"),
    supabase
      .from("recipes")
      .select(
        "slug, title, description, image_path, total_minutes, servings, kcal_per_serving, protein_per_serving, carbs_per_serving, fat_per_serving, cost_per_serving, processing_level, region_code",
      )
      .not("region_code", "is", null)
      .eq("status", "published")
      .eq("is_public", true)
      .order("title"),
  ]);

  const all = (recipes ?? []) as RegionalRecipe[];
  const counts = new Map<string, number>();
  for (const r of all) if (r.region_code) counts.set(r.region_code, (counts.get(r.region_code) ?? 0) + 1);

  // Solo las regiones que ya tienen alguna receta.
  const withRecipes = (regions ?? []).filter((r) => counts.has(r.code));
  const selected = withRecipes.find((r) => r.code === region) ?? null;
  const groups = (selected ? [selected] : withRecipes)
    .map((r) => ({ region: r, recipes: all.filter((x) => x.region_code === r.code) }))
    .filter((g) => g.recipes.length > 0);

  const chip = (active: boolean) =>
    cn(
      "shrink-0 rounded-full border px-3 py-1 text-sm transition-colors",
      active ? "border-primary bg-primary text-primary-foreground" : "hover:bg-muted",
    );

  return (
    <div className="space-y-6">
      <section className="space-y-1">
        <h1 className="text-2xl font-bold tracking-tight">Recetas de la abuela</h1>
        <p className="text-muted-foreground">
          Los platos de toda la vida de cada comunidad, hechos con AOVE, materia prima y sin azúcares añadidos.
        </p>
      </section>

      <nav aria-label="Filtrar por región" className="-mx-4 flex gap-2 overflow-x-auto px-4 pb-1 sm:flex-wrap">
        <Link href="/recetas-de-la-abuela" className={chip(!selected)} aria-current={!selected ? "page" : undefined}>
          Todas
        </Link>
        {withRecipes.map((r) => (
          <Link
            key={r.code}
            href={`/recetas-de-la-abuela?region=${r.code}`}
            className={chip(selected?.code === r.code)}
            aria-current={selected?.code === r.code ? "page" : undefined}
          >
            {r.name_es} <span className="opacity-70">({counts.get(r.code)})</span>
          </Link>
        ))}
      </nav>

      {error ? (
        <p className="rounded-md border border-destructive/40 bg-destructive/10 p-4 text-sm">
          No hemos podido cargar las recetas. Inténtalo de nuevo en unos segundos.
        </p>
      ) : groups.length === 0 ? (
        <p className="text-muted-foreground">Todavía no hay recetas regionales publicadas.</p>
      ) : (
        groups.map(({ region: r, recipes: list }, gi) => (
          <section key={r.code} className="space-y-3" aria-labelledby={`region-${r.code}`}>
            <h2 id={`region-${r.code}`} className="text-lg font-semibold">
              {r.name_es}
            </h2>
            <ul className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
              {list.map((recipe, i) => (
                <li key={recipe.slug}>
                  <RecipeCard recipe={recipe} priority={gi === 0 && i < 3} />
                </li>
              ))}
            </ul>
          </section>
        ))
      )}
    </div>
  );
}
