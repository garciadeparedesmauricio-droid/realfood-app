-- =============================================================================
-- Migración 14: recetas a partir de fotos (cámara + IA)
--
-- El usuario hace de 3 a 5 fotos (de lo que tiene en la nevera o de un plato)
-- y la IA propone una receta de comida real. La receta se guarda como receta
-- privada del usuario (recipes.author_id = usuario), con sus ingredientes
-- enlazados al catálogo: los macros, el coste y la clasificación se siguen
-- calculando solos con los triggers de la migración 5.
--
-- Esta migración añade:
--   · Bucket privado "recipe-scans" para las fotos: recipe-scans/<user_id>/<scan_id>/<n>.jpg
--   · Tabla photo_recipe_scans: registro de cada análisis (estado, fotos,
--     modelo, consumo de tokens, receta resultante).
--   · Límite diario de análisis por usuario (controla el gasto de la API).
--
-- Sin DROP ni DELETE (Supabase pide confirmación para esas sentencias).
-- =============================================================================

-- -----------------------------------------------------------------------------
-- Storage: fotos de la cámara. Privado: solo las ve su dueño.
-- -----------------------------------------------------------------------------
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('recipe-scans', 'recipe-scans', false, 4194304, array['image/jpeg', 'image/png', 'image/webp'])
on conflict (id) do update
set public = excluded.public,
    file_size_limit = excluded.file_size_limit,
    allowed_mime_types = excluded.allowed_mime_types;

create policy "recipe_scans_select_own" on storage.objects
  for select to authenticated
  using (bucket_id = 'recipe-scans' and (storage.foldername(name))[1] = (select auth.uid())::text);

create policy "recipe_scans_insert_own" on storage.objects
  for insert to authenticated
  with check (bucket_id = 'recipe-scans' and (storage.foldername(name))[1] = (select auth.uid())::text);

create policy "recipe_scans_delete_own" on storage.objects
  for delete to authenticated
  using (bucket_id = 'recipe-scans' and (storage.foldername(name))[1] = (select auth.uid())::text);

-- -----------------------------------------------------------------------------
-- Registro de análisis
-- -----------------------------------------------------------------------------
-- Las rutas de photo_paths solo se pueden leer si están en la carpeta del
-- usuario (políticas de Storage de arriba), así que no hace falta validarlas aquí.
create table public.photo_recipe_scans (
  id             uuid primary key default gen_random_uuid(),
  profile_id     uuid not null default auth.uid() references public.profiles (id) on delete cascade,
  -- 'ingredients' = fotos de lo que hay en casa; 'dish' = fotos de un plato.
  mode           text not null default 'ingredients' check (mode in ('ingredients', 'dish')),
  photo_paths    text[] not null check (cardinality(photo_paths) between 1 and 5),
  servings       smallint not null default 2 check (servings between 1 and 6),
  notes          text check (char_length(notes) <= 300),
  status         text not null default 'pending' check (status in ('pending', 'completed', 'failed')),
  -- Lo que la IA ha reconocido en las fotos (lista de textos).
  detected_items jsonb not null default '[]'::jsonb check (jsonb_typeof(detected_items) = 'array'),
  recipe_id      uuid references public.recipes (id) on delete set null,
  error_message  text,
  model          text,
  input_tokens   integer,
  output_tokens  integer,
  created_at     timestamptz not null default now(),
  completed_at   timestamptz
);

comment on table public.photo_recipe_scans is 'Cada análisis de fotos con IA que genera una receta. Las fotos viven en el bucket privado recipe-scans.';

create index photo_recipe_scans_profile_idx on public.photo_recipe_scans (profile_id, created_at desc);
create index photo_recipe_scans_recipe_idx  on public.photo_recipe_scans (recipe_id);

-- Límite diario: 15 análisis por usuario en las últimas 24 h.
create or replace function private.photo_recipe_scans_quota()
returns trigger
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_count integer;
begin
  select count(*) into v_count
  from public.photo_recipe_scans s
  where s.profile_id = new.profile_id
    and s.created_at > now() - interval '24 hours';

  if v_count >= 15 then
    raise exception 'Has llegado al límite de 15 recetas con fotos al día. Vuelve a probar mañana.'
      using errcode = 'P0001';
  end if;
  return new;
end;
$$;

revoke execute on function private.photo_recipe_scans_quota() from public, anon, authenticated;

create trigger photo_recipe_scans_quota
  before insert on public.photo_recipe_scans
  for each row execute function private.photo_recipe_scans_quota();

-- -----------------------------------------------------------------------------
-- RLS: cada usuario ve y gestiona solo sus análisis.
-- -----------------------------------------------------------------------------
alter table public.photo_recipe_scans enable row level security;

create policy "photo_recipe_scans_select_own" on public.photo_recipe_scans
  for select to authenticated
  using (profile_id = (select auth.uid()));

create policy "photo_recipe_scans_insert_own" on public.photo_recipe_scans
  for insert to authenticated
  with check (profile_id = (select auth.uid()));

-- La receta enlazada tiene que ser del propio usuario.
create policy "photo_recipe_scans_update_own" on public.photo_recipe_scans
  for update to authenticated
  using (profile_id = (select auth.uid()))
  with check (
    profile_id = (select auth.uid())
    and (recipe_id is null or private.can_edit_recipe(recipe_id))
  );

create policy "photo_recipe_scans_delete_own" on public.photo_recipe_scans
  for delete to authenticated
  using (profile_id = (select auth.uid()));

-- Columnas que el cliente puede escribir (profile_id y created_at no se tocan al actualizar).
revoke insert, update on public.photo_recipe_scans from anon, authenticated;
grant select, delete on public.photo_recipe_scans to authenticated;
grant insert (id, mode, photo_paths, servings, notes) on public.photo_recipe_scans to authenticated;
grant update (status, detected_items, recipe_id, error_message, model, input_tokens, output_tokens, completed_at)
  on public.photo_recipe_scans to authenticated;
