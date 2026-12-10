import type { Metadata } from "next";
import Image from "next/image";
import Link from "next/link";
import { notFound } from "next/navigation";
import { cache } from "react";
import { Camera, ChefHat, Clock, Euro, Minus, Plus, Trash2 } from "lucide-react";

import { deleteOwnRecipe } from "@/app/receta-con-fotos/actions";
import { AddToPlanForm } from "@/components/add-to-plan-form";
import { MacroPills } from "@/components/macro-pills";
import { ProcessingBadge } from "@/components/processing-badge";
import { recipeImageUrl } from "@/components/recipe-card";
import { Badge } from "@/components/ui/badge";
import { Button, buttonVariants } from "@/components/ui/button";
import { mostSpecificDiets } from "@/lib/diets";
import { DIFFICULTY, MEAL_TYPE, UNIT } from "@/lib/labels";
import { createClient, getCurrentUserId } from "@/lib/supabase/server";
import { cn, formatEuro, formatMinutes, formatNumber } from "@/lib/utils";
import { addDays, formatWeekRange, isoDayOfWeek, mondayOf, todayIso } from "@/lib/week";

type Params = Promise<{ slug: string }>;
type SearchParams = Promise<{ raciones?: string }>;

type Step = { step: number; text: string; minutes?: number };

const MIN_SERVINGS = 1;
const MAX_SERVINGS = 24;

// Memorizada por petición: generateMetadata y la página comparten la consulta.
const getRecipe = cache(async (slug: string) => {
  const supabase = await createClient();
  const { data } = await supabase
    .from("recipes")
    .select(
      "id, author_id, slug, title, description, steps, tips_es, image_path, prep_minutes, cook_minutes, total_minutes, servings, difficulty, meal_types, kcal_per_serving, protein_per_serving, carbs_per_serving, fat_per_serving, fiber_per_serving, cost_per_serving, processing_level, is_vegan, is_vegetarian, region_code, regions(name_es), recipe_equipment(kitchen_equipment(code, name_es))",
    )
    .eq("slug", slug)
    .maybeSingle();
  return { supabase, recipe: data };
});

export async function generateMetadata({ params }: { params: Params }): Promise<Metadata> {
  const { slug } = await params;
  const { recipe } = await getRecipe(slug);
  return recipe
    ? { title: recipe.title, description: recipe.description ?? undefined }
    : { title: "Receta no encontrada" };
}

