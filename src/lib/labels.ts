import type { Enums } from "@/types/database";

export const PROCESSING_LEVEL: Record<
  Enums<"processing_level">,
  { label: string; short: string; className: string }
> = {
  real_food: {
    label: "Comida real",
    short: "Real",
    className: "bg-real-food text-real-food-foreground",
  },
  acceptable_processed: {
    label: "Procesado aceptable",
    short: "Aceptable",
    className: "bg-acceptable text-acceptable-foreground",
  },
  ultra_processed: {
    label: "Ultraprocesado",
    short: "Ultraprocesado",
    className: "bg-ultra-processed text-ultra-processed-foreground",
  },
};

export const MEAL_TYPE: Record<Enums<"meal_type">, string> = {
  breakfast: "Desayuno",
  lunch: "Comida",
  snack: "Merienda",
  dinner: "Cena",
};

export const DIFFICULTY: Record<Enums<"recipe_difficulty">, string> = {
  easy: "Fácil",
  medium: "Media",
  hard: "Difícil",
};

export const UNIT: Record<Enums<"measure_unit">, { one: string; many: string }> = {
  g: { one: "g", many: "g" },
  kg: { one: "kg", many: "kg" },
  ml: { one: "ml", many: "ml" },
  l: { one: "l", many: "l" },
  unit: { one: "ud.", many: "uds." },
  tbsp: { one: "cucharada", many: "cucharadas" },
  tsp: { one: "cucharadita", many: "cucharaditas" },
  pinch: { one: "pizca", many: "pizcas" },
};
