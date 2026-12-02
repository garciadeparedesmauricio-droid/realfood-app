-- =============================================================================
-- Más dietas en el buscador: keto, paleo, baja en grasa, rica en fibra y baja
-- en azúcares
--
-- Todas se deducen de los macros por ración o de los ingredientes, sin que el
-- editor tenga que marcar nada (aunque puede hacerlo en recipe_diets):
--   * Keto (cetogénica): 10 g o menos de hidratos netos (hidratos − fibra) por
--     ración y al menos el 60 % de las kcal procedentes de la grasa.
--   * Paleo: sin cereales, legumbres, lácteos, soja, cacahuete ni
--     ultraprocesados entre los ingredientes obligatorios.
--   * Baja en grasa: la grasa aporta el 25 % de las kcal o menos.
--   * Rica en fibra: 8 g de fibra o más por ración.
--   * Baja en azúcares: 5 g de azúcares o menos por ración.
--
-- La lógica de todas las dietas vive ahora en una sola función,
-- recipe_meets_diet(), que usan el buscador, el plan automático (vía
-- search_recipes) y la ficha de la receta (vía diet_codes).
-- Solo altas y create or replace: no borra nada.
-- =============================================================================

-- 1. Descripción corta de cada dieta (se muestra en la interfaz).
alter table public.diets
  add column if not exists description_es text;

insert into public.diets (code, name_es, sort_order, description_es) values
  ('omnivore',      'Omnívora',              1, null),
  ('vegetarian',    'Vegetariana',           2, 'Sin carne ni pescado.'),
  ('vegan',         'Vegana',                3, 'Sin ningún ingrediente de origen animal.'),
  ('pescatarian',   'Pescetariana',          4, 'Sin carne; con pescado, huevos y lácteos.'),
  ('mediterranean', 'Mediterránea',          5, 'Sin carne roja ni procesada, mantequilla, nata ni ultraprocesados.'),
  ('keto',          'Keto',                  6, 'Hasta 10 g de hidratos netos por ración y al menos un 60 % de las kcal de grasa.'),
  ('paleo',         'Paleo',                 7, 'Sin cereales, legumbres, lácteos ni ultraprocesados.'),
  ('low_carb',      'Baja en hidratos',      8, 'Hasta 20 g de hidratos por ración.'),
  ('high_protein',  'Alta en proteína',      9, 'Al menos 25 g de proteína por ración o un 30 % de las kcal.'),
  ('low_fat',       'Baja en grasa',        10, 'La grasa aporta como mucho el 25 % de las kcal.'),
  ('high_fiber',    'Rica en fibra',        11, 'Al menos 8 g de fibra por ración.'),
  ('low_sugar',     'Baja en azúcares',     12, 'Hasta 5 g de azúcares por ración.'),
  ('gluten_free',   'Sin gluten',           13, 'Ningún ingrediente con gluten.'),
  ('lactose_free',  'Sin lactosa',          14, 'Ningún ingrediente lácteo.')
on conflict (code) do update
  set name_es        = excluded.name_es,
      sort_order     = excluded.sort_order,
      description_es = excluded.description_es;

-- 2. Ingredientes que no encajan en la dieta paleo y que no se detectan por
--    alérgenos (cereales sin gluten, legumbres, maíz...). La harina de
--    almendra sí es paleo. Lácteos, gluten,
--    soja y cacahuete se excluyen por sus alérgenos, y los ultraprocesados por
--    su nivel de procesado, así que también valen para ingredientes privados.
alter table public.ingredients
  add column if not exists is_paleo_excluded boolean not null default false;

comment on column public.ingredients.is_paleo_excluded is
  'Cereal, pseudocereal o legumbre que no encaja en la dieta paleo.';

