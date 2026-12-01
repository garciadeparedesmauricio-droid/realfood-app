-- =============================================================================
-- Fase 1 · Migración 3: tablas de referencia y catálogo de alimentos
-- =============================================================================

-- -----------------------------------------------------------------------------
-- Tablas de referencia (códigos estables en inglés, etiqueta en español)
-- -----------------------------------------------------------------------------
create table public.allergens (
  code       text primary key check (code ~ '^[a-z_]+$'),
  name_es    text not null,
  sort_order smallint not null default 0
);
comment on table public.allergens is 'Los 14 alérgenos de declaración obligatoria (Reglamento UE 1169/2011).';

create table public.diets (
  code       text primary key check (code ~ '^[a-z_]+$'),
  name_es    text not null,
  sort_order smallint not null default 0
);

create table public.kitchen_equipment (
  code       text primary key check (code ~ '^[a-z_]+$'),
  name_es    text not null,
  icon       text,
  sort_order smallint not null default 0
);

-- Alergias e intolerancias del usuario.
create table public.profile_allergens (
  profile_id    uuid not null references public.profiles (id) on delete cascade,
  allergen_code text not null references public.allergens (code) on delete cascade,
  primary key (profile_id, allergen_code)
);

-- Dietas que sigue el usuario (vegetariana, sin gluten...).
create table public.profile_diets (
  profile_id uuid not null references public.profiles (id) on delete cascade,
  diet_code  text not null references public.diets (code) on delete cascade,
  primary key (profile_id, diet_code)
);

-- Equipamiento que tiene el usuario en casa.
create table public.profile_equipment (
  profile_id     uuid not null references public.profiles (id) on delete cascade,
  equipment_code text not null references public.kitchen_equipment (code) on delete cascade,
  primary key (profile_id, equipment_code)
);

-- -----------------------------------------------------------------------------
-- Ingredientes (alimentos base con valores por 100 g)
-- -----------------------------------------------------------------------------
create table public.ingredients (
  id               uuid primary key default gen_random_uuid(),
  -- null = catálogo oficial; uuid = ingrediente privado creado por un usuario.
  created_by       uuid references public.profiles (id) on delete cascade,
  name_es          text not null check (char_length(name_es) between 2 and 120),
  slug             text not null,
  processing_level public.processing_level not null default 'real_food',
  aisle            public.supermarket_aisle not null default 'other',

  -- Valores nutricionales por 100 g de porción comestible.
  kcal_100g        numeric(6,1) not null default 0 check (kcal_100g  between 0 and 900),
  protein_100g     numeric(5,2) not null default 0 check (protein_100g between 0 and 100),
  fat_100g         numeric(5,2) not null default 0 check (fat_100g     between 0 and 100),
  sat_fat_100g     numeric(5,2) not null default 0 check (sat_fat_100g between 0 and 100),
  carbs_100g       numeric(5,2) not null default 0 check (carbs_100g   between 0 and 100),
  sugar_100g       numeric(5,2) not null default 0 check (sugar_100g   between 0 and 100),
  fiber_100g       numeric(5,2) not null default 0 check (fiber_100g   between 0 and 100),
  salt_100g        numeric(5,2) not null default 0 check (salt_100g    between 0 and 100),

  -- Conversión de unidades a gramos.
  unit_weight_g    numeric(7,1) check (unit_weight_g > 0),       -- peso de 1 pieza (huevo ≈ 60 g)
  density_g_ml     numeric(5,3) not null default 1 check (density_g_ml > 0), -- AOVE ≈ 0,916
  default_unit     public.measure_unit not null default 'g',

  -- Precio orientativo para el coste por ración.
  price_per_kg     numeric(7,2) check (price_per_kg >= 0),

  is_vegan         boolean not null default false,
  is_vegetarian    boolean not null default false,
  notes_es         text,             -- p. ej. "Elegir con ≥ 90 % de cacao"
  source           text,             -- BEDCA, USDA, etiqueta...
  created_at       timestamptz not null default now(),
  updated_at       timestamptz not null default now(),

  constraint ingredients_vegan_implies_vegetarian check (not is_vegan or is_vegetarian),
  constraint ingredients_sugar_le_carbs check (sugar_100g <= carbs_100g),
  constraint ingredients_satfat_le_fat  check (sat_fat_100g <= fat_100g)
);

comment on column public.ingredients.created_by is 'null = catálogo oficial gestionado por editores.';

-- Slug único dentro del catálogo oficial y dentro de los privados de cada usuario.
create unique index ingredients_official_slug_key on public.ingredients (slug) where created_by is null;
create unique index ingredients_private_slug_key  on public.ingredients (created_by, slug) where created_by is not null;
create index ingredients_name_trgm_idx on public.ingredients using gin (name_es extensions.gin_trgm_ops);
create index ingredients_processing_level_idx on public.ingredients (processing_level);

create or replace function public.ingredients_before_write()
returns trigger
language plpgsql
set search_path = ''
as $$
begin
  if new.slug is null or new.slug = '' or (tg_op = 'UPDATE' and new.name_es <> old.name_es and new.slug = old.slug) then
    new.slug := public.slugify(new.name_es);
  end if;
  if new.is_vegan then
    new.is_vegetarian := true;
  end if;
  return new;
end;
$$;

create trigger ingredients_before_write
  before insert or update on public.ingredients
  for each row execute function public.ingredients_before_write();

create trigger ingredients_set_updated_at
  before update on public.ingredients
  for each row execute function public.set_updated_at();

-- Alérgenos que contiene cada ingrediente.
create table public.ingredient_allergens (
  ingredient_id uuid not null references public.ingredients (id) on delete cascade,
  allergen_code text not null references public.allergens (code) on delete cascade,
  primary key (ingredient_id, allergen_code)
);
create index ingredient_allergens_allergen_idx on public.ingredient_allergens (allergen_code);
