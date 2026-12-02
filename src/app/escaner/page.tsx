import type { Metadata } from "next";
import Link from "next/link";
import { History, Info } from "lucide-react";

import { BarcodeScanner } from "@/components/barcode-scanner";
import { ProductThumb, ScoreBadge } from "@/components/product-score";
import { createClient } from "@/lib/supabase/server";

export const metadata: Metadata = {
  title: "Escáner de productos",
  description: "Escanea el código de barras y descubre si un producto es comida real.",
};

const dateFormat = new Intl.DateTimeFormat("es-ES", { day: "numeric", month: "short" });

export default async function ScannerPage() {
  const supabase = await createClient();
  const {
    data: { user },
  } = await supabase.auth.getUser();

  let history: {
    barcode: string;
    name_es: string;
    brand: string | null;
    image_path: string | null;
    realfood_score: number | null;
    scanned_at: string;
  }[] = [];

  if (user) {
    const { data } = await supabase
      .from("product_scans")
      .select("scanned_at, packaged_products(barcode, name_es, brand, image_path, realfood_score)")
      .order("scanned_at", { ascending: false })
      .limit(60);
    const seen = new Set<string>();
    for (const row of data ?? []) {
      const p = row.packaged_products as unknown as {
        barcode: string;
        name_es: string;
        brand: string | null;
        image_path: string | null;
        realfood_score: number | null;
      } | null;
      if (!p || seen.has(p.barcode)) continue;
      seen.add(p.barcode);
      history.push({ ...p, scanned_at: row.scanned_at });
    }
    history = history.slice(0, 20);
  }

  return (
    <main className="mx-auto max-w-2xl space-y-8 px-4 py-6">
      <header className="space-y-1">
        <h1 className="text-2xl font-bold">Escáner de productos</h1>
        <p className="text-muted-foreground">
          Escanea el código de barras de cualquier producto del súper y te decimos si es comida real,
          qué aditivos lleva y qué opciones mejores tienes.
        </p>
      </header>

      <BarcodeScanner />

      <section aria-labelledby="history-title" className="space-y-3">
        <h2 id="history-title" className="flex items-center gap-2 text-lg font-semibold">
          <History className="size-5" aria-hidden /> Escaneados recientemente
        </h2>
        {!user ? (
          <p className="text-sm text-muted-foreground">
            <Link href="/login?next=/escaner" className="font-medium text-primary underline-offset-4 hover:underline">
              Inicia sesión
            </Link>{" "}
            para guardar tu historial de productos.
          </p>
        ) : history.length === 0 ? (
          <p className="text-sm text-muted-foreground">Aún no has escaneado ningún producto.</p>
        ) : (
          <ul className="divide-y rounded-xl border bg-card">
            {history.map((item) => (
              <li key={item.barcode}>
                <Link
                  href={`/productos/${item.barcode}`}
                  prefetch={false}
                  className="flex items-center gap-3 p-3 hover:bg-accent/50"
                >
                  <ProductThumb src={item.image_path} alt="" />
                  <div className="min-w-0 flex-1">
                    <p className="truncate font-medium">{item.name_es}</p>
                    <p className="truncate text-sm text-muted-foreground">
                      {[item.brand, dateFormat.format(new Date(item.scanned_at))].filter(Boolean).join(" · ")}
                    </p>
                  </div>
                  {item.realfood_score != null && <ScoreBadge score={item.realfood_score} />}
                </Link>
              </li>
            ))}
          </ul>
        )}
      </section>

      <p className="flex gap-2 text-xs text-muted-foreground">
        <Info className="mt-0.5 size-3.5 shrink-0" aria-hidden />
        Los datos de los productos vienen de Open Food Facts, una base de datos abierta y colaborativa.
        La valoración es orientativa y la calcula Realfood.
      </p>
    </main>
  );
}
