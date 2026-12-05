import type { Metadata } from "next";
import Link from "next/link";
import { ChevronLeft, ChevronRight, X } from "lucide-react";

import { RecipeCard } from "@/components/recipe-card";
import { RecipeFilters } from "@/components/recipe-filters";
import { buttonVariants } from "@/components/ui/button";
import { MEAL_TYPE, PROCESSING_LEVEL } from "@/lib/labels";
import {
  PAGE_SIZE,
  countActiveFilters,
  parseRecipeFilters,
  recipeSearchHref,
  toSearchArgs,
  type RecipeFilters as Filters,
} from "@/lib/recipe-search";
import { createClient, getCurrentUserId } from "@/lib/supabase/server";
import { cn, formatEuro } from "@/lib/utils";

export const metadata: Metadata = {
  title: "Buscar recetas",
  description:
    "Encuentra recetas de comida real por ingrediente, tiempo, calorías, coste, alérgenos y dieta: mediterránea, keto, paleo, vegana, sin gluten…",
};

type PageProps = { searchParams: Promise<Record<string, string | string[] | undefined>> };

type Option = { code: string; name_es: string };

/** Filtros activos como etiquetas que se pueden quitar de una en una. */
function activeChips(f: Filters, names: Map<string, string>) {
  const chips: { label: string; href: string }[] = [];
  const without = (patch: Partial<Filters>) => recipeSearchHref({ ...f, ...patch, pagina: 1 });

  if (f.momento) chips.push({ label: MEAL_TYPE[f.momento], href: without({ momento: null }) });
  if (f.tiempo) chips.push({ label: `Hasta ${f.tiempo} min`, href: without({ tiempo: null }) });
  if (f.kcal) chips.push({ label: `Hasta ${f.kcal} kcal`, href: without({ kcal: null }) });
  if (f.proteina) chips.push({ label: `≥ ${f.proteina} g proteína`, href: without({ proteina: null }) });
  if (f.coste) chips.push({ label: `Hasta ${formatEuro(f.coste)}`, href: without({ coste: null }) });
  f.semaforo.forEach((l) =>
    chips.push({ label: PROCESSING_LEVEL[l].label, href: without({ semaforo: f.semaforo.filter((x) => x !== l) }) }),
  );
  f.dieta.forEach((d) =>
    chips.push({ label: names.get(`diet:${d}`) ?? d, href: without({ dieta: f.dieta.filter((x) => x !== d) }) }),
  );
  f.sin.forEach((a) =>
    chips.push({
      label: `Sin ${(names.get(`allergen:${a}`) ?? a).toLowerCase()}`,
      href: without({ sin: f.sin.filter((x) => x !== a) }),
    }),
  );
  f.equipo.forEach((e) =>
    chips.push({ label: names.get(`equipment:${e}`) ?? e, href: without({ equipo: f.equipo.filter((x) => x !== e) }) }),
  );
  if (f.perfil) chips.push({ label: "Según mi perfil", href: without({ perfil: false }) });
  if (f.favoritas) chips.push({ label: "Mis favoritas", href: without({ favoritas: false }) });
  return chips;
}

