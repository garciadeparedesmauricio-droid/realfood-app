"use client";

import { cn } from "@/lib/utils";

/** Select que envía su formulario al cambiar (sin botón aparte). */
export function AutoSubmitSelect({
  className,
  ...props
}: React.ComponentProps<"select">) {
  return (
    <select
      {...props}
      onChange={(e) => e.currentTarget.form?.requestSubmit()}
      className={cn(
        "h-8 rounded-md border border-input bg-background px-2 text-xs outline-none focus-visible:ring-[3px] focus-visible:ring-ring/50",
        className,
      )}
    />
  );
}
