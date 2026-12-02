"use server";

import { revalidatePath } from "next/cache";
import { redirect } from "next/navigation";

import { createClient } from "@/lib/supabase/server";
import { isValidMonday } from "@/lib/week";

const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

async function requireUser() {
  const supabase = await createClient();
  const {
    data: { user },
  } = await supabase.auth.getUser();
  if (!user) redirect("/login?next=/compra");
  return { supabase, user };
}

/** Crea la lista de la semana o la pone al día con el plan. */
export async function generateList(formData: FormData) {
  const week = formData.get("week");
  if (!isValidMonday(week)) return;
  const { supabase } = await requireUser();
  const { data: listId } = await supabase.rpc("generate_shopping_list", {
    p_week_start: week,
  });
  // Lo que ya no está en el plan queda sin gramos: se quita (los manuales se quedan).
  if (listId) {
    await supabase
      .from("shopping_list_items")
      .delete()
      .eq("list_id", listId)
      .eq("is_manual", false)
      .is("grams", null);
  }
  revalidatePath("/compra");
}

/** Tacha o destacha un artículo. */
export async function toggleItem(formData: FormData) {
  const id = String(formData.get("item") ?? "");
  if (!UUID.test(id)) return;
  const checked = formData.get("checked") === "1";
  const { supabase } = await requireUser();
  await supabase
    .from("shopping_list_items")
    .update({ is_checked: checked })
    .eq("id", id);
  revalidatePath("/compra");
}

/** Añade un artículo a mano (papel de cocina, café...). */
export async function addManualItem(formData: FormData) {
  const week = formData.get("week");
  const name = String(formData.get("name") ?? "").trim().slice(0, 120);
  const note = String(formData.get("note") ?? "").trim().slice(0, 120);
  if (!isValidMonday(week) || !name) return;

  const { supabase, user } = await requireUser();
  const { data: list } = await supabase
    .from("shopping_lists")
    .upsert(
      { profile_id: user.id, week_start: week },
      { onConflict: "profile_id,week_start" },
    )
    .select("id")
    .single();
  if (!list) return;

  await supabase.from("shopping_list_items").insert({
    list_id: list.id,
    name_es: name,
    note_es: note || null,
    is_manual: true,
  });
  revalidatePath("/compra");
}

export async function removeItem(formData: FormData) {
  const id = String(formData.get("item") ?? "");
  if (!UUID.test(id)) return;
  const { supabase } = await requireUser();
  await supabase.from("shopping_list_items").delete().eq("id", id);
  revalidatePath("/compra");
}

/** Desmarca todo para empezar la compra de nuevo. */
export async function uncheckAll(formData: FormData) {
  const id = String(formData.get("list") ?? "");
  if (!UUID.test(id)) return;
  const { supabase } = await requireUser();
  await supabase
    .from("shopping_list_items")
    .update({ is_checked: false })
    .eq("list_id", id)
    .eq("is_checked", true);
  revalidatePath("/compra");
}
