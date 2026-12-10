-- =============================================================================
-- Diario de comidas con foto
--
-- El usuario hace una foto de lo que come (o lo describe), la IA estima kcal y
-- macros y se apunta en su diario, por fecha, en una de cuatro comidas:
-- desayuno, almuerzo, cena o "picoteo y extras" (lo que se come fuera de esas
-- comidas). La estimación se puede corregir a mano antes y después de guardar.
--
-- Esta migración añade:
--   1. Tipo food_log_meal (breakfast, lunch, dinner, extra).
--   2. Bucket privado "food-log-photos": food-log-photos/<user_id>/<uuid>.jpg
--   3. food_photo_analyses: cada llamada a la IA (límite diario, consumo).
--   4. food_log_entries: lo que se ha comido, por fecha y comida.
--   5. get_my_food_log_totals(): kcal y macros apuntados por día.
--
-- Sin DROP ni DELETE (Supabase pide confirmación para esas sentencias).
-- =============================================================================

-- -----------------------------------------------------------------------------
-- 1. Comidas del diario
-- -----------------------------------------------------------------------------
create type public.food_log_meal as enum ('breakfast', 'lunch', 'dinner', 'extra');

comment on type public.food_log_meal is
  'Comida del diario: desayuno, almuerzo, cena o picoteo y extras (fuera de las comidas).';

-- -----------------------------------------------------------------------------
-- 2. Storage: fotos de los platos. Privado: solo las ve su dueño.
-- -----------------------------------------------------------------------------
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('food-log-photos', 'food-log-photos', false, 4194304, array['image/jpeg', 'image/png', 'image/webp'])
on conflict (id) do update
set public = excluded.public,
    file_size_limit = excluded.file_size_limit,
    allowed_mime_types = excluded.allowed_mime_types;

create policy "food_log_photos_select_own" on storage.objects
  for select to authenticated
  using (bucket_id = 'food-log-photos' and (storage.foldername(name))[1] = (select auth.uid())::text);

create policy "food_log_photos_insert_own" on storage.objects
  for insert to authenticated
  with check (bucket_id = 'food-log-photos' and (storage.foldername(name))[1] = (select auth.uid())::text);

create policy "food_log_photos_delete_own" on storage.objects
  for delete to authenticated
  using (bucket_id = 'food-log-photos' and (storage.foldername(name))[1] = (select auth.uid())::text);

-- -----------------------------------------------------------------------------
-- 3. Análisis con IA (uno por foto o descripción enviada)
-- -----------------------------------------------------------------------------
create table public.food_photo_analyses (
  id            uuid primary key default gen_random_uuid(),
  profile_id    uuid not null default auth.uid() references public.profiles (id) on delete cascade,
  photo_path    text check (photo_path is null or char_length(photo_path) <= 200),
  description   text check (char_length(description) <= 300),
  status        text not null default 'pending' check (status in ('pending', 'completed', 'failed')),
  -- Respuesta de la IA tal cual (para comparar con lo que corrige el usuario).
  result        jsonb,
  error_message text,
  model         text,
  input_tokens  integer,
  output_tokens integer,
  created_at    timestamptz not null default now(),
  completed_at  timestamptz,
  constraint food_photo_analyses_has_input check (photo_path is not null or description is not null)
);

comment on table public.food_photo_analyses is
  'Cada estimación de kcal y macros con IA (foto o descripción). Controla el límite diario.';

create index food_photo_analyses_profile_idx on public.food_photo_analyses (profile_id, created_at desc);

-- Límite: 40 análisis por usuario en las últimas 24 h (controla el gasto de la API).
create or replace function private.food_photo_analyses_quota()
returns trigger
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_count integer;
begin
  select count(*) into v_count
  from public.food_photo_analyses a
  where a.profile_id = new.profile_id
    and a.created_at > now() - interval '24 hours';

  if v_count >= 40 then
    raise exception 'Has llegado al límite de 40 fotos analizadas al día. Puedes apuntarlo a mano.'
      using errcode = 'P0001';
  end if;
  return new;
end;
$$;

revoke execute on function private.food_photo_analyses_quota() from public, anon, authenticated;

create trigger food_photo_analyses_quota
  before insert on public.food_photo_analyses
  for each row execute function private.food_photo_analyses_quota();

alter table public.food_photo_analyses enable row level security;

create policy "food_photo_analyses_select_own" on public.food_photo_analyses
  for select to authenticated
  using (profile_id = (select auth.uid()));

-- La foto tiene que estar en la carpeta del propio usuario.
create policy "food_photo_analyses_insert_own" on public.food_photo_analyses
  for insert to authenticated
  with check (
    profile_id = (select auth.uid())
    and (photo_path is null or split_part(photo_path, '/', 1) = (select auth.uid())::text)
  );

create policy "food_photo_analyses_update_own" on public.food_photo_analyses
  for update to authenticated
  using (profile_id = (select auth.uid()))
  with check (profile_id = (select auth.uid()));

