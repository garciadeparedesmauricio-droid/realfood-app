-- =============================================================================
-- Fase 1 · Migración 9: endurecimiento tras el Security/Performance Advisor
--
-- 1. Las funciones auxiliares de RLS pasan al esquema "private", que no se
--    expone por la API REST (no se pueden llamar vía /rpc).
-- 2. Las funciones de trigger dejan de ser ejecutables por anon/authenticated.
-- 3. Las políticas "for all" de escritura se separan en insert/update/delete
--    para no duplicar políticas de SELECT.
-- 4. Índices en claves foráneas que faltaban.
-- =============================================================================

create schema if not exists private;
grant usage on schema private to anon, authenticated, service_role;

-- -----------------------------------------------------------------------------
-- 1. Helpers de RLS en "private" (las políticas los referencian por OID, así
--    que siguen funcionando tras el cambio de esquema).
-- -----------------------------------------------------------------------------
alter function public.current_user_role()          set schema private;
alter function public.is_editor()                  set schema private;
alter function public.can_read_recipe(uuid)        set schema private;
alter function public.can_edit_recipe(uuid)        set schema private;
alter function public.can_read_ingredient(uuid)    set schema private;

create or replace function private.is_editor()
returns boolean
language sql stable security definer set search_path = ''
as $$
  select private.current_user_role() in ('editor', 'admin');
$$;

create or replace function private.can_read_recipe(p_recipe_id uuid)
returns boolean
language sql stable security definer set search_path = ''
as $$
  select exists (
    select 1 from public.recipes r
    where r.id = p_recipe_id
      and ((r.status = 'published' and r.is_public) or r.author_id = auth.uid() or private.is_editor())
  );
$$;

create or replace function private.can_edit_recipe(p_recipe_id uuid)
returns boolean
language sql stable security definer set search_path = ''
as $$
  select exists (
    select 1 from public.recipes r
    where r.id = p_recipe_id
      and ((auth.uid() is not null and r.author_id = auth.uid()) or private.is_editor())
  );
$$;

create or replace function private.can_read_ingredient(p_ingredient_id uuid)
returns boolean
language sql stable security definer set search_path = ''
as $$
  select exists (
    select 1 from public.ingredients i
    where i.id = p_ingredient_id
      and (i.created_by is null or i.created_by = auth.uid() or private.is_editor())
  );
$$;

create or replace function public.protect_profile_role()
returns trigger
language plpgsql security definer set search_path = ''
as $$
begin
  if new.role is distinct from old.role
     and auth.uid() is not null
     and private.current_user_role() <> 'admin' then
    raise exception 'No tienes permiso para cambiar el rol de usuario'
      using errcode = '42501';
  end if;
  return new;
end;
$$;

revoke execute on all functions in schema private from public;
grant execute on all functions in schema private to anon, authenticated, service_role;

-- -----------------------------------------------------------------------------
-- 2. Funciones de trigger: nadie las llama directamente.
-- -----------------------------------------------------------------------------
revoke execute on function
  public.handle_new_user(),
  public.protect_profile_role(),
  public.recipe_ingredients_after_change(),
  public.recipes_after_servings_change(),
  public.ingredients_after_nutrition_change(),
  public.recipe_ingredients_set_grams(),
  public.ingredients_before_write(),
  public.recipes_before_write(),
  public.set_updated_at()
from public, anon, authenticated;

-- -----------------------------------------------------------------------------
-- 3. Políticas de escritura separadas por acción.
-- -----------------------------------------------------------------------------
drop policy "allergens_write_editors" on public.allergens;
create policy "allergens_insert_editors" on public.allergens for insert to authenticated with check ((select private.is_editor()));
create policy "allergens_update_editors" on public.allergens for update to authenticated using ((select private.is_editor())) with check ((select private.is_editor()));
create policy "allergens_delete_editors" on public.allergens for delete to authenticated using ((select private.is_editor()));

drop policy "diets_write_editors" on public.diets;
create policy "diets_insert_editors" on public.diets for insert to authenticated with check ((select private.is_editor()));
create policy "diets_update_editors" on public.diets for update to authenticated using ((select private.is_editor())) with check ((select private.is_editor()));
create policy "diets_delete_editors" on public.diets for delete to authenticated using ((select private.is_editor()));

drop policy "kitchen_equipment_write_editors" on public.kitchen_equipment;
create policy "kitchen_equipment_insert_editors" on public.kitchen_equipment for insert to authenticated with check ((select private.is_editor()));
create policy "kitchen_equipment_update_editors" on public.kitchen_equipment for update to authenticated using ((select private.is_editor())) with check ((select private.is_editor()));
create policy "kitchen_equipment_delete_editors" on public.kitchen_equipment for delete to authenticated using ((select private.is_editor()));

drop policy "ingredient_allergens_write" on public.ingredient_allergens;
create policy "ingredient_allergens_insert" on public.ingredient_allergens for insert to authenticated
  with check ((select private.is_editor()) or exists (select 1 from public.ingredients i where i.id = ingredient_id and i.created_by = (select auth.uid())));
create policy "ingredient_allergens_delete" on public.ingredient_allergens for delete to authenticated
  using ((select private.is_editor()) or exists (select 1 from public.ingredients i where i.id = ingredient_id and i.created_by = (select auth.uid())));

drop policy "recipe_equipment_write" on public.recipe_equipment;
create policy "recipe_equipment_insert" on public.recipe_equipment for insert to authenticated with check (private.can_edit_recipe(recipe_id));
create policy "recipe_equipment_delete" on public.recipe_equipment for delete to authenticated using (private.can_edit_recipe(recipe_id));

drop policy "recipe_diets_write" on public.recipe_diets;
create policy "recipe_diets_insert" on public.recipe_diets for insert to authenticated with check (private.can_edit_recipe(recipe_id));
create policy "recipe_diets_delete" on public.recipe_diets for delete to authenticated using (private.can_edit_recipe(recipe_id));

drop policy "packaged_products_write_editors" on public.packaged_products;
create policy "packaged_products_insert_editors" on public.packaged_products for insert to authenticated with check ((select private.is_editor()));
create policy "packaged_products_update_editors" on public.packaged_products for update to authenticated using ((select private.is_editor())) with check ((select private.is_editor()));
create policy "packaged_products_delete_editors" on public.packaged_products for delete to authenticated using ((select private.is_editor()));

drop policy "packaged_product_allergens_write_editors" on public.packaged_product_allergens;
create policy "packaged_product_allergens_insert_editors" on public.packaged_product_allergens for insert to authenticated with check ((select private.is_editor()));
create policy "packaged_product_allergens_delete_editors" on public.packaged_product_allergens for delete to authenticated using ((select private.is_editor()));

-- -----------------------------------------------------------------------------
-- 4. Índices en claves foráneas.
-- -----------------------------------------------------------------------------
create index if not exists profile_allergens_allergen_idx  on public.profile_allergens (allergen_code);
create index if not exists profile_diets_diet_idx          on public.profile_diets (diet_code);
create index if not exists profile_equipment_equipment_idx on public.profile_equipment (equipment_code);
