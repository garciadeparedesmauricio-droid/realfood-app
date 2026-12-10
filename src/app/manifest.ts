import type { MetadataRoute } from "next";

export default function manifest(): MetadataRoute.Manifest {
  return {
    id: "/",
    name: "Plato Vivo · Recetas de comida real",
    short_name: "Plato Vivo",
    description: "Recetas saludables, planificador semanal y lista de la compra.",
    lang: "es-ES",
    dir: "ltr",
    start_url: "/",
    scope: "/",
    display: "standalone",
    orientation: "portrait",
    background_color: "#f7faf5",
    theme_color: "#2f8a4f",
    categories: ["food", "health", "lifestyle"],
    icons: [
      { src: "/icons/icon-192.png", sizes: "192x192", type: "image/png", purpose: "any" },
      { src: "/icons/icon-512.png", sizes: "512x512", type: "image/png", purpose: "any" },
      {
        src: "/icons/icon-maskable-512.png",
        sizes: "512x512",
        type: "image/png",
        purpose: "maskable",
      },
    ],
    shortcuts: [
      { name: "Buscar recetas", url: "/recetas" },
      { name: "Mi plan", url: "/plan" },
      { name: "Lista de la compra", url: "/compra" },
      { name: "Escáner", url: "/escaner" },
    ],
  };
}
