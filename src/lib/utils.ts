import { clsx, type ClassValue } from "clsx";
import { twMerge } from "tailwind-merge";

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}

const euro = new Intl.NumberFormat("es-ES", { style: "currency", currency: "EUR" });
const decimal = new Intl.NumberFormat("es-ES", { maximumFractionDigits: 1 });

export function formatEuro(value: number | null | undefined) {
  return value == null ? "—" : euro.format(value);
}

export function formatNumber(value: number | null | undefined) {
  return value == null ? "—" : decimal.format(value);
}

export function formatMinutes(minutes: number | null | undefined) {
  if (!minutes) return "—";
  if (minutes < 60) return `${minutes} min`;
  const h = Math.floor(minutes / 60);
  const m = minutes % 60;
  return m ? `${h} h ${m} min` : `${h} h`;
}
