import Image from "next/image";
import Link from "next/link";
import { Clock, Euro, Users, UtensilsCrossed } from "lucide-react";

import { MacroPills } from "@/components/macro-pills";
import { ProcessingBadge } from "@/components/processing-badge";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { formatEuro, formatMinutes } from "@/lib/utils";
import type { Tables } from "@/types/database";

export type RecipeCardData = Pick<
  Tables<"recipes">,
  | "slug"
  | "title"
  | "description"
  | "image_path"
  | "total_minutes"
  | "servings"
  | "kcal_per_serving"
  | "protein_per_serving"
  | "carbs_per_serving"
  | "fat_per_serving"
  | "cost_per_serving"
  | "processing_level"
>;

export function recipeImageUrl(imagePath: string | null) {
  if (!imagePath) return null;
  // Las fotos del catálogo pueden ser una URL completa; las subidas, una ruta del bucket.
  if (/^https?:\/\//.test(imagePath)) return imagePath;
  return `${process.env.NEXT_PUBLIC_SUPABASE_URL}/storage/v1/object/public/recipe-images/${imagePath}`;
}

export function RecipeCard({ recipe, priority = false }: { recipe: RecipeCardData; priority?: boolean }) {
  const image = recipeImageUrl(recipe.image_path);

  return (
    <Link href={`/recetas/${recipe.slug}`} className="group block focus-visible:outline-none">
      <Card className="h-full overflow-hidden transition-shadow group-hover:shadow-md group-focus-visible:ring-[3px] group-focus-visible:ring-ring/50">
        <div className="relative aspect-[4/3] bg-muted">
          {image ? (
            <Image
              src={image}
              alt=""
              fill
              sizes="(min-width: 1024px) 320px, (min-width: 640px) 50vw, 100vw"
              quality={70}
              priority={priority}
              className="object-cover"
            />
          ) : (
            <div className="flex size-full items-center justify-center text-muted-foreground">
              <UtensilsCrossed className="size-10" aria-hidden />
            </div>
          )}
          <ProcessingBadge level={recipe.processing_level} short className="absolute left-2 top-2 shadow-sm" />
        </div>
        <CardHeader className="pb-2">
          <CardTitle className="line-clamp-2 text-base">{recipe.title}</CardTitle>
          <div className="flex flex-wrap gap-x-3 gap-y-1 text-xs text-muted-foreground">
            <span className="inline-flex items-center gap-1">
              <Clock className="size-3.5" aria-hidden />
              {formatMinutes(recipe.total_minutes)}
            </span>
            <span className="inline-flex items-center gap-1">
              <Users className="size-3.5" aria-hidden />
              {recipe.servings} {recipe.servings === 1 ? "ración" : "raciones"}
            </span>
            <span className="inline-flex items-center gap-1">
              <Euro className="size-3.5" aria-hidden />
              {formatEuro(recipe.cost_per_serving)}/ración
            </span>
          </div>
        </CardHeader>
        <CardContent>
          <MacroPills
            macros={{
              kcal: recipe.kcal_per_serving,
              protein: recipe.protein_per_serving,
              carbs: recipe.carbs_per_serving,
              fat: recipe.fat_per_serving,
            }}
          />
        </CardContent>
      </Card>
    </Link>
  );
}
