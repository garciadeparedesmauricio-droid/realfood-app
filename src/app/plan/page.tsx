import type { Metadata } from "next";
import Link from "next/link";
import {
  CalendarDays,
  ChevronLeft,
  ChevronRight,
  Plus,
  RefreshCw,
  ShoppingCart,
  Sparkles,
  Target,
  X,
} from "lucide-react";

import { AutoSubmitSelect } from "@/components/auto-submit-select";
import { ProcessingBadge } from "@/components/processing-badge";
import { Button, buttonVariants } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { MEAL_ORDER, MEAL_TYPE } from "@/lib/labels";
import { createClient } from "@/lib/supabase/server";
import { cn, formatEuro, formatNumber } from "@/lib/utils";
import {
  DAY_NAMES,
  addDays,
  formatDayShort,
  formatWeekRange,
  mondayOf,
  parseWeek,
  todayIso,
} from "@/lib/week";
import type { Enums } from "@/types/database";

import { generatePlan, removeEntry, setEatenServings } from "./actions";

export const metadata: Metadata = { title: "Mi plan semanal" };

type PageProps = { searchParams: Promise<{ semana?: string | string[] }> };

const EATEN_OPTIONS = [0.5, 1, 1.5, 2, 2.5, 3];

function mealsFor(mealsPerDay: number): Enums<"meal_type">[] {
  if (mealsPerDay <= 2) return ["lunch", "dinner"];
  if (mealsPerDay === 3) return ["breakfast", "lunch", "dinner"];
  return MEAL_ORDER;
}

/** Barra de progreso de kcal del día frente al objetivo. */
function KcalBar({ kcal, target }: { kcal: number; target: number | null }) {
  if (!target) return null;
  const pct = Math.round((kcal / target) * 100);
  const tone =
    pct > 110
      ? "bg-ultra-processed"
      : pct >= 90
        ? "bg-primary"
        : "bg-acceptable";
  return (
    <div className="space-y-1">
      <div className="h-1.5 overflow-hidden rounded-full bg-muted" aria-hidden>
        <div
          className={cn("h-full rounded-full", tone)}
          style={{ width: `${Math.min(pct, 100)}%` }}
        />
      </div>
      <p className="text-xs text-muted-foreground">{pct} % de tu objetivo</p>
    </div>
  );
}