revoke insert, update, delete on public.food_photo_analyses from anon, authenticated;
grant select on public.food_photo_analyses to authenticated;
grant insert (id, photo_path, description) on public.food_photo_analyses to authenticated;
grant update (status, result, error_message, model, input_tokens, output_tokens, completed_at)
  on public.food_photo_analyses to authenticated;

-- -----------------------------------------------------------------------------
-- 4. Diario: lo que se ha comido, por fecha y comida
-- -----------------------------------------------------------------------------
create table public.food_log_entries (
  id             uuid primary key default gen_random_uuid(),
  profile_id     uuid not null default auth.uid() references public.profiles (id) on delete cascade,
  log_date       date not null default current_date,
  meal           public.food_log_meal not null,
  title          text not null check (char_length(title) between 1 and 120),
  description    text check (char_length(description) <= 500),
  photo_path     text check (photo_path is null or char_length(photo_path) <= 200),
  kcal           numeric(6,0) not null check (kcal between 0 and 5000),
  protein_g      numeric(5,1) not null default 0 check (protein_g between 0 and 500),
  carbs_g        numeric(5,1) not null default 0 check (carbs_g between 0 and 800),
  fat_g          numeric(5,1) not null default 0 check (fat_g between 0 and 500),
  fiber_g        numeric(5,1) check (fiber_g between 0 and 200),
  -- Clasificación comida real / aceptable / ultraprocesado estimada por la IA.
  processing_level public.processing_level,
  -- 'ai' = estimado con IA (foto o descripción), 'manual' = escrito a mano.
  source         text not null default 'manual' check (source in ('ai', 'manual')),
  -- true si el usuario cambió los números que dio la IA.
  is_edited      boolean not null default false,
  analysis_id    uuid references public.food_photo_analyses (id) on delete set null,
  created_at     timestamptz not null default now(),
  updated_at     timestamptz not null default now()
);

comment on table public.food_log_entries is
  'Diario de comidas: cada cosa que el usuario ha comido, por fecha y comida, con kcal y macros (estimados por IA o a mano).';

create index food_log_entries_profile_date_idx on public.food_log_entries (profile_id, log_date, meal);
create index food_log_entries_analysis_idx     on public.food_log_entries (analysis_id);

create trigger food_log_entries_set_updated_at
  before update on public.food_log_entries
  for each row execute function public.set_updated_at();

alter table public.food_log_entries enable row level security;

-- Cada usuario ve y gestiona solo su diario. La foto y el análisis enlazados
-- tienen que ser suyos.
create policy "food_log_entries_select_own" on public.food_log_entries
  for select to authenticated
  using (profile_id = (select auth.uid()));

create policy "food_log_entries_insert_own" on public.food_log_entries
  for insert to authenticated
  with check (
    profile_id = (select auth.uid())
    and (photo_path is null or split_part(photo_path, '/', 1) = (select auth.uid())::text)
    and (analysis_id is null or exists (
      select 1 from public.food_photo_analyses a
      where a.id = analysis_id and a.profile_id = (select auth.uid())
    ))
  );

create policy "food_log_entries_update_own" on public.food_log_entries
  for update to authenticated
  using (profile_id = (select auth.uid()))
  with check (
    profile_id = (select auth.uid())
    and (photo_path is null or split_part(photo_path, '/', 1) = (select auth.uid())::text)
  );

create policy "food_log_entries_delete_own" on public.food_log_entries
  for delete to authenticated
  using (profile_id = (select auth.uid()));

revoke insert, update on public.food_log_entries from anon, authenticated;
grant select, delete on public.food_log_entries to authenticated;
grant insert (id, log_date, meal, title, description, photo_path, kcal, protein_g, carbs_g, fat_g,
              fiber_g, processing_level, source, is_edited, analysis_id)
  on public.food_log_entries to authenticated;
grant update (log_date, meal, title, description, kcal, protein_g, carbs_g, fat_g, fiber_g,
              processing_level, is_edited)
  on public.food_log_entries to authenticated;

-- -----------------------------------------------------------------------------
-- 5. Totales del diario por día (se suman a lo marcado como comido del plan)
-- -----------------------------------------------------------------------------
create or replace function public.get_my_food_log_totals(p_from date, p_to date)
returns table (
  day       date,
  entries   integer,
  kcal      numeric,
  protein_g numeric,
  carbs_g   numeric,
  fat_g     numeric
)
language sql
stable
security invoker
set search_path = ''
as $$
  select
    e.log_date,
    count(*)::integer,
    round(sum(e.kcal), 0),
    round(sum(e.protein_g), 1),
    round(sum(e.carbs_g), 1),
    round(sum(e.fat_g), 1)
  from public.food_log_entries e
  where e.profile_id = (select auth.uid())
    and e.log_date between p_from and least(p_to, p_from + 92)
  group by e.log_date
  order by e.log_date;
$$;

comment on function public.get_my_food_log_totals is
  'Kcal y macros apuntados en el diario de comidas, por día (máximo 93 días).';

revoke execute on function public.get_my_food_log_totals(date, date) from public, anon;
grant execute on function public.get_my_food_log_totals(date, date) to authenticated;
