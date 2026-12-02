-- =============================================================================
-- Fase 4: lista de la compra y seguimiento
--
--   1. shopping_lists / shopping_list_items: lista de la semana, sumada por
--      ingrediente y agrupada por pasillo, más artículos añadidos a mano.
--   2. generate_shopping_list(): crea o actualiza la lista a partir del plan,
--      sin perder lo que ya está tachado ni lo añadido a mano. Los artículos
--      que ya no están en el plan quedan con grams null para que la app los quite.
--   3. body_measurements: peso (y cintura) por día.
--   4. water_logs: agua bebida por día.
--   5. get_my_daily_log(): kcal y macros planificadas y comidas, por día.
-- =============================================================================

-- -----------------------------------------------------------------------------
-- 1. Lista de la compra
-- -----------------------------------------------------------------------------
create table public.shopping_lists (
  id          uuid primary key default gen_random_uuid(),
  profile_id  uuid not null default auth.uid() references public.profiles (id) on delete cascade,
  week_start  date not null check (extract(isodow from week_start) = 1),
  created_at  timestamptz not null default now(),
  updated_at  timestamptz not null default now(),
  unique (profile_id, week_start)
);

comment on table public.shopping_lists is 'Lista de la compra de una semana (de lunes a domingo).';

create trigger shopping_lists_set_updated_at
  before update on public.shopping_lists
  for each row execute function public.set_updated_at();

create table public.shopping_list_items (
  id               uuid primary key default gen_random_uuid(),
  list_id          uuid not null references public.shopping_lists (id) on delete cascade,
  -- null en los artículos añadidos a mano que no son del catálogo.
  ingredient_id    uuid references public.ingredients (id) on delete set null,
  name_es          text not null check (char_length(name_es) between 1 and 120),
  aisle            public.supermarket_aisle not null default 'other',
  -- Total en gramos que pide el plan (null en los manuales).
  grams            numeric(10,1) check (grams >= 0),
  -- Cantidad para mostrar: piezas, ml o g. Null = "para condimentar".
  display_quantity numeric(9,1) check (display_quantity > 0),
  display_unit     public.measure_unit,
  -- Texto libre de los manuales ("2 paquetes").
  note_es          text check (char_length(note_es) <= 120),
  is_manual        boolean not null default false,
  is_checked       boolean not null default false,
  created_at       timestamptz not null default now()
);

create index shopping_list_items_list_idx on public.shopping_list_items (list_id, aisle, name_es);
create index shopping_list_items_ingredient_idx on public.shopping_list_items (ingredient_id);
-- Un ingrediente del plan aparece una sola vez por lista.
create unique index shopping_list_items_plan_key
  on public.shopping_list_items (list_id, ingredient_id)
  where not is_manual;

alter table public.shopping_lists      enable row level security;
alter table public.shopping_list_items enable row level security;

create policy "shopping_lists_own" on public.shopping_lists
  for all to authenticated
  using (profile_id = (select auth.uid()))
  with check (profile_id = (select auth.uid()));

create policy "shopping_list_items_own" on public.shopping_list_items
  for all to authenticated
  using (exists (
    select 1 from public.shopping_lists l
    where l.id = list_id and l.profile_id = (select auth.uid())
  ))
  with check (
    exists (
      select 1 from public.shopping_lists l
      where l.id = list_id and l.profile_id = (select auth.uid())
    )
    and (ingredient_id is null or private.can_read_ingredient(ingredient_id))
  );

grant select, insert, update, delete on public.shopping_lists, public.shopping_list_items to authenticated;

-- -----------------------------------------------------------------------------
-- 2. Generar la lista desde el plan
-- -----------------------------------------------------------------------------
create or replace function public.generate_shopping_list(p_week_start date)
returns uuid
language plpgsql
volatile
security invoker
set search_path = ''
as $$
declare
  v_uid     uuid := auth.uid();
  v_plan_id uuid;
  v_list_id uuid;
