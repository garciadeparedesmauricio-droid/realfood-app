import type { Enums } from "@/types/database";

export type FoodLogMeal = Enums<"food_log_meal">;

export const FOOD_LOG_MEALS: readonly FoodLogMeal[] = ["breakfast", "lunch", "dinner", "extra"];

export const FOOD_LOG_MEAL_LABEL: Record<FoodLogMeal, string> = {
  breakfast: "Desayuno",
  lunch: "Almuerzo",
  dinner: "Cena",
  extra: "Picoteo y extras",
};

export const FOOD_LOG_MEAL_HINT: Record<FoodLogMeal, string> = {
  breakfast: "Lo primero del día",
  lunch: "La comida del mediodía",
  dinner: "La última comida del día",
  extra: "Lo que comes entre horas: aperitivos, merienda, un café con algo…",
};

export function isFoodLogMeal(value: unknown): value is FoodLogMeal {
  return typeof value === "string" && (FOOD_LOG_MEALS as readonly string[]).includes(value);
}

/** Comida que toca según la hora de Madrid (para preseleccionarla). */
export function mealForNow(timeZone = "Europe/Madrid"): FoodLogMeal {
  const hour = Number(
    new Intl.DateTimeFormat("en-GB", { timeZone, hour: "2-digit", hourCycle: "h23" }).format(new Date()),
  );
  if (hour >= 5 && hour < 12) return "breakfast";
  if (hour >= 12 && hour < 17) return "lunch";
  if (hour >= 20 || hour < 2) return "dinner";
  return "extra";
}

export const FOOD_LOG_BUCKET = "food-log-photos";
