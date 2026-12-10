"use server";

import { revalidatePath } from "next/cache";
import { redirect } from "next/navigation";

import {
  generateRecipeFromPhotos,
  PhotoRecipeError,
  RECIPE_VARIANTS,
  type CatalogIngredient,
  type PhotoInput,
  type RecipeVariant,
} from "@/lib/photo-recipe/ai";
import type { PhotoRecipeOutput } from "@/lib/photo-recipe/schema";
import { sanitizeRecipe } from "@/lib/photo-recipe/sanitize";
import { createClient } from "@/lib/supabase/server";
type SupabaseServer = Awaited<ReturnType<typeof createClient>>;
import type { Enums } from "@/types/database";

export type CreatePhotoRecipeInput = {
  scanId: string;
  mode: "ingredients" | "dish";
  servings: number;
  notes: string;
  paths: string[];
};

export type PhotoRecipeOption = {
  slug: string;
  title: string;
  /** Enfoque de la propuesta ("Rápida", "Ligera"…); null en modo plato. */
  label: string | null;
  kcal: number | null;
  protein: number | null;
  minutes: number | null;
};

export type CreatePhotoRecipeResult =
  | { ok: true; recipes: PhotoRecipeOption[]; detected: string[] }
  | { ok: false; error: string; detected?: string[] };

const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;
const MAX_PHOTOS = 6;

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

  // 3. IA. En modo "lo que tengo" se piden varias propuestas en paralelo,
  //    cada una con un enfoque distinto; en modo "plato", una sola receta.
  const profile = {
    allergens: (allergensRes.data ?? []).map((a) => a.allergens?.name_es).filter((x): x is string => !!x),
    diets: (dietsRes.data ?? []).map((d) => d.diets?.name_es).filter((x): x is string => !!x),
    equipment: (equipmentRes.data ?? []).map((e) => e.equipment_code),
  };
  const variants: (RecipeVariant | undefined)[] = mode === "ingredients" ? [...RECIPE_VARIANTS] : [undefined];
  const settled = await Promise.allSettled(
    variants.map((variant) =>
      generateRecipeFromPhotos({ mode, variant, servings, notes, photos, catalog, profile }),
    ),
  );

  const answers = settled.flatMap((r, i) =>
    r.status === "fulfilled" ? [{ ...r.value, variant: variants[i] }] : [],
  );
  if (answers.length === 0) {
    const reason = settled.find((r): r is PromiseRejectedResult => r.status === "rejected")?.reason;
    console.error("photo-recipe AI error", reason);
    return fail(
      reason instanceof PhotoRecipeError
        ? reason.message
        : "La IA no ha podido analizar las fotos. Vuelve a intentarlo.",
    );
  }

  const detected = [...new Set(answers.flatMap((a) => a.output.detected_items))].slice(0, 60);
  const usable = answers.filter((a) => a.output.usable);
  if (usable.length === 0) {
    return fail(
      answers[0].output.message_es || "No vemos suficiente comida en las fotos para hacer una receta.",
      detected,
    );
  }

  // 4. Guarda cada propuesta como receta privada (en orden, para reutilizar
  //    los ingredientes nuevos que cree la primera). Se saltan títulos repetidos.
  const catalogBySlug = new Map(catalog.map((c) => [c.slug, c]));
  const seenTitles = new Set<string>();
  const saved: { id: string; slug: string; title: string; label: string | null }[] = [];
  for (const answer of usable) {
    const titleKey = answer.output.title.trim().toLowerCase();
    if (seenTitles.has(titleKey)) continue;
    seenTitles.add(titleKey);
    const recipe = await saveRecipe(supabase, user.id, answer.output, servings, catalogBySlug);
    if (recipe) saved.push({ ...recipe, label: answer.variant?.label ?? null });
  }

  if (saved.length === 0) {
    return fail("La IA no ha propuesto ninguna receta válida con estos ingredientes. Prueba con otras fotos.", detected);
  }

  // 5. Foto de portada: en modo "plato", la primera foto del usuario.
  if (mode === "dish" && photoBlobs[0]) {
    const coverPath = `${user.id}/${saved[0].id}/cover.${paths[0].split(".").pop() ?? "jpg"}`;
    const { error: uploadError } = await supabase.storage
      .from("recipe-images")
      .upload(coverPath, photoBlobs[0], { contentType: photos[0].mediaType, upsert: true });
    if (!uploadError) {
      await supabase.from("recipes").update({ image_path: coverPath }).eq("id", saved[0].id);
    }
  }

  // 6. Enlaza las propuestas con el análisis y lo da por terminado.
  const { error: linkError } = await supabase
    .from("photo_recipe_scan_recipes")
    .insert(saved.map((r, position) => ({ scan_id: input.scanId, recipe_id: r.id, position })));
  if (linkError) console.error("photo-recipe scan_recipes insert", linkError);

  await supabase
    .from("photo_recipe_scans")
    .update({
      status: "completed",
      recipe_id: saved[0].id,
      detected_items: detected,
      model: answers[0].model,
      input_tokens: answers.reduce((n, a) => n + a.inputTokens, 0),
      output_tokens: answers.reduce((n, a) => n + a.outputTokens, 0),
      completed_at: new Date().toISOString(),
    })
    .eq("id", input.scanId);

  // Macros calculados por la base de datos para enseñar las opciones.
  const { data: stats } = await supabase
    .from("recipes")
    .select("id, kcal_per_serving, protein_per_serving, total_minutes")
    .in("id", saved.map((r) => r.id));
  const statsById = new Map((stats ?? []).map((r) => [r.id, r]));

  revalidatePath("/receta-con-fotos");
  return {
    ok: true,
    detected,
    recipes: saved.map((r) => {
      const st = statsById.get(r.id);
      return {
        slug: r.slug,
        title: r.title,
        label: r.label,
        kcal: st ? Math.round(st.kcal_per_serving) : null,
        protein: st ? st.protein_per_serving : null,
        minutes: st?.total_minutes ?? null,
      };
    }),
  };
}

/**
 * Guarda una receta propuesta por la IA como receta privada del usuario,
 * creando ingredientes privados para lo que no esté en el catálogo.
 * Devuelve null si no se ha podido guardar.
 */
async function saveRecipe(
  supabase: SupabaseServer,
  userId: string,
  out: PhotoRecipeOutput,
  servings: number,
  catalogBySlug: Map<string, CatalogIngredient & { id: string }>,
): Promise<{ id: string; slug: string; title: string } | null> {
  const recipe = sanitizeRecipe(out, servings);
  if (recipe.ingredients.length === 0 || recipe.steps.length === 0) return null;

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
        .eq("created_by", userId)
        .ilike("name_es", ing.name_es)
        .limit(1)
        .maybeSingle();
      if (existing) {
        ingredientId = existing.id;
        unitWeight = existing.unit_weight_g;
      } else {
        const n = ing.new_ingredient;
        const { data: created, error } = await supabase
          .from("ingredients")
          .insert({
            created_by: userId,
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

  if (resolved.length === 0) return null;

  const { data: created, error: recipeError } = await supabase
    .from("recipes")
    .insert({
      author_id: userId,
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
    return null;
  }

  const { error: ingError } = await supabase.from("recipe_ingredients").insert(
    resolved.map((r, position) => ({ ...r, recipe_id: created.id, position })),
  );
  if (ingError) {
    console.error("photo-recipe recipe_ingredients insert", ingError);
    await supabase.from("recipes").delete().eq("id", created.id);
    return null;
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

  return { id: created.id, slug: created.slug, title: recipe.title };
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
