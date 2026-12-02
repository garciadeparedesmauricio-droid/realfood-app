import type { Enums } from "@/types/database";

import type { OffProduct } from "./open-food-facts";

/**
 * Valoración propia de un producto envasado (0-100) y semáforo de comida real.
 *
 * Reparto de la nota:
 *  - Calidad nutricional (Nutri-Score) ......... hasta 50 puntos
 *  - Grado de procesamiento (semáforo) ......... hasta 30 puntos
 *  - Aditivos .................................. hasta 20 puntos
 * Un ultraprocesado o un aditivo de riesgo alto limitan la nota a 49.
 */

export type AdditiveRisk = Enums<"additive_risk">;
export type AdditiveInfo = { code: string; name_es: string; risk: AdditiveRisk; note_es: string | null };
export type ProcessingLevel = Enums<"processing_level">;

export type IngredientFlag = {
  key: string;
  label: string;
  detail: string;
  severity: "major" | "minor";
  matches: string[];
};

export type Point = { label: string; detail?: string };

export type ProductRating = {
  score: number;
  band: RatingBand;
  processingLevel: ProcessingLevel | null;
  reason: string;
  flags: IngredientFlag[];
  additives: (AdditiveInfo & { known: boolean })[];
  positives: Point[];
  negatives: Point[];
  missingData: string[];
};

export type RatingBand = "excellent" | "good" | "moderate" | "avoid";

export const RATING_BAND: Record<RatingBand, { label: string; className: string; ring: string }> = {
  excellent: { label: "Excelente", className: "bg-emerald-600 text-white", ring: "stroke-emerald-600" },
  good: { label: "Buena opción", className: "bg-lime-500 text-lime-950", ring: "stroke-lime-500" },
  moderate: { label: "Con moderación", className: "bg-orange-400 text-orange-950", ring: "stroke-orange-400" },
  avoid: { label: "Mejor evitar", className: "bg-red-600 text-white", ring: "stroke-red-600" },
};

export function bandFor(score: number): RatingBand {
  if (score >= 75) return "excellent";
  if (score >= 50) return "good";
  if (score >= 25) return "moderate";
  return "avoid";
}

export const ADDITIVE_RISK: Record<AdditiveRisk, { label: string; className: string }> = {
  none: { label: "Sin riesgo", className: "bg-emerald-100 text-emerald-900 dark:bg-emerald-950 dark:text-emerald-100" },
  low: { label: "Riesgo bajo", className: "bg-lime-100 text-lime-900 dark:bg-lime-950 dark:text-lime-100" },
  moderate: { label: "Riesgo moderado", className: "bg-orange-100 text-orange-900 dark:bg-orange-950 dark:text-orange-100" },
  high: { label: "Riesgo alto", className: "bg-red-100 text-red-900 dark:bg-red-950 dark:text-red-100" },
};

/** Quita tildes y pasa a minúsculas para comparar ingredientes. */
function normalize(text: string): string {
  return text
    .toLowerCase()
    .normalize("NFD")
    .replace(/[̀-ͯ]/g, "")
    .replace(/_/g, "");
}

const RULES: { flag: Omit<IngredientFlag, "matches">; pattern: RegExp }[] = [
  {
    flag: {
      key: "added_sugar",
      label: "Azúcares añadidos",
      detail: "Azúcar, siropes, dextrosa, fructosa o similares añadidos durante la fabricación.",
      severity: "major",
    },
    pattern:
      /\b(azucar(es)?( moreno| de cana| invertido)?|jarabes?( de (glucosa|fructosa|maiz|arroz|agave))?|siropes?( de [a-z]+)?|dextrosa|glucosa|fructosa|maltodextrinas?|melaza|panela|miel)\b/g,
  },
  {
    flag: {
      key: "refined_oil",
      label: "Aceites o grasas refinados",
      detail: "Palma, girasol refinado, colza, soja o «aceites vegetales» sin especificar.",
      severity: "major",
    },
    pattern:
      /\b(aceites? (refinados? )?de (palma|palmiste|colza|soja|maiz|algodon|coco refinado)|aceites? (refinados? )?de girasol(?! alto oleico)|grasas? (refinadas? )?de (palma|palmiste|coco)|aceites? vegetal(es)?|grasas? vegetal(es)?|aceite refinado|margarina)\b/g,
  },
  {
    flag: {
      key: "hydrogenated",
      label: "Grasas hidrogenadas",
      detail: "Pueden contener grasas trans, las menos saludables.",
      severity: "major",
    },
    pattern: /\b(grasas? [a-z ]*hidrogenadas?|aceites? [a-z ]*hidrogenados?|parcialmente hidrogenad[ao]s?)\b/g,
  },
  {
    flag: {
      key: "refined_flour",
      label: "Harinas o almidones refinados",
      detail: "Harina blanca o almidones en lugar de cereal integral.",
      severity: "major",
    },
    pattern:
      /\b(harinas? (refinadas? )?de (trigo|arroz|maiz)(?! integral)|harina refinada|almidon(es)? (modificados?|de (trigo|maiz|patata))|almidon modificado)\b/g,
  },
  {
    flag: {
      key: "sweeteners",
      label: "Edulcorantes",
      detail: "Mantienen el gusto por lo muy dulce aunque no aporten calorías.",
      severity: "major",
    },
    pattern: /\b(edulcorantes?|aspartamo|sucralosa|acesulfamo|ciclamato|sacarina)\b/g,
  },
  {
    flag: {
      key: "flavourings",
      label: "Aromas añadidos",
      detail: "Habituales en ultraprocesados para imitar sabores.",
      severity: "minor",
    },
    pattern: /\baromas?\b(?! natural de (limon|vainilla))/g,
  },
  {
    flag: {
      key: "isolates",
      label: "Proteínas aisladas o hidrolizadas",
      detail: "Ingredientes de laboratorio, típicos de productos muy procesados.",
      severity: "minor",
    },
    pattern: /\b(proteinas? (aisladas?|hidrolizadas?)|aislados? de proteina|proteina de suero)\b/g,
  },
];

