"use server";

import { revalidatePath } from "next/cache";
import { redirect } from "next/navigation";

import { createClient } from "@/lib/supabase/server";
import type { Enums, TablesUpdate } from "@/types/database";

export type ProfileState = { error?: string; message?: string };

const SEXES = ["male", "female"] as const;
const ACTIVITY = [
  "sedentary",
  "light",
  "moderate",
  "active",
  "very_active",
] as const;
const GOALS = ["fat_loss", "maintenance", "muscle_gain"] as const;
const CODE_RE = /^[a-z_]{2,40}$/;

function text(formData: FormData, key: string) {
  return String(formData.get(key) ?? "").trim();
}

function num(formData: FormData, key: string, min: number, max: number) {
  const raw = text(formData, key).replace(",", ".");
  if (!raw) return { value: null };
  const n = Number(raw);
  return Number.isFinite(n) && n >= min && n <= max
    ? { value: n }
    : { error: true as const };
}

function oneOf<T extends string>(
  value: string,
  options: readonly T[],
): T | null {
  return options.includes(value as T) ? (value as T) : null;
}

function codes(formData: FormData, key: string) {
  return [
    ...new Set(
      formData
        .getAll(key)
        .map(String)
        .filter((c) => CODE_RE.test(c)),
    ),
  ];
}

export async function updateProfile(
  _prev: ProfileState,
  formData: FormData,
): Promise<ProfileState> {
  const supabase = await createClient();
  const {
    data: { user },
  } = await supabase.auth.getUser();
  if (!user) redirect("/login?next=/perfil");

  const height = num(formData, "height_cm", 100, 250);
  const weight = num(formData, "weight_kg", 30, 350);
  const meals = num(formData, "meals_per_day", 2, 6);
  const servings = num(formData, "default_servings", 1, 12);
  if ("error" in height)
    return { error: "La altura tiene que estar entre 100 y 250 cm." };
  if ("error" in weight)
    return { error: "El peso tiene que estar entre 30 y 350 kg." };
  if ("error" in meals || "error" in servings)
    return { error: "Revisa las comidas al día y las raciones." };

  const birthDate = text(formData, "birth_date");
  if (birthDate) {
    const date = new Date(`${birthDate}T00:00:00Z`);
    const years = (Date.now() - date.getTime()) / (365.25 * 86_400_000);
    if (Number.isNaN(date.getTime()) || years < 14 || years > 110) {
      return {
        error:
          "Revisa la fecha de nacimiento: la app es para mayores de 14 años.",
      };
    }
  }

  const update: TablesUpdate<"profiles"> = {
    display_name: text(formData, "display_name").slice(0, 80) || null,
    sex: oneOf(text(formData, "sex"), SEXES) as Enums<"biological_sex"> | null,
    birth_date: birthDate || null,
    height_cm: height.value,
    weight_kg: weight.value,
    activity_level: oneOf(text(formData, "activity_level"), ACTIVITY),
    goal: oneOf(text(formData, "goal"), GOALS) ?? "maintenance",
    meals_per_day: meals.value ?? 4,
    default_servings: servings.value ?? 2,
    onboarding_completed: true,
  };

  const { error } = await supabase
    .from("profiles")
    .update(update)
    .eq("id", user.id);
  if (error)
    return { error: "No hemos podido guardar tus datos. Inténtalo de nuevo." };

  // Preferencias: se reemplazan las del usuario por las marcadas.
  const allergens = codes(formData, "allergens");
  const diets = codes(formData, "diets");
  const equipment = codes(formData, "equipment");

  const results = await Promise.all([
    supabase.from("profile_allergens").delete().eq("profile_id", user.id),
    supabase.from("profile_diets").delete().eq("profile_id", user.id),
    supabase.from("profile_equipment").delete().eq("profile_id", user.id),
  ]);
  const inserts = await Promise.all([
    allergens.length
      ? supabase
          .from("profile_allergens")
          .insert(
            allergens.map((c) => ({ profile_id: user.id, allergen_code: c })),
          )
      : { error: null },
    diets.length
      ? supabase
          .from("profile_diets")
          .insert(diets.map((c) => ({ profile_id: user.id, diet_code: c })))
      : { error: null },
    equipment.length
      ? supabase
          .from("profile_equipment")
          .insert(
            equipment.map((c) => ({ profile_id: user.id, equipment_code: c })),
          )
      : { error: null },
  ]);
  if ([...results, ...inserts].some((r) => r.error)) {
    return {
      error:
        "Tus datos se han guardado, pero no las preferencias. Inténtalo de nuevo.",
    };
  }

  revalidatePath("/perfil");
  revalidatePath("/plan");
  return { message: "Datos guardados." };
}
