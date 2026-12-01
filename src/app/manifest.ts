import type { MetadataRoute } from "next";

export default function manifest(): MetadataRoute.Manifest {
  return {
    name: "Realfood · Recetas de comida real",
    short_name: "Realfood",
    description: "Recetas saludables, planificador semanal y lista de la compra.",
    lang: "es-ES",
    start_url: "/",
    display: "standalone",
    background_color: "#f7faf5",
    theme_color: "#2f8a4f",
    icons: [{ src: "/favicon.ico", sizes: "any", type: "image/x-icon" }],
  };
}
