import type { Metadata } from "next";
import Link from "next/link";
import { redirect } from "next/navigation";
import { Camera, ChevronRight, CircleAlert } from "lucide-react";

import { recipeImageUrl } from "@/components/recipe-card";
import { createClient } from "@/lib/supabase/server";
import { formatNumber } from "@/lib/utils";
import { PhotoRecipeForm } from "./photo-recipe-form";

export const metadata: Metadata = {
  title: "Receta con fotos",
  description: "Haz fotos de lo que tienes en casa y la IA te propone una receta de comida real.",
};

// El análisis con IA puede tardar ~40 s: margen para la Server Action.
export const maxDuration = 120;

export default async function PhotoRecipePage() {
  const supabase = await createClient();
  const {
    data: { user },
  } = await supabase.auth.getUser();
  if (!user) redirect("/login?next=/receta-con-fotos");

  const { data: scans } = await supabase
    .from("photo_recipe_scans")
    .select(
      "id, mode, status, error_message, created_at, recipes(slug, title, image_path, kcal_per_serving, protein_per_serving)",
    )
    .order("created_at", { ascending: false })
    .limit(20);

  const dateFormat = new Intl.DateTimeFormat("es-ES", { day: "numeric", month: "short" });

  return (
    <div className="mx-auto max-w-2xl space-y-8">
      <header className="space-y-1">
        <h1 className="flex items-center gap-2 text-2xl font-bold tracking-tight">
          <Camera className="size-6 text-primary" aria-hidden />
          Receta con fotos
        </h1>
        <p className="text-muted-foreground">
          Haz de 3 a 5 fotos de lo que tienes en la nevera o de un plato que te guste. Te
          proponemos una receta de comida real con sus macros, lista para añadir a tu plan.
        </p>
      </header>

      <PhotoRecipeForm userId={user.id} />

      {scans && scans.length > 0 && (
        <section className="space-y-3">
          <h2 className="text-lg font-semibold">Tus recetas con fotos</h2>
          <ul className="divide-y rounded-xl border">
            {scans.map((scan) => {
              const recipe = scan.recipes;
              const image = recipe ? recipeImageUrl(recipe.image_path) : null;
              const when = dateFormat.format(new Date(scan.created_at));
              if (recipe) {
                return (
                  <li key={scan.id}>
                    <Link
                      href={`/recetas/${recipe.slug}`}
                      className="flex items-center gap-3 px-4 py-3 hover:bg-accent"
                    >
                      <div className="size-12 shrink-0 overflow-hidden rounded-lg bg-muted">
                        {image && (
                          // eslint-disable-next-line @next/next/no-img-element
                          <img src={image} alt="" className="size-full object-cover" />
                        )}
                      </div>
                      <div className="min-w-0 flex-1">
                        <p className="truncate font-medium">{recipe.title}</p>
                        <p className="text-xs text-muted-foreground">
                          {when} · {scan.mode === "dish" ? "Plato" : "Lo que tenía"} ·{" "}
                          {formatNumber(Math.round(recipe.kcal_per_serving))} kcal ·{" "}
                          {formatNumber(recipe.protein_per_serving)} g proteína
                        </p>
                      </div>
                      <ChevronRight className="size-4 text-muted-foreground" aria-hidden />
                    </Link>
                  </li>
                );
              }
              return (
                <li key={scan.id} className="flex items-start gap-3 px-4 py-3 text-sm">
                  <CircleAlert className="mt-0.5 size-4 shrink-0 text-muted-foreground" aria-hidden />
                  <span className="text-muted-foreground">
                    {when} ·{" "}
                    {scan.status === "pending"
                      ? "Análisis sin terminar"
                      : scan.status === "failed"
                        ? scan.error_message ?? "No se pudo crear la receta"
                        : "Receta borrada"}
                  </span>
                </li>
              );
            })}
          </ul>
        </section>
      )}
    </div>
  );
}
