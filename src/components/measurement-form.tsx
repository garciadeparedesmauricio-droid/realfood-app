"use client";

import { useActionState } from "react";
import { Check, Loader2, Save } from "lucide-react";

import {
  saveMeasurement,
  type MeasureState,
} from "@/app/seguimiento/actions";
import { Button } from "@/components/ui/button";
import { Input, Label } from "@/components/ui/input";

export function MeasurementForm({
  weight,
  waist,
}: {
  weight: number | null;
  waist: number | null;
}) {
  const [state, action, pending] = useActionState<MeasureState, FormData>(
    saveMeasurement,
    {},
  );

  return (
    <form action={action} className="space-y-3">
      <div className="flex flex-wrap items-end gap-3">
        <div className="space-y-1.5">
          <Label htmlFor="weight_kg">Peso (kg)</Label>
          <Input
            id="weight_kg"
            name="weight_kg"
            inputMode="decimal"
            defaultValue={weight ?? ""}
            placeholder="75,5"
            className="w-28"
          />
        </div>
        <div className="space-y-1.5">
          <Label htmlFor="waist_cm">Cintura (cm)</Label>
          <Input
            id="waist_cm"
            name="waist_cm"
            inputMode="decimal"
            defaultValue={waist ?? ""}
            placeholder="Opcional"
            className="w-28"
          />
        </div>
        <Button type="submit" disabled={pending}>
          {pending ? (
            <Loader2 className="animate-spin" aria-hidden />
          ) : (
            <Save aria-hidden />
          )}
          Guardar hoy
        </Button>
      </div>
      <p aria-live="polite" className="text-sm">
        {state.error && <span className="text-destructive">{state.error}</span>}
        {state.message && (
          <span className="inline-flex items-center gap-1 text-primary">
            <Check className="size-4" aria-hidden />
            {state.message}
          </span>
        )}
      </p>
    </form>
  );
}
