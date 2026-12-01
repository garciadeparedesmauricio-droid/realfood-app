-- =============================================================================
-- Fase 1 · Migración 6: Row Level Security
--
-- Reglas generales:
--  · Catálogo oficial (created_by / author_id = null): lectura pública,
--    escritura solo editores/admin.
--  · Contenido privado: cada usuario ve y edita solo lo suyo.
--  · Recetas publicadas y públicas: visibles para todos, incluso sin sesión.
-- =============================================================================

alter table public.profiles             enable row level security;
alter table public.allergens            enable row level security;
alter table public.diets                enable row level security;
alter table public.kitchen_equipment    enable row level security;
alter table public.profile_allergens    enable row level security;
alter table public.profile_diets        enable row level security;
alter table public.profile_equipment    enable row level security;
alter table public.ingredients          enable row level security;
alter table public.ingredient_allergens enable row level security;
alter table public.recipes              enable row level security;
alter table public.recipe_ingredients   enable row level security;
alter table public.recipe_equipment     enable row level security;
alter table public.recipe_diets         enable row level security;
alter table public.favorite_recipes     enable row level security;

-- -----------------------------------------------------------------------------
-- Helpers de visibilidad (security definer para evitar recursión de políticas)
-- -----------------------------------------------------------------------------
create or replace function public.can_read_recipe(p_recipe_id uuid)
returns boolean
language sql
stable
security definer
set search_path = ''
as $$
  select exists (
    select 1 from public.recipes r
    where r.id = p_recipe_id
      and (
        (r.status = 'published' and r.is_public)
        or r.author_id = auth.uid()
        or public.is_editor()
      )
  );
$$;

create or replace function public.can_edit_recipe(p_recipe_id uuid)
returns boolean
language sql
stable
security definer
set search_path = ''
as $$
  select exists (
    select 1 from public.recipes r
    where r.id = p_recipe_id
      and (
        (auth.uid() is not null and r.author_id = auth.uid())
        or public.is_editor()
      )
  );
$$;

create or replace function public.can_read_ingredient(p_ingredient_id uuid)
returns boolean
language sql
stable
security definer
set search_path = ''
as $$
  select exists (
    select 1 from public.ingredients i
    where i.id = p_ingredient_id
      and (i.created_by is null or i.created_by = auth.uid() or public.is_editor())
  );
$$;

-- -----------------------------------------------------------------------------
-- profiles
-- -----------------------------------------------------------------------------
create policy "profiles_select_own" on public.profiles
  for select to authenticated
  using (id = (select auth.uid()) or (select public.is_editor()));

create policy "profiles_update_own" on public.profiles
  for update to authenticated
  using (id = (select auth.uid()))
  with check (id = (select auth.uid()));

-- El insert lo hace el trigger handle_new_user; no hay delete (se borra con auth.users).

-- -----------------------------------------------------------------------------
-- Tablas de referencia: lectura pública, escritura editores
-- -----------------------------------------------------------------------------
create policy "allergens_select_all" on public.allergens
  for select to anon, authenticated using (true);
create policy "allergens_write_editors" on public.allergens
  for all to authenticated
  using ((select public.is_editor())) with check ((select public.is_editor()));

create policy "diets_select_all" on public.diets
  for select to anon, authenticated using (true);
create policy "diets_write_editors" on public.diets
  for all to authenticated
  using ((select public.is_editor())) with check ((select public.is_editor()));

create policy "kitchen_equipment_select_all" on public.kitchen_equipment
  for select to anon, authenticated using (true);
create policy "kitchen_equipment_write_editors" on public.kitchen_equipment
  for all to authenticated
  using ((select public.is_editor())) with check ((select public.is_editor()));

-- -----------------------------------------------------------------------------
-- Preferencias del usuario
-- -----------------------------------------------------------------------------
create policy "profile_allergens_own" on public.profile_allergens
  for all to authenticated
  using (profile_id = (select auth.uid()))
  with check (profile_id = (select auth.uid()));

create policy "profile_diets_own" on public.profile_diets
  for all to authenticated
  using (profile_id = (select auth.uid()))
  with check (profile_id = (select auth.uid()));

create policy "profile_equipment_own" on public.profile_equipment
  for all to authenticated
  using (profile_id = (select auth.uid()))
  with check (profile_id = (select auth.uid()));

-- -----------------------------------------------------------------------------
-- ingredients
-- -----------------------------------------------------------------------------
create policy "ingredients_select" on public.ingredients
  for select to anon, authenticated
  using (
    created_by is null
    or created_by = (select auth.uid())
    or (select public.is_editor())
  );

