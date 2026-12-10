import type { Metadata } from "next";
import Link from "next/link";
import { Camera, Check, Droplet, Flame, Minus, NotebookPen, Plus, Scale, X } from "lucide-react";

import { MeasurementForm } from "@/components/measurement-form";
import { ProcessingBadge } from "@/components/processing-badge";
import { Button, buttonVariants } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { MEAL_ORDER, MEAL_TYPE } from "@/lib/labels";
import { createClient } from "@/lib/supabase/server";
import { cn, formatNumber } from "@/lib/utils";
import {
  DAY_NAMES,
  addDays,
  formatDayShort,
  isoDayOfWeek,
  mondayOf,
  todayIso,
} from "@/lib/week";

import {
  addWater,
  removeMeasurement,
  toggleMealDone,
} from "./actions";

export const metadata: Metadata = { title: "Seguimiento" };

const GLASS_ML = 250;

/** Línea de peso de los últimos meses (SVG sin librerías). */
function WeightChart({
  points,
}: {
  points: { date: string; weight: number }[];
}) {
  if (points.length < 2) return null;
  const width = 600;
  const height = 160;
  const pad = 24;
  const weights = points.map((p) => p.weight);
  const min = Math.floor(Math.min(...weights) - 0.5);
  const max = Math.ceil(Math.max(...weights) + 0.5);
  const first = new Date(points[0].date).getTime();
  const span = Math.max(new Date(points.at(-1)!.date).getTime() - first, 1);
  const x = (d: string) =>
    pad + ((new Date(d).getTime() - first) / span) * (width - pad * 2);
  const y = (w: number) =>
    pad + (1 - (w - min) / Math.max(max - min, 1)) * (height - pad * 2);
  const path = points
    .map((p, i) => `${i ? "L" : "M"}${x(p.date).toFixed(1)},${y(p.weight).toFixed(1)}`)
    .join(" ");

  return (
    <svg
      viewBox={`0 0 ${width} ${height}`}
      className="h-40 w-full text-primary"
      role="img"
      aria-label={`Evolución del peso: de ${formatNumber(points[0].weight)} a ${formatNumber(points.at(-1)!.weight)} kg`}
    >
      <text x={0} y={pad} className="fill-muted-foreground text-[11px]">
        {max} kg
      </text>
      <text x={0} y={height - pad + 4} className="fill-muted-foreground text-[11px]">
        {min} kg
      </text>
      <path d={path} fill="none" stroke="currentColor" strokeWidth={2.5} strokeLinejoin="round" />
      {points.map((p) => (
        <circle key={p.date} cx={x(p.date)} cy={y(p.weight)} r={3.5} fill="currentColor" />
      ))}
    </svg>
  );
}

