import { Suspense } from "react";
import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import {
  AlertTriangle,
  ArrowRight,
  CheckCircle2,
  FlaskConical,
  Lightbulb,
  ScanBarcode,
  SearchX,
  ThumbsDown,
  ThumbsUp,
  WifiOff,
} from "lucide-react";

import { ProcessingBadge } from "@/components/processing-badge";
import { NovaBadge, NutriScoreScale, ProductThumb, ScoreBadge, ScoreRing } from "@/components/product-score";
import { Badge } from "@/components/ui/badge";
import { buttonVariants } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { BARCODE_RE } from "@/lib/open-food-facts";
import { ADDITIVE_RISK, type AdditiveInfo, RATING_BAND, pickAlternatives } from "@/lib/product-rating";
import { cn, formatNumber } from "@/lib/utils";

import { getCandidates, getRatedProduct } from "./data";
import { RecordScan } from "./record-scan";

type Params = Promise<{ barcode: string }>;

export async function generateMetadata({ params }: { params: Params }): Promise<Metadata> {
  const { barcode } = await params;
  if (!BARCODE_RE.test(barcode)) return { title: "Producto no encontrado" };
  const result = await getRatedProduct(barcode);
  return result.status === "found"
    ? { title: `${result.product.name} · ${result.rating.score}/100` }
    : { title: "Producto no encontrado" };
}

function ScanAgain({ variant = "default" }: { variant?: "default" | "outline" }) {
  return (
    <Link href="/escaner" className={buttonVariants({ variant })}>
      <ScanBarcode aria-hidden />
      Escanear otro producto
    </Link>
  );
}

