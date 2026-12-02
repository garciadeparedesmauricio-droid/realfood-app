-- =============================================================================
-- Fase 3 · Migración 12: planificador semanal y objetivo nutricional (TMB/GET)
--
-- 1. calculate_nutrition_targets(): TMB con Mifflin-St Jeor, GET con el factor
--    de actividad, kcal objetivo según la meta y reparto de macros.
-- 2. get_my_nutrition_targets(): lo mismo con los datos del perfil conectado.
-- 3. meal_plans + meal_plan_entries: el plan de cada semana (lunes a domingo).
-- 4. get_meal_plan_day_totals(): kcal, macros y coste de cada día del plan.
-- 5. generate_meal_plan(): rellena la semana con recetas que encajan con el
--    perfil (alergias, dietas) y se acercan al objetivo de kcal de cada comida.
-- =============================================================================

-- -----------------------------------------------------------------------------
-- 1. Cálculo del objetivo (función pura, se puede usar sin cuenta)
-- -----------------------------------------------------------------------------
create or replace function public.calculate_nutrition_targets(
  p_sex            public.biological_sex,
  p_birth_date     date,
  p_height_cm      numeric,
  p_weight_kg      numeric,
  p_activity_level public.activity_level,
  p_goal           public.nutrition_goal default 'maintenance',
  p_on_date        date default current_date
)
returns table (
  age_years      integer,
  bmr_kcal       integer,   -- TMB: tasa metabólica basal
  tdee_kcal      integer,   -- GET: gasto energético total
  target_kcal    integer,   -- objetivo diario según la meta
  protein_g      integer,
  fat_g          integer,
  carbs_g        integer,
  missing_fields text[]     -- datos que faltan para poder calcular
)
language plpgsql
immutable
set search_path = ''
as $$
declare
  v_missing  text[] := '{}';
  v_age      integer;
  v_bmr      numeric;
  v_tdee     numeric;
  v_target   numeric;
  v_factor   numeric;
  v_protein  numeric;
  v_fat      numeric;
begin
  if p_sex            is null then v_missing := v_missing || 'sex'::text;            end if;
  if p_birth_date     is null then v_missing := v_missing || 'birth_date'::text;     end if;
  if p_height_cm      is null then v_missing := v_missing || 'height_cm'::text;      end if;
  if p_weight_kg      is null then v_missing := v_missing || 'weight_kg'::text;      end if;
  if p_activity_level is null then v_missing := v_missing || 'activity_level'::text; end if;

  if cardinality(v_missing) > 0 then
    return query select null::integer, null::integer, null::integer, null::integer,
                        null::integer, null::integer, null::integer, v_missing;
    return;
  end if;

  v_age := extract(year from age(p_on_date, p_birth_date))::integer;

  -- Mifflin-St Jeor
  v_bmr := 10 * p_weight_kg + 6.25 * p_height_cm - 5 * v_age
           + case p_sex when 'male' then 5 else -161 end;

  v_factor := case p_activity_level
    when 'sedentary'   then 1.2
    when 'light'       then 1.375
    when 'moderate'    then 1.55
    when 'active'      then 1.725
    when 'very_active' then 1.9
  end;
  v_tdee := v_bmr * v_factor;

  -- Déficit del 15 % para perder grasa, superávit del 10 % para ganar músculo.
  -- Nunca por debajo de la TMB.
  v_target := case coalesce(p_goal, 'maintenance')
    when 'fat_loss'    then greatest(v_tdee * 0.85, v_bmr)
    when 'muscle_gain' then v_tdee * 1.10
    else v_tdee
  end;

  -- Proteína en g por kg de peso; grasa el 30 % de las kcal; el resto, hidratos.
  v_protein := p_weight_kg * case coalesce(p_goal, 'maintenance')
    when 'fat_loss'    then 2.0
    when 'muscle_gain' then 1.8
    else 1.6
  end;
  v_fat := v_target * 0.30 / 9;

  return query select
    v_age,
    round(v_bmr)::integer,
    round(v_tdee)::integer,
    round(v_target)::integer,
    round(v_protein)::integer,
    round(v_fat)::integer,
    greatest(round((v_target - v_protein * 4 - v_fat * 9) / 4), 0)::integer,
    v_missing;
end;
$$;

comment on function public.calculate_nutrition_targets is
  'TMB (Mifflin-St Jeor), GET y objetivo diario de kcal y macros. Devuelve missing_fields si faltan datos.';

grant execute on function public.calculate_nutrition_targets(
  public.biological_sex, date, numeric, numeric, public.activity_level, public.nutrition_goal, date
) to anon, authenticated;

