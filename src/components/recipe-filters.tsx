"use client";

import { useEffect, useRef, useTransition } from "react";
import { useRouter } from "next/navigation";
import { Loader2, Search, SlidersHorizontal } from "lucide-react";

import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { MEAL_TYPE, PROCESSING_LEVEL } from "@/lib/labels";
import {
  COST_OPTIONS,
  KCAL_OPTIONS,
  PROTEIN_OPTIONS,
  SORT_OPTIONS,
  TIME_OPTIONS,
  type RecipeFilters as Filters,
} from "@/lib/recipe-search";
import { cn, formatEuro } from "@/lib/utils";

type Option = { code: string; name_es: string };
type DietOption = Option & { description_es?: string | null };

type Props = {
  filters: Filters;
  activeCount: number;
  diets: DietOption[];
  allergens: Option[];
  equipment: Option[];
  isLoggedIn: boolean;
};

const chip =
  "inline-flex cursor-pointer select-none items-center rounded-full border px-3 py-1.5 text-sm transition-colors hover:bg-muted has-[:checked]:border-primary has-[:checked]:bg-primary has-[:checked]:text-primary-foreground has-[:focus-visible]:ring-[3px] has-[:focus-visible]:ring-ring/50";

const select =
  "h-10 w-full rounded-md border border-input bg-background px-3 text-sm outline-none focus-visible:ring-[3px] focus-visible:ring-ring/50";

function Chip({
  name,
  value,
  checked,
  children,
  type = "checkbox",
  title,
  className,
}: {
  name: string;
  value: string;
  checked: boolean;
  children: React.ReactNode;
  type?: "checkbox" | "radio";
  title?: string;
  className?: string;
}) {
  return (
    <label className={cn(chip, className)} title={title}>
      <input type={type} name={name} value={value} defaultChecked={checked} className="sr-only" />
      {children}
    </label>
  );
}

function Group({ title, children }: { title: string; children: React.ReactNode }) {
  return (
    <fieldset className="space-y-2">
      <legend className="text-sm font-medium">{title}</legend>
      <div className="flex flex-wrap gap-2">{children}</div>
    </fieldset>
  );
}

