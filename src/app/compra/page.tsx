import type { Metadata } from "next";
import Link from "next/link";
import {
  CalendarDays,
  Check,
  ChevronLeft,
  ChevronRight,
  Plus,
  RefreshCw,
  RotateCcw,
  ShoppingCart,
  X,
} from "lucide-react";

import { CopyListButton } from "@/components/copy-list-button";
import { Button, buttonVariants } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { AISLE, AISLE_ORDER, UNIT } from "@/lib/labels";
import { createClient } from "@/lib/supabase/server";
import { cn, formatNumber } from "@/lib/utils";
import { addDays, formatWeekRange, mondayOf, parseWeek, todayIso } from "@/lib/week";
import type { Tables } from "@/types/database";

import {
  addManualItem,
  generateList,
  removeItem,
  toggleItem,
  uncheckAll,
} from "./actions";

export const metadata: Metadata = { title: "Lista de la compra" };

type PageProps = { searchParams: Promise<{ semana?: string | string[] }> };

type Item = Tables<"shopping_list_items">;

function quantityText(item: Item) {
  if (item.is_manual) return item.note_es ?? "";
  if (item.display_quantity == null || !item.display_unit)
    return "para condimentar";
  const q = Number(item.display_quantity);
  if (item.display_unit === "g" && q >= 1000)
    return `${formatNumber(Math.round(q / 100) / 10)} kg`;
  if (item.display_unit === "ml" && q >= 1000)
    return `${formatNumber(Math.round(q / 100) / 10)} l`;
  const unit = UNIT[item.display_unit];
  return `${formatNumber(q)} ${q === 1 ? unit.one : unit.many}`;
}

