import type { PhotoRecipeOutput } from "./schema";

const clampInt = (n: number, min: number, max: number) =>
  Math.min(max, Math.max(min, Math.round(Number.isFinite(n) ? n : min)));

const clampNum = (n: number, min: number, max: number) =>
  Math.min(max, Math.max(min, Number.isFinite(n) ? n : min));

const text = (s: string | null | undefined, max: number) => {
  const t = (s ?? "").replace(/\s+/g, " ").trim();
  return t ? t.slice(0, max) : null;
};

/**
 * Aplica los límites de la base de datos a lo que devuelve la IA
 * (longitudes, rangos, duplicados) antes de guardarlo.
 */
export function sanitizeRecipe(out: PhotoRecipeOutput, servings: number) {
  const title = text(out.title, 120) ?? "Receta con lo que tengo";
  const ingredients = out.ingredients
    .filter((i) => Number.isFinite(i.quantity) && i.quantity > 0 && text(i.name_es, 120))
    .slice(0, 25)
    .map((i) => {
      const n = i.new_ingredient;
      return {
        ...i,
        name_es: text(i.name_es, 120)!,
        // numeric(8,2): por debajo de 0,01 o por encima de 99.999 no cabe.
        quantity: Math.round(clampNum(i.quantity, 0.01, 99999) * 100) / 100,
        preparation_es: text(i.preparation_es, 120),
        new_ingredient: n && {
          ...n,
          unit_weight_g: n.unit_weight_g && n.unit_weight_g > 0 ? clampNum(n.unit_weight_g, 0.1, 99999) : null,
          kcal_100g: clampNum(n.kcal_100g, 0, 900),
          protein_100g: clampNum(n.protein_100g, 0, 100),
          fat_100g: clampNum(n.fat_100g, 0, 100),
          sat_fat_100g: clampNum(Math.min(n.sat_fat_100g, n.fat_100g), 0, 100),
          carbs_100g: clampNum(n.carbs_100g, 0, 100),
          sugar_100g: clampNum(Math.min(n.sugar_100g, n.carbs_100g), 0, 100),
          fiber_100g: clampNum(n.fiber_100g, 0, 100),
          salt_100g: clampNum(n.salt_100g, 0, 100),
        },
      };
    });

  const steps = out.steps
    .map((s) => ({ text: text(s.text, 1000), minutes: s.minutes }))
    .filter((s): s is { text: string; minutes: number | null } => !!s.text)
    .slice(0, 15)
    .map((s, i) => ({
      step: i + 1,
      text: s.text,
      ...(s.minutes && s.minutes > 0 ? { minutes: clampInt(s.minutes, 1, 600) } : {}),
    }));

  return {
    title: title.length >= 3 ? title : `${title} casero`,
    description: text(out.description, 1000),
    tips_es: text(out.tips_es, 1000),
    servings,
    prep_minutes: clampInt(out.prep_minutes, 0, 600),
    cook_minutes: clampInt(out.cook_minutes, 0, 600),
    difficulty: out.difficulty,
    meal_types: [...new Set(out.meal_types)],
    equipment: [...new Set(out.equipment)],
    diets: [...new Set(out.diets)],
    ingredients,
    steps,
  };
}
