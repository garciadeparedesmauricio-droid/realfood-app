"use client";

import { useActionState } from "react";
import { Check, Loader2 } from "lucide-react";

import { Button } from "@/components/ui/button";
import { Input, Label } from "@/components/ui/input";
import { ACTIVITY_LEVEL, GOAL, SEX } from "@/lib/labels";
import type { Tables } from "@/types/database";

import { updateProfile, type ProfileState } from "./actions";

type Option = { code: string; name_es: string };

type Props = {
  profile: Pick<
    Tables<"profiles">,
    | "display_name"
    | "sex"
    | "birth_date"
    | "height_cm"
    | "weight_kg"
    | "activity_level"
    | "goal"
    | "meals_per_day"
    | "default_servings"
  >;
  allergens: Option[];
  diets: Option[];
  equipment: Option[];
  selected: { allergens: string[]; diets: string[]; equipment: string[] };
};

const select =
  "h-10 w-full rounded-md border border-input bg-background px-3 text-sm outline-none focus-visible:ring-[3px] focus-visible:ring-ring/50";

const chip =
  "inline-flex cursor-pointer select-none items-center rounded-full border px-3 py-1.5 text-sm transition-colors hover:bg-muted has-[:checked]:border-primary has-[:checked]:bg-primary has-[:checked]:text-primary-foreground has-[:focus-visible]:ring-[3px] has-[:focus-visible]:ring-ring/50";

function Chips({
  name,
  options,
  selected,
}: {
  name: string;
  options: Option[];
  selected: string[];
}) {
  return (
    <div className="flex flex-wrap gap-2">
      {options.map((o) => (
        <label key={o.code} className={chip}>
          <input
            type="checkbox"
            name={name}
            value={o.code}
            defaultChecked={selected.includes(o.code)}
            className="sr-only"
          />
          {o.name_es}
        </label>
      ))}
    </div>
  );
}

function Field({
  label,
  htmlFor,
  children,
  hint,
}: {
  label: string;
  htmlFor: string;
  children: React.ReactNode;
  hint?: string;
}) {
  return (
    <div className="space-y-2">
      <Label htmlFor={htmlFor}>{label}</Label>
      {children}
      {hint && <p className="text-xs text-muted-foreground">{hint}</p>}
    </div>
  );
}

export function ProfileForm({
  profile,
  allergens,
  diets,
  equipment,
  selected,
}: Props) {
  const [state, action, pending] = useActionState<ProfileState, FormData>(
    updateProfile,
    {},
  );

  return (
    <form action={action} className="space-y-8">
      <fieldset className="space-y-4">
        <legend className="text-lg font-semibold">Tus datos</legend>
        <p className="text-sm text-muted-foreground">
          Los usamos para calcular tu gasto de energía y ajustar el plan. Solo
          los ves tú.
        </p>
        <div className="grid gap-4 sm:grid-cols-2">
          <Field label="Nombre" htmlFor="display_name">
            <Input
              id="display_name"
              name="display_name"
              defaultValue={profile.display_name ?? ""}
              maxLength={80}
            />
          </Field>
          <Field
            label="Sexo"
            htmlFor="sex"
            hint="La fórmula de Mifflin-St Jeor cambia según el sexo biológico."
          >
            <select
              id="sex"
              name="sex"
              defaultValue={profile.sex ?? ""}
              className={select}
            >
              <option value="">Sin indicar</option>
              {Object.entries(SEX).map(([v, l]) => (
                <option key={v} value={v}>
                  {l}
                </option>
              ))}
            </select>
          </Field>
          <Field label="Fecha de nacimiento" htmlFor="birth_date">
            <Input
              id="birth_date"
              name="birth_date"
              type="date"
              defaultValue={profile.birth_date ?? ""}
            />
          </Field>
          <div className="grid grid-cols-2 gap-4">
            <Field label="Altura (cm)" htmlFor="height_cm">
              <Input
                id="height_cm"
                name="height_cm"
                type="number"
                inputMode="decimal"
                min={100}
                max={250}
                step="0.5"
                defaultValue={profile.height_cm ?? ""}
              />
            </Field>
            <Field label="Peso (kg)" htmlFor="weight_kg">
              <Input
                id="weight_kg"
                name="weight_kg"
                type="number"
                inputMode="decimal"
                min={30}
                max={350}
                step="0.1"
                defaultValue={profile.weight_kg ?? ""}
              />
            </Field>
          </div>
          <Field label="Actividad física" htmlFor="activity_level">
            <select
              id="activity_level"
              name="activity_level"
              defaultValue={profile.activity_level ?? ""}
              className={select}
            >
              <option value="">Sin indicar</option>
              {Object.entries(ACTIVITY_LEVEL).map(([v, a]) => (
                <option key={v} value={v}>
                  {a.label}: {a.hint.toLowerCase()}
                </option>
              ))}
            </select>
          </Field>
          <Field label="Objetivo" htmlFor="goal">
            <select
              id="goal"
              name="goal"
              defaultValue={profile.goal}
              className={select}
            >
              {Object.entries(GOAL).map(([v, g]) => (
                <option key={v} value={v}>
                  {g.label} ({g.hint.toLowerCase()})
                </option>
              ))}
            </select>
          </Field>
          <Field label="Comidas al día" htmlFor="meals_per_day">
            <select
              id="meals_per_day"
              name="meals_per_day"
              defaultValue={profile.meals_per_day}
              className={select}
            >
              <option value={2}>2 (comida y cena)</option>
              <option value={3}>3 (desayuno, comida y cena)</option>
              <option value={4}>4 (con merienda)</option>
            </select>
          </Field>
          <Field
            label="Raciones que cocinas"
            htmlFor="default_servings"
            hint="Cuántas personas comen en casa."
          >
            <Input
              id="default_servings"
              name="default_servings"
              type="number"
              min={1}
              max={12}
              defaultValue={profile.default_servings}
            />
          </Field>
        </div>
      </fieldset>

      <fieldset className="space-y-3">
        <legend className="text-lg font-semibold">
          Alergias e intolerancias
        </legend>
        <p className="text-sm text-muted-foreground">
          El plan automático no te propondrá recetas con estos alérgenos.
        </p>
        <Chips
          name="allergens"
          options={allergens}
          selected={selected.allergens}
        />
      </fieldset>

      <fieldset className="space-y-3">
        <legend className="text-lg font-semibold">Tu dieta</legend>
        <Chips
          name="diets"
          options={diets.filter((d) => d.code !== "omnivore")}
          selected={selected.diets}
        />
      </fieldset>

      <fieldset className="space-y-3">
        <legend className="text-lg font-semibold">Tu cocina</legend>
        <Chips
          name="equipment"
          options={equipment.filter((e) => e.code !== "no_cook")}
          selected={selected.equipment}
        />
      </fieldset>

      <div className="flex items-center gap-3">
        <Button type="submit" disabled={pending}>
          {pending && <Loader2 className="animate-spin" aria-hidden />}
          Guardar
        </Button>
        <p aria-live="polite" className="text-sm">
          {state.error && (
            <span className="text-destructive">{state.error}</span>
          )}
          {state.message && (
            <span className="inline-flex items-center gap-1 text-primary">
              <Check className="size-4" aria-hidden />
              {state.message}
            </span>
          )}
        </p>
      </div>
    </form>
  );
}
