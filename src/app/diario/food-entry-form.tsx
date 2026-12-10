"use client";

import { useEffect, useRef, useState, useTransition } from "react";
import { useRouter } from "next/navigation";
import { Camera, ImagePlus, Loader2, PencilLine, Save, Sparkles, X } from "lucide-react";

import { Button } from "@/components/ui/button";
import { Input, Label } from "@/components/ui/input";
import { compressImage } from "@/lib/food-log/compress-image";
import {
  FOOD_LOG_BUCKET,
  FOOD_LOG_MEALS,
  FOOD_LOG_MEAL_LABEL,
  type FoodLogMeal,
} from "@/lib/food-log/meals";
import type { FoodEstimate } from "@/lib/food-log/schema";
import { PROCESSING_LEVEL } from "@/lib/labels";
import { createClient } from "@/lib/supabase/client";
import { cn, formatNumber } from "@/lib/utils";
import type { Enums } from "@/types/database";

import { analyzeFood, saveFoodEntry } from "./actions";

type Processing = Enums<"processing_level">;

export type FoodEntryInitial = {
  id: string | null;
  date: string;
  meal: FoodLogMeal;
  title: string;
  description: string;
  kcal: number | null;
  protein_g: number | null;
  carbs_g: number | null;
  fat_g: number | null;
  fiber_g: number | null;
  processing_level: Processing | null;
  photoUrl: string | null;
};

type Phase = "idle" | "uploading" | "thinking" | "saving";

const CONFIDENCE: Record<FoodEstimate["confidence"], string> = {
  low: "Confianza baja: revisa las cantidades",
  medium: "Confianza media",
  high: "Confianza alta",
};

const select =
  "h-10 w-full rounded-md border border-input bg-background px-3 text-sm outline-none focus-visible:ring-[3px] focus-visible:ring-ring/50";

/** Número de un campo de texto, admitiendo coma decimal. Vacío = null. */
function parse(value: string) {
  const raw = value.trim().replace(",", ".");
  if (!raw) return null;
  const n = Number(raw);
  return Number.isFinite(n) ? n : Number.NaN;
}

function show(value: number | null) {
  return value == null ? "" : String(value).replace(".", ",");
}

