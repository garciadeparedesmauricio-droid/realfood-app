"use server";

import { revalidatePath } from "next/cache";
import { redirect } from "next/navigation";

import { estimateFood, FoodEstimateError, type FoodPhoto } from "@/lib/food-log/ai";
import { FOOD_LOG_BUCKET, isFoodLogMeal, type FoodLogMeal } from "@/lib/food-log/meals";
import { sanitizeEstimate, type FoodEstimate } from "@/lib/food-log/schema";
import { createClient } from "@/lib/supabase/server";
import type { Enums, Json } from "@/types/database";

const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;
const ISO_DATE = /^\d{4}-\d{2}-\d{2}$/;
const PROCESSING = ["real_food", "acceptable_processed", "ultra_processed"] as const;

export type AnalyzeResult =
  | { ok: true; analysisId: string; estimate: FoodEstimate }
  | { ok: false; error: string };

export type SaveResult = { ok: true; date: string } | { ok: false; error: string };

export type FoodEntryInput = {
  id?: string | null;
  analysisId?: string | null;
  photoPath?: string | null;
  date: string;
  meal: FoodLogMeal;
  title: string;
  description: string;
  kcal: number;
  protein_g: number;
  carbs_g: number;
  fat_g: number;
  fiber_g: number | null;
  processing_level: Enums<"processing_level"> | null;
};

async function getUser() {
  const supabase = await createClient();
  const {
    data: { user },
  } = await supabase.auth.getUser();
  return { supabase, user };
}

function mediaTypeOf(path: string): FoodPhoto["mediaType"] {
  if (path.endsWith(".png")) return "image/png";
  if (path.endsWith(".webp")) return "image/webp";
  return "image/jpeg";
}

/**
 * Estima kcal y macros con IA a partir de la foto ya subida a
 * food-log-photos/<user>/<uuid>.jpg y/o de una descripción. No guarda nada en
 * el diario: el usuario revisa y corrige antes de guardar.
 */
export async function analyzeFood(input: {
  analysisId: string;
  photoPath: string | null;
  description: string;
}): Promise<AnalyzeResult> {
  const { supabase, user } = await getUser();
  if (!user) return { ok: false, error: "Entra con tu cuenta para apuntar comidas." };

  const description = (input.description ?? "").trim().slice(0, 300) || null;
  const photoPath = input.photoPath || null;
  if (!UUID.test(input.analysisId)) return { ok: false, error: "Vuelve a intentarlo." };
  if (photoPath && !(photoPath.startsWith(`${user.id}/`) && photoPath.length <= 200)) {
    return { ok: false, error: "No hemos recibido bien la foto. Vuelve a hacerla." };
  }
  if (!photoPath && !description) {
    return { ok: false, error: "Haz una foto o describe lo que has comido." };
  }

  // El trigger aplica el límite diario.
  const { error: insertError } = await supabase
    .from("food_photo_analyses")
    .insert({ id: input.analysisId, photo_path: photoPath, description });
  if (insertError) {
    return {
      ok: false,
      error: insertError.code === "P0001" ? insertError.message : "No hemos podido empezar el análisis.",
    };
  }

  const fail = async (message: string) => {
    await supabase
      .from("food_photo_analyses")
      .update({ status: "failed", error_message: message, completed_at: new Date().toISOString() })
      .eq("id", input.analysisId);
    return { ok: false as const, error: message };
  };

  let photo: FoodPhoto | null = null;
  if (photoPath) {
    const { data, error } = await supabase.storage.from(FOOD_LOG_BUCKET).download(photoPath);
    if (error || !data) return fail("No hemos podido leer la foto.");
    photo = {
      mediaType: mediaTypeOf(photoPath),
      base64: Buffer.from(await data.arrayBuffer()).toString("base64"),
    };
  }

  let ai;
  try {
    ai = await estimateFood({ photo, description });
  } catch (error) {
    console.error("food-log AI error", error);
    return fail(
      error instanceof FoodEstimateError
        ? error.message
        : "La IA no ha podido analizar la foto. Vuelve a intentarlo o apúntalo a mano.",
    );
  }

  if (!ai.output.usable) {
    return fail(ai.output.message_es || "No vemos comida en la foto. Prueba con otra o apúntalo a mano.");
  }

  const estimate = sanitizeEstimate(ai.output);
  await supabase
    .from("food_photo_analyses")
    .update({
      status: "completed",
      result: estimate as unknown as Json,
      model: ai.model,
      input_tokens: ai.inputTokens,
      output_tokens: ai.outputTokens,
      completed_at: new Date().toISOString(),
    })
    .eq("id", input.analysisId);

  return { ok: true, analysisId: input.analysisId, estimate };
}

