-- =============================================================================
-- Fase 1 · Migración 4: recetas, ingredientes de receta, equipamiento y favoritos
-- =============================================================================

create table public.recipes (
  id               uuid primary key default gen_random_uuid(),
  -- null = receta oficial; uuid = receta creada por un usuario.
  author_id        uuid references public.profiles (id) on delete set null,
  title            text not null check (char_length(title) between 3 and 140),
  slug             text not null unique,
  description      text check (char_length(description) <= 1000),
  -- Pasos: [{ "step": 1, "text": "...", "minutes": 5 }, ...]
  steps            jsonb not null default '[]'::jsonb check (jsonb_typeof(steps) = 'array'),
  tips_es          text,
  image_path       text,  -- ruta en el bucket "recipe-images"

  prep_minutes     smallint not null default 0 check (prep_minutes between 0 and 1440),
  cook_minutes     smallint not null default 0 check (cook_minutes between 0 and 1440),
  total_minutes    smallint generated always as (prep_minutes + cook_minutes) stored,
  servings         smallint not null default 2 check (servings between 1 and 24),
  difficulty       public.recipe_difficulty not null default 'easy',
  meal_types       public.meal_type[] not null default '{}',

  status           public.recipe_status not null default 'draft',
  is_public        boolean not null default false,
  published_at     timestamptz,

  -- Valores calculados automáticamente a partir de recipe_ingredients
  -- (ver migración 5). No se editan a mano.
  kcal_per_serving     numeric(7,1) not null default 0,
  protein_per_serving  numeric(6,1) not null default 0,
  fat_per_serving      numeric(6,1) not null default 0,
  carbs_per_serving    numeric(6,1) not null default 0,
  fiber_per_serving    numeric(6,1) not null default 0,
  sugar_per_serving    numeric(6,1) not null default 0,
  cost_per_serving     numeric(7,2),          -- null si falta el precio de algún ingrediente
  processing_level     public.processing_level not null default 'real_food',
  is_vegan             boolean not null default false,
  is_vegetarian        boolean not null default false,

  search_vector    tsvector generated always as (
    setweight(to_tsvector('spanish', coalesce(title, '')), 'A') ||
    setweight(to_tsvector('spanish', coalesce(description, '')), 'B')
  ) stored,

  created_at       timestamptz not null default now(),
  updated_at       timestamptz not null default now()
);

comment on table public.recipes is 'Recetas. Los macros, el coste y la clasificación se recalculan solos al cambiar sus ingredientes.';

-- Índices para el buscador y los filtros de la Fase 2.
create index recipes_search_idx       on public.recipes using gin (search_vector);
create index recipes_title_trgm_idx   on public.recipes using gin (title extensions.gin_trgm_ops);
create index recipes_meal_types_idx   on public.recipes using gin (meal_types);
create index recipes_published_idx    on public.recipes (published_at desc) where status = 'published' and is_public;
create index recipes_author_idx       on public.recipes (author_id);
create index recipes_kcal_idx         on public.recipes (kcal_per_serving);
create index recipes_protein_idx      on public.recipes (protein_per_serving);
create index recipes_total_minutes_idx on public.recipes (total_minutes);

create or replace function public.recipes_before_write()
returns trigger
language plpgsql
set search_path = ''
as $$
declare
  base_slug text;
begin
  if new.slug is null or new.slug = '' then
    base_slug := public.slugify(new.title);
    new.slug := base_slug;
    -- Si el slug ya existe, se añade un sufijo corto.
    if exists (select 1 from public.recipes r where r.slug = new.slug and r.id <> new.id) then
      new.slug := base_slug || '-' || substr(replace(new.id::text, '-', ''), 1, 6);
    end if;
  end if;

  if new.status = 'published' and new.published_at is null then
    new.published_at := now();
  end if;
  return new;
end;
$$;

create trigger recipes_before_write
  before insert or update on public.recipes
  for each row execute function public.recipes_before_write();

create trigger recipes_set_updated_at
  before update on public.recipes
  for each row execute function public.set_updated_at();

-- -----------------------------------------------------------------------------
-- Ingredientes de cada receta
-- -----------------------------------------------------------------------------
create table public.recipe_ingredients (
  id            uuid primary key default gen_random_uuid(),
  recipe_id     uuid not null references public.recipes (id) on delete cascade,
  ingredient_id uuid not null references public.ingredients (id) on delete restrict,
  position      smallint not null default 0,
  quantity      numeric(8,2) not null check (quantity > 0),
  unit          public.measure_unit not null default 'g',
  -- Cantidad normalizada a gramos (se calcula sola, ver migración 5).
  grams         numeric(9,2) not null default 0 check (grams >= 0),
  preparation_es text,           -- "picada fina", "en dados"
  is_optional   boolean not null default false,
  created_at    timestamptz not null default now()
);

create index recipe_ingredients_recipe_idx     on public.recipe_ingredients (recipe_id, position);
create index recipe_ingredients_ingredient_idx on public.recipe_ingredients (ingredient_id);

-- Equipamiento necesario (airfryer, horno, microondas, sin cocción...).
create table public.recipe_equipment (
  recipe_id      uuid not null references public.recipes (id) on delete cascade,
  equipment_code text not null references public.kitchen_equipment (code) on delete cascade,
  primary key (recipe_id, equipment_code)
);
create index recipe_equipment_code_idx on public.recipe_equipment (equipment_code);

-- Dietas declaradas por el editor (sin gluten, keto...). Vegana y vegetariana
-- también se deducen de los ingredientes en recipes.is_vegan / is_vegetarian.
create table public.recipe_diets (
  recipe_id uuid not null references public.recipes (id) on delete cascade,
  diet_code text not null references public.diets (code) on delete cascade,
  primary key (recipe_id, diet_code)
);
create index recipe_diets_code_idx on public.recipe_diets (diet_code);

-- Recetas favoritas de cada usuario.
create table public.favorite_recipes (
  profile_id uuid not null references public.profiles (id) on delete cascade,
  recipe_id  uuid not null references public.recipes (id) on delete cascade,
  created_at timestamptz not null default now(),
  primary key (profile_id, recipe_id)
);
create index favorite_recipes_recipe_idx on public.favorite_recipes (recipe_id);

-- -----------------------------------------------------------------------------
-- Vista: alérgenos de cada receta (derivados de sus ingredientes)
-- security_invoker = respeta el RLS de quien consulta.
-- -----------------------------------------------------------------------------
create view public.recipe_allergens
with (security_invoker = true)
as
select distinct ri.recipe_id, ia.allergen_code
from public.recipe_ingredients ri
join public.ingredient_allergens ia on ia.ingredient_id = ri.ingredient_id
where not ri.is_optional;
