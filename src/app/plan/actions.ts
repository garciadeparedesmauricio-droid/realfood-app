"use server";

import { revalidatePath } from "next/cache";
import { redirect } from "next/navigation";

import { createClient } from "@/lib/supabase/server";
import { MEAL_ORDER } from "@/lib/labels";
import { isValidMonday } from "@/lib/week";
import type { Enums } from "@/types/database";

export type PlanActionState = { error?: string; message?: string };

const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

async function requireUser() {
  const supabase = await createClient();
  const {
    data: { user },
  } = await supabase.auth.getUser();
  if (!user) redirect("/login?next=/plan");
  return { supabase, user };
}

function int(value: FormDataEntryValue | null, min: number, max: number) {
  const n = Number.parseInt(String(value ?? ""), 10);
  return Number.isFinite(n) && n >= min && n <= max ? n : null;
}

/** Rellena (o rehace) la semana con el plan automático. */
export async function generatePlan(formData: FormData) {
  const week = formData.get("week");
  if (!isValidMonday(week)) return;
  const replace = formData.get("replace") === "1";

  const { supabase } = await requireUser();
  await supabase.rpc("generate_meal_plan", {
    p_week_start: week,
    p_replace: replace,
  });
  revalidatePath("/plan");
}

export async function removeEntry(formData: FormData) {
  const id = String(formData.get("entry") ?? "");
  if (!UUID.test(id)) return;
  const { supabase } = await requireUser();
  await supabase.from("meal_plan_entries").delete().eq("id", id);
  revalidatePath("/plan");
}

/** Cambia las raciones que se come el usuario (afecta a sus kcal del día). */
export async function setEatenServings(formData: FormData) {
  const id = String(formData.get("entry") ?? "");
  const eaten = Number(String(formData.get("eaten") ?? "").replace(",", "."));
  if (!UUID.test(id) || !Number.isFinite(eaten) || eaten <= 0 || eaten > 10)
    return;
  const { supabase } = await requireUser();
  await supabase
    .from("meal_plan_entries")
    .update({ eaten_servings: Math.round(eaten * 2) / 2 })
    .eq("id", id);
  revalidatePath("/plan");
}

/** Añade una receta a un hueco del plan (desde la ficha de receta). */
export async function addToPlan(
  _prev: PlanActionState,
  formData: FormData,
): Promise<PlanActionState> {
  const recipeId = String(formData.get("recipe") ?? "");
  const week = formData.get("week");
  const day = int(formData.get("day"), 1, 7);
  const servings = int(formData.get("servings"), 1, 24) ?? 1;
  const meal = String(formData.get("meal") ?? "") as Enums<"meal_type">;

  if (
    !UUID.test(recipeId) ||
    !isValidMonday(week) ||
    !day ||
    !MEAL_ORDER.includes(meal)
  ) {
    return { error: "Elige un día y una comida." };
  }

  const { supabase, user } = await requireUser();

  const { data: plan, error: planError } = await supabase
    .from("meal_plans")
    .upsert(
      { profile_id: user.id, week_start: week },
      { onConflict: "profile_id,week_start" },
    )
    .select("id")
    .single();
  if (planError || !plan)
    return { error: "No hemos podido crear el plan de esa semana." };

  const { error } = await supabase.from("meal_plan_entries").insert({
    plan_id: plan.id,
    day_of_week: day,
    meal_type: meal,
    recipe_id: recipeId,
    servings,
  });
  if (error) return { error: "No hemos podido añadir la receta al plan." };

  revalidatePath("/plan");
  return { message: "Añadida a tu plan." };
}
