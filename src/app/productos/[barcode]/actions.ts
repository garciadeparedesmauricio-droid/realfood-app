"use server";

import { BARCODE_RE } from "@/lib/open-food-facts";
import { createClient } from "@/lib/supabase/server";

import { getRatedProduct } from "./data";

/**
 * Guarda el producto en caché y lo apunta en el historial del usuario.
 * Vuelve a pedir el producto en el servidor: no se fía de datos del navegador.
 */
export async function recordScan(barcode: string) {
  if (typeof barcode !== "string" || !BARCODE_RE.test(barcode)) return;
  const supabase = await createClient();
  const {
    data: { user },
  } = await supabase.auth.getUser();
  if (!user) return;

  const result = await getRatedProduct(barcode);
  if (result.status !== "found") return;
  const { product: p, rating } = result;
  const n = p.nutriments;

  await supabase.rpc("record_product_scan", {
    p_barcode: barcode,
    p_name_es: p.name,
    p_brand: p.brand,
    p_image_url: p.imageUrl,
    p_quantity: p.quantity,
    p_ingredients_text: p.ingredientsText,
    p_processing_level: rating.processingLevel,
    p_reason_es: rating.reason,
    p_nutriscore_grade: p.nutriscoreGrade,
    p_nova_group: p.novaGroup,
    p_additive_codes: p.additiveCodes,
    p_categories_tags: p.categoriesTags,
    p_realfood_score: rating.score,
    p_kcal_100g: n["energy-kcal_100g"] ?? null,
    p_protein_100g: n.proteins_100g ?? null,
    p_fat_100g: n.fat_100g ?? null,
    p_sat_fat_100g: n["saturated-fat_100g"] ?? null,
    p_carbs_100g: n.carbohydrates_100g ?? null,
    p_sugar_100g: n.sugars_100g ?? null,
    p_fiber_100g: n.fiber_100g ?? null,
    p_salt_100g: n.salt_100g ?? null,
  });
}