begin
  if v_uid is null then
    raise exception 'Tienes que iniciar sesión para crear la lista' using errcode = '42501';
  end if;
  if extract(isodow from p_week_start) <> 1 then
    raise exception 'La semana tiene que empezar en lunes' using errcode = '22023';
  end if;

  select id into v_plan_id
  from public.meal_plans
  where profile_id = v_uid and week_start = p_week_start;

  insert into public.shopping_lists (profile_id, week_start)
  values (v_uid, p_week_start)
  on conflict (profile_id, week_start) do update set updated_at = now()
  returning id into v_list_id;

  -- Se marcan todos los del plan como pendientes de recalcular (grams = null).
  -- Los que sigan en el plan recuperan sus gramos abajo; los que no, quedan
  -- con grams null y la app los quita (ver src/app/compra/actions.ts).
  update public.shopping_list_items
  set grams = null
  where list_id = v_list_id and not is_manual;

  -- Gramos totales de cada ingrediente, escalados a las raciones que se cocinan.
  with totals as (
    select
      ri.ingredient_id,
      sum(ri.grams * e.servings / greatest(r.servings, 1)) as grams,
      bool_and(ri.unit = 'pinch')                          as all_pinch
    from public.meal_plan_entries e
    join public.recipes r             on r.id = e.recipe_id
    join public.recipe_ingredients ri on ri.recipe_id = r.id and not ri.is_optional
    where e.plan_id = v_plan_id
    group by ri.ingredient_id
  )
  insert into public.shopping_list_items
    (list_id, ingredient_id, name_es, aisle, grams, display_quantity, display_unit, is_manual)
  select
    v_list_id,
    i.id,
    i.name_es,
    i.aisle,
    round(t.grams, 1),
    d.qty,
    d.unit,
    false
  from totals t
  join public.ingredients i on i.id = t.ingredient_id
  cross join lateral (
    select
      case
        -- Especias y sal: no tiene sentido una cantidad.
        when t.all_pinch or i.default_unit in ('pinch', 'tsp') then null
        when i.default_unit = 'unit' and i.unit_weight_g is not null
          then greatest(ceil(t.grams / i.unit_weight_g), 1)
        when i.default_unit in ('ml', 'l') or i.slug like 'aceite-%'
          then greatest(round(t.grams / i.density_g_ml / 10) * 10, 10)
        when t.grams >= 100 then round(t.grams / 10) * 10
        else greatest(round(t.grams / 5) * 5, 5)
      end as qty,
      case
        when t.all_pinch or i.default_unit in ('pinch', 'tsp') then null
        when i.default_unit = 'unit' and i.unit_weight_g is not null then 'unit'
        when i.default_unit in ('ml', 'l') or i.slug like 'aceite-%' then 'ml'
        else 'g'
      end::public.measure_unit as unit
  ) d
  on conflict (list_id, ingredient_id) where not is_manual
  do update set
    name_es          = excluded.name_es,
    aisle            = excluded.aisle,
    grams            = excluded.grams,
    display_quantity = excluded.display_quantity,
    display_unit     = excluded.display_unit;

  return v_list_id;
end;
$$;

comment on function public.generate_shopping_list is
  'Crea o actualiza la lista de la compra de la semana a partir del plan. Mantiene lo tachado y lo añadido a mano.';

revoke execute on function public.generate_shopping_list(date) from public, anon;
grant execute on function public.generate_shopping_list(date) to authenticated;

-- -----------------------------------------------------------------------------
-- 3. Peso y medidas
-- -----------------------------------------------------------------------------
create table public.body_measurements (
  id          uuid primary key default gen_random_uuid(),
  profile_id  uuid not null default auth.uid() references public.profiles (id) on delete cascade,
  measured_on date not null default current_date,
  weight_kg   numeric(5,1) check (weight_kg between 20 and 400),
  waist_cm    numeric(5,1) check (waist_cm between 30 and 300),
  created_at  timestamptz not null default now(),
  constraint body_measurements_has_value check (weight_kg is not null or waist_cm is not null),
  unique (profile_id, measured_on)
);

comment on table public.body_measurements is 'Registro de peso y cintura, uno por día.';

alter table public.body_measurements enable row level security;

create policy "body_measurements_own" on public.body_measurements
  for all to authenticated
  using (profile_id = (select auth.uid()))
  with check (profile_id = (select auth.uid()));

grant select, insert, update, delete on public.body_measurements to authenticated;

-- -----------------------------------------------------------------------------
-- 4. Agua
-- -----------------------------------------------------------------------------
create table public.water_logs (
  profile_id  uuid not null default auth.uid() references public.profiles (id) on delete cascade,
  log_date    date not null default current_date,
  ml          integer not null default 0 check (ml between 0 and 10000),
  updated_at  timestamptz not null default now(),
  primary key (profile_id, log_date)
);