export default async function TrackingPage() {
  const today = todayIso();
  const week = mondayOf(today);
  const dayOfWeek = isoDayOfWeek(today);
  const from = addDays(today, -6);

  const supabase = await createClient();
  const [
    { data: profile },
    { data: targetsRows },
    { data: plan },
    { data: log },
    { data: measurements },
    { data: foodLog },
  ] = await Promise.all([
    supabase.from("profiles").select("weight_kg").maybeSingle(),
    supabase.rpc("get_my_nutrition_targets"),
    supabase.from("meal_plans").select("id").eq("week_start", week).maybeSingle(),
    supabase.rpc("get_my_daily_log", { p_from: from, p_to: today }),
    supabase
      .from("body_measurements")
      .select("id, measured_on, weight_kg, waist_cm")
      .gte("measured_on", addDays(today, -180))
      .order("measured_on", { ascending: true }),
    supabase.rpc("get_my_food_log_totals", { p_from: from, p_to: today }),
  ]);

  const { data: todayEntries } = plan
    ? await supabase
        .from("meal_plan_entries")
        .select(
          "id, meal_type, eaten_servings, is_done, recipes(slug, title, kcal_per_serving, protein_per_serving, processing_level)",
        )
        .eq("plan_id", plan.id)
        .eq("day_of_week", dayOfWeek)
        .order("position")
        .order("created_at")
    : { data: [] };

  const targets = targetsRows?.[0] ?? null;
  const targetKcal = targets?.target_kcal ?? null;
  const entries = [...(todayEntries ?? [])].sort(
    (a, b) => MEAL_ORDER.indexOf(a.meal_type) - MEAL_ORDER.indexOf(b.meal_type),
  );
  // Lo apuntado en el diario de comidas (fotos) se suma a lo marcado del plan.
  const diary = new Map((foodLog ?? []).map((f) => [f.day, f]));
  const days = (log ?? []).map((d) => {
    const f = diary.get(d.day);
    return {
      ...d,
      diary_entries: f?.entries ?? 0,
      eaten_kcal: Number(d.eaten_kcal) + Number(f?.kcal ?? 0),
      eaten_protein: Number(d.eaten_protein) + Number(f?.protein_g ?? 0),
    };
  });
  const todayLog = days.find((d) => d.day === today);
  const eatenKcal = Number(todayLog?.eaten_kcal ?? 0);
  const eatenProtein = Number(todayLog?.eaten_protein ?? 0);
  const waterMl = todayLog?.water_ml ?? 0;
  // 35 ml por kg, redondeado a vasos; 2 l si no hay peso.
  const waterGoal = profile?.weight_kg
    ? Math.round((profile.weight_kg * 35) / GLASS_ML) * GLASS_ML
    : 2000;
  const glasses = Math.ceil(waterGoal / GLASS_ML);
  const kcalPct = targetKcal ? Math.round((eatenKcal / targetKcal) * 100) : null;

  const allMeasurements = measurements ?? [];
  const todayMeasurement = allMeasurements.find((m) => m.measured_on === today);
  const weightPoints = allMeasurements
    .filter((m) => m.weight_kg != null)
    .map((m) => ({ date: m.measured_on, weight: Number(m.weight_kg) }));
  const firstWeight = weightPoints[0]?.weight;
  const lastWeight = weightPoints.at(-1)?.weight;
  const change =
    firstWeight != null && lastWeight != null && weightPoints.length > 1
      ? Math.round((lastWeight - firstWeight) * 10) / 10
      : null;

  return (
    <div className="space-y-6">
      <section className="space-y-1">
        <h1 className="text-2xl font-bold tracking-tight">Seguimiento</h1>
        <p className="text-muted-foreground">
          Hoy, {DAY_NAMES[dayOfWeek - 1].toLowerCase()} {formatDayShort(today)}
        </p>
      </section>

      <div className="grid gap-4 md:grid-cols-2">
        <Card>
          <CardHeader className="pb-3">
            <CardTitle className="flex items-center gap-2 text-base">
              <Flame className="size-4 text-primary" aria-hidden />
              Lo que llevas comido
            </CardTitle>
          </CardHeader>
          <CardContent className="space-y-3">
            <p>
              <span className="text-3xl font-bold tabular-nums">
                {formatNumber(eatenKcal)}
              </span>{" "}
              {targetKcal ? `de ${formatNumber(targetKcal)} kcal` : "kcal"}
            </p>
            {kcalPct != null && (
              <div className="h-2 overflow-hidden rounded-full bg-muted" aria-hidden>
                <div
                  className={cn(
                    "h-full rounded-full",
                    kcalPct > 110 ? "bg-ultra-processed" : "bg-primary",
                  )}
                  style={{ width: `${Math.min(kcalPct, 100)}%` }}
                />
              </div>
            )}
            <p className="text-sm text-muted-foreground">
              Proteína {formatNumber(eatenProtein)}
              {targets ? ` de ${targets.protein_g}` : ""} g · Marca cada comida
              cuando te la tomes o apúntala con una foto.
            </p>
            <div className="flex flex-wrap gap-2">
              <Link href="/diario/nuevo" className={buttonVariants({ size: "sm" })}>
                <Camera aria-hidden />
                Apuntar con foto
              </Link>
              <Link href="/diario" className={buttonVariants({ size: "sm", variant: "outline" })}>
                <NotebookPen aria-hidden />
                Diario de comidas
              </Link>
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="pb-3">
            <CardTitle className="flex items-center gap-2 text-base">
              <Droplet className="size-4 text-primary" aria-hidden />
              Agua
            </CardTitle>
          </CardHeader>
          <CardContent className="space-y-3">
            <p>
              <span className="text-3xl font-bold tabular-nums">
                {formatNumber(waterMl / 1000)}
              </span>{" "}
              de {formatNumber(waterGoal / 1000)} litros
            </p>
            <div className="flex flex-wrap gap-1" aria-hidden>
              {Array.from({ length: glasses }, (_, i) => (
                <Droplet
                  key={i}
                  className={cn(
                    "size-5",
                    (i + 1) * GLASS_ML <= waterMl
                      ? "fill-primary text-primary"
                      : "text-muted-foreground/40",
                  )}
                />
              ))}
            </div>
            <div className="flex gap-2">
              <form action={addWater}>
                <input type="hidden" name="ml" value={GLASS_ML} />
                <Button type="submit" size="sm">
                  <Plus aria-hidden />
                  Un vaso
                </Button>
              </form>
              <form action={addWater}>
                <input type="hidden" name="ml" value={-GLASS_ML} />
                <Button
                  type="submit"
                  size="sm"
                  variant="outline"
                  disabled={waterMl <= 0}
                  aria-label="Quitar un vaso"
                >
                  <Minus aria-hidden />
                </Button>
              </form>
            </div>
          </CardContent>
        </Card>
      </div>

      <Card>
        <CardHeader className="pb-3">
          <CardTitle className="text-base">Comidas de hoy</CardTitle>
        </CardHeader>
        <CardContent>
          {entries.length === 0 ? (
            <p className="text-sm text-muted-foreground">
              No tienes nada planificado para hoy.{" "}
              <Link
                href="/plan"
                className="font-medium text-primary underline-offset-4 hover:underline"
              >
                Ir a mi plan
              </Link>
            </p>
          ) : (
            <ul className="space-y-2">
              {entries.map((entry) =>
                entry.recipes ? (
                  <li
                    key={entry.id}
                    className={cn(
                      "flex items-center gap-3 rounded-md border p-2",
                      entry.is_done && "bg-muted/60",
                    )}
                  >
                    <form action={toggleMealDone}>
                      <input type="hidden" name="entry" value={entry.id} />
                      <input type="hidden" name="done" value={entry.is_done ? "0" : "1"} />
                      <Button
                        type="submit"
                        size="icon"
                        variant={entry.is_done ? "default" : "outline"}
                        className="size-9"
                        aria-pressed={entry.is_done}
                        aria-label={
                          entry.is_done
                            ? `Desmarcar ${entry.recipes.title}`
                            : `Marcar ${entry.recipes.title} como comida`
                        }
                      >
                        <Check aria-hidden />
                      </Button>
                    </form>
                    <div className="min-w-0 flex-1">
                      <p className="text-xs font-semibold uppercase tracking-wide text-muted-foreground">
                        {MEAL_TYPE[entry.meal_type]}
                      </p>
                      <Link
                        href={`/recetas/${entry.recipes.slug}`}
                        className={cn(
                          "line-clamp-1 text-sm font-medium hover:underline",
                          entry.is_done && "text-muted-foreground",
                        )}
                      >
                        {entry.recipes.title}
                      </Link>
                    </div>
                    <ProcessingBadge level={entry.recipes.processing_level} short className="shrink-0" />
                    <span className="shrink-0 text-sm tabular-nums text-muted-foreground">
                      {formatNumber(
                        Math.round(entry.recipes.kcal_per_serving * entry.eaten_servings),
                      )}{" "}
                      kcal
                    </span>
                  </li>
                ) : null,
              )}
            </ul>
          )}
        </CardContent>
      </Card>

      <Card>
        <CardHeader className="pb-3">
          <CardTitle className="text-base">Últimos 7 días</CardTitle>
        </CardHeader>
        <CardContent className="overflow-x-auto">
          <table className="w-full text-sm">
            <thead className="text-left text-xs text-muted-foreground">
              <tr>
                <th className="py-1 pr-3 font-medium">Día</th>
                <th className="py-1 pr-3 font-medium">Comidas</th>
                <th className="py-1 pr-3 font-medium">Kcal</th>
                <th className="py-1 font-medium">Agua</th>
              </tr>
            </thead>
            <tbody className="divide-y tabular-nums">
              {[...days].reverse().map((d) => (
                <tr key={d.day} className={cn(d.day === today && "font-medium")}>
                  <td className="py-1.5 pr-3">
                    {DAY_NAMES[isoDayOfWeek(d.day) - 1].slice(0, 3)} {formatDayShort(d.day)}
                  </td>
                  <td className="py-1.5 pr-3">
                    {d.meals_planned ? `${d.meals_done}/${d.meals_planned}` : "—"}
                    {d.diary_entries ? (
                      <Link
                        href={`/diario?fecha=${d.day}`}
                        className="ml-1 text-xs text-primary underline-offset-4 hover:underline"
                      >
                        +{d.diary_entries} diario
                      </Link>
                    ) : null}
                  </td>
                  <td className="py-1.5 pr-3">
                    {d.meals_done || d.diary_entries ? formatNumber(Number(d.eaten_kcal)) : "—"}
                    {targetKcal && (d.meals_done || d.diary_entries) ? (
                      <span className="text-xs text-muted-foreground">
                        {" "}
                        ({Math.round((Number(d.eaten_kcal) / targetKcal) * 100)} %)
                      </span>
                    ) : null}
                  </td>
                  <td className="py-1.5">
                    {d.water_ml ? `${formatNumber(d.water_ml / 1000)} l` : "—"}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </CardContent>
      </Card>

      <Card>
        <CardHeader className="pb-3">
          <CardTitle className="flex items-center gap-2 text-base">
            <Scale className="size-4 text-primary" aria-hidden />
            Peso
            {change != null && (
              <span className="ml-auto text-sm font-normal text-muted-foreground">
                {change > 0 ? "+" : ""}
                {formatNumber(change)} kg desde {formatDayShort(weightPoints[0].date)}
              </span>
            )}
          </CardTitle>
        </CardHeader>
        <CardContent className="space-y-4">
          <MeasurementForm
            weight={todayMeasurement?.weight_kg ?? null}
            waist={todayMeasurement?.waist_cm ?? null}
          />
          <WeightChart points={weightPoints} />
          {allMeasurements.length > 0 && (
            <ul className="divide-y text-sm">
              {[...allMeasurements]
                .reverse()
                .slice(0, 8)
                .map((m) => (
                  <li key={m.id} className="flex items-center gap-3 py-1.5">
                    <span className="w-20 text-muted-foreground">
                      {formatDayShort(m.measured_on)}
                    </span>
                    <span className="flex-1 tabular-nums">
                      {m.weight_kg != null && `${formatNumber(Number(m.weight_kg))} kg`}
                      {m.weight_kg != null && m.waist_cm != null && " · "}
                      {m.waist_cm != null && `cintura ${formatNumber(Number(m.waist_cm))} cm`}
                    </span>
                    <form action={removeMeasurement}>
                      <input type="hidden" name="measurement" value={m.id} />
                      <Button
                        type="submit"
                        variant="ghost"
                        size="icon"
                        className="size-7"
                        aria-label={`Borrar la medida del ${formatDayShort(m.measured_on)}`}
                      >
                        <X aria-hidden />
                      </Button>
                    </form>
                  </li>
                ))}
            </ul>
          )}
        </CardContent>
      </Card>
    </div>
  );
}
