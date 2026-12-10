/**
 * Cliente mínimo de Open Food Facts (datos abiertos, licencia ODbL).
 * - Ficha de producto: API v2 de world.openfoodfacts.org.
 * - Alternativas: buscador search.openfoodfacts.org (la búsqueda de la API v2
 *   suele estar desactivada por carga).
 * Las respuestas se cachean 24 h en Vercel para no saturar el servicio.
 */

const USER_AGENT = "PlatoVivoApp/0.1 (https://realfood-app.vercel.app)";
const ONE_DAY = 60 * 60 * 24;

export const BARCODE_RE = /^[0-9]{8,14}$/;

const PRODUCT_FIELDS = [
  "code",
  "product_name",
  "product_name_es",
  "brands",
  "quantity",
  "image_front_url",
  "image_front_small_url",
  "ingredients_text",
  "ingredients_text_es",
  "ingredients_analysis_tags",
  "additives_tags",
  "allergens_tags",
  "categories_tags",
  "nova_group",
  "nutriscore_grade",
  "nutriments",
  "nutrient_levels",
].join(",");

export type OffNutriments = Partial<
  Record<
    | "energy-kcal_100g"
    | "proteins_100g"
    | "fat_100g"
    | "saturated-fat_100g"
    | "carbohydrates_100g"
    | "sugars_100g"
    | "added-sugars_100g"
    | "fiber_100g"
    | "salt_100g",
    number
  >
>;

export type OffProduct = {
  code: string;
  name: string;
  brand: string | null;
  quantity: string | null;
  imageUrl: string | null;
  ingredientsText: string | null;
  analysisTags: string[];
  additiveCodes: string[];
  allergenTags: string[];
  categoriesTags: string[];
  novaGroup: 1 | 2 | 3 | 4 | null;
  nutriscoreGrade: "a" | "b" | "c" | "d" | "e" | null;
  nutriments: OffNutriments;
  nutrientLevels: Partial<Record<"fat" | "saturated-fat" | "sugars" | "salt", "low" | "moderate" | "high">>;
};

type RawProduct = Record<string, unknown>;

function str(value: unknown): string | null {
  return typeof value === "string" && value.trim() ? value.trim() : null;
}

function strArray(value: unknown): string[] {
  return Array.isArray(value) ? value.filter((v): v is string => typeof v === "string") : [];
}

function cleanBrand(value: unknown): string | null {
  // La ficha trae "Hacendado,Mercadona"; el buscador, ["xx:hacendado", "xx:MERCADONA"].
  const list = Array.isArray(value) ? strArray(value) : (str(value)?.split(",") ?? []);
  const first = list.map((b) => b.replace(/^[a-z]{2}:/, "").trim()).find(Boolean);
  if (!first) return null;
  return first === first.toLowerCase() ? first.charAt(0).toUpperCase() + first.slice(1) : first;
}

/** "en:e150d" → "e150d"; descarta variantes como "en:e322i" → "e322". */
export function additiveCode(tag: string): string | null {
  const match = /e(\d{3,4})([a-z]?)/i.exec(tag.replace(/^[a-z]{2}:/, ""));
  if (!match) return null;
  const [, digits, letter] = match;
  // Mantén la letra solo cuando distingue aditivos distintos (e150a-d, e160a-e, e472a-f).
  const keepLetter = ["150", "160", "472"].includes(digits) && letter;
  return `e${digits}${keepLetter ? letter.toLowerCase() : ""}`;
}

function parseProduct(raw: RawProduct, code: string): OffProduct {
  const nova = Number(raw.nova_group);
  const grade = str(raw.nutriscore_grade)?.toLowerCase();
  const additives = [...new Set(strArray(raw.additives_tags ?? raw.additives).map(additiveCode))].filter(
    (c): c is string => Boolean(c),
  );
  const nutriments = (raw.nutriments ?? {}) as Record<string, unknown>;
  const pick = (key: keyof OffNutriments) => {
    const value = Number(nutriments[key]);
    return Number.isFinite(value) && value >= 0 ? value : undefined;
  };

  return {
    code: str(raw.code) ?? code,
    name: str(raw.product_name_es) ?? str(raw.product_name) ?? "Producto sin nombre",
    brand: cleanBrand(raw.brands),
    quantity: str(raw.quantity),
    imageUrl: str(raw.image_front_url) ?? str(raw.image_front_small_url),
    ingredientsText: str(raw.ingredients_text_es) ?? str(raw.ingredients_text),
    analysisTags: strArray(raw.ingredients_analysis_tags),
    additiveCodes: additives,
    allergenTags: strArray(raw.allergens_tags),
    categoriesTags: strArray(raw.categories_tags ?? raw.categories),
    novaGroup: nova >= 1 && nova <= 4 ? (nova as 1 | 2 | 3 | 4) : null,
    nutriscoreGrade: grade && "abcde".includes(grade) && grade.length === 1 ? (grade as OffProduct["nutriscoreGrade"]) : null,
    nutriments: {
      "energy-kcal_100g": pick("energy-kcal_100g"),
      proteins_100g: pick("proteins_100g"),
      fat_100g: pick("fat_100g"),
      "saturated-fat_100g": pick("saturated-fat_100g"),
      carbohydrates_100g: pick("carbohydrates_100g"),
      sugars_100g: pick("sugars_100g"),
      "added-sugars_100g": pick("added-sugars_100g"),
      fiber_100g: pick("fiber_100g"),
      salt_100g: pick("salt_100g"),
    },
    nutrientLevels: (raw.nutrient_levels ?? {}) as OffProduct["nutrientLevels"],
  };
}

