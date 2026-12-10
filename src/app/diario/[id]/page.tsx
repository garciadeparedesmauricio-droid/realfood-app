import type { Metadata } from "next";
import Link from "next/link";
import { notFound, redirect } from "next/navigation";
import { ChevronLeft, Trash2 } from "lucide-react";

import { Button } from "@/components/ui/button";
import { FOOD_LOG_BUCKET } from "@/lib/food-log/meals";
import { createClient } from "@/lib/supabase/server";

import { deleteFoodEntry } from "../actions";
import { FoodEntryForm } from "../food-entry-form";

export const metadata: Metadata = { title: "Editar comida" };

const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

export default async function EditFoodEntryPage({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  if (!UUID.test(id)) notFound();

  const supabase = await createClient();
  const {
    data: { user },
  } = await supabase.auth.getUser();
  if (!user) redirect(`/login?next=/diario/${id}`);

  const { data: entry } = await supabase
    .from("food_log_entries")
    .select(
      "id, log_date, meal, title, description, photo_path, kcal, protein_g, carbs_g, fat_g, fiber_g, processing_level",
    )
    .eq("id", id)
    .maybeSingle();
  if (!entry) notFound();

  const { data: signed } = entry.photo_path
    ? await supabase.storage.from(FOOD_LOG_BUCKET).createSignedUrl(entry.photo_path, 3600)
    : { data: null };

  return (
    <div className="mx-auto max-w-2xl space-y-5">
      <Link
        href={`/diario?fecha=${entry.log_date}`}
        className="inline-flex items-center gap-1 text-sm text-muted-foreground hover:text-foreground"
      >
        <ChevronLeft className="size-4" aria-hidden />
        Diario
      </Link>
      <h1 className="text-2xl font-bold tracking-tight">Editar comida</h1>
      <FoodEntryForm
        userId={user.id}
        initial={{
          id: entry.id,
          date: entry.log_date,
          meal: entry.meal,
          title: entry.title,
          description: entry.description ?? "",
          kcal: Number(entry.kcal),
          protein_g: Number(entry.protein_g),
          carbs_g: Number(entry.carbs_g),
          fat_g: Number(entry.fat_g),
          fiber_g: entry.fiber_g == null ? null : Number(entry.fiber_g),
          processing_level: entry.processing_level,
          photoUrl: signed?.signedUrl ?? null,
        }}
      />
      <form action={deleteFoodEntry} className="border-t pt-4">
        <input type="hidden" name="entry" value={entry.id} />
        <Button type="submit" variant="outline" className="text-destructive">
          <Trash2 aria-hidden />
          Borrar del diario
        </Button>
      </form>
    </div>
  );
}
