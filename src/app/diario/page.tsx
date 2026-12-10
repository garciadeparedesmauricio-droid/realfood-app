import type { Metadata } from "next";
import Link from "next/link";
import { redirect } from "next/navigation";
import { Camera, ChevronLeft, ChevronRight, NotebookPen, Plus, Sparkles } from "lucide-react";

import { ProcessingBadge } from "@/components/processing-badge";
import { buttonVariants } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import {
  FOOD_LOG_BUCKET,
  FOOD_LOG_MEALS,
  FOOD_LOG_MEAL_HINT,
  FOOD_LOG_MEAL_LABEL,
} from "@/lib/food-log/meals";
import { createClient } from "@/lib/supabase/server";
import { cn, formatNumber } from "@/lib/utils";
import { DAY_NAMES, addDays, formatDayShort, isoDayOfWeek, todayIso } from "@/lib/week";

export const metadata: Metadata = { title: "Diario de comidas" };

const ISO_DATE = /^\d{4}-\d{2}-\d{2}$/;

function parseDate(value: string | string[] | undefined, today: string) {
  const raw = Array.isArray(value) ? value[0] : value;
  if (raw && ISO_DATE.test(raw) && !Number.isNaN(Date.parse(raw)) && raw <= today) return raw;
  return today;
}

function Bar({
  label,
  value,
  target,
  unit,
  className,
}: {
  label: string;
  value: number;
  target: number | null;
  unit: string;
  className: string;
}) {
  const pct = target ? Math.round((value / target) * 100) : null;
  return (
    <div className="space-y-1">
      <div className="flex justify-between text-xs">
        <span className="font-medium">{label}</span>
        <span className="tabular-nums text-muted-foreground">
          {formatNumber(Math.round(value))}
          {target ? ` / ${formatNumber(target)}` : ""} {unit}
        </span>
      </div>
      <div className="h-2 overflow-hidden rounded-full bg-muted" aria-hidden>
        <div
          className={cn("h-full rounded-full", pct != null && pct > 110 ? "bg-ultra-processed" : className)}
          style={{ width: `${Math.min(pct ?? 0, 100)}%` }}
        />
      </div>
    </div>
  );
}

