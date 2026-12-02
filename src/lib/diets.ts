/**
 * Dietas que se solapan: si una receta es vegana también es vegetariana y
 * pescetariana, y si es keto también es baja en hidratos. En la ficha solo se
 * muestra la más concreta para no repetir etiquetas.
 */
const IMPLIED_BY: Record<string, string[]> = {
  vegetarian: ["vegan"],
  pescatarian: ["vegan", "vegetarian"],
  low_carb: ["keto"],
};

export function mostSpecificDiets(codes: readonly string[]): string[] {
  const set = new Set(codes);
  return codes.filter((c) => !(IMPLIED_BY[c] ?? []).some((parent) => set.has(parent)));
}