export default async function ShoppingListPage({ searchParams }: PageProps) {
  const { semana } = await searchParams;
  const week = parseWeek(semana);
  const thisWeek = mondayOf(todayIso());

  const supabase = await createClient();
  const [{ data: list }, { data: plan }] = await Promise.all([
    supabase
      .from("shopping_lists")
      .select("id, updated_at")
      .eq("week_start", week)
      .maybeSingle(),
    supabase
      .from("meal_plans")
      .select("id, updated_at, meal_plan_entries(count)")
      .eq("week_start", week)
      .maybeSingle(),
  ]);

  const { data: itemRows } = list
    ? await supabase
        .from("shopping_list_items")
        .select("*")
        .eq("list_id", list.id)
        .order("name_es")
    : { data: [] as Item[] };

  // Los del plan sin gramos son restos de un plan anterior.
  const items = (itemRows ?? []).filter((i) => i.is_manual || i.grams != null);
  const plannedMeals = plan?.meal_plan_entries?.[0]?.count ?? 0;
  const pending = items.filter((i) => !i.is_checked).length;
  const checked = items.length - pending;
  // Si el plan cambió después de crear la lista, se avisa.
  const planChanged =
    !!list && !!plan && new Date(plan.updated_at) > new Date(list.updated_at);

  const groups = AISLE_ORDER.map((aisle) => ({
    aisle,
    items: items
      .filter((i) => i.aisle === aisle)
      .sort((a, b) => Number(a.is_checked) - Number(b.is_checked)),
  })).filter((g) => g.items.length > 0);

  const asText = [
    `Lista de la compra (${formatWeekRange(week)})`,
    ...groups.flatMap((g) => [
      "",
      `${AISLE[g.aisle]}:`,
      ...g.items
        .filter((i) => !i.is_checked)
        .map((i) => {
          const q = quantityText(i);
          return `- ${i.name_es}${q ? ` (${q})` : ""}`;
        }),
    ]),
  ].join("\n");

  return (
    <div className="space-y-6">
      <section className="flex flex-wrap items-end justify-between gap-4">
        <div className="space-y-1">
          <h1 className="text-2xl font-bold tracking-tight">
            Lista de la compra
          </h1>
          <p className="inline-flex items-center gap-1.5 text-muted-foreground">
            <CalendarDays className="size-4" aria-hidden />
            Semana del {formatWeekRange(week)}
          </p>
        </div>
        <nav className="flex items-center gap-1" aria-label="Cambiar de semana">
          <Link
            href={`/compra?semana=${addDays(week, -7)}`}
            className={buttonVariants({ variant: "outline", size: "sm" })}
            aria-label="Semana anterior"
          >
            <ChevronLeft aria-hidden />
          </Link>
          {week !== thisWeek && (
            <Link
              href="/compra"
              className={buttonVariants({ variant: "outline", size: "sm" })}
            >
              Esta semana
            </Link>
          )}
          <Link
            href={`/compra?semana=${addDays(week, 7)}`}
            className={buttonVariants({ variant: "outline", size: "sm" })}
            aria-label="Semana siguiente"
          >
            <ChevronRight aria-hidden />
          </Link>
        </nav>
      </section>

      {plannedMeals === 0 && items.length === 0 ? (
        <p className="rounded-lg border border-dashed p-6 text-center text-sm text-muted-foreground">
          Todavía no tienes recetas en el plan de esta semana. Crea tu{" "}
          <Link
            href={`/plan?semana=${week}`}
            className="font-medium text-primary underline-offset-4 hover:underline"
          >
            plan semanal
          </Link>{" "}
          y aquí verás todo lo que tienes que comprar, sumado y ordenado por
          pasillos.
        </p>
      ) : (
        <section className="flex flex-wrap items-center gap-2">
          {plannedMeals > 0 && (
            <form action={generateList}>
              <input type="hidden" name="week" value={week} />
              <Button type="submit">
                {list ? (
                  <RefreshCw aria-hidden />
                ) : (
                  <ShoppingCart aria-hidden />
                )}
                {list ? "Actualizar con el plan" : "Crear lista desde el plan"}
              </Button>
            </form>
          )}
          {items.length > 0 && <CopyListButton text={asText} />}
          {checked > 0 && list && (
            <form action={uncheckAll}>
              <input type="hidden" name="list" value={list.id} />
              <Button type="submit" variant="ghost">
                <RotateCcw aria-hidden />
                Desmarcar todo
              </Button>
            </form>
          )}
          {items.length > 0 && (
            <p className="ml-auto text-sm text-muted-foreground">
              {pending === 0
                ? "¡Lo tienes todo!"
                : `Te faltan ${pending} de ${items.length}`}
            </p>
          )}
        </section>
      )}

      {planChanged && (
        <p
          role="status"
          className="rounded-lg border border-acceptable bg-acceptable/40 p-4 text-sm"
        >
          Has cambiado el plan después de crear la lista. Pulsa
          &quot;Actualizar con el plan&quot; para recalcularla; lo que ya
          tienes tachado y lo que añadiste a mano se mantiene.
        </p>
      )}

      <div className="grid gap-4 md:grid-cols-2">
        {groups.map((group) => (
          <Card key={group.aisle}>
            <CardHeader className="pb-2">
              <CardTitle className="text-base">{AISLE[group.aisle]}</CardTitle>
            </CardHeader>
            <CardContent>
              <ul className="divide-y">
                {group.items.map((item) => (
                  <li key={item.id} className="flex items-center gap-2 py-1.5">
                    <form action={toggleItem} className="min-w-0 flex-1">
                      <input type="hidden" name="item" value={item.id} />
                      <input
                        type="hidden"
                        name="checked"
                        value={item.is_checked ? "0" : "1"}
                      />
                      <button
                        type="submit"
                        className="flex w-full items-center gap-3 rounded-md py-1 text-left outline-none focus-visible:ring-[3px] focus-visible:ring-ring/50"
                        aria-pressed={item.is_checked}
                      >
                        <span
                          className={cn(
                            "flex size-5 shrink-0 items-center justify-center rounded border",
                            item.is_checked
                              ? "border-primary bg-primary text-primary-foreground"
                              : "border-input",
                          )}
                          aria-hidden
                        >
                          {item.is_checked && <Check className="size-3.5" />}
                        </span>
                        <span
                          className={cn(
                            "min-w-0 flex-1",
                            item.is_checked &&
                              "text-muted-foreground line-through",
                          )}
                        >
                          <span className="text-sm font-medium">
                            {item.name_es}
                          </span>
                          {quantityText(item) && (
                            <span className="ml-2 text-xs text-muted-foreground">
                              {quantityText(item)}
                            </span>
                          )}
                        </span>
                      </button>
                    </form>
                    {item.is_manual && (
                      <form action={removeItem}>
                        <input type="hidden" name="item" value={item.id} />
                        <Button
                          type="submit"
                          variant="ghost"
                          size="icon"
                          className="size-8"
                          aria-label={`Quitar ${item.name_es}`}
                        >
                          <X aria-hidden />
                        </Button>
                      </form>
                    )}
                  </li>
                ))}
              </ul>
            </CardContent>
          </Card>
        ))}
      </div>

      <Card>
        <CardHeader className="pb-2">
          <CardTitle className="text-base">Añadir algo más</CardTitle>
        </CardHeader>
        <CardContent>
          <form action={addManualItem} className="flex flex-wrap gap-2">
            <input type="hidden" name="week" value={week} />
            <Input
              name="name"
              required
              maxLength={120}
              placeholder="Papel de cocina, café..."
              aria-label="Artículo"
              className="min-w-40 flex-[2]"
            />
            <Input
              name="note"
              maxLength={120}
              placeholder="Cantidad (opcional)"
              aria-label="Cantidad"
              className="min-w-32 flex-1"
            />
            <Button type="submit" variant="outline">
              <Plus aria-hidden />
              Añadir
            </Button>
          </form>
        </CardContent>
      </Card>
    </div>
  );
}
