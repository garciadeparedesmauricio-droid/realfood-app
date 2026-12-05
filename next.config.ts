import type { NextConfig } from "next";

const supabaseHost = process.env.NEXT_PUBLIC_SUPABASE_URL
  ? new URL(process.env.NEXT_PUBLIC_SUPABASE_URL).hostname
  : "aquxsoulgbungedhakyv.supabase.co";

const nextConfig: NextConfig = {
  images: {
    // Las fotos IA del catálogo pesan ~600 KB (1168×880 JPEG) y se ven a ~320 px.
    // next/image las sirve redimensionadas en WebP y cacheadas en la CDN de Vercel.
    formats: ["image/webp"],
    // Pocos tamaños = pocas transformaciones distintas por foto (cuentan en el plan de Vercel).
    deviceSizes: [640, 828, 1200],
    imageSizes: [96, 384],
    qualities: [70],
    minimumCacheTTL: 60 * 60 * 24 * 31,
    remotePatterns: [
      { protocol: "https", hostname: "d8j0ntlcm91z4.cloudfront.net" },
      { protocol: "https", hostname: supabaseHost, pathname: "/storage/v1/object/public/**" },
    ],
  },
};

export default nextConfig;