export default async function ProductPage({ params }: { params: Params }) {
  const { barcode } = await params;
  if (!BARCODE_RE.test(barcode)) notFound();
  const result = await getRatedProduct(barcode);

  if (result.status !== "found") {
    const notFoundState = result.status === "not_found";
    return (
      <main className="mx-auto flex max-w-md flex-col items-center gap-4 px-4 py-16 text-center">
        {notFoundState ? (
          <SearchX className="size-12 text-muted-foreground" aria-hidden />
        ) : (
          <WifiOff className="size-12 text-muted-foreground" aria-hidden />
        )}
        <h1 className="text-xl font-semibold">
          {notFoundState ? "No conocemos este producto" : "No hemos podido consultar el producto"}
        </h1>
        <p className="text-muted-foreground">
          {notFoundState ? (
            <>
              El código <span className="font-mono">{barcode}</span> todavía no está en Open Food Facts. Puedes
              añadirlo tú con su app gratuita y en unos minutos aparecerá aquí.
            </>
          ) : (
            "La base de datos de productos no responde ahora mismo. Inténtalo de nuevo en unos segundos."
          )}
        </p>
        <ScanAgain />
      </main>
    );
  }

  const { product, rating, catalog } = result;
  const band = RATING_BAND[rating.band];
  const n = product.nutriments;
  const nutritionRows: [string, number | undefined, string][] = [
    ["Energía", n["energy-kcal_100g"], "kcal"],
    ["Proteínas", n.proteins_100g, "g"],
    ["Hidratos de carbono", n.carbohydrates_100g, "g"],
    ["  de los cuales azúcares", n.sugars_100g, "g"],
    ["Grasas", n.fat_100g, "g"],
    ["  de las cuales saturadas", n["saturated-fat_100g"], "g"],
    ["Fibra", n.fiber_100g, "g"],
    ["Sal", n.salt_100g, "g"],
  ];
  const hasNutrition = nutritionRows.some(([, value]) => value != null);

  return (
    <main className="mx-auto max-w-2xl space-y-6 px-4 py-6">
      <RecordScan barcode={barcode} />

      {/* Cabecera con la nota */}
      <section className="flex gap-4">
        <ProductThumb src={product.imageUrl} alt={product.name} className="size-28 border" />
        <div className="min-w-0 flex-1 space-y-1">
          <h1 className="text-xl font-bold leading-tight">{product.name}</h1>
          <p className="text-sm text-muted-foreground">
            {[product.brand, product.quantity].filter(Boolean).join(" · ")}
          </p>
          {rating.processingLevel && <ProcessingBadge level={rating.processingLevel} />}
        </div>
      </section>

      <Card>
        <CardContent className="flex items-center gap-4 pt-4">
          <ScoreRing score={rating.score} />
          <div className="space-y-1.5">
            <span className={cn("inline-block rounded-full px-3 py-1 text-sm font-semibold", band.className)}>
              {band.label}
            </span>
            <p className="text-sm">{rating.reason}.</p>
            {rating.missingData.length > 0 && (
              <p className="text-xs text-muted-foreground">
                Faltan datos: {rating.missingData.join(", ")}. La nota es aproximada.
              </p>
            )}
          </div>
        </CardContent>
      </Card>

      {/* Lo bueno y lo malo */}
      <div className="grid gap-4 sm:grid-cols-2">
        <Card>
          <CardHeader className="pb-2">
            <CardTitle className="flex items-center gap-2 text-base">
              <ThumbsDown className="size-4 text-red-600" aria-hidden /> Lo malo
            </CardTitle>
          </CardHeader>
          <CardContent>
            {rating.negatives.length ? (
              <ul className="space-y-2 text-sm">
                {rating.negatives.map((point) => (
                  <li key={point.label} className="flex gap-2">
                    <AlertTriangle className="mt-0.5 size-4 shrink-0 text-red-600" aria-hidden />
                    <span>
                      <span className="font-medium">{point.label}</span>
                      {point.detail && <span className="block text-muted-foreground">{point.detail}</span>}
                    </span>
                  </li>
                ))}
              </ul>
            ) : (
              <p className="text-sm text-muted-foreground">Nada destacable.</p>
            )}
          </CardContent>
        </Card>
        <Card>
          <CardHeader className="pb-2">
            <CardTitle className="flex items-center gap-2 text-base">
              <ThumbsUp className="size-4 text-emerald-600" aria-hidden /> Lo bueno
            </CardTitle>
          </CardHeader>
          <CardContent>
            {rating.positives.length ? (
              <ul className="space-y-2 text-sm">
                {rating.positives.map((point) => (
                  <li key={point.label} className="flex gap-2">
                    <CheckCircle2 className="mt-0.5 size-4 shrink-0 text-emerald-600" aria-hidden />
                    <span>
                      <span className="font-medium">{point.label}</span>
                      {point.detail && <span className="block text-muted-foreground">{point.detail}</span>}
                    </span>
                  </li>
                ))}
              </ul>
            ) : (
              <p className="text-sm text-muted-foreground">Nada destacable.</p>
            )}
          </CardContent>
        </Card>
      </div>

      {/* Nutri-Score y NOVA */}
      <Card>
        <CardContent className="grid gap-4 pt-4 sm:grid-cols-2">
          <div className="space-y-2">
            <h2 className="text-sm font-semibold">Calidad nutricional (Nutri-Score)</h2>
            <NutriScoreScale grade={product.nutriscoreGrade} />
          </div>
          <div className="space-y-2">
            <h2 className="text-sm font-semibold">Grado de procesamiento (NOVA)</h2>
            <NovaBadge group={product.novaGroup} />
          </div>
        </CardContent>
      </Card>

      {/* Alternativas */}
      <Suspense fallback={<AlternativesSkeleton />}>
        <Alternatives
          barcode={barcode}
          categories={product.categoriesTags}
          score={rating.score}
          catalog={catalog}
        />
      </Suspense>

      {/* Ingredientes */}
      <Card>
        <CardHeader className="pb-2">
          <CardTitle className="text-base">Ingredientes</CardTitle>
        </CardHeader>
        <CardContent className="space-y-3">
          {rating.flags.length > 0 && (
            <ul className="space-y-2">
              {rating.flags.map((flag) => (
                <li
                  key={flag.key}
                  className={cn(
                    "rounded-lg border p-3 text-sm",
                    flag.severity === "major"
                      ? "border-red-200 bg-red-50 dark:border-red-900 dark:bg-red-950/40"
                      : "border-orange-200 bg-orange-50 dark:border-orange-900 dark:bg-orange-950/40",
                  )}
                >
                  <p className="font-medium">{flag.label}</p>
                  <p className="text-muted-foreground">{flag.detail}</p>
                  <p className="mt-1 text-xs">
                    Encontrado: <span className="font-medium">{flag.matches.join(", ")}</span>
                  </p>
                </li>
              ))}
            </ul>
          )}
          {product.ingredientsText ? (
            <p className="text-sm leading-relaxed text-muted-foreground">{product.ingredientsText}</p>
          ) : (
            <p className="text-sm text-muted-foreground">Este producto no tiene la lista de ingredientes registrada.</p>
          )}
        </CardContent>
      </Card>

      {/* Aditivos */}
      <Card>
        <CardHeader className="pb-2">
          <CardTitle className="flex items-center gap-2 text-base">
            <FlaskConical className="size-4" aria-hidden /> Aditivos
            <span className="text-sm font-normal text-muted-foreground">({rating.additives.length})</span>
          </CardTitle>
        </CardHeader>
        <CardContent>
          {rating.additives.length ? (
            <ul className="divide-y">
              {rating.additives.map((additive) => (
                <li key={additive.code} className="flex items-start justify-between gap-3 py-2.5 text-sm">
                  <div>
                    <p className="font-medium">
                      <span className="font-mono">{additive.code.toUpperCase()}</span>
                      {additive.known && <> · {additive.name_es}</>}
                    </p>
                    {additive.note_es && <p className="text-muted-foreground">{additive.note_es}</p>}
                    {!additive.known && <p className="text-muted-foreground">Aún no lo tenemos valorado.</p>}
                  </div>
                  <Badge className={cn("shrink-0", ADDITIVE_RISK[additive.risk].className)}>
                    {ADDITIVE_RISK[additive.risk].label}
                  </Badge>
                </li>
              ))}
            </ul>
          ) : (
            <p className="text-sm text-muted-foreground">No lleva aditivos declarados.</p>
          )}
        </CardContent>
      </Card>

      {/* Información nutricional */}
      {hasNutrition && (
        <Card>
          <CardHeader className="pb-2">
            <CardTitle className="text-base">Información nutricional por 100 g</CardTitle>
          </CardHeader>
          <CardContent>
            <table className="w-full text-sm">
              <tbody className="divide-y">
                {nutritionRows.map(([label, value, unit]) => (
                  <tr key={label}>
                    <th
                      scope="row"
                      className={cn("py-1.5 text-left font-normal", label.startsWith("  ") && "pl-4 text-muted-foreground")}
                    >
                      {label.trim()}
                    </th>
                    <td className="py-1.5 text-right tabular-nums">
                      {value == null ? "—" : `${formatNumber(Math.round(value * 10) / 10)} ${unit}`}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </CardContent>
        </Card>
      )}

      <div className="flex flex-col items-center gap-3 pt-2">
        <ScanAgain variant="outline" />
        <p className="text-center text-xs text-muted-foreground">
          Código {barcode} · Datos de{" "}
          <a
            href={`https://world.openfoodfacts.org/product/${barcode}`}
            target="_blank"
            rel="noreferrer"
            className="underline underline-offset-2"
          >
            Open Food Facts
          </a>{" "}
          (licencia ODbL). Valoración orientativa calculada por Plato Vivo.
        </p>
      </div>
    </main>
  );
}

async function Alternatives({
  barcode,
  categories,
  score,
  catalog,
}: {
  barcode: string;
  categories: string[];
  score: number;
  catalog: Map<string, AdditiveInfo>;
}) {
  if (score >= 75) return null;
  const candidates = await getCandidates(categories, barcode);
  const alternatives = pickAlternatives(score, candidates, catalog);

  return (
    <Card>
      <CardHeader className="pb-2">
        <CardTitle className="flex items-center gap-2 text-base">
          <Lightbulb className="size-4 text-amber-500" aria-hidden /> Mejores opciones
        </CardTitle>
      </CardHeader>
      <CardContent>
        {alternatives.length ? (
          <ul className="divide-y">
            {alternatives.map(({ product, rating }) => (
              <li key={product.code}>
                <Link
                  href={`/productos/${product.code}`}
                  prefetch={false}
                  className="flex items-center gap-3 py-2.5 hover:bg-accent/40"
                >
                  <ProductThumb src={product.imageUrl} alt="" className="size-12" />
                  <div className="min-w-0 flex-1">
                    <p className="truncate text-sm font-medium">{product.name}</p>
                    <p className="truncate text-xs text-muted-foreground">
                      {[product.brand, RATING_BAND[rating.band].label].filter(Boolean).join(" · ")}
                    </p>
                  </div>
                  <ScoreBadge score={rating.score} />
                  <ArrowRight className="size-4 text-muted-foreground" aria-hidden />
                </Link>
              </li>
            ))}
          </ul>
        ) : (
          <p className="text-sm text-muted-foreground">
            No hemos encontrado alternativas claramente mejores en esta categoría. Si puedes, prepáralo en casa con
            ingredientes frescos:{" "}
            <Link href="/recetas" className="font-medium text-primary underline-offset-4 hover:underline">
              ver recetas
            </Link>
            .
          </p>
        )}
      </CardContent>
    </Card>
  );
}

function AlternativesSkeleton() {
  return (
    <Card aria-busy="true">
      <CardHeader className="pb-2">
        <CardTitle className="flex items-center gap-2 text-base">
          <Lightbulb className="size-4 text-amber-500" aria-hidden /> Buscando mejores opciones…
        </CardTitle>
      </CardHeader>
      <CardContent className="space-y-3">
        {[0, 1, 2].map((i) => (
          <div key={i} className="flex items-center gap-3">
            <div className="size-12 animate-pulse rounded-lg bg-muted" />
            <div className="h-4 flex-1 animate-pulse rounded bg-muted" />
          </div>
        ))}
      </CardContent>
    </Card>
  );
}