update public.ingredients
set is_paleo_excluded = true
where created_by is null
  and not is_paleo_excluded
  and (
       slug like 'arroz-%'
    or slug like 'alubias-%'
    or slug like 'garbanzos-%'
    or slug like 'lentejas-%'
    or slug like 'copos-de-avena%'
    or slug like 'bebida-de-avena%'
    or slug like 'fideos-de-arroz%'
    or slug like 'pan-%'
    or slug like 'pasta-%integral%'
    or slug like 'tortillas-%'
    or slug in ('harina-de-garbanzo', 'harina-integral-de-trigo')
    or slug like 'harina-de-trigo%'
    or slug like 'harina-de-avena%'
    or slug like 'harina-de-arroz%'
    or slug like 'harina-de-maiz%'
    or slug like 'guisantes%'
    or slug like 'edamame%'
    or slug like 'maiz-%'
    or slug in ('quinoa', 'mijo', 'trigo-sarraceno', 'bulgur', 'cuscus-integral', 'brotes-de-soja', 'soja-texturizada')
  );

-- 3. ¿Cumple la receta la dieta? Primero lo que marque el editor; si no, se
--    deduce de los ingredientes o de los macros por ración.
create or replace function public.recipe_meets_diet(p_recipe public.recipes, p_code text)
returns boolean
language sql
stable
security invoker
set search_path = ''
as $$
  select
    p_code = 'omnivore'
    or exists (
      select 1 from public.recipe_diets rd
      where rd.recipe_id = p_recipe.id and rd.diet_code = p_code
    )
    or coalesce(case p_code
      when 'vegan'        then p_recipe.is_vegan
      when 'vegetarian'   then p_recipe.is_vegetarian or p_recipe.is_vegan
      when 'pescatarian'  then p_recipe.is_vegetarian or p_recipe.is_vegan
      when 'gluten_free'  then not exists (
                                 select 1 from public.recipe_allergens ra
                                 where ra.recipe_id = p_recipe.id and ra.allergen_code = 'gluten')
      when 'lactose_free' then not exists (
                                 select 1 from public.recipe_allergens ra
                                 where ra.recipe_id = p_recipe.id and ra.allergen_code = 'milk')
      -- Baja en hidratos: 20 g o menos por ración.
      when 'low_carb'     then p_recipe.carbs_per_serving <= 20
      -- Alta en proteína: 25 g o más por ración, o al menos el 30 % de las kcal.
      when 'high_protein' then p_recipe.protein_per_serving >= 25
                               or (p_recipe.kcal_per_serving > 0
                                   and p_recipe.protein_per_serving * 4 >= p_recipe.kcal_per_serving * 0.30)
      -- Keto: ≤ 10 g de hidratos netos y ≥ 60 % de las kcal de grasa.
      when 'keto'         then p_recipe.kcal_per_serving > 0
                               and p_recipe.carbs_per_serving - p_recipe.fiber_per_serving <= 10
                               and p_recipe.fat_per_serving * 9 >= p_recipe.kcal_per_serving * 0.60
      -- Baja en grasa: ≤ 25 % de las kcal de grasa.
      when 'low_fat'      then p_recipe.kcal_per_serving > 0
                               and p_recipe.fat_per_serving * 9 <= p_recipe.kcal_per_serving * 0.25
      -- Rica en fibra: ≥ 8 g por ración.
      when 'high_fiber'   then p_recipe.fiber_per_serving >= 8
      -- Baja en azúcares: ≤ 5 g por ración.
      when 'low_sugar'    then p_recipe.sugar_per_serving <= 5
      -- Paleo: sin cereales, legumbres, lácteos, soja, cacahuete ni ultraprocesados.
      when 'paleo'        then p_recipe.processing_level <> 'ultra_processed'
                               and not exists (
                                 select 1 from public.recipe_allergens ra
                                 where ra.recipe_id = p_recipe.id
                                   and ra.allergen_code in ('gluten', 'milk', 'soy', 'peanuts'))
                               and not exists (
                                 select 1
                                 from public.recipe_ingredients ri
                                 join public.ingredients i on i.id = ri.ingredient_id
                                 where ri.recipe_id = p_recipe.id
                                   and not ri.is_optional
                                   and (i.is_paleo_excluded or i.processing_level = 'ultra_processed'))
      -- Mediterránea: sin ultraprocesados ni ingredientes de consumo ocasional.
      when 'mediterranean' then p_recipe.processing_level <> 'ultra_processed'
                               and not exists (
                                 select 1
                                 from public.recipe_ingredients ri
                                 join public.ingredients i on i.id = ri.ingredient_id
                                 where ri.recipe_id = p_recipe.id
                                   and not ri.is_optional
                                   and i.is_mediterranean_limited)
      else false
    end, false);
