import type { Metadata } from "next";
import Link from "next/link";
import { redirect } from "next/navigation";
import { ChevronLeft } from "lucide-react";

import { isFoodLogMeal, mealForNow } from "@/lib/food-log/meals";
import { createClient } from "@/lib/supabase/server";
import { todayIso } from "@/lib/week";

import { FoodEntryForm } from "../food-entry-form";

export const metadata: Metadata = { title: "Apuntar comida" };

// La estimación con IA puede tardar unos segundos: margen para la Server Action.
export const maxDuration = 90;

const ISO_DATE = /^\d{4}-\d{2}-\d{2}$/;

export default async function NewFoodEntryPage({
  searchParams,
}: {
  searchParams: Promise<{ fecha?: string; comida?: string }>;
}) {
  const params = await searchParams;
  const today = todayIso();
  const date = params.fecha && ISO_DATE.test(params.fecha) && params.fecha <= today ? params.fecha : today;
  const meal = isFoodLogMeal(params.comida) ? params.comida : mealForNow();

  const supabase = await createClient();
  const {
    data: { user },
  } = await supabase.auth.getUser();
  if (!user) redirect("/login?next=/diario/nuevo");

  return (
    <div className="mx-auto max-w-2xl space-y-5">
      <Link
        href={`/diario?fecha=${date}`}
        className="inline-flex items-center gap-1 text-sm text-muted-foreground hover:text-foreground"
      >
        <ChevronLeft className="size-4" aria-hidden />
        Diario
      </Link>
      <header className="space-y-1">
        <h1 className="text-2xl font-bold tracking-tight">Apuntar comida</h1>
        <p className="text-muted-foreground">
          Haz una foto de lo que vas a comer y la IA calcula las calorías y los macros. Puedes
          corregirlos antes de guardar.
        </p>
      </header>
      <FoodEntryForm
        userId={user.id}
        initial={{
          id: null,
          date,
          meal,
          title: "",
          description: "",
          kcal: null,
          protein_g: null,
          carbs_g: null,
          fat_g: null,
          fiber_g: null,
          processing_level: null,
          photoUrl: null,
        }}
      />
    </div>
  );
}
