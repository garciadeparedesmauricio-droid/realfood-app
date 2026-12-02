"use server";

import { revalidatePath } from "next/cache";
import { redirect } from "next/navigation";

import { createClient } from "@/lib/supabase/server";
import { todayIso } from "@/lib/week";

const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

export type MeasureState = { error?: string; message?: string };

async function requireUser() {
  const supabase = await createClient();
  const {
    data: { user },
  } = await supabase.auth.getUser();
  if (!user) redirect("/login?next=/seguimiento");
  return { supabase, user };
}

function decimal(value: FormDataEntryValue | null) {
  const raw = String(value ?? "").trim().replace(",", ".");
  if (!raw) return null;
  const n = Number(raw);
  return Number.isFinite(n) ? Math.round(n * 10) / 10 : Number.NaN;
}

/** Marca una comida del plan como hecha (o la desmarca). */
export async function toggleMealDone(formData: FormData) {
  const id = String(formData.get("entry") ?? "");
  if (!UUID.test(id)) return;
  const done = formData.get("done") === "1";
  const { supabase } = await requireUser();
  await supabase.from("meal_plan_entries").update({ is_done: done }).eq("id", id);
  revalidatePath("/seguimiento");
  revalidatePath("/plan");
}

/** Suma o resta un vaso de agua al día de hoy. */
export async function addWater(formData: FormData) {
  const ml = Number.parseInt(String(formData.get("ml") ?? ""), 10);
  if (![250, -250, 500].includes(ml)) return;
  const { supabase } = await requireUser();
  await supabase.rpc("add_water", { p_date: todayIso(), p_ml: ml });
  revalidatePath("/seguimiento");
}

/** Guarda el peso (y la cintura) de hoy y actualiza el peso del perfil. */
export async function saveMeasurement(
  _prev: MeasureState,
  formData: FormData,
): Promise<MeasureState> {
  const weight = decimal(formData.get("weight_kg"));
  const waist = decimal(formData.get("waist_cm"));

  if (weight == null && waist == null)
    return { error: "Escribe tu peso o tu cintura." };
  if (weight != null && !(weight >= 20 && weight <= 400))
    return { error: "El peso tiene que estar entre 20 y 400 kg." };
  if (waist != null && !(waist >= 30 && waist <= 300))
    return { error: "La cintura tiene que estar entre 30 y 300 cm." };

  const { supabase, user } = await requireUser();
  const today = todayIso();

  const { error } = await supabase.from("body_measurements").upsert(
    {
      profile_id: user.id,
      measured_on: today,
      weight_kg: weight,
      waist_cm: waist,
    },
    { onConflict: "profile_id,measured_on" },
  );
  if (error) return { error: "No hemos podido guardar la medida." };

  // El peso nuevo recalcula tus calorías objetivo.
  if (weight != null && weight >= 30 && weight <= 350) {
    await supabase.from("profiles").update({ weight_kg: weight }).eq("id", user.id);
  }

  revalidatePath("/seguimiento");
  revalidatePath("/plan");
  revalidatePath("/perfil");
  return { message: "Guardado. Tu objetivo se ha recalculado." };
}

export async function removeMeasurement(formData: FormData) {
  const id = String(formData.get("measurement") ?? "");
  if (!UUID.test(id)) return;
  const { supabase } = await requireUser();
  await supabase.from("body_measurements").delete().eq("id", id);
  revalidatePath("/seguimiento");
}