/** Analiza la lista de ingredientes y devuelve los ingredientes problemáticos. */
export function ingredientFlags(text: string | null): IngredientFlag[] {
  if (!text) return [];
  const clean = normalize(text);
  const flags: IngredientFlag[] = [];
  for (const { flag, pattern } of RULES) {
    const found = [...clean.matchAll(pattern)].map((m) => m[0].trim());
    if (found.length) flags.push({ ...flag, matches: [...new Set(found)].slice(0, 4) });
  }
  return flags;
}

/** Número de ingredientes de primer nivel (las comas dentro de paréntesis no cuentan). */
export function countIngredients(text: string | null): number {
  if (!text) return 0;
  let depth = 0;
  let count = 1;
  for (const ch of text.replace(/[.\s]+$/, "")) {
    if (ch === "(" || ch === "[") depth++;
    else if (ch === ")" || ch === "]") depth = Math.max(0, depth - 1);
    else if ((ch === "," || ch === ";") && depth === 0) count++;
  }
  return count;
}

const NUTRISCORE_POINTS = { a: 50, b: 40, c: 25, d: 12, e: 0 } as const;
const PROCESSING_POINTS: Record<ProcessingLevel, number> = {
  real_food: 30,
  acceptable_processed: 18,
  ultra_processed: 0,
};
const ADDITIVE_PENALTY: Record<AdditiveRisk, number> = { none: 0, low: 1, moderate: 5, high: 10 };

function joinEs(items: string[]): string {
  if (items.length <= 1) return items[0] ?? "";
  return `${items.slice(0, -1).join(", ")} y ${items.at(-1)}`;
}

