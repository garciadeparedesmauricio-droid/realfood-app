import type { Metadata, Viewport } from "next";

import Link from "next/link";

import { ServiceWorkerRegister } from "@/components/service-worker-register";
import { SiteHeader } from "@/components/site-header";
import "./globals.css";

export const metadata: Metadata = {
  title: {
    default: "Plato Vivo · Recetas de comida real",
    template: "%s · Plato Vivo",
  },
  description:
    "Recetas saludables de comida real, planificación nutricional semanal y lista de la compra inteligente.",
  applicationName: "Plato Vivo",
  appleWebApp: { capable: true, title: "Plato Vivo", statusBarStyle: "default" },
  icons: {
    icon: [
      { url: "/favicon.ico", sizes: "any" },
      { url: "/icons/icon-192.png", type: "image/png", sizes: "192x192" },
    ],
    apple: "/apple-touch-icon.png",
  },
};

export const viewport: Viewport = {
  themeColor: [
    { media: "(prefers-color-scheme: light)", color: "#f7faf5" },
    { media: "(prefers-color-scheme: dark)", color: "#1a221c" },
  ],
  width: "device-width",
  initialScale: 1,
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="es-ES">
      <body className="min-h-dvh">
        <SiteHeader />
        <main className="mx-auto max-w-5xl px-4 py-6">{children}</main>
        <footer className="mx-auto flex max-w-5xl flex-wrap gap-x-4 gap-y-1 px-4 pb-8 pt-2 text-xs text-muted-foreground">
          <Link href="/privacidad" className="hover:underline">
            Privacidad
          </Link>
          <Link href="/eliminar-cuenta" className="hover:underline">
            Eliminar cuenta
          </Link>
        </footer>
        <ServiceWorkerRegister />
      </body>
    </html>
  );
}
