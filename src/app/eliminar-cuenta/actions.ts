"use server";

import { redirect } from "next/navigation";

import { createClient } from "@/lib/supabase/server";

export type DeleteAccountState = { error?: string };

/** Carpetas de Storage donde el usuario guarda archivos bajo <user_id>/. */
const USER_BUCKETS = ["recipe-scans", "recipe-images", "avatars"] as const;

type SupabaseClient = Awaited<ReturnType<typeof createClient>>;

/** Lista recursivamente los archivos de una carpeta (las carpetas no tienen id). */
async function listFilesRecursive(
  supabase: SupabaseClient,
  bucket: string,
  prefix: string,
): Promise<string[]> {
  const { data, error } = await supabase.storage.from(bucket).list(prefix, { limit: 1000 });
  if (error || !data) return [];
  const nested = await Promise.all(
    data.map((entry) =>
      entry.id
        ? Promise.resolve([`${prefix}/${entry.name}`])
        : listFilesRecursive(supabase, bucket, `${prefix}/${entry.name}`),
    ),
  );
  return nested.flat();
}

export async function deleteAccount(
  _prev: DeleteAccountState,
  formData: FormData,
): Promise<DeleteAccountState> {
  if (String(formData.get("confirm") ?? "").trim().toUpperCase() !== "ELIMINAR") {
    return { error: "Escribe ELIMINAR para confirmar." };
  }

  const supabase = await createClient();
  const {
    data: { user },
  } = await supabase.auth.getUser();
  if (!user) redirect("/login?next=/eliminar-cuenta");

  // 1) Fotos y archivos del usuario (mejor esfuerzo: si falla, seguimos).
  await Promise.all(
    USER_BUCKETS.map(async (bucket) => {
      const files = await listFilesRecursive(supabase, bucket, user.id);
      if (files.length > 0) await supabase.storage.from(bucket).remove(files);
    }),
  );

  // 2) Cuenta y datos en cascada.
  const { error } = await supabase.rpc("delete_my_account");
  if (error) {
    return { error: "No hemos podido eliminar la cuenta. Inténtalo de nuevo en unos minutos." };
  }

  await supabase.auth.signOut();
  redirect("/eliminar-cuenta?hecho=1");
}
