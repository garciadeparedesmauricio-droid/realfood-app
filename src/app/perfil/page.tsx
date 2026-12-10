import type { Metadata } from "next";
import Link from "next/link";
import { redirect } from "next/navigation";
import { Flame, Target } from "lucide-react";

import { buttonVariants } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { createClient } from "@/lib/supabase/server";
import { formatNumber } from "@/lib/utils";

import { ProfileForm } from "./profile-form";

export const metadata: Metadata = { title: "Mi perfil" };

const FIELD_NAMES: Record<string, string> = {
  sex: "sexo",
  birth_date: "fecha de nacimiento",
  height_cm: "altura",
  weight_kg: "peso",
  activity_level: "actividad física",
};

export default async function ProfilePage() {
  const supabase = await createClient();
  const {
    data: { user },
  } = await supabase.auth.getUser();
  if (!user) redirect("/login?next=/perfil");

  const [
    profile,
    targets,
    allergens,
    diets,
    equipment,
    myAllergens,
    myDiets,
    myEquipment,
  ] = await Promise.all([
    supabase
      .from("profiles")
      .select(
        "display_name, sex, birth_date, height_cm, weight_kg, activity_level, goal, meals_per_day, default_servings",
      )
      .eq("id", user.id)
      .single(),
    supabase.rpc("get_my_nutrition_targets"),
    supabase.from("allergens").select("code, name_es").order("sort_order"),
    supabase.from("diets").select("code, name_es").order("sort_order"),
    supabase
      .from("kitchen_equipment")
      .select("code, name_es")
      .order("sort_order"),
    supabase.from("profile_allergens").select("allergen_code"),
    supabase.from("profile_diets").select("diet_code"),
    supabase.from("profile_equipment").select("equipment_code"),
  ]);

  if (!profile.data) {
    return (
      <p className="text-muted-foreground">
        No hemos encontrado tu perfil. Cierra sesión y vuelve a entrar.
      </p>
    );
  }

  const t = targets.data?.[0];
  const missing = (t?.missing_fields ?? []).map((f) => FIELD_NAMES[f] ?? f);

  return (
    <div className="mx-auto max-w-3xl space-y-8">
      <section className="space-y-1">
        <h1 className="text-2xl font-bold tracking-tight">Mi perfil</h1>
        <p className="text-muted-foreground">{user.email}</p>
      </section>

      <Card>
        <CardHeader className="pb-3">
          <CardTitle className="flex items-center gap-2 text-base">
            <Target className="size-4 text-primary" aria-hidden />
            Tus calorías
          </CardTitle>
        </CardHeader>
        <CardContent>
          {t?.target_kcal ? (
            <div className="space-y-4">
              <dl className="grid grid-cols-3 gap-3 text-center">
                <div className="rounded-lg bg-muted p-3">
                  <dt className="text-xs text-muted-foreground">
                    TMB (en reposo)
                  </dt>
                  <dd className="text-lg font-semibold tabular-nums">
                    {formatNumber(t.bmr_kcal)}
                  </dd>
                </div>
                <div className="rounded-lg bg-muted p-3">
                  <dt className="text-xs text-muted-foreground">
                    GET (con actividad)
                  </dt>
                  <dd className="text-lg font-semibold tabular-nums">
                    {formatNumber(t.tdee_kcal)}
                  </dd>
                </div>
                <div className="rounded-lg bg-primary p-3 text-primary-foreground">
                  <dt className="text-xs opacity-80">Tu objetivo</dt>
                  <dd className="text-lg font-semibold tabular-nums">
                    {formatNumber(t.target_kcal)}
                  </dd>
                </div>
              </dl>
              <p className="text-sm text-muted-foreground">
                Reparto diario: proteína {t.protein_g} g, hidratos {t.carbs_g} g
                y grasa {t.fat_g} g. Son valores orientativos; si tienes una
                condición médica, consulta con un profesional.
              </p>
              <Link href="/plan" className={buttonVariants({ size: "sm" })}>
                <Flame aria-hidden />
                Ir a mi plan semanal
              </Link>
            </div>
          ) : (
            <p className="text-sm">
              Para calcularlas nos falta:{" "}
              <span className="font-medium">{missing.join(", ")}</span>.
            </p>
          )}
        </CardContent>
      </Card>

      <ProfileForm
        profile={profile.data}
        allergens={allergens.data ?? []}
        diets={diets.data ?? []}
        equipment={equipment.data ?? []}
        selected={{
          allergens: (myAllergens.data ?? []).map((a) => a.allergen_code),
          diets: (myDiets.data ?? []).map((d) => d.diet_code),
          equipment: (myEquipment.data ?? []).map((e) => e.equipment_code),
        }}
      />

      <p className="border-t pt-4 text-sm text-muted-foreground">
        ¿Quieres irte?{" "}
        <Link href="/eliminar-cuenta" className="text-destructive underline">
          Eliminar mi cuenta y mis datos
        </Link>
      </p>
    </div>
  );
}