-- -----------------------------------------------------------------------------
-- 2. Objetivo del usuario conectado (lee su perfil; RLS solo deja ver el suyo)
-- -----------------------------------------------------------------------------
create or replace function public.get_my_nutrition_targets()
returns table (
  age_years      integer,
  bmr_kcal       integer,
  tdee_kcal      integer,
  target_kcal    integer,
  protein_g      integer,
  fat_g          integer,
  carbs_g        integer,
  missing_fields text[]
)
language sql
stable
security invoker
set search_path = ''
as $$
  select t.*
  from public.profiles p
  cross join lateral public.calculate_nutrition_targets(
    p.sex, p.birth_date, p.height_cm, p.weight_kg, p.activity_level, p.goal, current_date
  ) t
  where p.id = auth.uid();
$$;

revoke execute on function public.get_my_nutrition_targets() from public, anon;
grant execute on function public.get_my_nutrition_targets() to authenticated;

-- -----------------------------------------------------------------------------
-- 3. Planes semanales
-- -----------------------------------------------------------------------------
create table public.meal_plans (
  id          uuid primary key default gen_random_uuid(),
  profile_id  uuid not null default auth.uid() references public.profiles (id) on delete cascade,
  -- Siempre un lunes.
  week_start  date not null check (extract(isodow from week_start) = 1),
  notes_es    text check (char_length(notes_es) <= 1000),
  created_at  timestamptz not null default now(),
  updated_at  timestamptz not null default now(),
  unique (profile_id, week_start)
);

comment on table public.meal_plans is 'Plan de comidas de una semana (de lunes a domingo) de un usuario.';

create trigger meal_plans_set_updated_at
  before update on public.meal_plans
  for each row execute function public.set_updated_at();

create table public.meal_plan_entries (
  id             uuid primary key default gen_random_uuid(),
  plan_id        uuid not null references public.meal_plans (id) on delete cascade,
  day_of_week    smallint not null check (day_of_week between 1 and 7),  -- 1 = lunes
  meal_type      public.meal_type not null,
  recipe_id      uuid not null references public.recipes (id) on delete cascade,
  -- Raciones que se cocinan (para la lista de la compra).
  servings       smallint not null default 1 check (servings between 1 and 24),
  -- Raciones que se come el usuario (para sus kcal y macros).
  eaten_servings numeric(3,1) not null default 1 check (eaten_servings > 0 and eaten_servings <= 10),
  position       smallint not null default 0,
  -- Seguimiento (Fase 4): marcado como comido.
  is_done        boolean not null default false,
  created_at     timestamptz not null default now()
);

create index meal_plan_entries_plan_idx   on public.meal_plan_entries (plan_id, day_of_week, meal_type, position);
create index meal_plan_entries_recipe_idx on public.meal_plan_entries (recipe_id);

alter table public.meal_plans        enable row level security;
alter table public.meal_plan_entries enable row level security;

create policy "meal_plans_own" on public.meal_plans
  for all to authenticated
  using (profile_id = (select auth.uid()))
  with check (profile_id = (select auth.uid()));

-- Solo en planes propios y con recetas que el usuario puede ver.
create policy "meal_plan_entries_own" on public.meal_plan_entries
  for all to authenticated
  using (exists (
    select 1 from public.meal_plans mp
    where mp.id = plan_id and mp.profile_id = (select auth.uid())
  ))
  with check (
    exists (
      select 1 from public.meal_plans mp
      where mp.id = plan_id and mp.profile_id = (select auth.uid())
    )
    and private.can_read_recipe(recipe_id)
  );

grant select, insert, update, delete on public.meal_plans, public.meal_plan_entries to authenticated;

-- -----------------------------------------------------------------------------
-- 4. Totales por día
-- -----------------------------------------------------------------------------
create or replace function public.get_meal_plan_day_totals(p_plan_id uuid)
returns table (
  day_of_week   smallint,
  kcal          numeric,
  protein_g     numeric,
  carbs_g       numeric,
  fat_g         numeric,
  fiber_g       numeric,
  cost_eur      numeric,  -- coste de lo que se cocina (servings)
  missing_price boolean,
  meals         integer
)
language sql
stable
security invoker
set search_path = ''
as $$
  select
    e.day_of_week,
    round(sum(r.kcal_per_serving    * e.eaten_servings), 0),
    round(sum(r.protein_per_serving * e.eaten_servings), 1),
    round(sum(r.carbs_per_serving   * e.eaten_servings), 1),
    round(sum(r.fat_per_serving     * e.eaten_servings), 1),
    round(sum(r.fiber_per_serving   * e.eaten_servings), 1),
    round(sum(coalesce(r.cost_per_serving, 0) * e.servings), 2),
    bool_or(r.cost_per_serving is null),
    count(*)::integer
  from public.meal_plan_entries e
  join public.recipes r on r.id = e.recipe_id
  where e.plan_id = p_plan_id
  group by e.day_of_week
  order by e.day_of_week;
