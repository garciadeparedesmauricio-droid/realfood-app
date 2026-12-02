import { cache } from "react";

import { fetchProduct, searchSameCategory, specificCategory } from "@/lib/open-food-facts";
import { type AdditiveInfo, rateProduct } from "@/lib/product-rating";
import { createClient } from "@/lib/supabase/server";

/** Catálogo de aditivos (106 filas, cambia muy poco). */
export const getAdditiveCatalog = cache(async () => {
  const supabase = await createClient();
  const { data } = await supabase.from("food_additives").select("code, name_es, risk, note_es");
  return new Map<string, AdditiveInfo>((data ?? []).map((a) => [a.code, a]));
});

/** Producto de Open Food Facts + valoración, compartido entre la página y los metadatos. */
export const getRatedProduct = cache(async (barcode: string) => {
  const [lookup, catalog] = await Promise.all([fetchProduct(barcode), getAdditiveCatalog()]);
  if (lookup.status !== "found") return { ...lookup, catalog } as const;
  return { status: "found", product: lookup.product, rating: rateProduct(lookup.product, catalog), catalog } as const;
});

export async function getCandidates(categories: string[], barcode: string) {
  const category = specificCategory(categories);
  if (!category) return [];
  return searchSameCategory(category, barcode);
}
