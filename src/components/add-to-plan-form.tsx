"use client";

import { useActionState } from "react";
import Link from "next/link";
import { CalendarPlus, Check, Loader2 } from "lucide-react";

import { addToPlan, type PlanActionState } from "@/app/plan/actions";
import { Button } from "@/components/ui/button";
import { MEAL_ORDER, MEAL_TYPE } from "@/lib/labels";
import { DAY_NAMES } from "@/lib/week";
import type { Enums } from "@/types/database";

const select =
  "h-9 rounded-md border border-input bg-background px-2 text-sm outline-none focus-visible:ring-[3px] focus-visible:ring-ring/50";

type Props = {
  recipeId: string;
  servings: number;
  mealTypes: Enums<"meal_type">[];
  weeks: { value: string; label: string }[];
  defaultDay: number;
};

export function AddToPlanForm({
  recipeId,
  servings,
  mealTypes,
  weeks,
  defaultDay,
}: Props) {
  const [state, action, pending] = useActionState<PlanActionState, FormData>(
    addToPlan,
    {},
  );

  return (
    <form action={action} className="space-y-3 rounded-xl border p-4">
      <h2 className="flex items-center gap-2 font-semibold">
        <CalendarPlus className="size-4 text-primary" aria-hidden />
        Añadir al plan
      </h2>
      <input type="hidden" name="recipe" value={recipeId} />
      <input type="hidden" name="servings" value={servings} />
      <div className="flex flex-wrap gap-2">
        <select
          name="week"
          defaultValue={weeks[0]?.value}
          className={select}
          aria-label="Semana"
        >
          {weeks.map((w) => (
            <option key={w.value} value={w.value}>
              {w.label}
            </option>
          ))}
        </select>
        <select
          name="day"
          defaultValue={defaultDay}
          className={select}
          aria-label="Día"
        >
          {DAY_NAMES.map((name, i) => (
            <option key={name} value={i + 1}>
              {name}
            </option>
          ))}
        </select>
        <select
          name="meal"
          defaultValue={mealTypes[0] ?? "lunch"}
          className={select}
          aria-label="Comida"
        >
          {MEAL_ORDER.map((m) => (
            <option key={m} value={m}>
              {MEAL_TYPE[m]}
            </option>
          ))}
        </select>
        <Button type="submit" size="sm" className="h-9" disabled={pending}>
          {pending ? (
            <Loader2 className="animate-spin" aria-hidden />
          ) : (
            <CalendarPlus aria-hidden />
          )}
          Añadir ({servings} {servings === 1 ? "ración" : "raciones"})
        </Button>
      </div>
      <p aria-live="polite" className="text-sm">
        {state.error && <span className="text-destructive">{state.error}</span>}
        {state.message && (
          <span className="inline-flex items-center gap-1 text-primary">
            <Check className="size-4" aria-hidden />
            {state.message}{" "}
            <Link href="/plan" className="underline underline-offset-4">
              Ver mi plan
            </Link>
          </span>
        )}
      </p>
    </form>
  );
}