export default async function RecipePage({
  params,
  searchParams,
}: {
  params: Params;
  searchParams: SearchParams;
}) {
  const { slug } = await params;
  const { raciones } = await searchParams;
  const { supabase, recipe } = await getRecipe(slug);
  if (!recipe) notFound();

  const requested = Number.parseInt(raciones ?? "", 10);
  const servings = Number.isFinite(requested)
    ? Math.min(MAX_SERVINGS, Math.max(MIN_SERVINGS, requested))
    : recipe.servings;

  const [{ data: ingredients }, { data: allergens }, userId, dietCodes, { data: dietList }] = await Promise.all([
    supabase.rpc("get_scaled_recipe_ingredients", {
      p_recipe_id: recipe.id,
      p_servings: servings,
    }),
    supabase
      .from("recipe_allergens")
      .select("allergens(code, name_es)")
      .eq("recipe_id", recipe.id),
    getCurrentUserId(),
    // diet_codes es una columna calculada (función de la BD): dietas marcadas
    // por el editor y las que se deducen de ingredientes y macros.
    supabase
      .from("recipes")
      .select("diet_codes")
      .eq("id", recipe.id)
      .maybeSingle()
      .then(({ data }) => ((data as unknown as { diet_codes: string[] } | null)?.diet_codes ?? [])),
    supabase.from("diets").select("code, name_es, description_es"),
  ]);

  const today = todayIso();
  const thisWeek = mondayOf(today);
  const planWeeks = [0, 1, 2].map((n) => {
    const value = addDays(thisWeek, n * 7);
    return { value, label: n === 0 ? "Esta semana" : n === 1 ? "La próxima" : formatWeekRange(value) };
  });

  const steps = (Array.isArray(recipe.steps) ? recipe.steps : []) as Step[];
  const image = recipeImageUrl(recipe.image_path);
  const dietByCode = new Map((dietList ?? []).map((d) => [d.code, d]));
  const diets = mostSpecificDiets(dietCodes)
    .map((code) => dietByCode.get(code))
    .filter((d) => d !== undefined);
  const equipment = recipe.recipe_equipment.map((e) => e.kitchen_equipment).filter(Boolean);
  const allergenNames = (allergens ?? []).map((a) => a.allergens?.name_es).filter(Boolean);

  const isOwn = !!userId && recipe.author_id === userId;
  const servingsHref = (n: number) => `/recetas/${recipe.slug}?raciones=${n}`;

  return (
    <article className="mx-auto max-w-2xl space-y-6">
      {image && (
        <div className="relative aspect-[16/10] w-full overflow-hidden rounded-xl bg-muted">
          <Image src={image} alt="" fill priority sizes="(min-width: 672px) 672px, 100vw" quality={70} className="object-cover" />
        </div>
      )}

      <header className="space-y-3">
        <div className="flex flex-wrap items-center gap-2">
          {isOwn && (
            <Badge className="gap-1">
              <Camera className="size-3" aria-hidden />
              Tu receta
            </Badge>
          )}
          <ProcessingBadge level={recipe.processing_level} />
          {recipe.region_code && recipe.regions && (
            <Link href={`/recetas-de-la-abuela?region=${recipe.region_code}`}>
              <Badge variant="outline">Receta de la abuela · {recipe.regions.name_es}</Badge>
            </Link>
          )}
          {diets.map((d) => (
            <Link key={d.code} href={`/recetas?dieta=${d.code}`} title={d.description_es ?? undefined}>
              <Badge variant={d.code === "vegan" || d.code === "vegetarian" ? "secondary" : "outline"}>
                {d.name_es}
              </Badge>
            </Link>
          ))}
        </div>
        <h1 className="text-2xl font-bold tracking-tight">{recipe.title}</h1>
        {recipe.description && <p className="text-muted-foreground">{recipe.description}</p>}
        <div className="flex flex-wrap gap-x-4 gap-y-1 text-sm text-muted-foreground">
          <span className="inline-flex items-center gap-1">
            <Clock className="size-4" aria-hidden />
            {formatMinutes(recipe.total_minutes)}
            {recipe.cook_minutes > 0 && ` (${recipe.prep_minutes} prep. + ${recipe.cook_minutes} cocción)`}
          </span>
          <span className="inline-flex items-center gap-1">
            <ChefHat className="size-4" aria-hidden />
            {DIFFICULTY[recipe.difficulty]}
          </span>
          <span className="inline-flex items-center gap-1">
            <Euro className="size-4" aria-hidden />
            {formatEuro(recipe.cost_per_serving)} por ración
          </span>
        </div>
        {recipe.meal_types.length > 0 && (
          <p className="text-sm text-muted-foreground">
            Ideal para: {recipe.meal_types.map((m) => MEAL_TYPE[m].toLowerCase()).join(", ")}
          </p>
        )}
      </header>

      <section className="space-y-2">
        <h2 className="text-sm font-semibold uppercase tracking-wide text-muted-foreground">
          Por ración
        </h2>
        <MacroPills
          macros={{
            kcal: recipe.kcal_per_serving,
            protein: recipe.protein_per_serving,
            carbs: recipe.carbs_per_serving,
            fat: recipe.fat_per_serving,
          }}
        />
        <p className="text-xs text-muted-foreground">
          Fibra: {formatNumber(recipe.fiber_per_serving)} g. Valores orientativos.
        </p>
      </section>

      {userId ? (
        <AddToPlanForm
          recipeId={recipe.id}
          servings={servings}
          mealTypes={recipe.meal_types}
          weeks={planWeeks}
          defaultDay={isoDayOfWeek(today)}
        />
      ) : (
        <p className="rounded-xl border p-4 text-sm">
          <Link
            href={`/login?next=/recetas/${recipe.slug}`}
            className="font-medium text-primary underline-offset-4 hover:underline"
          >
            Entra
          </Link>{" "}
          para añadir esta receta a tu plan semanal.
        </p>
      )}

      <section className="space-y-3">
        <div className="flex items-center justify-between gap-4">
          <h2 className="text-lg font-semibold">Ingredientes</h2>
          <div className="flex items-center gap-2" aria-label="Número de raciones">
            <Link
              href={servingsHref(Math.max(MIN_SERVINGS, servings - 1))}
              aria-label="Una ración menos"
              aria-disabled={servings <= MIN_SERVINGS}
              className={cn(
                buttonVariants({ variant: "outline", size: "icon" }),
                "size-8",
                servings <= MIN_SERVINGS && "pointer-events-none opacity-50",
              )}
              scroll={false}
            >
              <Minus aria-hidden />
            </Link>
            <span className="min-w-20 text-center text-sm font-medium tabular-nums">
              {servings} {servings === 1 ? "ración" : "raciones"}
            </span>
            <Link
              href={servingsHref(Math.min(MAX_SERVINGS, servings + 1))}
              aria-label="Una ración más"
              aria-disabled={servings >= MAX_SERVINGS}
              className={cn(
                buttonVariants({ variant: "outline", size: "icon" }),
                "size-8",
                servings >= MAX_SERVINGS && "pointer-events-none opacity-50",
              )}
              scroll={false}
            >
              <Plus aria-hidden />
            </Link>
          </div>
        </div>
        <ul className="divide-y rounded-xl border">
          {(ingredients ?? []).map((ing) => {
            const unit = UNIT[ing.unit];
            return (
              <li key={ing.ingredient_id} className="flex items-baseline justify-between gap-3 px-4 py-2.5">
                <span>
                  <span className="font-medium">{ing.name_es}</span>
                  {ing.preparation_es && (
                    <span className="text-muted-foreground">, {ing.preparation_es}</span>
                  )}
                  {ing.is_optional && <span className="text-muted-foreground"> (opcional)</span>}
                </span>
                <span className="shrink-0 text-sm tabular-nums text-muted-foreground">
                  {formatNumber(ing.quantity)} {ing.quantity === 1 ? unit.one : unit.many}
                  {ing.unit !== "g" && ing.unit !== "kg" && ` · ${formatNumber(Math.round(ing.grams))} g`}
                </span>
              </li>
            );
          })}
        </ul>
        {allergenNames.length > 0 && (
          <p className="text-sm">
            <span className="font-medium">Alérgenos:</span> {allergenNames.join(", ")}
          </p>
        )}
        {equipment.length > 0 && (
          <p className="text-sm text-muted-foreground">
            Necesitas: {equipment.map((e) => e!.name_es.toLowerCase()).join(", ")}
          </p>
        )}
      </section>

      <section className="space-y-3">
        <h2 className="text-lg font-semibold">Preparación</h2>
        <ol className="space-y-3">
          {steps.map((step) => (
            <li key={step.step} className="flex gap-3">
              <span className="flex size-7 shrink-0 items-center justify-center rounded-full bg-primary text-sm font-semibold text-primary-foreground">
                {step.step}
              </span>
              <p className="pt-0.5">{step.text}</p>
            </li>
          ))}
        </ol>
        {recipe.tips_es && (
          <p className="rounded-lg bg-accent p-3 text-sm text-accent-foreground">
            <span className="font-medium">Consejo:</span> {recipe.tips_es}
          </p>
        )}
      </section>

      {isOwn && (
        <footer className="flex flex-wrap items-center justify-between gap-3 border-t pt-4 text-sm text-muted-foreground">
          <p>Receta privada: solo la ves tú. Los macros se calculan con el catálogo de ingredientes.</p>
          <form action={deleteOwnRecipe}>
            <input type="hidden" name="recipe" value={recipe.id} />
            <Button type="submit" variant="outline" size="sm" className="text-destructive">
              <Trash2 aria-hidden />
              Borrar receta
            </Button>
          </form>
        </footer>
      )}
    </article>
  );
}