export default async function PlanPage({ searchParams }: PageProps) {
  const { semana } = await searchParams;
  const week = parseWeek(semana);
  const today = todayIso();
  const thisWeek = mondayOf(today);

  const supabase = await createClient();

  const [
    { data: profile },
    { data: targetsRows },
    { data: plan },
    { data: myDiets },
    { data: myAllergens },
  ] = await Promise.all([
    supabase
      .from("profiles")
      .select("meals_per_day, default_servings")
      .maybeSingle(),
    supabase.rpc("get_my_nutrition_targets"),
    supabase
      .from("meal_plans")
      .select("id")
      .eq("week_start", week)
      .maybeSingle(),
    supabase.from("profile_diets").select("diets(name_es)"),
    supabase.from("profile_allergens").select("allergens(name_es)"),
  ]);

  const preferences = [
    ...(myDiets ?? []).map((d) => d.diets?.name_es.toLowerCase()),
    ...(myAllergens ?? []).map((a) =>
      a.allergens ? `sin ${a.allergens.name_es.toLowerCase()}` : undefined,
    ),
  ].filter(Boolean);

  const targets = targetsRows?.[0] ?? null;
  const targetKcal = targets?.target_kcal ?? null;
  const meals = mealsFor(profile?.meals_per_day ?? 4);

  const [{ data: entries }, { data: totals }] = plan
    ? await Promise.all([
        supabase
          .from("meal_plan_entries")
          .select(
            "id, day_of_week, meal_type, servings, eaten_servings, position, recipes(slug, title, kcal_per_serving, protein_per_serving, processing_level)",
          )
          .eq("plan_id", plan.id)
          .order("position")
          .order("created_at"),
        supabase.rpc("get_meal_plan_day_totals", { p_plan_id: plan.id }),
      ])
    : [{ data: [] }, { data: [] }];

  const entryList = entries ?? [];
  const totalsByDay = new Map((totals ?? []).map((t) => [t.day_of_week, t]));
  const weekCost = (totals ?? []).reduce(
    (sum, t) => sum + Number(t.cost_eur),
    0,
  );
  const daysWithFood = (totals ?? []).length;
  const avgKcal = daysWithFood
    ? Math.round(
        (totals ?? []).reduce((sum, t) => sum + Number(t.kcal), 0) /
          daysWithFood,
      )
    : 0;
  const isEmpty = entryList.length === 0;
  const emptySlots = plan
    ? DAY_NAMES.reduce(
        (sum, _, i) =>
          sum +
          meals.filter(
            (m) =>
              !entryList.some(
                (e) => e.day_of_week === i + 1 && e.meal_type === m,
              ),
          ).length,
        0,
      )
    : 0;

  return (
    <div className="space-y-6">
      <section className="flex flex-wrap items-end justify-between gap-4">
        <div className="space-y-1">
          <h1 className="text-2xl font-bold tracking-tight">Mi plan semanal</h1>
          <p className="inline-flex items-center gap-1.5 text-muted-foreground">
            <CalendarDays className="size-4" aria-hidden />
            Semana del {formatWeekRange(week)}
          </p>
        </div>
        <nav className="flex items-center gap-1" aria-label="Cambiar de semana">
          <Link
            href={`/plan?semana=${addDays(week, -7)}`}
            className={buttonVariants({ variant: "outline", size: "sm" })}
            aria-label="Semana anterior"
          >
            <ChevronLeft aria-hidden />
          </Link>
          {week !== thisWeek && (
            <Link
              href="/plan"
              className={buttonVariants({ variant: "outline", size: "sm" })}
            >
              Esta semana
            </Link>
          )}
          <Link
            href={`/plan?semana=${addDays(week, 7)}`}
            className={buttonVariants({ variant: "outline", size: "sm" })}
            aria-label="Semana siguiente"
          >
            <ChevronRight aria-hidden />
          </Link>
        </nav>
      </section>

      <Card>
        <CardHeader className="pb-3">
          <CardTitle className="flex items-center gap-2 text-base">
            <Target className="size-4 text-primary" aria-hidden />
            Tu objetivo diario
          </CardTitle>
        </CardHeader>
        <CardContent>
          {targets && targetKcal ? (
            <div className="flex flex-wrap items-center gap-x-6 gap-y-2 text-sm">
              <p>
                <span className="text-2xl font-bold tabular-nums">
                  {formatNumber(targetKcal)}
                </span>{" "}
                kcal
              </p>
              <p className="text-muted-foreground">
                Proteína {targets.protein_g} g · Hidratos {targets.carbs_g} g ·
                Grasa {targets.fat_g} g
              </p>
              <p className="text-xs text-muted-foreground">
                TMB {formatNumber(targets.bmr_kcal)} kcal · GET{" "}
                {formatNumber(targets.tdee_kcal)} kcal
              </p>
              <Link
                href="/perfil"
                className="text-xs text-primary underline-offset-4 hover:underline"
              >
                Cambiar datos
              </Link>
            </div>
          ) : (
            <p className="text-sm">
              Completa tus datos para calcular cuántas calorías necesitas.{" "}
              <Link
                href="/perfil"
                className="font-medium text-primary underline-offset-4 hover:underline"
              >
                Ir a mi perfil
              </Link>
            </p>
          )}
        </CardContent>
      </Card>

      <section className="flex flex-wrap items-center gap-2">
        <form action={generatePlan}>
          <input type="hidden" name="week" value={week} />
          <Button type="submit">
            <Sparkles aria-hidden />
            {isEmpty ? "Crear plan automático" : "Completar huecos"}
          </Button>
        </form>
        {!isEmpty && (
          <form action={generatePlan}>
            <input type="hidden" name="week" value={week} />
            <input type="hidden" name="replace" value="1" />
            <Button type="submit" variant="outline">
              <RefreshCw aria-hidden />
              Rehacer la semana
            </Button>
          </form>
        )}
        {!isEmpty && (
          <Link
            href={`/compra?semana=${week}`}
            className={buttonVariants({ variant: "ghost" })}
          >
            <ShoppingCart aria-hidden />
            Lista de la compra
          </Link>
        )}
        {!isEmpty && (
          <p className="ml-auto text-sm text-muted-foreground">
            Media {formatNumber(avgKcal)} kcal/día · Compra estimada{" "}
            {formatEuro(weekCost)}
          </p>
        )}
      </section>

      {plan && emptySlots > 0 && (
        <div
          role="status"
          className="rounded-lg border border-acceptable bg-acceptable/40 p-4 text-sm"
        >
          <p className="font-medium">
            {isEmpty
              ? "No hemos encontrado recetas para tu plan."
              : `Quedan ${emptySlots} ${emptySlots === 1 ? "hueco" : "huecos"} sin receta.`}
          </p>
          <p className="mt-1">
            El plan automático solo usa recetas del momento del día que cumplen
            todas tus preferencias
            {preferences.length > 0 && <> ({preferences.join(", ")})</>}. Si
            faltan opciones, quita alguna en{" "}
            <Link
              href="/perfil"
              className="font-medium text-primary underline-offset-4 hover:underline"
            >
              tu perfil
            </Link>{" "}
            o añade recetas a mano desde el{" "}
            <Link
              href="/recetas"
              className="font-medium text-primary underline-offset-4 hover:underline"
            >
              buscador
            </Link>
            .
          </p>
        </div>
      )}

      {isEmpty && !plan && (
        <p className="rounded-lg border border-dashed p-6 text-center text-sm text-muted-foreground">
          Esta semana está vacía. Crea un plan automático con recetas que
          encajan con tu perfil, o añade recetas desde su ficha con el botón
          &quot;Añadir al plan&quot;.
        </p>
      )}

      <ol className="grid gap-4 md:grid-cols-2 xl:grid-cols-3">
        {DAY_NAMES.map((dayName, index) => {
          const day = index + 1;
          const date = addDays(week, index);
          const dayTotals = totalsByDay.get(day);
          const dayEntries = entryList.filter((e) => e.day_of_week === day);
          const extraMeals = MEAL_ORDER.filter(
            (m) =>
              !meals.includes(m) && dayEntries.some((e) => e.meal_type === m),
          );

          return (
            <li key={day}>
              <Card
                className={cn(
                  "h-full",
                  date === today && "ring-2 ring-primary",
                )}
              >
                <CardHeader className="space-y-2 pb-3">
                  <div className="flex items-baseline justify-between gap-2">
                    <CardTitle className="text-base">
                      {dayName}{" "}
                      <span className="font-normal text-muted-foreground">
                        {formatDayShort(date)}
                      </span>
                    </CardTitle>
                    {dayTotals && (
                      <span className="text-sm font-semibold tabular-nums">
                        {formatNumber(Number(dayTotals.kcal))} kcal
                      </span>
                    )}
                  </div>
                  {dayTotals && (
                    <>
                      <KcalBar
                        kcal={Number(dayTotals.kcal)}
                        target={targetKcal}
                      />
                      <p className="text-xs text-muted-foreground">
                        P {formatNumber(Number(dayTotals.protein_g))} g · HC{" "}
                        {formatNumber(Number(dayTotals.carbs_g))} g · G{" "}
                        {formatNumber(Number(dayTotals.fat_g))} g
                      </p>
                    </>
                  )}
                </CardHeader>
                <CardContent className="space-y-3">
                  {[...meals, ...extraMeals]
                    .sort(
                      (a, b) => MEAL_ORDER.indexOf(a) - MEAL_ORDER.indexOf(b),
                    )
                    .map((meal) => {
                      const slot = dayEntries.filter(
                        (e) => e.meal_type === meal,
                      );
                      return (
                        <div key={meal} className="space-y-1.5">
                          <h3 className="text-xs font-semibold uppercase tracking-wide text-muted-foreground">
                            {MEAL_TYPE[meal]}
                          </h3>
                          {slot.map((entry) =>
                            entry.recipes ? (
                              <div
                                key={entry.id}
                                className="flex items-center gap-2 rounded-md border p-2"
                              >
                                <ProcessingBadge
                                  level={entry.recipes.processing_level}
                                  short
                                  className="shrink-0"
                                />
                                <div className="min-w-0 flex-1">
                                  <Link
                                    href={`/recetas/${entry.recipes.slug}?raciones=${entry.servings}`}
                                    className="line-clamp-1 text-sm font-medium hover:underline"
                                  >
                                    {entry.recipes.title}
                                  </Link>
                                  <p className="text-xs text-muted-foreground">
                                    {formatNumber(
                                      Math.round(
                                        entry.recipes.kcal_per_serving *
                                          entry.eaten_servings,
                                      ),
                                    )}{" "}
                                    kcal · cocinas {entry.servings}
                                  </p>
                                </div>
                                <form action={setEatenServings}>
                                  <input
                                    type="hidden"
                                    name="entry"
                                    value={entry.id}
                                  />
                                  <AutoSubmitSelect
                                    name="eaten"
                                    defaultValue={String(entry.eaten_servings)}
                                    aria-label="Raciones que te comes"
                                    title="Raciones que te comes"
                                  >
                                    {EATEN_OPTIONS.map((v) => (
                                      <option key={v} value={v}>
                                        {formatNumber(v)} rac.
                                      </option>
                                    ))}
                                  </AutoSubmitSelect>
                                </form>
                                <form action={removeEntry}>
                                  <input
                                    type="hidden"
                                    name="entry"
                                    value={entry.id}
                                  />
                                  <Button
                                    type="submit"
                                    variant="ghost"
                                    size="icon"
                                    className="size-8"
                                    aria-label={`Quitar ${entry.recipes.title}`}
                                  >
                                    <X aria-hidden />
                                  </Button>
                                </form>
                              </div>
                            ) : null,
                          )}
                          {slot.length === 0 && (
                            <Link
                              href={`/recetas?momento=${meal}`}
                              className="flex items-center gap-1.5 rounded-md border border-dashed p-2 text-sm text-muted-foreground hover:bg-muted"
                            >
                              <Plus className="size-4" aria-hidden />
                              Añadir {MEAL_TYPE[meal].toLowerCase()}
                            </Link>
                          )}
                        </div>
                      );
                    })}
                </CardContent>
              </Card>
            </li>
          );
        })}
      </ol>
    </div>
  );
}
