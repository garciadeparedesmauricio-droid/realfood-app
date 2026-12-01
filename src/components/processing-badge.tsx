import { Leaf } from "lucide-react";

import { Badge } from "@/components/ui/badge";
import { PROCESSING_LEVEL } from "@/lib/labels";
import { cn } from "@/lib/utils";
import type { Enums } from "@/types/database";

export function ProcessingBadge({
  level,
  short = false,
  className,
}: {
  level: Enums<"processing_level">;
  short?: boolean;
  className?: string;
}) {
  const info = PROCESSING_LEVEL[level];
  return (
    <Badge className={cn(info.className, className)} title={info.label}>
      <Leaf aria-hidden />
      {short ? info.short : info.label}
    </Badge>
  );
}