-- Un usuario crea ingredientes privados; un editor también oficiales (created_by null).
create policy "ingredients_insert" on public.ingredients
  for insert to authenticated
  with check (
    created_by = (select auth.uid())
    or (created_by is null and (select public.is_editor()))
  );

create policy "ingredients_update" on public.ingredients
  for update to authenticated
  using (created_by = (select auth.uid()) or (select public.is_editor()))
  with check (created_by = (select auth.uid()) or (select public.is_editor()));

create policy "ingredients_delete" on public.ingredients
  for delete to authenticated
  using (created_by = (select auth.uid()) or (select public.is_editor()));

create policy "ingredient_allergens_select" on public.ingredient_allergens
  for select to anon, authenticated
  using (public.can_read_ingredient(ingredient_id));

create policy "ingredient_allergens_write" on public.ingredient_allergens
  for all to authenticated
  using (
    (select public.is_editor())
    or exists (select 1 from public.ingredients i
               where i.id = ingredient_id and i.created_by = (select auth.uid()))
  )
  with check (
    (select public.is_editor())
    or exists (select 1 from public.ingredients i
               where i.id = ingredient_id and i.created_by = (select auth.uid()))
  );

-- -----------------------------------------------------------------------------
-- recipes
-- -----------------------------------------------------------------------------
create policy "recipes_select" on public.recipes
  for select to anon, authenticated
  using (
    (status = 'published' and is_public)
    or author_id = (select auth.uid())
    or (select public.is_editor())
  );

-- Los usuarios crean recetas propias; solo editores crean oficiales (author_id null).
create policy "recipes_insert" on public.recipes
  for insert to authenticated
  with check (
    author_id = (select auth.uid())
    or (author_id is null and (select public.is_editor()))
  );

create policy "recipes_update" on public.recipes
  for update to authenticated
  using (author_id = (select auth.uid()) or (select public.is_editor()))
  with check (author_id = (select auth.uid()) or (select public.is_editor()));

create policy "recipes_delete" on public.recipes
  for delete to authenticated
  using (author_id = (select auth.uid()) or (select public.is_editor()));

-- Hijas de recipes: se heredan los permisos de la receta.
create policy "recipe_ingredients_select" on public.recipe_ingredients
  for select to anon, authenticated
  using (public.can_read_recipe(recipe_id));

-- Además, solo se pueden usar ingredientes que el usuario puede ver.
create policy "recipe_ingredients_insert" on public.recipe_ingredients
  for insert to authenticated
  with check (public.can_edit_recipe(recipe_id) and public.can_read_ingredient(ingredient_id));
create policy "recipe_ingredients_update" on public.recipe_ingredients
  for update to authenticated
  using (public.can_edit_recipe(recipe_id))
  with check (public.can_edit_recipe(recipe_id) and public.can_read_ingredient(ingredient_id));
create policy "recipe_ingredients_delete" on public.recipe_ingredients
  for delete to authenticated
  using (public.can_edit_recipe(recipe_id));

create policy "recipe_equipment_select" on public.recipe_equipment
  for select to anon, authenticated
  using (public.can_read_recipe(recipe_id));
create policy "recipe_equipment_write" on public.recipe_equipment
  for all to authenticated
  using (public.can_edit_recipe(recipe_id))
  with check (public.can_edit_recipe(recipe_id));

create policy "recipe_diets_select" on public.recipe_diets
  for select to anon, authenticated
  using (public.can_read_recipe(recipe_id));
create policy "recipe_diets_write" on public.recipe_diets
  for all to authenticated
  using (public.can_edit_recipe(recipe_id))
  with check (public.can_edit_recipe(recipe_id));

-- -----------------------------------------------------------------------------
-- favorite_recipes
-- -----------------------------------------------------------------------------
create policy "favorite_recipes_own" on public.favorite_recipes
  for all to authenticated
  using (profile_id = (select auth.uid()))
  with check (profile_id = (select auth.uid()) and public.can_read_recipe(recipe_id));

-- -----------------------------------------------------------------------------
-- Columnas calculadas: los usuarios no pueden escribirlas directamente.
-- (Los triggers security definer sí, porque se ejecutan como propietario.)
-- -----------------------------------------------------------------------------
revoke insert, update on public.recipes from anon, authenticated;
grant insert (author_id, title, slug, description, steps, tips_es, image_path,
              prep_minutes, cook_minutes, servings, difficulty, meal_types,
              status, is_public)
  on public.recipes to authenticated;
grant update (title, slug, description, steps, tips_es, image_path,
              prep_minutes, cook_minutes, servings, difficulty, meal_types,
              status, is_public)
  on public.recipes to authenticated;

-- recipe_ingredients.grams no necesita protección: el trigger
-- recipe_ingredients_set_grams lo recalcula en cada insert/update.