$$;

comment on function public.recipe_meets_diet(public.recipes, text) is
  'true si la receta encaja en la dieta: marcada por el editor o deducida de ingredientes y macros.';

grant execute on function public.recipe_meets_diet(public.recipes, text) to anon, authenticated;

-- 4. Dietas en las que encaja una receta. Al recibir la fila de recipes,
--    PostgREST la expone como columna calculada: select=...,diet_codes
create or replace function public.diet_codes(p_recipe public.recipes)
returns text[]
language sql
stable
security invoker
set search_path = ''
as $$
  select coalesce(array_agg(d.code order by d.sort_order), '{}')
  from public.diets d
  where d.code <> 'omnivore'
    and public.recipe_meets_diet(p_recipe, d.code);
$$;

comment on function public.diet_codes(public.recipes) is
  'Códigos de las dietas en las que encaja la receta (columna calculada para la API).';

grant execute on function public.diet_codes(public.recipes) to anon, authenticated;

-- 5. Buscador: misma firma y mismos filtros; las dietas pasan por recipe_meets_diet.
create or replace function public.search_recipes(
  p_query             text                       default null,
  p_meal_type         public.meal_type           default null,
  p_max_minutes       smallint                   default null,
  p_max_kcal          numeric                    default null,
  p_min_protein       numeric                    default null,
  p_max_cost          numeric                    default null,
  p_processing_levels public.processing_level[]  default null,
  p_diets             text[]                     default null,
  p_exclude_allergens text[]                     default null,
  p_equipment         text[]                     default null,
  p_only_favorites    boolean                    default false,
  p_apply_profile     boolean                    default false,
  p_sort              text                       default 'relevance',
  p_limit             integer                    default 24,
  p_offset            integer                    default 0
)
returns table (
  id                  uuid,
  slug                text,
  title               text,
  description         text,
  image_path          text,
  total_minutes       smallint,
  servings            smallint,
  difficulty          public.recipe_difficulty,
  meal_types          public.meal_type[],
  kcal_per_serving    numeric,
  protein_per_serving numeric,
  carbs_per_serving   numeric,
  fat_per_serving     numeric,
  cost_per_serving    numeric,
  processing_level    public.processing_level,
  is_vegan            boolean,
  is_vegetarian       boolean,
  published_at        timestamptz,
  rank                real,
  total_count         bigint
)
language plpgsql
stable
security invoker
set search_path = ''
as $$
declare
  v_uid       uuid    := auth.uid();
  v_query     text    := nullif(btrim(p_query), '');
  v_norm      text;
  v_tsquery   tsquery;
  v_allergens text[]  := coalesce(p_exclude_allergens, '{}');
  v_diets     text[]  := coalesce(p_diets, '{}');
  v_sort      text    := coalesce(p_sort, 'relevance');
  v_limit     integer := least(greatest(coalesce(p_limit, 24), 1), 48);
  v_offset    integer := greatest(coalesce(p_offset, 0), 0);
