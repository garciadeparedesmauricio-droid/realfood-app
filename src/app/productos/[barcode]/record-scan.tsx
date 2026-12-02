"use client";

import { useEffect } from "react";

import { recordScan } from "./actions";

/** Apunta el producto en el historial al abrir la ficha (solo con sesión). */
export function RecordScan({ barcode }: { barcode: string }) {
  useEffect(() => {
    recordScan(barcode).catch(() => {});
  }, [barcode]);
  return null;
}
