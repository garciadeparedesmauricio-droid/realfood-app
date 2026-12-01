-- =============================================================================
-- Fase 1 · Migración 8: productos envasados (base del escáner de código de barras)
--
-- Cada producto del súper se clasifica en verde / amarillo / rojo según su
-- lista de ingredientes. Los datos pueden venir de Open Food Facts y se cachean
-- aquí. El escáner y la lógica de clasificación llegarán en una fase posterior.
-- =============================================================================

create table public.packaged_products (
  id                 uuid primary key default gen_random_uuid(),
  barcode            text not null unique check (barcode ~ '^[0-9]{8,14}$'),
  name_es            text not null,
  brand              text,
  image_path         text,
  ingredients_text   text,     -- lista de ingredientes tal cual aparece en la etiqueta
  processing_level   public.processing_level,           -- null = pendiente de clasificar
  classification_reason_es text,                        -- "Contiene azúcar añadido y aceite de palma"
  aisle              public.supermarket_aisle not null default 'other',

  kcal_100g          numeric(6,1) check (kcal_100g between 0 and 900),
  protein_100g       numeric(5,2) check (protein_100g between 0 and 100),
  fat_100g           numeric(5,2) check (fat_100g between 0 and 100),
  sat_fat_100g       numeric(5,2) check (sat_fat_100g between 0 and 100),
  carbs_100g         numeric(5,2) check (carbs_100g between 0 and 100),
  sugar_100g         numeric(5,2) check (sugar_100g between 0 and 100),
  fiber_100g         numeric(5,2) check (fiber_100g between 0 and 100),
  salt_100g          numeric(5,2) check (salt_100g between 0 and 100),

  -- Ingrediente genérico equivalente, para usarlo en recetas y la lista de la compra.
  ingredient_id      uuid references public.ingredients (id) on delete set null,
  source             text not null default 'manual',    -- manual, open_food_facts
  reviewed_at        timestamptz,                       -- revisado por un editor
  created_at         timestamptz not null default now(),
  updated_at         timestamptz not null default now()
);

create index packaged_products_name_trgm_idx on public.packaged_products using gin (name_es extensions.gin_trgm_ops);
create index packaged_products_level_idx     on public.packaged_products (processing_level);
create index packaged_products_ingredient_idx on public.packaged_products (ingredient_id);

create trigger packaged_products_set_updated_at
  before update on public.packaged_products
  for each row execute function public.set_updated_at();

create table public.packaged_product_allergens (
  product_id    uuid not null references public.packaged_products (id) on delete cascade,
  allergen_code text not null references public.allergens (code) on delete cascade,
  primary key (product_id, allergen_code)
);
create index packaged_product_allergens_allergen_idx on public.packaged_product_allergens (allergen_code);

-- Historial de escaneos del usuario ("lo que he escaneado").
create table public.product_scans (
  id         bigint generated always as identity primary key,
  profile_id uuid not null references public.profiles (id) on delete cascade,
  product_id uuid not null references public.packaged_products (id) on delete cascade,
  scanned_at timestamptz not null default now()
);
create index product_scans_profile_idx on public.product_scans (profile_id, scanned_at desc);
create index product_scans_product_idx on public.product_scans (product_id);

alter table public.packaged_products          enable row level security;
alter table public.packaged_product_allergens enable row level security;
alter table public.product_scans              enable row level security;

create policy "packaged_products_select_all" on public.packaged_products
  for select to anon, authenticated using (true);
create policy "packaged_products_write_editors" on public.packaged_products
  for all to authenticated
  using ((select public.is_editor())) with check ((select public.is_editor()));

create policy "packaged_product_allergens_select_all" on public.packaged_product_allergens
  for select to anon, authenticated using (true);
create policy "packaged_product_allergens_write_editors" on public.packaged_product_allergens
  for all to authenticated
  using ((select public.is_editor())) with check ((select public.is_editor()));

-- Los productos nuevos los crea una Edge Function con service_role tras
-- consultar Open Food Facts; el usuario solo guarda su historial.
create policy "product_scans_own" on public.product_scans
  for all to authenticated
  using (profile_id = (select auth.uid()))
  with check (profile_id = (select auth.uid()));
