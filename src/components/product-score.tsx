import { Package } from "lucide-react";

import { RATING_BAND, bandFor } from "@/lib/product-rating";
import { cn } from "@/lib/utils";

/** Pastilla compacta con la nota (para listas). */
export function ScoreBadge({ score, className }: { score: number; className?: string }) {
  const band = RATING_BAND[bandFor(score)];
  return (
    <span
      className={cn(
        "inline-flex min-w-11 items-center justify-center rounded-full px-2 py-1 text-sm font-bold tabular-nums",
        band.className,
        className,
      )}
      title={`${score}/100 · ${band.label}`}
    >
      {score}
    </span>
  );
}

/** Anillo grande con la nota sobre 100. */
export function ScoreRing({ score }: { score: number }) {
  const band = RATING_BAND[bandFor(score)];
  const radius = 42;
  const circumference = 2 * Math.PI * radius;
  return (
    <div className="relative size-28 shrink-0" role="img" aria-label={`Puntuación ${score} sobre 100: ${band.label}`}>
      <svg viewBox="0 0 100 100" className="size-full -rotate-90">
        <circle cx="50" cy="50" r={radius} className="fill-none stroke-muted" strokeWidth="10" />
        <circle
          cx="50"
          cy="50"
          r={radius}
          className={cn("fill-none", band.ring)}
          strokeWidth="10"
          strokeLinecap="round"
          strokeDasharray={circumference}
          strokeDashoffset={circumference * (1 - score / 100)}
        />
      </svg>
      <div className="absolute inset-0 flex flex-col items-center justify-center">
        <span className="text-3xl font-bold tabular-nums leading-none">{score}</span>
        <span className="text-xs text-muted-foreground">/100</span>
      </div>
    </div>
  );
}

export function ProductThumb({ src, alt, className }: { src: string | null; alt: string; className?: string }) {
  return (
    <div className={cn("flex size-14 shrink-0 items-center justify-center overflow-hidden rounded-lg bg-white", className)}>
      {src ? (
        // eslint-disable-next-line @next/next/no-img-element
        <img src={src} alt={alt} className="size-full object-contain" loading="lazy" />
      ) : (
        <Package className="size-6 text-muted-foreground" aria-hidden />
      )}
    </div>
  );
}

const NUTRISCORE_COLORS: Record<string, string> = {
  a: "bg-emerald-700 text-white",
  b: "bg-lime-500 text-lime-950",
  c: "bg-yellow-400 text-yellow-950",
  d: "bg-orange-500 text-white",
  e: "bg-red-600 text-white",
};

/** Escala A-E con la letra del producto resaltada (diseño propio). */
export function NutriScoreScale({ grade }: { grade: string | null }) {
  if (!grade) return <span className="text-sm text-muted-foreground">Sin datos</span>;
  return (
    <div className="flex items-end gap-0.5" role="img" aria-label={`Nutri-Score ${grade.toUpperCase()}`}>
      {["a", "b", "c", "d", "e"].map((letter) => (
        <span
          key={letter}
          className={cn(
            "flex items-center justify-center rounded font-bold uppercase transition",
            NUTRISCORE_COLORS[letter],
            letter === grade ? "h-9 w-8 text-lg ring-2 ring-foreground/70" : "h-6 w-6 text-xs opacity-35",
          )}
        >
          {letter}
        </span>
      ))}
    </div>
  );
}

const NOVA_LABEL: Record<number, { label: string; className: string }> = {
  1: { label: "Sin procesar o mínimamente procesado", className: "bg-emerald-600 text-white" },
  2: { label: "Ingrediente culinario procesado", className: "bg-lime-500 text-lime-950" },
  3: { label: "Alimento procesado", className: "bg-orange-400 text-orange-950" },
  4: { label: "Ultraprocesado", className: "bg-red-600 text-white" },
};

export function NovaBadge({ group }: { group: number | null }) {
  if (!group) return <span className="text-sm text-muted-foreground">Sin datos</span>;
  const info = NOVA_LABEL[group];
  return (
    <div className="flex items-center gap-2">
      <span className={cn("flex size-9 items-center justify-center rounded-lg text-lg font-bold", info.className)}>
        {group}
      </span>
      <span className="text-sm leading-tight">{info.label}</span>
    </div>
  );
}
