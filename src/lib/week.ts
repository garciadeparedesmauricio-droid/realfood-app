/**
 * Utilidades de semanas (lunes a domingo) con fechas ISO "YYYY-MM-DD".
 * Se trabaja en UTC para que el cambio de hora no mueva los días.
 */

const ISO_DATE = /^\d{4}-\d{2}-\d{2}$/;
const DAY_MS = 86_400_000;

export const DAY_NAMES = [
  "Lunes",
  "Martes",
  "Miércoles",
  "Jueves",
  "Viernes",
  "Sábado",
  "Domingo",
] as const;

function toDate(iso: string) {
  return new Date(`${iso}T00:00:00Z`);
}

function toIso(date: Date) {
  return date.toISOString().slice(0, 10);
}

/** Hoy en Madrid, como "YYYY-MM-DD". */
export function todayIso(timeZone = "Europe/Madrid") {
  return new Intl.DateTimeFormat("en-CA", {
    timeZone,
    year: "numeric",
    month: "2-digit",
    day: "2-digit",
  }).format(new Date());
}

export function addDays(iso: string, days: number) {
  return toIso(new Date(toDate(iso).getTime() + days * DAY_MS));
}

/** Lunes de la semana que contiene la fecha dada. */
export function mondayOf(iso: string) {
  const isoDow = ((toDate(iso).getUTCDay() + 6) % 7) + 1; // 1 = lunes
  return addDays(iso, 1 - isoDow);
}

/** Día de la semana ISO (1 = lunes ... 7 = domingo). */
export function isoDayOfWeek(iso: string) {
  return ((toDate(iso).getUTCDay() + 6) % 7) + 1;
}

/** Lee ?semana=YYYY-MM-DD y devuelve siempre un lunes válido. */
export function parseWeek(value: string | string[] | undefined) {
  const raw = Array.isArray(value) ? value[0] : value;
  if (raw && ISO_DATE.test(raw) && !Number.isNaN(toDate(raw).getTime()))
    return mondayOf(raw);
  return mondayOf(todayIso());
}

export function isValidMonday(value: unknown): value is string {
  return (
    typeof value === "string" &&
    ISO_DATE.test(value) &&
    mondayOf(value) === value
  );
}

const short = new Intl.DateTimeFormat("es-ES", {
  day: "numeric",
  month: "short",
  timeZone: "UTC",
});

/** "1 dic. – 7 dic." */
export function formatWeekRange(monday: string) {
  return `${short.format(toDate(monday))} – ${short.format(toDate(addDays(monday, 6)))}`;
}

export function formatDayShort(iso: string) {
  return short.format(toDate(iso));
}