export function RecipeFilters({ filters, activeCount, diets, allergens, equipment, isLoggedIn }: Props) {
  const router = useRouter();
  const formRef = useRef<HTMLFormElement>(null);
  const debounce = useRef<ReturnType<typeof setTimeout>>(undefined);
  const [isPending, startTransition] = useTransition();

  useEffect(() => () => clearTimeout(debounce.current), []);

  function navigate() {
    const form = formRef.current;
    if (!form) return;
    const params = new URLSearchParams();
    for (const [key, value] of new FormData(form)) {
      if (typeof value === "string" && value !== "" && !(key === "orden" && value === "relevance")) {
        params.append(key, value);
      }
    }
    const qs = params.toString();
    startTransition(() => router.replace(qs ? `/recetas?${qs}` : "/recetas", { scroll: false }));
  }

  function onChange(event: React.FormEvent<HTMLFormElement>) {
    clearTimeout(debounce.current);
    const isText = (event.target as HTMLInputElement).type === "search";
    debounce.current = setTimeout(navigate, isText ? 400 : 0);
  }

  return (
    <form
      ref={formRef}
      action="/recetas"
      method="get"
      role="search"
      onChange={onChange}
      onSubmit={(e) => {
        e.preventDefault();
        clearTimeout(debounce.current);
        navigate();
      }}
      className="space-y-3"
    >
      <div className="flex gap-2">
        <div className="relative flex-1">
          <Search
            className="pointer-events-none absolute left-3 top-1/2 size-4 -translate-y-1/2 text-muted-foreground"
            aria-hidden
          />
          <Input
            type="search"
            name="q"
            defaultValue={filters.q}
            placeholder="Busca por receta o ingrediente: garbanzos, salmón…"
            aria-label="Buscar recetas"
            className="pl-9"
            autoComplete="off"
          />
        </div>
        <Button type="submit" className="shrink-0">
          {isPending ? <Loader2 className="animate-spin" aria-hidden /> : <Search aria-hidden />}
          <span className="sr-only sm:not-sr-only">Buscar</span>
        </Button>
      </div>

      <div className="flex flex-wrap items-center gap-2">
        <label className="sr-only" htmlFor="orden">
          Ordenar por
        </label>
        <select id="orden" name="orden" defaultValue={filters.orden} className={cn(select, "w-auto")}>
          {Object.entries(SORT_OPTIONS).map(([value, label]) => (
            <option key={value} value={value}>
              {label}
            </option>
          ))}
        </select>
        {isLoggedIn && (
          <>
            <Chip name="perfil" value="1" checked={filters.perfil}>
              Según mi perfil
            </Chip>
            <Chip name="favoritas" value="1" checked={filters.favoritas}>
              Mis favoritas
            </Chip>
          </>
        )}
      </div>

      {diets.length > 0 && (
        <fieldset className="space-y-2">
          <legend className="text-sm font-medium">Dieta</legend>
          <div className="-mx-4 flex gap-2 overflow-x-auto px-4 pb-1 [scrollbar-width:none] sm:mx-0 sm:flex-wrap sm:overflow-visible sm:px-0">
            {diets
              .filter((d) => d.code !== "omnivore")
              .map((d) => (
                <Chip
                  key={d.code}
                  name="dieta"
                  value={d.code}
                  checked={filters.dieta.includes(d.code)}
                  title={d.description_es ?? undefined}
                  className="shrink-0 whitespace-nowrap"
                >
                  {d.name_es}
                </Chip>
              ))}
          </div>
        </fieldset>
      )}

      <details className="group rounded-lg border" open={activeCount > 0}>
        <summary className="flex cursor-pointer list-none items-center gap-2 px-4 py-3 text-sm font-medium [&::-webkit-details-marker]:hidden">
          <SlidersHorizontal className="size-4" aria-hidden />
          Filtros
          {activeCount > 0 && (
            <span className="rounded-full bg-primary px-2 py-0.5 text-xs text-primary-foreground">
              {activeCount}
            </span>
          )}
          <span className="ml-auto text-xs text-muted-foreground group-open:hidden">Mostrar</span>
          <span className="ml-auto hidden text-xs text-muted-foreground group-open:inline">Ocultar</span>
        </summary>

        <div className="space-y-5 border-t px-4 py-4">
          <Group title="Momento del día">
            <Chip type="radio" name="momento" value="" checked={!filters.momento}>
              Todos
            </Chip>
            {Object.entries(MEAL_TYPE).map(([code, label]) => (
              <Chip key={code} type="radio" name="momento" value={code} checked={filters.momento === code}>
                {label}
              </Chip>
            ))}
          </Group>

          <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
            <label className="space-y-2 text-sm font-medium">
              <span>Tiempo máximo</span>
              <select name="tiempo" defaultValue={filters.tiempo ?? ""} className={select}>
                <option value="">Sin límite</option>
                {TIME_OPTIONS.map((m) => (
                  <option key={m} value={m}>
                    Hasta {m} min
                  </option>
                ))}
              </select>
            </label>
            <label className="space-y-2 text-sm font-medium">
              <span>Calorías por ración</span>
              <select name="kcal" defaultValue={filters.kcal ?? ""} className={select}>
                <option value="">Sin límite</option>
                {KCAL_OPTIONS.map((k) => (
                  <option key={k} value={k}>
                    Hasta {k} kcal
                  </option>
                ))}
              </select>
            </label>
            <label className="space-y-2 text-sm font-medium">
              <span>Proteína por ración</span>
              <select name="proteina" defaultValue={filters.proteina ?? ""} className={select}>
                <option value="">Cualquiera</option>
                {PROTEIN_OPTIONS.map((p) => (
                  <option key={p} value={p}>
                    Al menos {p} g
                  </option>
                ))}
              </select>
            </label>
            <label className="space-y-2 text-sm font-medium">
              <span>Coste por ración</span>
              <select name="coste" defaultValue={filters.coste ?? ""} className={select}>
                <option value="">Sin límite</option>
                {COST_OPTIONS.map((c) => (
                  <option key={c} value={c}>
                    Hasta {formatEuro(c)}
                  </option>
                ))}
              </select>
            </label>
          </div>

          <Group title="Semáforo">
            {Object.entries(PROCESSING_LEVEL).map(([code, level]) => (
              <Chip key={code} name="semaforo" value={code} checked={filters.semaforo.includes(code as never)}>
                {level.label}
              </Chip>
            ))}
          </Group>

          {allergens.length > 0 && (
            <Group title="Sin alérgenos">
              {allergens.map((a) => (
                <Chip key={a.code} name="sin" value={a.code} checked={filters.sin.includes(a.code)}>
                  Sin {a.name_es.toLowerCase()}
                </Chip>
              ))}
            </Group>
          )}

          {equipment.length > 0 && (
            <Group title="Lo que tengo en la cocina">
              {equipment
                .filter((e) => e.code !== "no_cook")
                .map((e) => (
                  <Chip key={e.code} name="equipo" value={e.code} checked={filters.equipo.includes(e.code)}>
                    {e.name_es}
                  </Chip>
                ))}
            </Group>
          )}
          {equipment.length > 0 && (
            <p className="-mt-3 text-xs text-muted-foreground">
              Si marcas algo, solo verás recetas que se pueden hacer con eso.
            </p>
          )}
        </div>
      </details>
    </form>
  );
}
