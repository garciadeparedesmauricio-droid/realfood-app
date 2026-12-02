import * as z from "zod";

/**
 * Formato de la respuesta que pedimos al modelo de visión (salidas estructuradas).
 * Sin min/max: los límites se aplican después en `sanitizeRecipe`.
 */
const MEASURE_UNITS = ["g", "kg", "ml", "l", "unit", "tbsp", "tsp", "pinch"] as const;
const MEAL_TYPES = ["breakfast", "lunch", "snack", "dinner"] as const;
const AISLES = [
  "produce",
  "meat_fish",
  "dairy_eggs",
  "refrigerated",
  "bakery",
  "pantry",
  "frozen",
  "other",
] as const;
const PROCESSING = ["real_food", "acceptable_processed", "ultra_processed"] as const;

export const EQUIPMENT_CODES = [
  "stovetop",
  "oven",
  "airfryer",
  "microwave",
  "blender",
  "pressure_cooker",
  "no_cook",
] as const;

/** Dietas que la IA puede declarar. Vegana/vegetariana, low carb y alta en proteína se calculan solas. */
export const DECLARABLE_DIETS = ["gluten_free", "lactose_free", "pescatarian", "mediterranean"] as const;

const NewIngredient = z.object({
  aisle: z.enum(AISLES),
  processing_level: z.enum(PROCESSING),
  is_vegan: z.boolean(),
  is_vegetarian: z.boolean(),
  unit_weight_g: z.number().nullable(),
  kcal_100g: z.number(),
  protein_100g: z.number(),
  fat_100g: z.number(),
  sat_fat_100g: z.number(),
  carbs_100g: z.number(),
  sugar_100g: z.number(),
  fiber_100g: z.number(),
  salt_100g: z.number(),
});

export const PhotoRecipeOutput = z.object({
  usable: z
    .boolean()
    .describe("false si en las fotos no hay comida reconocible o no da para una receta"),
  message_es: z
    .string()
    .nullable()
    .describe("Si usable = false, explica al usuario qué falta, en una o dos frases"),
  detected_items: z.array(z.string()).describe("Alimentos reconocidos en las fotos, en español"),
  title: z.string(),
  description: z.string(),
  servings: z.number().int(),
  prep_minutes: z.number().int(),
  cook_minutes: z.number().int(),
  difficulty: z.enum(["easy", "medium", "hard"]),
  meal_types: z.array(z.enum(MEAL_TYPES)),
  equipment: z.array(z.enum(EQUIPMENT_CODES)),
  diets: z.array(z.enum(DECLARABLE_DIETS)),
  ingredients: z.array(
    z.object({
      catalog_slug: z
        .string()
        .nullable()
        .describe("slug exacto del catálogo, o null si el ingrediente no está en el catálogo"),
      name_es: z.string(),
      quantity: z.number().describe("cantidad para TODAS las raciones de la receta"),
      unit: z.enum(MEASURE_UNITS),
      preparation_es: z.string().nullable(),
      optional: z.boolean(),
      seen_in_photos: z.boolean(),
      new_ingredient: NewIngredient.nullable().describe(
        "solo si catalog_slug es null: valores por 100 g de porción comestible",
      ),
    }),
  ),
  steps: z.array(z.object({ text: z.string(), minutes: z.number().int().nullable() })),
  tips_es: z.string().nullable(),
});

export type PhotoRecipeOutput = z.infer<typeof PhotoRecipeOutput>;