begin
  if v_query is not null then
    v_query   := left(v_query, 100);
    v_norm    := lower(extensions.unaccent(v_query));
    v_tsquery := websearch_to_tsquery('spanish', v_query);
  end if;

  -- Preferencias guardadas del usuario (solo las suyas, por RLS).
  if p_apply_profile and v_uid is not null then
    select v_allergens || coalesce(array_agg(pa.allergen_code), '{}')
      into v_allergens
    from public.profile_allergens pa
    where pa.profile_id = v_uid;

    select v_diets || coalesce(array_agg(pd.diet_code), '{}')
      into v_diets
    from public.profile_diets pd
    where pd.profile_id = v_uid;
  end if;

  -- Si no hay texto, "relevancia" no significa nada: se ordena por novedad.
  if v_query is null and v_sort = 'relevance' then
    v_sort := 'newest';
  end if;

  return query
  with candidates as (
    select
      r.*,
      case when v_query is null then 0::real
      else (
        coalesce(ts_rank(r.search_vector, v_tsquery), 0)
        + extensions.word_similarity(v_norm, lower(extensions.unaccent(r.title))) * 0.5
        + case when exists (
            select 1
            from public.recipe_ingredients ri
            join public.ingredients i on i.id = ri.ingredient_id
            where ri.recipe_id = r.id
              and lower(extensions.unaccent(i.name_es)) like '%' || v_norm || '%'
          ) then 0.2 else 0 end
      )::real
      end as text_rank
    from public.recipes r
    where
      ((r.status = 'published' and r.is_public) or (v_uid is not null and r.author_id = v_uid))

      -- Texto libre
      and (
        v_query is null
        or r.search_vector @@ v_tsquery
        or lower(extensions.unaccent(r.title)) like '%' || v_norm || '%'
        or extensions.word_similarity(v_norm, lower(extensions.unaccent(r.title))) >= 0.45
        or exists (
          select 1
          from public.recipe_ingredients ri
          join public.ingredients i on i.id = ri.ingredient_id
          where ri.recipe_id = r.id
            and lower(extensions.unaccent(i.name_es)) like '%' || v_norm || '%'
        )
      )

      -- Filtros numéricos y de categoría
      and (p_meal_type   is null or p_meal_type = any (r.meal_types))
      and (p_max_minutes is null or r.total_minutes <= p_max_minutes)
      and (p_max_kcal    is null or r.kcal_per_serving <= p_max_kcal)
      and (p_min_protein is null or r.protein_per_serving >= p_min_protein)
      and (p_max_cost    is null or (r.cost_per_serving is not null and r.cost_per_serving <= p_max_cost))
      and (p_processing_levels is null or cardinality(p_processing_levels) = 0
           or r.processing_level = any (p_processing_levels))

      -- Alérgenos a evitar (derivados de los ingredientes no opcionales)
      and not exists (
        select 1 from public.recipe_allergens ra
        where ra.recipe_id = r.id and ra.allergen_code = any (v_allergens)
      )

      -- Dietas: la receta tiene que cumplirlas todas (ver recipe_meets_diet).
      and not exists (
        select 1
        from unnest(v_diets) as d(code)
        where not public.recipe_meets_diet(r, d.code)
      )

      -- Equipamiento: todo lo que pide la receta lo tiene el usuario
      -- ("sin cocción" no requiere nada).
      and (
        p_equipment is null
        or not exists (
          select 1 from public.recipe_equipment re
          where re.recipe_id = r.id
            and re.equipment_code <> 'no_cook'
            and not (re.equipment_code = any (p_equipment))
        )
      )

      -- Favoritas
      and (
        not coalesce(p_only_favorites, false)
        or exists (
          select 1 from public.favorite_recipes f
          where f.recipe_id = r.id and f.profile_id = v_uid
        )
      )
  )
  select
    c.id, c.slug, c.title, c.description, c.image_path,
    c.total_minutes, c.servings, c.difficulty, c.meal_types,
    c.kcal_per_serving, c.protein_per_serving, c.carbs_per_serving, c.fat_per_serving,
    c.cost_per_serving, c.processing_level, c.is_vegan, c.is_vegetarian,
    c.published_at,
    c.text_rank,
    count(*) over () as total_count
  from candidates c
  order by
    case when v_sort = 'relevance' then c.text_rank end desc nulls last,
    case when v_sort = 'quickest'  then c.total_minutes end asc nulls last,
    case when v_sort = 'cheapest'  then c.cost_per_serving end asc nulls last,
    case when v_sort = 'protein'   then c.protein_per_serving end desc nulls last,
    case when v_sort = 'lightest'  then c.kcal_per_serving end asc nulls last,
    c.published_at desc nulls last,
    c.id
  limit v_limit
  offset v_offset;
end;
$$;

comment on function public.search_recipes is
  'Buscador de recetas: texto, filtros, preferencias del perfil, orden (relevance, newest, quickest, cheapest, protein, lightest) y paginación.';

grant execute on function public.search_recipes(
  text, public.meal_type, smallint, numeric, numeric, numeric,
  public.processing_level[], text[], text[], text[], boolean, boolean, text, integer, integer
) to anon, authenticated;
