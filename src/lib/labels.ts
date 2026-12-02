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

export const SEX: Record<Enums<"biological_sex">, string> = {
  male: "Hombre",
  female: "Mujer",
};

export const ACTIVITY_LEVEL: Record<Enums<"activity_level">, { label: string; hint: string }> = {
  sedentary: { label: "Sedentaria", hint: "Trabajo sentado y casi nada de ejercicio" },
  light: { label: "Ligera", hint: "Ejercicio suave 1 a 3 días por semana" },
  moderate: { label: "Moderada", hint: "Ejercicio 3 a 5 días por semana" },
  active: { label: "Alta", hint: "Ejercicio intenso 6 o 7 días por semana" },
  very_active: { label: "Muy alta", hint: "Trabajo físico o entrenas dos veces al día" },
};

export const GOAL: Record<Enums<"nutrition_goal">, { label: string; hint: string }> = {
  fat_loss: { label: "Perder grasa", hint: "Déficit moderado del 15 %" },
  maintenance: { label: "Mantenerme", hint: "Comer lo que gastas" },
  muscle_gain: { label: "Ganar músculo", hint: "Superávit ligero del 10 %" },
};

/** Orden de las comidas en el día. */
export const MEAL_ORDER: Enums<"meal_type">[] = ["breakfast", "lunch", "snack", "dinner"];

/** Pasillos del súper, en el orden en que se recorren. */
export const AISLE: Record<Enums<"supermarket_aisle">, string> = {
  produce: "Frutería y verdulería",
  meat_fish: "Carnicería y pescadería",
  dairy_eggs: "Lácteos y huevos",
  refrigerated: "Refrigerados",
  bakery: "Panadería",
  pantry: "Despensa",
  frozen: "Congelados",
  other: "Otros",
};

export const AISLE_ORDER = Object.keys(AISLE) as Enums<"supermarket_aisle">[];