export function FoodEntryForm({
  userId,
  initial,
}: {
  userId: string;
  initial: FoodEntryInitial;
}) {
  const router = useRouter();
  const isNew = initial.id == null;
  const cameraRef = useRef<HTMLInputElement>(null);
  const galleryRef = useRef<HTMLInputElement>(null);

  const [photo, setPhoto] = useState<{ blob: Blob; url: string } | null>(null);
  const [photoPath, setPhotoPath] = useState<string | null>(null);
  const [analysisId, setAnalysisId] = useState<string | null>(null);
  const [estimate, setEstimate] = useState<FoodEstimate | null>(null);
  const [showFields, setShowFields] = useState(!isNew);

  const [date, setDate] = useState(initial.date);
  const [meal, setMeal] = useState<FoodLogMeal>(initial.meal);
  const [title, setTitle] = useState(initial.title);
  const [description, setDescription] = useState(initial.description);
  const [kcal, setKcal] = useState(show(initial.kcal));
  const [protein, setProtein] = useState(show(initial.protein_g));
  const [carbs, setCarbs] = useState(show(initial.carbs_g));
  const [fat, setFat] = useState(show(initial.fat_g));
  const [fiber, setFiber] = useState(show(initial.fiber_g));
  const [processing, setProcessing] = useState<Processing | null>(initial.processing_level);

  const [phase, setPhase] = useState<Phase>("idle");
  const [error, setError] = useState<string | null>(null);
  const [, startTransition] = useTransition();
  const busy = phase !== "idle";

  // Libera la URL de vista previa al cambiar de foto o salir.
  useEffect(() => () => {
    if (photo) URL.revokeObjectURL(photo.url);
  }, [photo]);

  async function pickFile(files: FileList | null) {
    const file = files?.[0];
    if (!file) return;
    setError(null);
    try {
      const blob = await compressImage(file);
      setPhoto({ blob, url: URL.createObjectURL(blob) });
      setPhotoPath(null);
      setEstimate(null);
      setAnalysisId(null);
    } catch {
      setError("No hemos podido leer la foto. Prueba a hacerla otra vez.");
    }
  }

  function removePhoto() {
    setPhoto(null);
    setPhotoPath(null);
  }

  function applyEstimate(e: FoodEstimate) {
    setTitle(e.title);
    setKcal(show(e.kcal));
    setProtein(show(e.protein_g));
    setCarbs(show(e.carbs_g));
    setFat(show(e.fat_g));
    setFiber(show(e.fiber_g));
    setProcessing(e.processing_level);
    setShowFields(true);
  }

  async function analyze() {
    if (busy) return;
    if (!photo && !description.trim()) {
      setError("Haz una foto o describe lo que has comido.");
      return;
    }
    setError(null);

    let path = photoPath;
    if (photo && !path) {
      setPhase("uploading");
      path = `${userId}/${crypto.randomUUID()}.jpg`;
      const { error: uploadError } = await createClient()
        .storage.from(FOOD_LOG_BUCKET)
        .upload(path, photo.blob, { contentType: "image/jpeg", upsert: false });
      if (uploadError) {
        setPhase("idle");
        setError("No hemos podido subir la foto. Revisa la conexión y vuelve a probar.");
        return;
      }
      setPhotoPath(path);
    }

    setPhase("thinking");
    const result = await analyzeFood({
      analysisId: crypto.randomUUID(),
      photoPath: path,
      description,
    });
    setPhase("idle");
    if (!result.ok) {
      setError(result.error);
      return;
    }
    setAnalysisId(result.analysisId);
    setEstimate(result.estimate);
    applyEstimate(result.estimate);
  }

  async function save() {
    if (busy) return;
    const values = {
      kcal: parse(kcal),
      protein_g: parse(protein) ?? 0,
      carbs_g: parse(carbs) ?? 0,
      fat_g: parse(fat) ?? 0,
      fiber_g: parse(fiber),
    };
    if (values.kcal == null || Number.isNaN(values.kcal)) {
      setError("Escribe las calorías.");
      return;
    }
    if (Object.values(values).some((v) => v != null && (Number.isNaN(v) || v < 0))) {
      setError("Revisa los macros: algún número no es válido.");
      return;
    }
    setError(null);
    setPhase("saving");

    // Foto sin analizar (apuntado a mano): se sube igualmente para el diario.
    let path = photoPath;
    if (isNew && photo && !path) {
      path = `${userId}/${crypto.randomUUID()}.jpg`;
      const { error: uploadError } = await createClient()
        .storage.from(FOOD_LOG_BUCKET)
        .upload(path, photo.blob, { contentType: "image/jpeg", upsert: false });
      if (uploadError) path = null;
    }

    const result = await saveFoodEntry({
      id: initial.id,
      analysisId,
      photoPath: path,
      date,
      meal,
      title,
      description,
      kcal: values.kcal,
      protein_g: values.protein_g,
      carbs_g: values.carbs_g,
      fat_g: values.fat_g,
      fiber_g: values.fiber_g,
      processing_level: processing,
    });
    if (!result.ok) {
      setPhase("idle");
      setError(result.error);
      return;
    }
    startTransition(() => {
      router.push(`/diario?fecha=${result.date}`);
      router.refresh();
    });
  }

  const previewUrl = photo?.url ?? initial.photoUrl;

  return (
    <div className="space-y-5">
      <div className="grid grid-cols-2 gap-3">
        <div className="space-y-1.5">
          <Label htmlFor="meal">Comida</Label>
          <select
            id="meal"
            value={meal}
            onChange={(e) => setMeal(e.target.value as FoodLogMeal)}
            className={select}
            disabled={busy}
          >
            {FOOD_LOG_MEALS.map((m) => (
              <option key={m} value={m}>
                {FOOD_LOG_MEAL_LABEL[m]}
              </option>
            ))}
          </select>
        </div>
        <div className="space-y-1.5">
          <Label htmlFor="date">Fecha</Label>
          <Input
            id="date"
            type="date"
            value={date}
            onChange={(e) => setDate(e.target.value)}
            disabled={busy}
            required
          />
        </div>
      </div>

      <section className="space-y-3">
        {previewUrl ? (
          <div className="relative aspect-[4/3] overflow-hidden rounded-xl bg-muted">
            {/* eslint-disable-next-line @next/next/no-img-element */}
            <img src={previewUrl} alt="Foto del plato" className="size-full object-cover" />
            {isNew && !busy && (
              <button
                type="button"
                onClick={removePhoto}
                className="absolute right-2 top-2 rounded-full bg-black/60 p-1.5 text-white"
                aria-label="Quitar la foto"
              >
                <X className="size-4" aria-hidden />
              </button>
            )}
          </div>
        ) : (
          isNew && (
            <button
              type="button"
              onClick={() => cameraRef.current?.click()}
              disabled={busy}
              className="flex aspect-[4/3] w-full flex-col items-center justify-center gap-2 rounded-xl border-2 border-dashed text-muted-foreground transition-colors hover:border-primary hover:text-primary disabled:opacity-50"
            >
              <Camera className="size-8" aria-hidden />
              <span className="text-sm font-medium">Hacer foto del plato</span>
              <span className="text-xs">Desde arriba, con buena luz y el plato entero</span>
            </button>
          )
        )}

        {isNew && (
          <>
            <input
              ref={cameraRef}
              type="file"
              accept="image/*"
              capture="environment"
              className="sr-only"
              tabIndex={-1}
              onChange={(e) => {
                void pickFile(e.target.files);
                e.target.value = "";
              }}
            />
            <input
              ref={galleryRef}
              type="file"
              accept="image/*"
              className="sr-only"
              tabIndex={-1}
              onChange={(e) => {
                void pickFile(e.target.files);
                e.target.value = "";
              }}
            />
            <div className="flex flex-wrap gap-2">
              {photo && (
                <Button type="button" variant="outline" size="sm" onClick={() => cameraRef.current?.click()} disabled={busy}>
                  <Camera aria-hidden />
                  Repetir foto
                </Button>
              )}
              <Button type="button" variant="outline" size="sm" onClick={() => galleryRef.current?.click()} disabled={busy}>
                <ImagePlus aria-hidden />
                Elegir de la galería
              </Button>
            </div>
          </>
        )}
      </section>

      <div className="space-y-1.5">
        <Label htmlFor="description">
          {isNew ? "Detalles (opcional)" : "Notas"}
        </Label>
        <textarea
          id="description"
          value={description}
          onChange={(e) => setDescription(e.target.value)}
          maxLength={300}
          rows={2}
          disabled={busy}
          placeholder={
            isNew
              ? "Ej.: media ración, con una cucharada de aceite, sin pan… Sin foto, describe lo que has comido."
              : ""
          }
          className="w-full rounded-md border border-input bg-background px-3 py-2 text-base outline-none placeholder:text-muted-foreground focus-visible:ring-[3px] focus-visible:ring-ring/50 md:text-sm"
        />
      </div>

      {isNew && (
        <div className="flex flex-wrap gap-2">
          <Button type="button" onClick={analyze} disabled={busy || (!photo && !description.trim())}>
            {phase === "uploading" || phase === "thinking" ? (
              <Loader2 className="animate-spin" aria-hidden />
            ) : (
              <Sparkles aria-hidden />
            )}
            {phase === "uploading"
              ? "Subiendo foto…"
              : phase === "thinking"
                ? "Calculando calorías…"
                : estimate
                  ? "Volver a calcular"
                  : "Calcular calorías con IA"}
          </Button>
          {!showFields && (
            <Button type="button" variant="ghost" onClick={() => setShowFields(true)} disabled={busy}>
              <PencilLine aria-hidden />
              Apuntar a mano
            </Button>
          )}
        </div>
      )}

      {error && (
        <p role="alert" className="rounded-md bg-destructive/10 px-3 py-2 text-sm text-destructive">
          {error}
        </p>
      )}

      {estimate && (
        <div className="space-y-2 rounded-xl border bg-muted/40 p-3 text-sm">
          <p className="font-medium">
            La IA calcula unas {formatNumber(estimate.kcal)} kcal.{" "}
            <span className="font-normal text-muted-foreground">{CONFIDENCE[estimate.confidence]}.</span>
          </p>
          {estimate.items.length > 0 && (
            <ul className="space-y-0.5 text-muted-foreground">
              {estimate.items.map((item, i) => (
                <li key={i} className="flex justify-between gap-3">
                  <span>
                    {item.name_es} <span className="text-xs">({formatNumber(item.grams)} g)</span>
                  </span>
                  <span className="tabular-nums">{formatNumber(item.kcal)} kcal</span>
                </li>
              ))}
            </ul>
          )}
          {estimate.notes_es && <p className="text-xs text-muted-foreground">{estimate.notes_es}</p>}
          <p className="text-xs text-muted-foreground">
            Es una estimación: corrige lo que haga falta antes de guardar.
          </p>
        </div>
      )}

      {showFields && (
        <section className="space-y-4">
          <div className="space-y-1.5">
            <Label htmlFor="title">Qué has comido</Label>
            <Input
              id="title"
              value={title}
              onChange={(e) => setTitle(e.target.value)}
              maxLength={120}
              placeholder="Lentejas con verduras"
              disabled={busy}
            />
          </div>

          <div className="grid grid-cols-2 gap-3 sm:grid-cols-5">
            {(
              [
                { id: "kcal", label: "Kcal", value: kcal, set: setKcal },
                { id: "protein", label: "Proteína (g)", value: protein, set: setProtein },
                { id: "carbs", label: "Hidratos (g)", value: carbs, set: setCarbs },
                { id: "fat", label: "Grasa (g)", value: fat, set: setFat },
                { id: "fiber", label: "Fibra (g)", value: fiber, set: setFiber },
              ] as const
            ).map((f) => (
              <div key={f.id} className="space-y-1.5">
                <Label htmlFor={f.id}>{f.label}</Label>
                <Input
                  id={f.id}
                  inputMode="decimal"
                  value={f.value}
                  onChange={(e) => f.set(e.target.value)}
                  className="tabular-nums"
                  disabled={busy}
                />
              </div>
            ))}
          </div>

          <fieldset className="space-y-1.5" disabled={busy}>
            <legend className="text-sm font-medium">Tipo de comida</legend>
            <div className="flex flex-wrap gap-2">
              {(Object.keys(PROCESSING_LEVEL) as Processing[]).map((level) => (
                <button
                  key={level}
                  type="button"
                  onClick={() => setProcessing(processing === level ? null : level)}
                  aria-pressed={processing === level}
                  className={cn(
                    "rounded-full px-3 py-1 text-xs font-medium transition-opacity",
                    PROCESSING_LEVEL[level].className,
                    processing === level ? "ring-2 ring-ring ring-offset-1" : "opacity-50 hover:opacity-80",
                  )}
                >
                  {PROCESSING_LEVEL[level].label}
                </button>
              ))}
            </div>
          </fieldset>

          <Button type="button" onClick={save} disabled={busy} className="w-full sm:w-auto">
            {phase === "saving" ? <Loader2 className="animate-spin" aria-hidden /> : <Save aria-hidden />}
            {isNew ? `Apuntar en ${FOOD_LOG_MEAL_LABEL[meal].toLowerCase()}` : "Guardar cambios"}
          </Button>
        </section>
      )}
    </div>
  );
}