$$;

revoke execute on function public.get_meal_plan_day_totals(uuid) from public, anon;
grant execute on function public.get_meal_plan_day_totals(uuid) to authenticated;

-- -----------------------------------------------------------------------------
-- 5. Plan automático
--
-- Para cada día y comida elige una receta publicada que:
--   * sea de ese momento del día,
--   * respete las alergias y dietas del perfil (vía search_recipes),
--   * se repita lo menos posible en la semana,
--   * tenga unas kcal cercanas al objetivo de esa comida.
-- Hay algo de azar para que cada plan sea distinto.
-- -----------------------------------------------------------------------------
create or replace function public.generate_meal_plan(
  p_week_start date,
  p_replace    boolean default false
)
returns uuid
language plpgsql
volatile
security invoker
set search_path = ''
as $$
declare
  v_uid        uuid := auth.uid();
  v_plan_id    uuid;
  v_profile    public.profiles%rowtype;
  v_target     integer;
  v_meals      public.meal_type[];
  v_share      numeric;
  v_share_sum  numeric;
  v_meal       public.meal_type;
  v_day        smallint;
  v_recipe_id  uuid;
  v_meal_kcal  numeric;
  v_used       jsonb := '{}'::jsonb;
begin
  if v_uid is null then
    raise exception 'Tienes que iniciar sesión para crear un plan' using errcode = '42501';
  end if;
  if extract(isodow from p_week_start) <> 1 then
    raise exception 'La semana tiene que empezar en lunes' using errcode = '22023';
  end if;

  select * into v_profile from public.profiles where id = v_uid;
  select t.target_kcal into v_target from public.get_my_nutrition_targets() t;

  v_meals := case
    when v_profile.meals_per_day <= 2 then array['lunch', 'dinner']::public.meal_type[]
    when v_profile.meals_per_day = 3  then array['breakfast', 'lunch', 'dinner']::public.meal_type[]
    else array['breakfast', 'lunch', 'snack', 'dinner']::public.meal_type[]
  end;
  select sum(case m when 'breakfast' then 0.25 when 'lunch' then 0.35 when 'snack' then 0.10 else 0.30 end)
    into v_share_sum
  from unnest(v_meals) m;

  insert into public.meal_plans (profile_id, week_start)
  values (v_uid, p_week_start)
  on conflict (profile_id, week_start) do update set updated_at = now()
  returning id into v_plan_id;

  if p_replace then
    delete from public.meal_plan_entries where plan_id = v_plan_id;
  end if;

  for v_day in 1..7 loop
    foreach v_meal in array v_meals loop
      -- Si el hueco ya tiene receta (y no se reemplaza), se respeta.
      continue when exists (
        select 1 from public.meal_plan_entries e
        where e.plan_id = v_plan_id and e.day_of_week = v_day and e.meal_type = v_meal
      );

      v_share := case v_meal when 'breakfast' then 0.25 when 'lunch' then 0.35 when 'snack' then 0.10 else 0.30 end;
      v_meal_kcal := case when v_target is null then null else v_target * v_share / v_share_sum end;

      select s.id into v_recipe_id
      from public.search_recipes(
        p_meal_type     => v_meal,
        p_apply_profile => true,
        p_sort          => 'newest',
        p_limit         => 48
      ) s
      order by
        coalesce((v_used ->> s.id::text)::integer, 0),
        case when v_meal_kcal is null then 0
             else abs(s.kcal_per_serving - v_meal_kcal) / greatest(v_meal_kcal, 1) end
          + random() * 0.35
      limit 1;

      continue when v_recipe_id is null;

      insert into public.meal_plan_entries (plan_id, day_of_week, meal_type, recipe_id, servings, eaten_servings)
      values (v_plan_id, v_day, v_meal, v_recipe_id, coalesce(v_profile.default_servings, 1), 1);

      v_used := jsonb_set(
        v_used, array[v_recipe_id::text],
        to_jsonb(coalesce((v_used ->> v_recipe_id::text)::integer, 0) + 1)
      );
    end loop;
  end loop;

  return v_plan_id;
end;
$$;

comment on function public.generate_meal_plan is
  'Crea o completa el plan de la semana con recetas que respetan el perfil y se acercan al objetivo de kcal.';

revoke execute on function public.generate_meal_plan(date, boolean) from public, anon;
grant execute on function public.generate_meal_plan(date, boolean) to authenticated;
