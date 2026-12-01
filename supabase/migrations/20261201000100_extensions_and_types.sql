-- =============================================================================
-- Fase 1 · Migración 1: extensiones, tipos enumerados y utilidades comunes
-- =============================================================================

create extension if not exists pg_trgm  with schema extensions;
create extension if not exists unaccent with schema extensions;

-- -----------------------------------------------------------------------------
-- Enumerados
-- -----------------------------------------------------------------------------

-- Clasificación tipo NOVA / RealFood. El orden importa: se usa max() para
-- obtener el peor nivel de una receta a partir de sus ingredientes.
create type public.processing_level as enum (
  'real_food',            -- verde: comida real / buen procesado
  'acceptable_processed', -- amarillo: procesado aceptable
  'ultra_processed'       -- rojo: ultraprocesado a evitar
);

create type public.user_role as enum ('user', 'editor', 'admin');

create type public.biological_sex as enum ('male', 'female');

create type public.activity_level as enum (
  'sedentary',   -- x1.2
  'light',       -- x1.375
  'moderate',    -- x1.55
  'active',      -- x1.725
  'very_active'  -- x1.9
);

create type public.nutrition_goal as enum ('fat_loss', 'maintenance', 'muscle_gain');

create type public.meal_type as enum ('breakfast', 'lunch', 'snack', 'dinner');

-- Pasillos del supermercado para agrupar la lista de la compra.
create type public.supermarket_aisle as enum (
  'produce',       -- frutería y verdulería
  'meat_fish',     -- carnicería y pescadería
  'dairy_eggs',    -- refrigerados: lácteos y huevos
  'refrigerated',  -- otros refrigerados
  'bakery',        -- panadería
  'pantry',        -- despensa (legumbres, cereales, aceites, especias)
  'frozen',        -- congelados
  'other'
);

create type public.measure_unit as enum (
  'g', 'kg', 'ml', 'l',
  'unit',  -- pieza (1 huevo, 1 tomate)
  'tbsp',  -- cucharada (15 ml)
  'tsp',   -- cucharadita (5 ml)
  'pinch'  -- pizca (~0,5 g)
);

create type public.recipe_status as enum ('draft', 'published', 'archived');

create type public.recipe_difficulty as enum ('easy', 'medium', 'hard');

-- -----------------------------------------------------------------------------
-- Utilidades
-- -----------------------------------------------------------------------------

-- Mantiene updated_at al día en cualquier tabla que lo tenga.
create or replace function public.set_updated_at()
returns trigger
language plpgsql
set search_path = ''
as $$
begin
  new.updated_at := now();
  return new;
end;
$$;

-- Slug en minúsculas, sin tildes y con guiones ("Crema de calabaza" -> "crema-de-calabaza").
create or replace function public.slugify(value text)
returns text
language sql
immutable
strict
set search_path = ''
as $$
  select trim(both '-' from regexp_replace(
    lower(extensions.unaccent('extensions.unaccent'::regdictionary, value)),
    '[^a-z0-9]+', '-', 'g'
  ));
$$;
