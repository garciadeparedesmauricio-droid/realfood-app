-- =============================================================================
-- Fase 1 · Migración 9: endurecimiento tras el Security/Performance Advisor
--
-- 1. Las funciones auxiliares de RLS pasan al esquema "private", que no se
--    expone por la API REST (no se pueden llamar vía /rpc).
-- 2. Las funciones de trigger dejan de ser ejecutables por anon/authenticated.
-- 3. Índices en claves foráneas que faltaban.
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
-- 3. Índices en claves foráneas.
-- -----------------------------------------------------------------------------
create index if not exists profile_allergens_allergen_idx  on public.profile_allergens (allergen_code);
create index if not exists profile_diets_diet_idx          on public.profile_diets (diet_code);
create index if not exists profile_equipment_equipment_idx on public.profile_equipment (equipment_code);