export type ProductLookup =
  | { status: "found"; product: OffProduct }
  | { status: "not_found" }
  | { status: "error" };

export async function fetchProduct(barcode: string): Promise<ProductLookup> {
  if (!BARCODE_RE.test(barcode)) return { status: "not_found" };
  try {
    const res = await fetch(
      `https://world.openfoodfacts.org/api/v2/product/${barcode}.json?fields=${PRODUCT_FIELDS}`,
      {
        headers: { "User-Agent": USER_AGENT, Accept: "application/json" },
        next: { revalidate: ONE_DAY },
        signal: AbortSignal.timeout(8000),
      },
    );
    if (res.status === 404) return { status: "not_found" };
    if (!res.ok) return { status: "error" };
    const json = (await res.json()) as { status?: number; product?: RawProduct };
    if (json.status !== 1 || !json.product) return { status: "not_found" };
    return { status: "found", product: parseProduct(json.product, barcode) };
  } catch {
    return { status: "error" };
  }
}

/** Categorías demasiado genéricas para buscar alternativas. */
const GENERIC_CATEGORIES = new Set([
  "en:groceries",
  "en:plant-based-foods-and-beverages",
  "en:plant-based-foods",
  "en:beverages",
  "en:foods",
  "en:snacks",
  "en:sweet-snacks",
  "en:salty-snacks",
  "en:condiments",
  "en:dairies",
  "en:meals",
  "en:breakfasts",
  "en:fruits-and-vegetables-based-foods",
  "en:vegetable-based-foods-and-beverages",
  "en:vegetables-based-foods",
  "en:cereals-and-potatoes",
  "en:cereals-and-their-products",
  "en:meats-and-their-products",
  "en:fermented-foods",
  "en:fermented-milk-products",
  "en:frozen-foods",
  "en:canned-foods",
  "en:desserts",
]);

/** La categoría más concreta (OFF las ordena de general a específica). */
export function specificCategory(tags: string[]): string | null {
  const useful = tags.filter((t) => t.startsWith("en:") && !GENERIC_CATEGORIES.has(t));
  return useful.at(-1) ?? null;
}

const SEARCH_FIELDS = [
  "code",
  "product_name",
  "product_name_es",
  "brands",
  "image_front_small_url",
  "ingredients_text_es",
  "ingredients_text",
  "ingredients_analysis_tags",
  "additives",
  "nova_group",
  "nutriscore_grade",
  "categories",
].join(",");

/** Productos de la misma categoría vendidos en España, ordenados por popularidad. */
export async function searchSameCategory(category: string, excludeCode: string): Promise<OffProduct[]> {
  const q = `categories:"${category.replace(/"/g, "")}" AND countries:"en:spain" AND nova_group:[1 TO 4]`;
  const url = `https://search.openfoodfacts.org/search?q=${encodeURIComponent(q)}&page_size=40&fields=${SEARCH_FIELDS}&sort_by=-unique_scans_n`;
  try {
    const res = await fetch(url, {
      headers: { "User-Agent": USER_AGENT, Accept: "application/json" },
      next: { revalidate: ONE_DAY },
      signal: AbortSignal.timeout(8000),
    });
    if (!res.ok) return [];
    const json = (await res.json()) as { hits?: RawProduct[] };
    return (json.hits ?? [])
      .map((hit) => parseProduct(hit, String(hit.code ?? "")))
      .filter((p) => BARCODE_RE.test(p.code) && p.code !== excludeCode && p.name !== "Producto sin nombre");
  } catch {
    return [];
  }
}