comment on table public.water_logs is 'Agua bebida al día, en ml.';

create trigger water_logs_set_updated_at
  before update on public.water_logs
  for each row execute function public.set_updated_at();

alter table public.water_logs enable row level security;

create policy "water_logs_own" on public.water_logs
  for all to authenticated
  using (profile_id = (select auth.uid()))
  with check (profile_id = (select auth.uid()));

grant select, insert, update, delete on public.water_logs to authenticated;

-- Suma (o resta) agua del día sin pasarse de los límites.
create or replace function public.add_water(p_date date, p_ml integer)
returns integer
language plpgsql
volatile
security invoker
set search_path = ''
as $$
declare
  v_uid uuid := auth.uid();
  v_ml  integer;
begin
  if v_uid is null then
    raise exception 'Tienes que iniciar sesión' using errcode = '42501';
  end if;
  if p_ml not between -2000 and 2000 then
    raise exception 'Cantidad de agua no válida' using errcode = '22023';
  end if;

  insert into public.water_logs (profile_id, log_date, ml)
  values (v_uid, p_date, least(greatest(p_ml, 0), 10000))
  on conflict (profile_id, log_date)
  do update set ml = least(greatest(public.water_logs.ml + p_ml, 0), 10000)
  returning ml into v_ml;

  return v_ml;
end;
$$;

revoke execute on function public.add_water(date, integer) from public, anon;
grant execute on function public.add_water(date, integer) to authenticated;

-- -----------------------------------------------------------------------------
-- 5. Resumen diario: lo planificado frente a lo marcado como comido
-- -----------------------------------------------------------------------------
create or replace function public.get_my_daily_log(p_from date, p_to date)
returns table (
  day           date,
  meals_planned integer,
  meals_done    integer,
  planned_kcal  numeric,
  eaten_kcal    numeric,
  eaten_protein numeric,
  eaten_carbs   numeric,
  eaten_fat     numeric,
  water_ml      integer
)
language sql
stable
security invoker
set search_path = ''
as $$
  with days as (
    select d::date as day
    from generate_series(p_from, least(p_to, p_from + 92), interval '1 day') d
  ),
  meals as (
    select
      (mp.week_start + (e.day_of_week - 1))                                          as day,
      count(*)::integer                                                              as meals_planned,
      (count(*) filter (where e.is_done))::integer                                   as meals_done,
      round(sum(r.kcal_per_serving * e.eaten_servings), 0)                           as planned_kcal,
      round(coalesce(sum(r.kcal_per_serving    * e.eaten_servings) filter (where e.is_done), 0), 0) as eaten_kcal,
      round(coalesce(sum(r.protein_per_serving * e.eaten_servings) filter (where e.is_done), 0), 1) as eaten_protein,
      round(coalesce(sum(r.carbs_per_serving   * e.eaten_servings) filter (where e.is_done), 0), 1) as eaten_carbs,
      round(coalesce(sum(r.fat_per_serving     * e.eaten_servings) filter (where e.is_done), 0), 1) as eaten_fat
    from public.meal_plans mp
    join public.meal_plan_entries e on e.plan_id = mp.id
    join public.recipes r           on r.id = e.recipe_id
    where mp.profile_id = (select auth.uid())
      and mp.week_start between p_from - 6 and p_to
    group by 1
  )
  select
    d.day,
    coalesce(m.meals_planned, 0),
    coalesce(m.meals_done, 0),
    coalesce(m.planned_kcal, 0),
    coalesce(m.eaten_kcal, 0),
    coalesce(m.eaten_protein, 0),
    coalesce(m.eaten_carbs, 0),
    coalesce(m.eaten_fat, 0),
    coalesce(w.ml, 0)
  from days d
  left join meals m on m.day = d.day
  left join public.water_logs w on w.profile_id = (select auth.uid()) and w.log_date = d.day
  order by d.day;
$$;

comment on function public.get_my_daily_log is
  'Por día: comidas planificadas y hechas, kcal y macros comidas y agua (máximo 93 días).';

revoke execute on function public.get_my_daily_log(date, date) from public, anon;
grant execute on function public.get_my_daily_log(date, date) to authenticated;
