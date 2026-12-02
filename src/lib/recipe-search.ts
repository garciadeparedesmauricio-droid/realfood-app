import type { Database, Enums } from "@/types/database";

export type SearchRecipesArgs = Database["public"]["Functions"]["search_recipes"]["Args"];
export type SearchRecipeRow = Database["public"]["Functions"]["search_recipes"]["Returns"][number];

export const PAGE_SIZE = 12;

export const SORT_OPTIONS = {
  relevance: "Más relevantes",
  newest: "Más nuevas",
  quickest: "Más rápidas",
  cheapest: "Más baratas",
  protein: "Más proteína",
  lightest: "Menos calorías",
} as const;
export type SortOption = keyof typeof SORT_OPTIONS;

export const TIME_OPTIONS = [15, 30, 45, 60] as const;
export const KCAL_OPTIONS = [300, 450, 600, 800] as const;
export const PROTEIN_OPTIONS = [15, 25, 35] as const;
export const COST_OPTIONS = [1, 2, 3, 5] as const;

const MEAL_TYPES = ["breakfast", "lunch", "snack", "dinner"] as const;
const LEVELS = ["real_food", "acceptable_processed", "ultra_processed"] as const;
const CODE_RE = /^[a-z_]{2,40}$/;

/** Filtros del buscador tal y como viven en la URL (/recetas?q=...&dieta=vegan). */
export type RecipeFilters = {
  q: string;
  momento: Enums<"meal_type"> | null;
  tiempo: number | null;
  kcal: number | null;
  proteina: number | null;
  coste: number | null;
  semaforo: Enums<"processing_level">[];
  dieta: string[];
  sin: string[];
  equipo: string[];
  favoritas: boolean;
  perfil: boolean;
  orden: SortOption;
  pagina: number;
};

type RawParams = Record<string, string | string[] | undefined>;

function all(params: RawParams, key: string): string[] {
  const value = params[key];
  if (value == null) return [];
  return (Array.isArray(value) ? value : [value]).flatMap((v) => v.split(",")).filter(Boolean);
}

function first(params: RawParams, key: string): string | null {
  return all(params, key)[0] ?? null;
}

function positive(value: string | null, max: number): number | null {
  if (!value) return null;
  const n = Number(value.replace(",", "."));
  return Number.isFinite(n) && n > 0 ? Math.min(n, max) : null;
}

function codes(params: RawParams, key: string): string[] {
  return [...new Set(all(params, key).filter((c) => CODE_RE.test(c)))].slice(0, 20);
}

export function parseRecipeFilters(params: RawParams): RecipeFilters {
  const momento = first(params, "momento");
  const orden = first(params, "orden");
  const pagina = Math.floor(positive(first(params, "pagina"), 1000) ?? 1);

  return {
    q: (first(params, "q") ?? "").trim().slice(0, 100),
    momento: MEAL_TYPES.includes(momento as never) ? (momento as Enums<"meal_type">) : null,
    tiempo: positive(first(params, "tiempo"), 1440),
    kcal: positive(first(params, "kcal"), 5000),
    proteina: positive(first(params, "proteina"), 500),
    coste: positive(first(params, "coste"), 100),
    semaforo: all(params, "semaforo").filter((l): l is Enums<"processing_level"> =>
      LEVELS.includes(l as never),
    ),
    dieta: codes(params, "dieta"),
    sin: codes(params, "sin"),
    equipo: codes(params, "equipo"),
    favoritas: first(params, "favoritas") === "1",
    perfil: first(params, "perfil") === "1",
    orden: orden && orden in SORT_OPTIONS ? (orden as SortOption) : "relevance",
    pagina,
  };
}

export function toSearchArgs(f: RecipeFilters): SearchRecipesArgs {
  return {
    p_query: f.q || null,
    p_meal_type: f.momento,
    p_max_minutes: f.tiempo,
    p_max_kcal: f.kcal,
    p_min_protein: f.proteina,
    p_max_cost: f.coste,
    p_processing_levels: f.semaforo.length ? f.semaforo : null,
    p_diets: f.dieta.length ? f.dieta : null,
    p_exclude_allergens: f.sin.length ? f.sin : null,
    p_equipment: f.equipo.length ? f.equipo : null,
    p_only_favorites: f.favoritas,
    p_apply_profile: f.perfil,
    p_sort: f.orden,
    p_limit: PAGE_SIZE,
    p_offset: (f.pagina - 1) * PAGE_SIZE,
  };
}

/** Construye la URL de /recetas con los filtros dados (sin los vacíos). */
export function recipeSearchHref(f: Partial<RecipeFilters>): string {
  const sp = new URLSearchParams();
  if (f.q) sp.set("q", f.q);
  if (f.momento) sp.set("momento", f.momento);
  if (f.tiempo) sp.set("tiempo", String(f.tiempo));
  if (f.kcal) sp.set("kcal", String(f.kcal));
  if (f.proteina) sp.set("proteina", String(f.proteina));
  if (f.coste) sp.set("coste", String(f.coste));
  f.semaforo?.forEach((v) => sp.append("semaforo", v));
  f.dieta?.forEach((v) => sp.append("dieta", v));
  f.sin?.forEach((v) => sp.append("sin", v));
  f.equipo?.forEach((v) => sp.append("equipo", v));
  if (f.favoritas) sp.set("favoritas", "1");
  if (f.perfil) sp.set("perfil", "1");
  if (f.orden && f.orden !== "relevance") sp.set("orden", f.orden);
  if (f.pagina && f.pagina > 1) sp.set("pagina", String(f.pagina));
  const qs = sp.toString();
  return qs ? `/recetas?${qs}` : "/recetas";
}

/** Filtros activos dentro del panel plegable (dieta, perfil y favoritas van fuera). */
export function countActiveFilters(f: RecipeFilters): number {
  return (
    (f.momento ? 1 : 0) +
    (f.tiempo ? 1 : 0) +
    (f.kcal ? 1 : 0) +
    (f.proteina ? 1 : 0) +
    (f.coste ? 1 : 0) +
    f.semaforo.length +
    f.sin.length +
    f.equipo.length
  );
}
