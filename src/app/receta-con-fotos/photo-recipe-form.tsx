"use client";

import { useEffect, useRef, useState, useTransition } from "react";
import { useRouter } from "next/navigation";
import { Camera, ImagePlus, Loader2, Refrigerator, Sparkles, UtensilsCrossed, X } from "lucide-react";

import { Button } from "@/components/ui/button";
import { createClient } from "@/lib/supabase/client";
import { cn } from "@/lib/utils";
import { createPhotoRecipe } from "./actions";

const MAX_PHOTOS = 5;
const RECOMMENDED_PHOTOS = 3;
/** Lado largo máximo: lo que el modelo de visión aprovecha sin recortar. */
const MAX_EDGE = 1568;

type Photo = { id: string; blob: Blob; url: string };
type Mode = "ingredients" | "dish";
type Phase = "idle" | "uploading" | "thinking";

const select =
  "h-10 rounded-md border border-input bg-background px-3 text-sm outline-none focus-visible:ring-[3px] focus-visible:ring-ring/50";

/** Reduce la foto a JPEG ≤ 1568 px (≈ 200–400 KB) para subirla rápido. */
async function compressImage(file: File): Promise<Blob> {
  let source: ImageBitmap | HTMLImageElement;
  try {
    source = await createImageBitmap(file, { imageOrientation: "from-image" });
  } catch {
    // Safari antiguo / HEIC: se decodifica con <img>.
    source = await new Promise<HTMLImageElement>((resolve, reject) => {
      const img = new Image();
      img.onload = () => resolve(img);
      img.onerror = () => reject(new Error("No se puede leer la imagen"));
      img.src = URL.createObjectURL(file);
    });
  }
  const scale = Math.min(1, MAX_EDGE / Math.max(source.width, source.height));
  const canvas = document.createElement("canvas");
  canvas.width = Math.round(source.width * scale);
  canvas.height = Math.round(source.height * scale);
  canvas.getContext("2d")!.drawImage(source, 0, 0, canvas.width, canvas.height);
  if ("close" in source) source.close();
  return new Promise((resolve, reject) =>
    canvas.toBlob((b) => (b ? resolve(b) : reject(new Error("No se puede comprimir"))), "image/jpeg", 0.82),
  );
}

