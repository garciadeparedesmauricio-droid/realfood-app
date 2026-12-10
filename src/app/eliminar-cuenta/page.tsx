import type { Metadata } from "next";
import Link from "next/link";

import { buttonVariants } from "@/components/ui/button";
import { LEGAL } from "@/lib/legal";
import { getCurrentUserId } from "@/lib/supabase/server";
import { DeleteAccountForm } from "./delete-account-form";

export const metadata: Metadata = {
  title: "Eliminar cuenta",
  description: `Cómo eliminar tu cuenta de ${LEGAL.appName} y todos tus datos.`,
};

export default async function DeleteAccountPage({
  searchParams,
}: {
  searchParams: Promise<{ hecho?: string }>;
}) {
  const { hecho } = await searchParams;
  const userId = hecho ? null : await getCurrentUserId();

  return (
    <article className="mx-auto max-w-2xl space-y-5">
      <h1 className="text-2xl font-bold tracking-tight">Eliminar tu cuenta de {LEGAL.appName}</h1>

      {hecho ? (
        <p className="rounded-lg border bg-secondary p-4">
          Tu cuenta y todos tus datos se han eliminado. Gracias por haber usado {LEGAL.appName}.
        </p>
      ) : (
        <>
          <section className="space-y-2 text-sm leading-relaxed">
            <p>Al eliminar la cuenta borramos de forma inmediata y definitiva:</p>
            <ul className="list-disc space-y-1 pl-5">
              <li>Tu usuario, correo y contraseña.</li>
              <li>Tu perfil nutricional (edad, sexo, peso, altura, actividad, objetivo, alergias y dietas).</li>
              <li>Tus menús semanales, listas de la compra y despensa.</li>
              <li>Tu seguimiento de peso, medidas, agua y comidas.</li>
              <li>Las fotos que subiste y el historial de recetas con fotos y de productos escaneados.</li>
            </ul>
            <p>
              Las recetas que hayas publicado para todos se conservan sin tu nombre. No guardamos
              copias de tus datos después del borrado.
            </p>
          </section>

          {userId ? (
            <DeleteAccountForm />
          ) : (
            <section className="space-y-3 text-sm">
              <p>Para eliminarla desde aquí, inicia sesión con tu cuenta.</p>
              <Link href="/login?next=/eliminar-cuenta" className={buttonVariants()}>
                Iniciar sesión
              </Link>
              <p className="text-muted-foreground">
                Si no puedes entrar, escríbenos a{" "}
                <a className="underline" href={`mailto:${LEGAL.contactEmail}`}>
                  {LEGAL.contactEmail}
                </a>{" "}
                desde el correo de tu cuenta y la eliminaremos en un plazo máximo de 30 días.
              </p>
            </section>
          )}
        </>
      )}
    </article>
  );
}
