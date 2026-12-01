import { RecipeCard } from "@/components/recipe-card";
import { createClient } from "@/lib/supabase/server";

export const revalidate = 60;

export default async function HomePage() {
  const supabase = await createClient();
  const { data: recipes, error } = await supabase
    .from("recipes")
    .select(
      "slug, title, description, image_path, total_minutes, servings, kcal_per_serving, protein_per_serving, carbs_per_serving, fat_per_serving, cost_per_serving, processing_level",
    )
    .eq("status", "published")
    .eq("is_public", true)
    .order("published_at", { ascending: false })
    .limit(24);

  return (
    <div className="space-y-6">
      <section className="space-y-1">
        <h1 className="text-2xl font-bold tracking-tight">Recetas de comida real</h1>
        <p className="text-muted-foreground">
          Platos sencillos con materia prima, AOVE y cero azúcares añadidos. Macros y coste por
          ración calculados al momento.
        </p>
      </section>

      {error ? (
        <p className="rounded-md border border-destructive/40 bg-destructive/10 p-4 text-sm">
          No hemos podido cargar las recetas. Inténtalo de nuevo en unos segundos.
        </p>
      ) : recipes && recipes.length > 0 ? (
        <ul className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {recipes.map((recipe) => (
            <li key={recipe.slug}>
              <RecipeCard recipe={recipe} />
            </li>
          ))}
        </ul>
      ) : (
        <p className="text-muted-foreground">Todavía no hay recetas publicadas.</p>
      )}
    </div>
  );
}
