-- =============================================================================
-- Fase 1 · Migración 5: cálculo automático de gramos, macros, coste y
-- clasificación de cada receta
-- =============================================================================

-- -----------------------------------------------------------------------------
-- Convierte una cantidad en cualquier unidad a gramos.
-- -----------------------------------------------------------------------------
create or replace function public.to_grams(
  p_quantity      numeric,
  p_unit          public.measure_unit,
  p_unit_weight_g numeric,
  p_density_g_ml  numeric
)
returns numeric
language plpgsql
immutable
set search_path = ''
as $$
begin
  return round(case p_unit
    when 'g'     then p_quantity
    when 'kg'    then p_quantity * 1000
    when 'ml'    then p_quantity * coalesce(p_density_g_ml, 1)
    when 'l'     then p_quantity * 1000 * coalesce(p_density_g_ml, 1)
    when 'tbsp'  then p_quantity * 15 * coalesce(p_density_g_ml, 1)
    when 'tsp'   then p_quantity * 5  * coalesce(p_density_g_ml, 1)
    when 'pinch' then p_quantity * 0.5
    when 'unit'  then
      case when p_unit_weight_g is null
        then null
        else p_quantity * p_unit_weight_g
      end
  end, 2);
end;
$$;

-- Rellena recipe_ingredients.grams antes de guardar.
create or replace function public.recipe_ingredients_set_grams()
returns trigger
language plpgsql
set search_path = ''
as $$
declare
  v_unit_weight numeric;
  v_density     numeric;
  v_name        text;
begin
  select i.unit_weight_g, i.density_g_ml, i.name_es
    into v_unit_weight, v_density, v_name
  from public.ingredients i
  where i.id = new.ingredient_id;

  new.grams := public.to_grams(new.quantity, new.unit, v_unit_weight, v_density);

  if new.grams is null then
    raise exception 'El ingrediente "%" no tiene peso por unidad; usa gramos o mililitros', v_name
      using errcode = '22023';
  end if;
  return new;
end;
$$;

create trigger recipe_ingredients_set_grams
  before insert or update on public.recipe_ingredients
  for each row execute function public.recipe_ingredients_set_grams();

-- -----------------------------------------------------------------------------
-- Recalcula los valores por ración de una receta.
-- security definer: debe poder leer ingredientes privados del autor aunque
-- quien dispare el cambio sea un editor, y escribir columnas calculadas.
-- -----------------------------------------------------------------------------
create or replace function public.recompute_recipe_nutrition(p_recipe_id uuid)
returns void
language plpgsql
security definer
set search_path = ''
as $$
begin
  update public.recipes r
  set
    kcal_per_serving    = coalesce(t.kcal,    0) / r.servings,
    protein_per_serving = coalesce(t.protein, 0) / r.servings,
    fat_per_serving     = coalesce(t.fat,     0) / r.servings,
    carbs_per_serving   = coalesce(t.carbs,   0) / r.servings,
    fiber_per_serving   = coalesce(t.fiber,   0) / r.servings,
    sugar_per_serving   = coalesce(t.sugar,   0) / r.servings,
    cost_per_serving    = case when t.missing_price then null else coalesce(t.cost, 0) / r.servings end,
    processing_level    = coalesce(t.worst_level, 'real_food'),
    is_vegan            = coalesce(t.all_vegan, false),
    is_vegetarian       = coalesce(t.all_vegetarian, false)
  from (
    select
      sum(ri.grams * i.kcal_100g    / 100) filter (where not ri.is_optional) as kcal,
      sum(ri.grams * i.protein_100g / 100) filter (where not ri.is_optional) as protein,
      sum(ri.grams * i.fat_100g     / 100) filter (where not ri.is_optional) as fat,
      sum(ri.grams * i.carbs_100g   / 100) filter (where not ri.is_optional) as carbs,
      sum(ri.grams * i.fiber_100g   / 100) filter (where not ri.is_optional) as fiber,
      sum(ri.grams * i.sugar_100g   / 100) filter (where not ri.is_optional) as sugar,
      sum(ri.grams / 1000 * i.price_per_kg) filter (where not ri.is_optional) as cost,
      coalesce(bool_or(i.price_per_kg is null) filter (where not ri.is_optional), false) as missing_price,
      max(i.processing_level) as worst_level,
      bool_and(i.is_vegan)      as all_vegan,
      bool_and(i.is_vegetarian) as all_vegetarian
    from public.recipe_ingredients ri
    join public.ingredients i on i.id = ri.ingredient_id
    where ri.recipe_id = p_recipe_id
  ) t
  where r.id = p_recipe_id;
