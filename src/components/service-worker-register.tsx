"use client";

import { useEffect } from "react";

/** Registra /sw.js (página sin conexión; necesario para la app de Android). */
export function ServiceWorkerRegister() {
  useEffect(() => {
    if (process.env.NODE_ENV !== "production" || !("serviceWorker" in navigator)) return;
    navigator.serviceWorker.register("/sw.js").catch(() => {
      // Sin service worker la web sigue funcionando igual.
    });
  }, []);
  return null;
}
