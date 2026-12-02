"use server";

import { revalidatePath } from "next/cache";
import { redirect } from "next/navigation";

import {
  generateRecipeFromPhotos,
  PhotoRecipeError,
  type PhotoInput,
} from "@/lib/photo-recipe/ai";
import { sanitizeRecipe } from "@/lib/photo-recipe/sanitize";
import { createClient } from "@/lib/supabase/server";
import type { Enums } from "@/types/database";

export type CreatePhotoRecipeInput = {
  scanId: string;
  mode: "ingredients" | "dish";
  servings: number;
  notes: string;
  paths: string[];
};

export type CreatePhotoRecipeResult =
  | { ok: true; slug: string }
  | { ok: false; error: string; detected?: string[] };

const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;
const MAX_PHOTOS = 5;

function mediaTypeOf(path: string): PhotoInput["mediaType"] {
  if (path.endsWith(".png")) return "image/png";
  if (path.endsWith(".webp")) return "image/webp";
  return "image/jpeg";
}

/**
 * Analiza las fotos ya subidas a recipe-scans/<user>/<scanId>/ y guarda la
 * receta generada como receta privada del usuario. Devuelve su slug.
 */
export async function createPhotoRecipe(
  input: CreatePhotoRecipeInput,
): Promise<CreatePhotoRecipeResult> {
  const supabase = await createClient();
  const {
    data: { user },
  } = await supabase.auth.getUser();
  if (!user) return { ok: false, error: "Entra con tu cuenta para crear recetas con fotos." };

  const mode = input.mode === "dish" ? "dish" : "ingredients";
  const servings = Math.min(6, Math.max(1, Math.round(Number(input.servings) || 2)));
  const notes = (input.notes ?? "").trim().slice(0, 300) || null;
  const prefix = `${user.id}/${input.scanId}/`;
  const paths = Array.isArray(input.paths) ? input.paths.slice(0, MAX_PHOTOS) : [];

  if (!UUID.test(input.scanId) || paths.length === 0 || !paths.every((p) => p.startsWith(prefix))) {
    return { ok: false, error: "No hemos recibido bien las fotos. Vuelve a hacerlas." };
  }

  // 1. Registro del análisis (el trigger aplica el límite diario).
  const { error: scanError } = await supabase.from("photo_recipe_scans").insert({
    id: input.scanId,
    mode,
    servings,
    notes,
    photo_paths: paths,
  });
  if (scanError) {
    return {
      ok: false,
      error: scanError.code === "P0001" ? scanError.message : "No hemos podido empezar el análisis.",
    };
  }

  const fail = async (message: string, detected: string[] = []) => {
    await supabase
      .from("photo_recipe_scans")
      .update({
        status: "failed",
        error_message: message,
        detected_items: detected,
        completed_at: new Date().toISOString(),
      })
      .eq("id", input.scanId);
    return { ok: false as const, error: message, detected };
  };

  // 2. Fotos, catálogo y preferencias del perfil, en paralelo.
  const [photoResults, catalogRes, allergensRes, dietsRes, equipmentRes] = await Promise.all([
    Promise.all(paths.map((p) => supabase.storage.from("recipe-scans").download(p))),
    supabase
      .from("ingredients")
      .select("id, slug, name_es, unit_weight_g")
      .is("created_by", null)
      .order("slug"),
    supabase.from("profile_allergens").select("allergens(name_es)").eq("profile_id", user.id),
    supabase.from("profile_diets").select("diets(name_es)").eq("profile_id", user.id),
    supabase.from("profile_equipment").select("equipment_code").eq("profile_id", user.id),
  ]);

  const photos: PhotoInput[] = [];
  const photoBlobs: Blob[] = [];
  for (const [i, res] of photoResults.entries()) {
    if (res.error || !res.data) return fail("No hemos podido leer alguna de las fotos.");
    photoBlobs.push(res.data);
    photos.push({
      mediaType: mediaTypeOf(paths[i]),
      base64: Buffer.from(await res.data.arrayBuffer()).toString("base64"),
    });
  }
  const catalog = catalogRes.data ?? [];
  if (catalog.length === 0) return fail("No hemos podido cargar el catálogo de ingredientes.");

  // 3. IA.
  let ai;
  try {
    ai = await generateRecipeFromPhotos({
      mode,
      servings,
      notes,
      photos,
      catalog,
      profile: {
        allergens: (allergensRes.data ?? []).map((a) => a.allergens?.name_es).filter((x): x is string => !!x),
        diets: (dietsRes.data ?? []).map((d) => d.diets?.name_es).filter((x): x is string => !!x),
        equipment: (equipmentRes.data ?? []).map((e) => e.equipment_code),
      },
    });
  } catch (error) {
    console.error("photo-recipe AI error", error);
    return fail(
      error instanceof PhotoRecipeError
        ? error.message
        : "La IA no ha podido analizar las fotos. Vuelve a intentarlo.",
    );
  }

  const out = ai.output;
  if (!out.usable) {
    return fail(
      out.message_es || "No vemos suficiente comida en las fotos para hacer una receta.",
      out.detected_items,
    );
  }

  const recipe = sanitizeRecipe(out, servings);
  if (recipe.ingredients.length === 0 || recipe.steps.length === 0) {
    return fail("La receta propuesta no tenía ingredientes o pasos válidos. Prueba con otras fotos.", out.detected_items);
  }

  // 4. Ingredientes nuevos (privados del usuario) para lo que no está en el catálogo.
  const catalogBySlug = new Map(catalog.map((c) => [c.slug, c]));
  const resolved: {
    ingredient_id: string;
    quantity: number;
    unit: Enums<"measure_unit">;
    preparation_es: string | null;
    is_optional: boolean;
  }[] = [];

  for (const ing of recipe.ingredients) {
    let ingredientId: string | null = null;
    let unitWeight: number | null = null;

    const fromCatalog = ing.catalog_slug ? catalogBySlug.get(ing.catalog_slug) : undefined;
    if (fromCatalog) {
      ingredientId = fromCatalog.id;
      unitWeight = fromCatalog.unit_weight_g;
    } else if (ing.new_ingredient) {
      const { data: existing } = await supabase
        .from("ingredients")
        .select("id, unit_weight_g")
        .eq("created_by", user.id)
        .ilike("name_es", ing.name_es)
        .maybeSingle();
      if (existing) {
        ingredientId = existing.id;
        unitWeight = existing.unit_weight_g;
      } else {
        const n = ing.new_ingredient;
        const { data: created, error } = await supabase
          .from("ingredients")
          .insert({
            created_by: user.id,
            name_es: ing.name_es,
            slug: "",
            aisle: n.aisle,
            processing_level: n.processing_level,
            is_vegan: n.is_vegan,
            is_vegetarian: n.is_vegetarian || n.is_vegan,
            unit_weight_g: n.unit_weight_g,
            default_unit: n.unit_weight_g ? "unit" : "g",
            kcal_100g: n.kcal_100g,
            protein_100g: n.protein_100g,
            fat_100g: n.fat_100g,
            sat_fat_100g: n.sat_fat_100g,
            carbs_100g: n.carbs_100g,
            sugar_100g: n.sugar_100g,
            fiber_100g: n.fiber_100g,
            salt_100g: n.salt_100g,
            source: "Estimación IA (receta con fotos)",
          })
          .select("id, unit_weight_g")
          .single();
        if (error || !created) {
          console.error("photo-recipe ingredient insert", error);
          continue;
        }
        ingredientId = created.id;
        unitWeight = created.unit_weight_g;
      }
    }
    if (!ingredientId) continue;

    // "unit" sin peso por unidad no se puede pasar a gramos: se asume 100 g por pieza.
    let { quantity, unit } = ing;
    if (unit === "unit" && !unitWeight) {
      quantity = Math.round(quantity * 100);
      unit = "g";
    }

    const duplicate = resolved.find((r) => r.ingredient_id === ingredientId);
    if (duplicate) {
      if (duplicate.unit === unit) duplicate.quantity += quantity;
      continue;
    }
    resolved.push({
      ingredient_id: ingredientId,
      quantity,
      unit,
      preparation_es: ing.preparation_es,
      is_optional: ing.optional,
    });
  }

  if (resolved.length === 0) {
    return fail("No hemos podido encajar los ingredientes en el catálogo. Prueba con otras fotos.", out.detected_items);
  }

  // 5. Receta privada del usuario.
  const { data: created, error: recipeError } = await supabase
    .from("recipes")
    .insert({
      author_id: user.id,
      title: recipe.title,
      slug: "",
      description: recipe.description,
      steps: recipe.steps,
      tips_es: recipe.tips_es,
      prep_minutes: recipe.prep_minutes,
      cook_minutes: recipe.cook_minutes,
      servings,
      difficulty: recipe.difficulty,
      meal_types: recipe.meal_types,
      status: "published",
      is_public: false,
    })
    .select("id, slug")
    .single();
  if (recipeError || !created) {
    console.error("photo-recipe recipe insert", recipeError);
    return fail("No hemos podido guardar la receta.", out.detected_items);
  }

  const { error: ingError } = await supabase.from("recipe_ingredients").insert(
    resolved.map((r, position) => ({ ...r, recipe_id: created.id, position })),
  );
  if (ingError) {
    console.error("photo-recipe recipe_ingredients insert", ingError);
    await supabase.from("recipes").delete().eq("id", created.id);
    return fail("No hemos podido guardar los ingredientes de la receta.", out.detected_items);
  }

  await Promise.all([
    recipe.equipment.length
      ? supabase
          .from("recipe_equipment")
          .insert(recipe.equipment.map((code) => ({ recipe_id: created.id, equipment_code: code })))
      : null,
    recipe.diets.length
      ? supabase
          .from("recipe_diets")
          .insert(recipe.diets.map((code) => ({ recipe_id: created.id, diet_code: code })))
      : null,
  ]);

  // 6. Foto de portada: en modo "plato", la primera foto del usuario.
  if (mode === "dish" && photoBlobs[0]) {
    const coverPath = `${user.id}/${created.id}/cover.${paths[0].split(".").pop() ?? "jpg"}`;
    const { error: uploadError } = await supabase.storage
      .from("recipe-images")
      .upload(coverPath, photoBlobs[0], { contentType: photos[0].mediaType, upsert: true });
    if (!uploadError) {
      await supabase.from("recipes").update({ image_path: coverPath }).eq("id", created.id);
    }
  }

  await supabase
    .from("photo_recipe_scans")
    .update({
      status: "completed",
      recipe_id: created.id,
      detected_items: out.detected_items,
      model: ai.model,
      input_tokens: ai.inputTokens,
      output_tokens: ai.outputTokens,
      completed_at: new Date().toISOString(),
    })
    .eq("id", input.scanId);

  revalidatePath("/receta-con-fotos");
  return { ok: true, slug: created.slug };
}

/** Borra una receta propia (y su registro de análisis queda sin receta). */
export async function deleteOwnRecipe(formData: FormData) {
  const id = String(formData.get("recipe") ?? "");
  if (!UUID.test(id)) return;
  const supabase = await createClient();
  const {
    data: { user },
  } = await supabase.auth.getUser();
  if (!user) return;
  await supabase.from("recipes").delete().eq("id", id).eq("author_id", user.id);
  revalidatePath("/receta-con-fotos");
  redirect("/receta-con-fotos");
}