end;
$$;

revoke execute on function public.recompute_recipe_nutrition(uuid) from public, anon, authenticated;

-- Al cambiar los ingredientes de una receta.
create or replace function public.recipe_ingredients_after_change()
returns trigger
language plpgsql
security definer
set search_path = ''
as $$
begin
  if tg_op in ('UPDATE', 'DELETE') then
    perform public.recompute_recipe_nutrition(old.recipe_id);
  end if;
  if tg_op in ('INSERT', 'UPDATE') and (tg_op = 'INSERT' or new.recipe_id <> old.recipe_id) then
    perform public.recompute_recipe_nutrition(new.recipe_id);
  end if;
  return null;
end;
$$;

create trigger recipe_ingredients_after_change
  after insert or update or delete on public.recipe_ingredients
  for each row execute function public.recipe_ingredients_after_change();

-- Al cambiar el número de raciones de la receta.
create or replace function public.recipes_after_servings_change()
returns trigger
language plpgsql
security definer
set search_path = ''
as $$
begin
  perform public.recompute_recipe_nutrition(new.id);
  return null;
end;
$$;

create trigger recipes_after_servings_change
  after update of servings on public.recipes
  for each row
  when (old.servings is distinct from new.servings)
  execute function public.recipes_after_servings_change();

-- Al corregir los valores de un ingrediente, se recalculan todas sus recetas.
create or replace function public.ingredients_after_nutrition_change()
returns trigger
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_recipe_id uuid;
begin
  -- Si cambia el peso por unidad o la densidad, se recalculan los gramos.
  if new.unit_weight_g is distinct from old.unit_weight_g
     or new.density_g_ml is distinct from old.density_g_ml then
    -- El trigger recipe_ingredients_set_grams recalcula los gramos con los
    -- valores nuevos del ingrediente.
    update public.recipe_ingredients ri
    set quantity = ri.quantity
    where ri.ingredient_id = new.id;
  end if;

  for v_recipe_id in
    select distinct ri.recipe_id from public.recipe_ingredients ri where ri.ingredient_id = new.id
  loop
    perform public.recompute_recipe_nutrition(v_recipe_id);
  end loop;
  return null;
end;
$$;

create trigger ingredients_after_nutrition_change
  after update of kcal_100g, protein_100g, fat_100g, carbs_100g, fiber_100g, sugar_100g,
                  price_per_kg, processing_level, is_vegan, is_vegetarian,
                  unit_weight_g, density_g_ml
  on public.ingredients
  for each row execute function public.ingredients_after_nutrition_change();

-- -----------------------------------------------------------------------------
-- Escalado de ingredientes según comensales (lo usará la ficha de receta).
-- -----------------------------------------------------------------------------
create or replace function public.get_scaled_recipe_ingredients(
  p_recipe_id uuid,
  p_servings  smallint
)
returns table (
  ingredient_id    uuid,
  name_es          text,
  quantity         numeric,
  unit             public.measure_unit,
  grams            numeric,
  preparation_es   text,
  is_optional      boolean,
  processing_level public.processing_level,
  aisle            public.supermarket_aisle
)
language sql
stable
security invoker
set search_path = ''
as $$
  select
    i.id,
    i.name_es,
    round(ri.quantity * p_servings / r.servings, 2),
    ri.unit,
    round(ri.grams * p_servings / r.servings, 1),
    ri.preparation_es,
    ri.is_optional,
    i.processing_level,
    i.aisle
  from public.recipe_ingredients ri
  join public.recipes r     on r.id = ri.recipe_id
  join public.ingredients i on i.id = ri.ingredient_id
  where ri.recipe_id = p_recipe_id
    and p_servings between 1 and 24
  order by ri.position;
$$;