function num(value: unknown, min: number, max: number, decimals = 1) {
  const n = Number(value);
  if (!Number.isFinite(n) || n < min || n > max) return null;
  const f = 10 ** decimals;
  return Math.round(n * f) / f;
}

/** Crea o actualiza una entrada del diario. */
export async function saveFoodEntry(input: FoodEntryInput): Promise<SaveResult> {
  const { supabase, user } = await getUser();
  if (!user) return { ok: false, error: "Entra con tu cuenta para apuntar comidas." };

  const title = (input.title ?? "").trim().slice(0, 120);
  const description = (input.description ?? "").trim().slice(0, 500) || null;
  const kcal = num(input.kcal, 0, 5000, 0);
  const protein = num(input.protein_g ?? 0, 0, 500);
  const carbs = num(input.carbs_g ?? 0, 0, 800);
  const fat = num(input.fat_g ?? 0, 0, 500);
  const fiber = input.fiber_g == null ? null : num(input.fiber_g, 0, 200);
  const processing =
    input.processing_level && (PROCESSING as readonly string[]).includes(input.processing_level)
      ? input.processing_level
      : null;

  if (!ISO_DATE.test(input.date) || Number.isNaN(Date.parse(input.date)))
    return { ok: false, error: "La fecha no es válida." };
  if (!isFoodLogMeal(input.meal)) return { ok: false, error: "Elige en qué comida lo apuntas." };
  if (!title) return { ok: false, error: "Ponle un nombre a lo que has comido." };
  if (kcal == null) return { ok: false, error: "Las calorías tienen que estar entre 0 y 5.000." };
  if (protein == null || carbs == null || fat == null || (input.fiber_g != null && fiber == null))
    return { ok: false, error: "Revisa los macros: algún número no es válido." };

  // ¿Ha cambiado el usuario los números de la IA?
  let analysisId: string | null = null;
  let isEdited = false;
  if (input.analysisId && UUID.test(input.analysisId)) {
    const { data: analysis } = await supabase
      .from("food_photo_analyses")
      .select("id, result")
      .eq("id", input.analysisId)
      .maybeSingle();
    if (analysis) {
      analysisId = analysis.id;
      const r = (analysis.result ?? {}) as Partial<FoodEstimate>;
      isEdited =
        r.kcal !== kcal ||
        r.protein_g !== protein ||
        r.carbs_g !== carbs ||
        r.fat_g !== fat;
    }
  }

  const values = {
    log_date: input.date,
    meal: input.meal,
    title,
    description,
    kcal,
    protein_g: protein,
    carbs_g: carbs,
    fat_g: fat,
    fiber_g: fiber,
    processing_level: processing,
  };

  if (input.id) {
    if (!UUID.test(input.id)) return { ok: false, error: "No encontramos esa comida." };
    const { data: current } = await supabase
      .from("food_log_entries")
      .select("kcal, protein_g, carbs_g, fat_g, is_edited, source")
      .eq("id", input.id)
      .maybeSingle();
    if (!current) return { ok: false, error: "No encontramos esa comida." };
    const changed =
      Number(current.kcal) !== kcal ||
      Number(current.protein_g) !== protein ||
      Number(current.carbs_g) !== carbs ||
      Number(current.fat_g) !== fat;
    const { error } = await supabase
      .from("food_log_entries")
      .update({ ...values, is_edited: current.is_edited || (current.source === "ai" && changed) })
      .eq("id", input.id);
    if (error) return { ok: false, error: "No hemos podido guardar los cambios." };
  } else {
    const photoPath =
      input.photoPath && input.photoPath.startsWith(`${user.id}/`) ? input.photoPath : null;
    const { error } = await supabase.from("food_log_entries").insert({
      ...values,
      photo_path: photoPath,
      source: analysisId ? "ai" : "manual",
      is_edited: isEdited,
      analysis_id: analysisId,
    });
    if (error) {
      console.error("food-log insert error", error);
      return { ok: false, error: "No hemos podido apuntar la comida." };
    }
  }

  revalidatePath("/diario");
  revalidatePath("/seguimiento");
  return { ok: true, date: input.date };
}

/** Borra una entrada del diario (y su foto). */
export async function deleteFoodEntry(formData: FormData) {
  const id = String(formData.get("entry") ?? "");
  const { supabase, user } = await getUser();
  if (!user) redirect("/login?next=/diario");
  if (!UUID.test(id)) return;

  const { data: entry } = await supabase
    .from("food_log_entries")
    .select("log_date, photo_path")
    .eq("id", id)
    .maybeSingle();
  if (!entry) return;

  await supabase.from("food_log_entries").delete().eq("id", id);
  if (entry.photo_path) {
    await supabase.storage.from(FOOD_LOG_BUCKET).remove([entry.photo_path]);
  }

  revalidatePath("/diario");
  revalidatePath("/seguimiento");
  redirect(`/diario?fecha=${entry.log_date}`);
}
