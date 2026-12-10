-- =============================================================================
-- Receta con fotos: hasta 6 fotos y varias propuestas por análisis
-- =============================================================================
--   · photo_recipe_scans.photo_paths admite de 1 a 6 fotos (antes 1 a 5).
--   · Tabla photo_recipe_scan_recipes: las recetas que ha propuesto cada
--     análisis (en modo "lo que tengo" la IA propone varias). La columna
--     photo_recipe_scans.recipe_id se mantiene y apunta a la primera propuesta.
-- =============================================================================

-- -----------------------------------------------------------------------------
-- Hasta 6 fotos
-- -----------------------------------------------------------------------------
alter table public.photo_recipe_scans
  drop constraint if exists photo_recipe_scans_photo_paths_check;

alter table public.photo_recipe_scans
  add constraint photo_recipe_scans_photo_paths_check
  check (cardinality(photo_paths) between 1 and 6);

-- -----------------------------------------------------------------------------
-- Propuestas de cada análisis
-- -----------------------------------------------------------------------------
create table public.photo_recipe_scan_recipes (
  scan_id   uuid not null references public.photo_recipe_scans (id) on delete cascade,
  recipe_id uuid not null references public.recipes (id) on delete cascade,
  position  smallint not null default 0 check (position between 0 and 9),
  primary key (scan_id, recipe_id)
);

comment on table public.photo_recipe_scan_recipes is 'Recetas propuestas por cada análisis de fotos (varias opciones por análisis).';

create index photo_recipe_scan_recipes_recipe_idx on public.photo_recipe_scan_recipes (recipe_id);

alter table public.photo_recipe_scan_recipes enable row level security;

-- Cada usuario ve solo las propuestas de sus análisis.
create policy "photo_recipe_scan_recipes_select_own" on public.photo_recipe_scan_recipes
  for select to authenticated
  using (
    exists (
      select 1 from public.photo_recipe_scans s
      where s.id = scan_id and s.profile_id = (select auth.uid())
    )
  );

-- Solo se enlazan recetas propias a análisis propios.
create policy "photo_recipe_scan_recipes_insert_own" on public.photo_recipe_scan_recipes
  for insert to authenticated
  with check (
    exists (
      select 1 from public.photo_recipe_scans s
      where s.id = scan_id and s.profile_id = (select auth.uid())
    )
    and private.can_edit_recipe(recipe_id)
  );

create policy "photo_recipe_scan_recipes_delete_own" on public.photo_recipe_scan_recipes
  for delete to authenticated
  using (
    exists (
      select 1 from public.photo_recipe_scans s
      where s.id = scan_id and s.profile_id = (select auth.uid())
    )
  );

revoke all on public.photo_recipe_scan_recipes from anon, authenticated;
grant select, insert, delete on public.photo_recipe_scan_recipes to authenticated;