export default async function RecipesSearchPage({ searchParams }: PageProps) {
  const filters = parseRecipeFilters(await searchParams);
  const supabase = await createClient();

  const [userId, results, diets, allergens, equipment] = await Promise.all([
    getCurrentUserId(),
    supabase.rpc("search_recipes", toSearchArgs(filters)),
    supabase.from("diets").select("code, name_es, description_es").order("sort_order"),
    supabase.from("allergens").select("code, name_es").order("sort_order"),
    supabase.from("kitchen_equipment").select("code, name_es").order("sort_order"),
  ]);

  const isLoggedIn = Boolean(userId);
  const recipes = results.data ?? [];
  const total = recipes[0]?.total_count ?? 0;
  const totalPages = Math.max(1, Math.ceil(total / PAGE_SIZE));
  const activeCount = countActiveFilters(filters);

  const names = new Map<string, string>();
  diets.data?.forEach((d) => names.set(`diet:${d.code}`, d.name_es));
  (allergens.data as Option[] | null)?.forEach((a) => names.set(`allergen:${a.code}`, a.name_es));
  (equipment.data as Option[] | null)?.forEach((e) => names.set(`equipment:${e.code}`, e.name_es));
  const chips = activeChips(filters, names);

  // El formulario se vuelve a montar cuando cambian los filtros desde fuera
  // (quitar una etiqueta), pero no mientras se escribe en el buscador.
  const formKey = recipeSearchHref({ ...filters, q: "", pagina: 1 });

  return (
    <div className="space-y-6">
      <section className="space-y-1">
        <h1 className="text-2xl font-bold tracking-tight">Buscar recetas</h1>
        <p className="text-muted-foreground">
          Filtra por dieta (mediterránea, keto, paleo, vegana…), ingrediente, tiempo, calorías, coste o alérgenos.
        </p>
      </section>

      <RecipeFilters
        key={formKey}
        filters={filters}
        activeCount={activeCount}
        diets={diets.data ?? []}
        allergens={(allergens.data as Option[] | null) ?? []}
        equipment={(equipment.data as Option[] | null) ?? []}
        isLoggedIn={isLoggedIn}
      />

      {chips.length > 0 && (
        <div className="flex flex-wrap items-center gap-2">
          {chips.map((c) => (
            <Link
              key={c.label}
              href={c.href}
              scroll={false}
              className="inline-flex items-center gap-1 rounded-full bg-secondary px-3 py-1 text-xs font-medium text-secondary-foreground hover:bg-secondary/80"
            >
              {c.label}
              <X className="size-3" aria-label="Quitar filtro" />
            </Link>
          ))}
          <Link
            href={recipeSearchHref({ q: filters.q, orden: filters.orden })}
            scroll={false}
            className="text-xs text-muted-foreground underline underline-offset-4 hover:text-foreground"
          >
            Quitar todos
          </Link>
        </div>
      )}

      {results.error ? (
        <p className="rounded-md border border-destructive/40 bg-destructive/10 p-4 text-sm">
          No hemos podido hacer la búsqueda. Inténtalo de nuevo en unos segundos.
        </p>
      ) : recipes.length === 0 ? (
        <div className="rounded-lg border border-dashed p-8 text-center">
          <p className="font-medium">No hay recetas con estos filtros.</p>
          <p className="mt-1 text-sm text-muted-foreground">
            Prueba con otra palabra o quita algún filtro.
          </p>
        </div>
      ) : (
        <>
          <p className="text-sm text-muted-foreground" aria-live="polite">
            {total === 1 ? "1 receta" : `${total} recetas`}
          </p>
          <ul className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
            {recipes.map((recipe, i) => (
              <li key={recipe.id}>
                <RecipeCard recipe={recipe} priority={i < 3} />
              </li>
            ))}
          </ul>

          {totalPages > 1 && (
            <nav className="flex items-center justify-center gap-2" aria-label="Paginación">
              <Link
                href={recipeSearchHref({ ...filters, pagina: filters.pagina - 1 })}
                aria-disabled={filters.pagina <= 1}
                className={cn(
                  buttonVariants({ variant: "outline", size: "sm" }),
                  filters.pagina <= 1 && "pointer-events-none opacity-50",
                )}
              >
                <ChevronLeft aria-hidden />
                Anterior
              </Link>
              <span className="text-sm text-muted-foreground">
                Página {filters.pagina} de {totalPages}
              </span>
              <Link
                href={recipeSearchHref({ ...filters, pagina: filters.pagina + 1 })}
                aria-disabled={filters.pagina >= totalPages}
                className={cn(
                  buttonVariants({ variant: "outline", size: "sm" }),
                  filters.pagina >= totalPages && "pointer-events-none opacity-50",
                )}
              >
                Siguiente
                <ChevronRight aria-hidden />
              </Link>
            </nav>
          )}
        </>
      )}
    </div>
  );
}