export default async function FoodDiaryPage({
  searchParams,
}: {
  searchParams: Promise<{ fecha?: string | string[] }>;
}) {
  const today = todayIso();
  const date = parseDate((await searchParams).fecha, today);

  const supabase = await createClient();
  const {
    data: { user },
  } = await supabase.auth.getUser();
  if (!user) redirect(`/login?next=/diario?fecha=${date}`);

  const [{ data: entries }, { data: targetsRows }, { data: planLog }] = await Promise.all([
    supabase
      .from("food_log_entries")
      .select("id, meal, title, photo_path, kcal, protein_g, carbs_g, fat_g, processing_level, source, is_edited")
      .eq("log_date", date)
      .order("created_at"),
    supabase.rpc("get_my_nutrition_targets"),
    supabase.rpc("get_my_daily_log", { p_from: date, p_to: date }),
  ]);

  const list = entries ?? [];
  const paths = list.map((e) => e.photo_path).filter((p): p is string => !!p);
  const { data: signed } = paths.length
    ? await supabase.storage.from(FOOD_LOG_BUCKET).createSignedUrls(paths, 3600)
    : { data: [] };
  const photoUrl = new Map((signed ?? []).filter((s) => s.signedUrl).map((s) => [s.path, s.signedUrl]));

  const targets = targetsRows?.[0] ?? null;
  const plan = planLog?.[0];
  const planKcal = Number(plan?.eaten_kcal ?? 0);
  const totals = list.reduce(
    (acc, e) => ({
      kcal: acc.kcal + Number(e.kcal),
      protein: acc.protein + Number(e.protein_g),
      carbs: acc.carbs + Number(e.carbs_g),
      fat: acc.fat + Number(e.fat_g),
    }),
    {
      kcal: planKcal,
      protein: Number(plan?.eaten_protein ?? 0),
      carbs: Number(plan?.eaten_carbs ?? 0),
      fat: Number(plan?.eaten_fat ?? 0),
    },
  );
  const left = targets?.target_kcal ? targets.target_kcal - Math.round(totals.kcal) : null;

  const dayLabel =
    date === today
      ? "Hoy"
      : date === addDays(today, -1)
        ? "Ayer"
        : DAY_NAMES[isoDayOfWeek(date) - 1];

  return (
    <div className="mx-auto max-w-2xl space-y-6">
      <header className="space-y-3">
        <h1 className="flex items-center gap-2 text-2xl font-bold tracking-tight">
          <NotebookPen className="size-6 text-primary" aria-hidden />
          Diario de comidas
        </h1>
        <nav className="flex items-center justify-between gap-2" aria-label="Cambiar de día">
          <Link
            href={`/diario?fecha=${addDays(date, -1)}`}
            className={buttonVariants({ variant: "outline", size: "icon" })}
            aria-label="Día anterior"
          >
            <ChevronLeft aria-hidden />
          </Link>
          <div className="text-center">
            <p className="font-semibold">{dayLabel}</p>
            <p className="text-sm text-muted-foreground">{formatDayShort(date)}</p>
          </div>
          {date < today ? (
            <Link
              href={`/diario?fecha=${addDays(date, 1)}`}
              className={buttonVariants({ variant: "outline", size: "icon" })}
              aria-label="Día siguiente"
            >
              <ChevronRight aria-hidden />
            </Link>
          ) : (
            <span className="size-10" aria-hidden />
          )}
        </nav>
      </header>

      <Card>
        <CardContent className="space-y-3 pt-6">
          <div className="flex items-end justify-between gap-3">
            <p>
              <span className="text-3xl font-bold tabular-nums">{formatNumber(Math.round(totals.kcal))}</span>{" "}
              {targets?.target_kcal ? `de ${formatNumber(targets.target_kcal)} kcal` : "kcal"}
            </p>
            {left != null && (
              <p className={cn("text-sm", left < 0 ? "text-ultra-processed-foreground" : "text-muted-foreground")}>
                {left >= 0 ? `Te quedan ${formatNumber(left)}` : `${formatNumber(-left)} de más`}
              </p>
            )}
          </div>
          <Bar label="Calorías" value={totals.kcal} target={targets?.target_kcal ?? null} unit="kcal" className="bg-primary" />
          <div className="grid gap-3 sm:grid-cols-3">
            <Bar label="Proteína" value={totals.protein} target={targets?.protein_g ?? null} unit="g" className="bg-sky-500" />
            <Bar label="Hidratos" value={totals.carbs} target={targets?.carbs_g ?? null} unit="g" className="bg-amber-500" />
            <Bar label="Grasa" value={totals.fat} target={targets?.fat_g ?? null} unit="g" className="bg-rose-500" />
          </div>
          {planKcal > 0 && (
            <p className="text-xs text-muted-foreground">
              Incluye {formatNumber(planKcal)} kcal de las comidas de tu plan marcadas como hechas en{" "}
              <Link href="/seguimiento" className="underline-offset-4 hover:underline">
                Seguimiento
              </Link>
              .
            </p>
          )}
        </CardContent>
      </Card>

      <Link
        href={`/diario/nuevo?fecha=${date}`}
        className={cn(buttonVariants({ size: "lg" }), "w-full")}
      >
        <Camera aria-hidden />
        Hacer foto y apuntar
      </Link>

      {FOOD_LOG_MEALS.map((meal) => {
        const items = list.filter((e) => e.meal === meal);
        const mealKcal = items.reduce((s, e) => s + Number(e.kcal), 0);
        return (
          <Card key={meal}>
            <CardHeader className="pb-3">
              <CardTitle className="flex items-baseline justify-between gap-2 text-base">
                <span>{FOOD_LOG_MEAL_LABEL[meal]}</span>
                <span className="text-sm font-normal tabular-nums text-muted-foreground">
                  {items.length ? `${formatNumber(mealKcal)} kcal` : ""}
                </span>
              </CardTitle>
            </CardHeader>
            <CardContent className="space-y-2">
              {items.length === 0 && (
                <p className="text-sm text-muted-foreground">{FOOD_LOG_MEAL_HINT[meal]}</p>
              )}
              {items.length > 0 && (
                <ul className="divide-y rounded-lg border">
                  {items.map((e) => {
                    const url = e.photo_path ? photoUrl.get(e.photo_path) : null;
                    return (
                      <li key={e.id}>
                        <Link href={`/diario/${e.id}`} className="flex items-center gap-3 p-2 hover:bg-accent">
                          <div className="flex size-14 shrink-0 items-center justify-center overflow-hidden rounded-md bg-muted">
                            {url ? (
                              // eslint-disable-next-line @next/next/no-img-element
                              <img src={url} alt="" className="size-full object-cover" loading="lazy" />
                            ) : (
                              <NotebookPen className="size-5 text-muted-foreground" aria-hidden />
                            )}
                          </div>
                          <div className="min-w-0 flex-1">
                            <p className="line-clamp-1 text-sm font-medium">{e.title}</p>
                            <p className="text-xs tabular-nums text-muted-foreground">
                              P {formatNumber(Number(e.protein_g))} g · HC {formatNumber(Number(e.carbs_g))} g · G{" "}
                              {formatNumber(Number(e.fat_g))} g
                              {e.source === "ai" && (
                                <span className="ml-1 inline-flex items-center gap-0.5">
                                  · <Sparkles className="size-3" aria-hidden />
                                  {e.is_edited ? "IA corregida" : "IA"}
                                </span>
                              )}
                            </p>
                          </div>
                          {e.processing_level && (
                            <ProcessingBadge level={e.processing_level} short className="hidden shrink-0 sm:inline-flex" />
                          )}
                          <span className="shrink-0 text-sm font-medium tabular-nums">
                            {formatNumber(Number(e.kcal))} kcal
                          </span>
                        </Link>
                      </li>
                    );
                  })}
                </ul>
              )}
              <Link
                href={`/diario/nuevo?fecha=${date}&comida=${meal}`}
                className={buttonVariants({ variant: "ghost", size: "sm" })}
              >
                <Plus aria-hidden />
                Añadir
              </Link>
            </CardContent>
          </Card>
        );
      })}
    </div>
  );
}
