import type { Metadata } from "next";
import { redirect } from "next/navigation";

import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { createClient } from "@/lib/supabase/server";
import { LoginForm } from "./login-form";

export const metadata: Metadata = { title: "Entrar" };

export default async function LoginPage({
  searchParams,
}: {
  searchParams: Promise<{ next?: string; error?: string }>;
}) {
  const { next = "/", error } = await searchParams;
  const supabase = await createClient();
  const {
    data: { user },
  } = await supabase.auth.getUser();
  if (user) redirect(next.startsWith("/") ? next : "/");

  return (
    <div className="mx-auto max-w-sm pt-6">
      <Card>
        <CardHeader>
          <CardTitle className="text-xl">Bienvenido</CardTitle>
          <CardDescription>
            Entra para guardar favoritos, planificar tu semana y generar tu lista de la compra.
          </CardDescription>
        </CardHeader>
        <CardContent>
          {error && (
            <p role="alert" className="mb-4 text-sm text-destructive">
              El enlace no es válido o ha caducado. Vuelve a intentarlo.
            </p>
          )}
          <LoginForm next={next} />
        </CardContent>
      </Card>
    </div>
  );
}
