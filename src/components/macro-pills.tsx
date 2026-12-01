import { formatNumber } from "@/lib/utils";
import { cn } from "@/lib/utils";

type Macros = {
  kcal: number;
  protein: number;
  carbs: number;
  fat: number;
};

const ITEMS: { key: keyof Macros; label: string; unit: string; className: string }[] = [
  { key: "kcal", label: "kcal", unit: "", className: "bg-secondary text-secondary-foreground" },
  { key: "protein", label: "Prot.", unit: "g", className: "bg-sky-100 text-sky-900 dark:bg-sky-950 dark:text-sky-100" },
  { key: "carbs", label: "HC", unit: "g", className: "bg-amber-100 text-amber-900 dark:bg-amber-950 dark:text-amber-100" },
  { key: "fat", label: "Grasa", unit: "g", className: "bg-rose-100 text-rose-900 dark:bg-rose-950 dark:text-rose-100" },
];

export function MacroPills({ macros, className }: { macros: Macros; className?: string }) {
  return (
    <dl className={cn("grid grid-cols-4 gap-1.5 text-center", className)}>
      {ITEMS.map((item) => (
        <div key={item.key} className={cn("rounded-md px-1 py-1.5", item.className)}>
          <dt className="text-[10px] uppercase tracking-wide opacity-75">{item.label}</dt>
          <dd className="text-sm font-semibold tabular-nums">
            {formatNumber(Math.round(macros[item.key]))}
            {item.unit}
          </dd>
        </div>
      ))}
    </dl>
  );
}
