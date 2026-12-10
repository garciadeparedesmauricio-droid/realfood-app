import * as z from "zod";

/**
 * Formato de la respuesta que pedimos al modelo de visión (salidas estructuradas).
 * Sin min/max: los límites se aplican después en `sanitizeEstimate`.
 */
export const FoodEstimateOutput = z.object({
  usable: z
    .boolean()
    .describe("false si en la foto no hay comida o bebida reconocible y la descripción tampoco basta"),
  message_es: z
    .string()
    .nullable()
    .describe("Si usable = false, explica al usuario qué pasa, en una frase"),
  title: z.string().describe("Nombre corto del plato o de lo que se come, en español de España"),
  items: z
    .array(
      z.object({
        name_es: z.string(),
        grams: z.number().describe("Cantidad estimada en gramos (o ml en bebidas)"),
        kcal: z.number(),
      }),
    )
    .describe("Componentes que se ven en el plato, con la cantidad estimada"),
  kcal: z.number().describe("Total de kilocalorías de lo que hay en la foto"),
  protein_g: z.number(),
  carbs_g: z.number(),
  fat_g: z.number(),
  fiber_g: z.number(),
  processing_level: z
    .enum(["real_food", "acceptable_processed", "ultra_processed"])
    .describe("Clasificación global: comida real, procesado aceptable o ultraprocesado"),
  confidence: z.enum(["low", "medium", "high"]).describe("Confianza en la estimación"),
  notes_es: z
    .string()
    .nullable()
    .describe("Una frase con lo que has supuesto (tamaño de ración, aceite, salsa…)"),
});

export type FoodEstimateOutput = z.infer<typeof FoodEstimateOutput>;

export type FoodEstimate = {
  title: string;
  items: { name_es: string; grams: number; kcal: number }[];
  kcal: number;
  protein_g: number;
  carbs_g: number;
  fat_g: number;
  fiber_g: number;
  processing_level: FoodEstimateOutput["processing_level"];
  confidence: FoodEstimateOutput["confidence"];
  notes_es: string | null;
};

const clamp = (n: number, min: number, max: number, decimals = 1) => {
  const v = Number.isFinite(n) ? Math.min(max, Math.max(min, n)) : 0;
  const f = 10 ** decimals;
  return Math.round(v * f) / f;
};

/** Aplica los mismos límites que la tabla food_log_entries. */
export function sanitizeEstimate(out: FoodEstimateOutput): FoodEstimate {
  return {
    title: (out.title || "Comida").trim().slice(0, 120),
    items: out.items.slice(0, 15).map((i) => ({
      name_es: i.name_es.trim().slice(0, 80),
      grams: clamp(i.grams, 0, 3000, 0),
      kcal: clamp(i.kcal, 0, 5000, 0),
    })),
    kcal: clamp(out.kcal, 0, 5000, 0),
    protein_g: clamp(out.protein_g, 0, 500),
    carbs_g: clamp(out.carbs_g, 0, 800),
    fat_g: clamp(out.fat_g, 0, 500),
    fiber_g: clamp(out.fiber_g, 0, 200),
    processing_level: out.processing_level,
    confidence: out.confidence,
    notes_es: out.notes_es?.trim().slice(0, 300) || null,
  };
}