export function PhotoRecipeForm({ userId }: { userId: string }) {
  const router = useRouter();
  const cameraRef = useRef<HTMLInputElement>(null);
  const galleryRef = useRef<HTMLInputElement>(null);
  const [photos, setPhotos] = useState<Photo[]>([]);
  const [mode, setMode] = useState<Mode>("ingredients");
  const [servings, setServings] = useState(2);
  const [notes, setNotes] = useState("");
  const [phase, setPhase] = useState<Phase>("idle");
  const [error, setError] = useState<string | null>(null);
  const [detected, setDetected] = useState<string[]>([]);
  const [, startTransition] = useTransition();

  const busy = phase !== "idle";
  const full = photos.length >= MAX_PHOTOS;

  // Libera las URLs de vista previa al salir.
  const photosRef = useRef(photos);
  useEffect(() => {
    photosRef.current = photos;
  }, [photos]);
  useEffect(() => () => photosRef.current.forEach((p) => URL.revokeObjectURL(p.url)), []);

  async function addFiles(files: FileList | null) {
    if (!files?.length) return;
    setError(null);
    const room = MAX_PHOTOS - photos.length;
    const picked = Array.from(files).filter((f) => f.type.startsWith("image/") || f.name.match(/\.(heic|heif)$/i)).slice(0, room);
    try {
      const added = await Promise.all(
        picked.map(async (file) => {
          const blob = await compressImage(file);
          return { id: crypto.randomUUID(), blob, url: URL.createObjectURL(blob) };
        }),
      );
      setPhotos((prev) => [...prev, ...added].slice(0, MAX_PHOTOS));
    } catch {
      setError("No hemos podido leer alguna foto. Prueba a hacerla otra vez.");
    }
  }

  function removePhoto(id: string) {
    setPhotos((prev) => {
      const gone = prev.find((p) => p.id === id);
      if (gone) URL.revokeObjectURL(gone.url);
      return prev.filter((p) => p.id !== id);
    });
  }

  async function submit() {
    if (photos.length === 0 || busy) return;
    setError(null);
    setDetected([]);
    setPhase("uploading");

    const scanId = crypto.randomUUID();
    const supabase = createClient();
    const paths: string[] = [];
    for (const [i, photo] of photos.entries()) {
      const path = `${userId}/${scanId}/${i + 1}.jpg`;
      const { error: uploadError } = await supabase.storage
        .from("recipe-scans")
        .upload(path, photo.blob, { contentType: "image/jpeg", upsert: false });
      if (uploadError) {
        setPhase("idle");
        setError("No hemos podido subir las fotos. Revisa la conexión y vuelve a probar.");
        return;
      }
      paths.push(path);
    }

    setPhase("thinking");
    const result = await createPhotoRecipe({ scanId, mode, servings, notes, paths });
    if (result.ok) {
      startTransition(() => router.push(`/recetas/${result.slug}`));
      return;
    }
    setPhase("idle");
    setError(result.error);
    setDetected(result.detected ?? []);
  }

  return (
    <div className="space-y-5">
      <fieldset className="space-y-2" disabled={busy}>
        <legend className="mb-2 text-sm font-medium">¿Qué vas a fotografiar?</legend>
        <div className="grid grid-cols-2 gap-2">
          {(
            [
              { value: "ingredients", label: "Lo que tengo", hint: "Nevera, despensa, encimera", Icon: Refrigerator },
              { value: "dish", label: "Un plato", hint: "Para sacar su receta", Icon: UtensilsCrossed },
            ] as const
          ).map(({ value, label, hint, Icon }) => (
            <button
              key={value}
              type="button"
              onClick={() => setMode(value)}
              aria-pressed={mode === value}
              className={cn(
                "flex flex-col items-start gap-1 rounded-xl border p-3 text-left transition-colors",
                mode === value ? "border-primary bg-primary/5 ring-1 ring-primary" : "hover:bg-accent",
              )}
            >
              <Icon className="size-5 text-primary" aria-hidden />
              <span className="text-sm font-medium">{label}</span>
              <span className="text-xs text-muted-foreground">{hint}</span>
            </button>
          ))}
        </div>
      </fieldset>

      <section className="space-y-3">
        <div className="flex items-baseline justify-between">
          <h2 className="text-sm font-medium">
            Fotos <span className="text-muted-foreground">({photos.length}/{MAX_PHOTOS})</span>
          </h2>
          <span className="text-xs text-muted-foreground">Mejor de {RECOMMENDED_PHOTOS} a {MAX_PHOTOS}</span>
        </div>

        <div className="grid grid-cols-3 gap-2 sm:grid-cols-5">
          {photos.map((p, i) => (
            <div key={p.id} className="relative aspect-square overflow-hidden rounded-lg bg-muted">
              {/* eslint-disable-next-line @next/next/no-img-element */}
              <img src={p.url} alt={`Foto ${i + 1}`} className="size-full object-cover" />
              {!busy && (
                <button
                  type="button"
                  onClick={() => removePhoto(p.id)}
                  className="absolute right-1 top-1 rounded-full bg-black/60 p-1 text-white"
                  aria-label={`Quitar foto ${i + 1}`}
                >
                  <X className="size-4" aria-hidden />
                </button>
              )}
            </div>
          ))}
          {!full && (
            <button
              type="button"
              onClick={() => cameraRef.current?.click()}
              disabled={busy}
              className="flex aspect-square flex-col items-center justify-center gap-1 rounded-lg border-2 border-dashed text-muted-foreground transition-colors hover:border-primary hover:text-primary disabled:opacity-50"
            >
              <Camera className="size-6" aria-hidden />
              <span className="text-xs font-medium">Hacer foto</span>
            </button>
          )}
        </div>

        <input
          ref={cameraRef}
          type="file"
          accept="image/*"
          capture="environment"
          className="sr-only"
          tabIndex={-1}
          onChange={(e) => {
            void addFiles(e.target.files);
            e.target.value = "";
          }}
        />
        <input
          ref={galleryRef}
          type="file"
          accept="image/*"
          multiple
          className="sr-only"
          tabIndex={-1}
          onChange={(e) => {
            void addFiles(e.target.files);
            e.target.value = "";
          }}
        />
        {!full && (
          <Button type="button" variant="outline" size="sm" onClick={() => galleryRef.current?.click()} disabled={busy}>
            <ImagePlus aria-hidden />
            Elegir de la galería
          </Button>
        )}
        <p className="text-xs text-muted-foreground">
          {mode === "ingredients"
            ? "Abre la nevera y haz fotos con buena luz: baldas, cajón de verduras y despensa."
            : "Haz el plato desde arriba y de lado, con buena luz."}
        </p>
      </section>

      <div className="flex flex-wrap items-end gap-3">
        <label className="space-y-1 text-sm">
          <span className="block font-medium">Raciones</span>
          <select
            value={servings}
            onChange={(e) => setServings(Number(e.target.value))}
            className={select}
            disabled={busy}
          >
            {[1, 2, 3, 4, 5, 6].map((n) => (
              <option key={n} value={n}>
                {n} {n === 1 ? "persona" : "personas"}
              </option>
            ))}
          </select>
        </label>
        <label className="min-w-56 flex-1 space-y-1 text-sm">
          <span className="block font-medium">
            Algo más <span className="font-normal text-muted-foreground">(opcional)</span>
          </span>
          <input
            value={notes}
            onChange={(e) => setNotes(e.target.value)}
            maxLength={300}
            placeholder="Para cenar, rápido, sin horno…"
            className="h-10 w-full rounded-md border border-input bg-background px-3 text-sm outline-none focus-visible:ring-[3px] focus-visible:ring-ring/50"
            disabled={busy}
          />
        </label>
      </div>

      <Button type="button" size="lg" className="w-full" onClick={submit} disabled={busy || photos.length === 0}>
        {busy ? <Loader2 className="animate-spin" aria-hidden /> : <Sparkles aria-hidden />}
        {phase === "uploading"
          ? "Subiendo fotos…"
          : phase === "thinking"
            ? "Pensando tu receta…"
            : "Crear receta"}
      </Button>

      <div aria-live="polite" className="space-y-2 text-sm">
        {phase === "thinking" && (
          <p className="text-muted-foreground">
            La IA está mirando tus fotos y calculando los macros. Suele tardar entre 20 y 40 segundos.
          </p>
        )}
        {photos.length > 0 && photos.length < RECOMMENDED_PHOTOS && phase === "idle" && !error && (
          <p className="text-muted-foreground">
            Con {RECOMMENDED_PHOTOS} fotos o más la receta sale mejor, pero ya puedes probar.
          </p>
        )}
        {error && <p className="rounded-lg bg-destructive/10 p-3 text-destructive">{error}</p>}
        {detected.length > 0 && (
          <p className="text-muted-foreground">Hemos visto: {detected.join(", ")}.</p>
        )}
      </div>
    </div>
  );
}
