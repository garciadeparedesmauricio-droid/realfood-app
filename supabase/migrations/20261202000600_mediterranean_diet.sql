-- =============================================================================
-- Dieta mediterránea
--
-- Nueva opción de dieta en el perfil y en el buscador. Una receta encaja en la
-- dieta mediterránea si:
--   * no es ultraprocesada, y
--   * ninguno de sus ingredientes obligatorios es de consumo ocasional en este
--     patrón: carne roja o procesada, mantequilla, nata, grasas tropicales o
--     productos ultraprocesados.
-- Además, el editor puede marcarla a mano en recipe_diets.
-- =============================================================================

alter table public.ingredients
  add column if not exists is_mediterranean_limited boolean not null default false;

comment on column public.ingredients.is_mediterranean_limited is
  'Ingrediente ocasional en la dieta mediterránea (carne roja o procesada, mantequilla, nata, grasas tropicales, ultraprocesados).';

update public.ingredients
set is_mediterranean_limited = true
where created_by is null
  and not is_mediterranean_limited
  and (
    slug in ('ternera-picada-magra', 'lomo-de-cerdo', 'leche-de-coco')
    or processing_level = 'ultra_processed'
  );

insert into public.diets (code, name_es, sort_order)
values ('mediterranean', 'Mediterránea', 9)
on conflict (code) do update set name_es = excluded.name_es;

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

      -- Dietas: la receta tiene que cumplirlas todas. Además de las declaradas
      -- por el editor, se deducen de los ingredientes (vegana, vegetariana,
      -- pescetariana, sin gluten, sin lactosa, mediterránea) y de los macros (baja en
      -- hidratos, alta en proteína).
      and not exists (
        select 1
        from unnest(v_diets) as d(code)
        where d.code <> 'omnivore'
          and not exists (select 1 from public.recipe_diets rd where rd.recipe_id = r.id and rd.diet_code = d.code)
          and not case d.code
            when 'vegan'        then r.is_vegan
            when 'vegetarian'   then r.is_vegetarian or r.is_vegan
            when 'pescatarian'  then r.is_vegetarian or r.is_vegan
            when 'gluten_free'  then not exists (select 1 from public.recipe_allergens ra where ra.recipe_id = r.id and ra.allergen_code = 'gluten')
            when 'lactose_free' then not exists (select 1 from public.recipe_allergens ra where ra.recipe_id = r.id and ra.allergen_code = 'milk')
            -- Baja en hidratos: 20 g o menos por ración.
            when 'low_carb'     then r.carbs_per_serving <= 20
            -- Alta en proteína: 25 g o más por ración, o al menos el 30 % de las kcal.
            when 'high_protein' then r.protein_per_serving >= 25
                                     or (r.kcal_per_serving > 0 and r.protein_per_serving * 4 >= r.kcal_per_serving * 0.30)
            -- Mediterránea: sin ultraprocesados ni ingredientes de consumo ocasional.
            when 'mediterranean' then r.processing_level <> 'ultra_processed'
                                      and not exists (
                                        select 1
                                        from public.recipe_ingredients ri
                                        join public.ingredients i on i.id = ri.ingredient_id
                                        where ri.recipe_id = r.id
                                          and not ri.is_optional
                                          and i.is_mediterranean_limited
                                      )
            else false
          end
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