export function rateProduct(product: OffProduct, catalog: Map<string, AdditiveInfo>): ProductRating {
  const flags = ingredientFlags(product.ingredientsText);
  const majorFlags = flags.filter((f) => f.severity === "major");
  const additives = product.additiveCodes.map((code) => {
    const info = catalog.get(code);
    return info
      ? { ...info, known: true }
      : { code, name_es: code.toUpperCase(), risk: "low" as const, note_es: null, known: false };
  });
  const highRisk = additives.filter((a) => a.risk === "high");
  const relevantAdditives = additives.filter((a) => a.risk !== "none");
  const ingredientCount = countIngredients(product.ingredientsText);
  const hasIngredients = Boolean(product.ingredientsText);

  // ---- Semáforo de comida real ---------------------------------------------
  let processingLevel: ProcessingLevel | null = null;
  const reasons: string[] = [];
  if (product.novaGroup || hasIngredients) {
    if (majorFlags.length || product.novaGroup === 4 || highRisk.length) {
      processingLevel = "ultra_processed";
      reasons.push(...majorFlags.map((f) => f.label.toLowerCase()));
      if (highRisk.length) reasons.push("aditivos de riesgo alto");
      if (!reasons.length) reasons.push("ingredientes propios de ultraprocesados (NOVA 4)");
    } else if (
      (product.novaGroup === 1 || (hasIngredients && ingredientCount <= 1)) &&
      !flags.length &&
      !relevantAdditives.length
    ) {
      processingLevel = "real_food";
      reasons.push(ingredientCount <= 1 && hasIngredients ? "un solo ingrediente" : "sin procesar o mínimamente procesado");
    } else {
      processingLevel = "acceptable_processed";
      reasons.push(
        flags.length
          ? `procesado sencillo, aunque lleva ${joinEs(flags.map((f) => f.label.toLowerCase()))}`
          : "procesado sencillo con ingredientes de calidad",
      );
    }
  }
  const reason = reasons.length
    ? `${processingLevel === "ultra_processed" ? "Contiene " : ""}${joinEs(reasons)}`.replace(/^./, (c) => c.toUpperCase())
    : "Sin datos suficientes de ingredientes";

  // ---- Nota ---------------------------------------------------------------------
  const nutrition = product.nutriscoreGrade ? NUTRISCORE_POINTS[product.nutriscoreGrade] : 25;
  const processing = processingLevel ? PROCESSING_POINTS[processingLevel] : 15;
  const additivePoints = Math.max(0, 20 - additives.reduce((sum, a) => sum + ADDITIVE_PENALTY[a.risk], 0));
  let score = nutrition + processing + additivePoints;
  if (processingLevel === "ultra_processed" || highRisk.length) score = Math.min(score, 49);
  score = Math.max(0, Math.min(100, Math.round(score)));

  // ---- Lo bueno y lo malo ---------------------------------------------------
  const positives: Point[] = [];
  const negatives: Point[] = [];
  const n = product.nutriments;
  const levels = product.nutrientLevels;

  if (processingLevel === "real_food") positives.push({ label: "Comida real", detail: reason });
  if (processingLevel && processingLevel !== "ultra_processed" && !additives.length)
    positives.push({ label: "Sin aditivos" });
  if (product.nutriscoreGrade && "ab".includes(product.nutriscoreGrade))
    positives.push({ label: `Nutri-Score ${product.nutriscoreGrade.toUpperCase()}`, detail: "Buen perfil nutricional" });
  if ((n.fiber_100g ?? 0) >= 6) positives.push({ label: "Rico en fibra", detail: `${n.fiber_100g} g por 100 g` });
  else if ((n.fiber_100g ?? 0) >= 3) positives.push({ label: "Fuente de fibra", detail: `${n.fiber_100g} g por 100 g` });
  if ((n.proteins_100g ?? 0) >= 12) positives.push({ label: "Rico en proteína", detail: `${n.proteins_100g} g por 100 g` });
  if (levels.sugars === "low") positives.push({ label: "Poco azúcar" });
  if (levels.salt === "low") positives.push({ label: "Poca sal" });
  if (product.analysisTags.includes("en:palm-oil-free") && hasIngredients)
    positives.push({ label: "Sin aceite de palma" });

  for (const flag of majorFlags) negatives.push({ label: flag.label, detail: flag.matches.join(", ") });
  if (highRisk.length)
    negatives.push({ label: "Aditivos de riesgo alto", detail: highRisk.map((a) => a.code.toUpperCase()).join(", ") });
  if (levels.sugars === "high") negatives.push({ label: "Mucho azúcar", detail: n.sugars_100g != null ? `${n.sugars_100g} g por 100 g` : undefined });
  if (levels.salt === "high") negatives.push({ label: "Mucha sal", detail: n.salt_100g != null ? `${n.salt_100g} g por 100 g` : undefined });
  if (levels["saturated-fat"] === "high")
    negatives.push({ label: "Muchas grasas saturadas", detail: n["saturated-fat_100g"] != null ? `${n["saturated-fat_100g"]} g por 100 g` : undefined });
  if ((n["energy-kcal_100g"] ?? 0) >= 450) negatives.push({ label: "Muy calórico", detail: `${n["energy-kcal_100g"]} kcal por 100 g` });
  if (product.nutriscoreGrade && "de".includes(product.nutriscoreGrade))
    negatives.push({ label: `Nutri-Score ${product.nutriscoreGrade.toUpperCase()}`, detail: "Perfil nutricional pobre" });

  const missingData: string[] = [];
  if (!product.nutriscoreGrade) missingData.push("Nutri-Score");
  if (!hasIngredients) missingData.push("lista de ingredientes");
  if (!product.novaGroup) missingData.push("grupo NOVA");

  return {
    score,
    band: bandFor(score),
    processingLevel,
    reason,
    flags,
    additives: additives.sort((a, b) => ADDITIVE_PENALTY[b.risk] - ADDITIVE_PENALTY[a.risk]),
    positives,
    negatives,
    missingData,
  };
}

/** Alternativas con mejor nota de la misma categoría. */
export function pickAlternatives(
  current: number,
  candidates: OffProduct[],
  catalog: Map<string, AdditiveInfo>,
  limit = 5,
) {
  const threshold = Math.max(current + 10, 50);
  const seen = new Set<string>();
  return candidates
    .map((product, index) => ({ product, rating: rateProduct(product, catalog), index }))
    .filter(({ product, rating }) => {
      const key = `${product.name}|${product.brand}`.toLowerCase();
      if (seen.has(key) || rating.score < threshold || rating.missingData.length > 1) return false;
      seen.add(key);
      return true;
    })
    .sort((a, b) => b.rating.score - a.rating.score || a.index - b.index)
    .slice(0, limit);
}
