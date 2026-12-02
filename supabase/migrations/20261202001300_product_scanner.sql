-- =============================================================================
-- Escáner de productos · Migración 13
--
-- Amplía packaged_products (migración 8) con los datos que trae Open Food Facts
-- (Nutri-Score, NOVA, aditivos, categorías) y la puntuación Realfood calculada
-- en la app. Añade el catálogo de aditivos con su nivel de riesgo y la función
-- record_product_scan(), que guarda en caché el producto y apunta el escaneo en
-- el historial del usuario.
--
-- Sin borrados: se puede aplicar tal cual desde el MCP de Supabase.
-- =============================================================================

-- 1. Nivel de riesgo de un aditivo --------------------------------------------
do $$
begin
  if not exists (select 1 from pg_type where typname = 'additive_risk' and typnamespace = 'public'::regnamespace) then
    create type public.additive_risk as enum ('none', 'low', 'moderate', 'high');
  end if;
end $$;

-- 2. Catálogo de aditivos -----------------------------------------------------
create table if not exists public.food_additives (
  code       text primary key check (code ~ '^e[0-9]{3,4}[a-z]?$'),  -- 'e330', 'e150d'
  name_es    text not null,
  risk       public.additive_risk not null default 'low',
  note_es    text,
  updated_at timestamptz not null default now()
);

alter table public.food_additives enable row level security;

do $$
begin
  if not exists (select 1 from pg_policies where schemaname = 'public' and tablename = 'food_additives' and policyname = 'food_additives_select_all') then
    create policy "food_additives_select_all" on public.food_additives
      for select to anon, authenticated using (true);
  end if;
  if not exists (select 1 from pg_policies where schemaname = 'public' and tablename = 'food_additives' and policyname = 'food_additives_insert_editors') then
    create policy "food_additives_insert_editors" on public.food_additives
      for insert to authenticated with check ((select private.is_editor()));
  end if;
  if not exists (select 1 from pg_policies where schemaname = 'public' and tablename = 'food_additives' and policyname = 'food_additives_update_editors') then
    create policy "food_additives_update_editors" on public.food_additives
      for update to authenticated
      using ((select private.is_editor())) with check ((select private.is_editor()));
  end if;
end $$;

-- 3. Más datos en packaged_products --------------------------------------------
alter table public.packaged_products
  add column if not exists quantity          text,
  add column if not exists nutriscore_grade  text check (nutriscore_grade in ('a', 'b', 'c', 'd', 'e')),
  add column if not exists nova_group        smallint check (nova_group between 1 and 4),
  add column if not exists additive_codes    text[] not null default '{}',
  add column if not exists categories_tags   text[] not null default '{}',
  add column if not exists realfood_score    smallint check (realfood_score between 0 and 100),
  add column if not exists off_fetched_at    timestamptz;

create index if not exists product_scans_profile_product_idx
  on public.product_scans (profile_id, product_id, scanned_at desc);

-- 4. Guardar producto + historial ----------------------------------------------
-- La ficha la calcula la app con los datos de Open Food Facts. Esta función
-- solo cachea un resumen y apunta el escaneo del usuario con sesión iniciada.
-- No pisa productos creados o revisados por un editor, y no repite el mismo
-- escaneo si el usuario ya lo abrió en los últimos 10 minutos.
create or replace function public.record_product_scan(
  p_barcode          text,
  p_name_es          text,
  p_brand            text,
  p_image_url        text,
  p_quantity         text,
  p_ingredients_text text,
  p_processing_level public.processing_level,
  p_reason_es        text,
  p_nutriscore_grade text,
  p_nova_group       smallint,
  p_additive_codes   text[],
  p_categories_tags  text[],
  p_realfood_score   smallint,
  p_kcal_100g        numeric,
  p_protein_100g     numeric,
  p_fat_100g         numeric,
  p_sat_fat_100g     numeric,
  p_carbs_100g       numeric,
  p_sugar_100g       numeric,
  p_fiber_100g       numeric,
  p_salt_100g        numeric
)
returns uuid
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_user    uuid := auth.uid();
  v_product uuid;
begin
  if v_user is null then
    raise exception 'Necesitas iniciar sesión' using errcode = '42501';
  end if;
  if p_barcode is null or p_barcode !~ '^[0-9]{8,14}$' then
    raise exception 'Código de barras no válido' using errcode = '22023';
  end if;
  if p_image_url is not null and p_image_url !~ '^https://images\.openfoodfacts\.org/' then
    p_image_url := null;
  end if;

  insert into public.packaged_products as pp (
    barcode, name_es, brand, image_path, quantity, ingredients_text,
    processing_level, classification_reason_es, nutriscore_grade, nova_group,
    additive_codes, categories_tags, realfood_score,
    kcal_100g, protein_100g, fat_100g, sat_fat_100g, carbs_100g, sugar_100g, fiber_100g, salt_100g,
    source, off_fetched_at
  ) values (
    p_barcode, left(coalesce(nullif(trim(p_name_es), ''), 'Producto sin nombre'), 200),
    left(p_brand, 120), p_image_url, left(p_quantity, 60), left(p_ingredients_text, 4000),
    p_processing_level, left(p_reason_es, 300), p_nutriscore_grade, p_nova_group,
    coalesce(p_additive_codes[1:60], '{}'), coalesce(p_categories_tags[1:60], '{}'), p_realfood_score,
    least(p_kcal_100g, 900), least(p_protein_100g, 100), least(p_fat_100g, 100), least(p_sat_fat_100g, 100),
    least(p_carbs_100g, 100), least(p_sugar_100g, 100), least(p_fiber_100g, 100), least(p_salt_100g, 100),
    'open_food_facts', now()
  )
  on conflict (barcode) do update set
    name_es                  = excluded.name_es,
    brand                    = excluded.brand,
    image_path               = excluded.image_path,
    quantity                 = excluded.quantity,
    ingredients_text         = excluded.ingredients_text,
    processing_level         = excluded.processing_level,
    classification_reason_es = excluded.classification_reason_es,
    nutriscore_grade         = excluded.nutriscore_grade,
    nova_group               = excluded.nova_group,
    additive_codes           = excluded.additive_codes,
    categories_tags          = excluded.categories_tags,
    realfood_score           = excluded.realfood_score,
    kcal_100g                = excluded.kcal_100g,
    protein_100g             = excluded.protein_100g,
    fat_100g                 = excluded.fat_100g,
    sat_fat_100g             = excluded.sat_fat_100g,
    carbs_100g               = excluded.carbs_100g,
    sugar_100g               = excluded.sugar_100g,
    fiber_100g               = excluded.fiber_100g,
    salt_100g                = excluded.salt_100g,
    off_fetched_at           = now()
  where pp.source = 'open_food_facts' and pp.reviewed_at is null;

  select id into v_product from public.packaged_products where barcode = p_barcode;

  if not exists (
    select 1 from public.product_scans
    where profile_id = v_user and product_id = v_product
      and scanned_at > now() - interval '10 minutes'
  ) then
    insert into public.product_scans (profile_id, product_id) values (v_user, v_product);
  end if;

  return v_product;
end;
$$;

revoke all on function public.record_product_scan(
  text, text, text, text, text, text, public.processing_level, text, text, smallint,
  text[], text[], smallint, numeric, numeric, numeric, numeric, numeric, numeric, numeric, numeric
) from public, anon;
grant execute on function public.record_product_scan(
  text, text, text, text, text, text, public.processing_level, text, text, smallint,
  text[], text[], smallint, numeric, numeric, numeric, numeric, numeric, numeric, numeric, numeric
) to authenticated;

-- 5. Aditivos frecuentes ----------------------------------------------------------
-- Valoración propia y prudente: 'high' para los prohibidos o con advertencia
-- obligatoria en la UE y los que pueden formar compuestos cancerígenos;
-- 'moderate' para los que conviene limitar; 'low'/'none' para el resto.
insert into public.food_additives (code, name_es, risk, note_es) values
  ('e100',  'Curcumina', 'none', 'Colorante natural de la cúrcuma.'),
  ('e101',  'Riboflavina', 'none', 'Vitamina B2 usada como colorante.'),
  ('e102',  'Tartracina', 'high', 'Colorante azoico. En la UE debe advertir que puede afectar a la actividad y la atención de los niños.'),
  ('e104',  'Amarillo de quinoleína', 'high', 'En la UE debe advertir que puede afectar a la actividad y la atención de los niños.'),
  ('e110',  'Amarillo ocaso FCF', 'high', 'Colorante azoico. En la UE debe advertir que puede afectar a la actividad y la atención de los niños.'),
  ('e120',  'Carmín (cochinilla)', 'moderate', 'Colorante de origen animal que puede causar reacciones alérgicas.'),
  ('e122',  'Azorrubina', 'high', 'Colorante azoico. En la UE debe advertir que puede afectar a la actividad y la atención de los niños.'),
  ('e124',  'Rojo cochinilla A (Ponceau 4R)', 'high', 'Colorante azoico. En la UE debe advertir que puede afectar a la actividad y la atención de los niños.'),
  ('e127',  'Eritrosina', 'moderate', 'Colorante sintético con uso muy restringido.'),
  ('e129',  'Rojo allura AC', 'high', 'Colorante azoico. En la UE debe advertir que puede afectar a la actividad y la atención de los niños.'),
  ('e131',  'Azul patente V', 'moderate', 'Colorante sintético.'),
  ('e133',  'Azul brillante FCF', 'low', 'Colorante sintético.'),
  ('e140',  'Clorofilas', 'none', 'Colorante natural.'),
  ('e141',  'Complejos cúpricos de clorofilas', 'low', 'Colorante derivado de la clorofila.'),
  ('e150a', 'Caramelo natural', 'none', 'Azúcar caramelizado.'),
  ('e150c', 'Caramelo amónico', 'moderate', 'Puede contener 4-MEI, un subproducto que conviene limitar.'),
  ('e150d', 'Caramelo de sulfito amónico', 'moderate', 'Típico de refrescos de cola. Puede contener 4-MEI.'),
  ('e160a', 'Carotenos', 'none', 'Colorante natural (provitamina A).'),
  ('e160c', 'Extracto de pimentón', 'none', 'Colorante natural.'),
  ('e162',  'Rojo de remolacha', 'none', 'Colorante natural.'),
  ('e163',  'Antocianinas', 'none', 'Colorante natural de frutas y verduras.'),
  ('e170',  'Carbonato cálcico', 'none', 'Mineral.'),
  ('e171',  'Dióxido de titanio', 'high', 'Prohibido como aditivo alimentario en la UE desde 2022.'),
  ('e173',  'Aluminio', 'high', 'Colorante metálico; conviene evitarlo.'),
  ('e200',  'Ácido sórbico', 'low', 'Conservante.'),
  ('e202',  'Sorbato potásico', 'low', 'Conservante habitual y bien tolerado.'),
  ('e210',  'Ácido benzoico', 'moderate', 'Conservante. Puede formar benceno junto a la vitamina C.'),
  ('e211',  'Benzoato sódico', 'moderate', 'Conservante. Puede formar benceno junto a la vitamina C.'),
  ('e220',  'Dióxido de azufre', 'moderate', 'Sulfito: alérgeno de declaración obligatoria.'),
  ('e221',  'Sulfito sódico', 'moderate', 'Sulfito: alérgeno de declaración obligatoria.'),
  ('e223',  'Metabisulfito sódico', 'moderate', 'Sulfito: alérgeno de declaración obligatoria.'),
  ('e224',  'Metabisulfito potásico', 'moderate', 'Sulfito: alérgeno de declaración obligatoria.'),
  ('e249',  'Nitrito potásico', 'high', 'Conservante de embutidos. Puede formar nitrosaminas.'),
  ('e250',  'Nitrito sódico', 'high', 'Conservante de embutidos. Puede formar nitrosaminas.'),
  ('e251',  'Nitrato sódico', 'high', 'Se transforma en nitrito. Puede formar nitrosaminas.'),
  ('e252',  'Nitrato potásico', 'high', 'Se transforma en nitrito. Puede formar nitrosaminas.'),
  ('e260',  'Ácido acético', 'none', 'Vinagre.'),
  ('e270',  'Ácido láctico', 'none', 'Ácido de fermentación.'),
  ('e282',  'Propionato cálcico', 'low', 'Conservante del pan de molde.'),
  ('e290',  'Dióxido de carbono', 'none', 'Gas de las bebidas con burbujas.'),
  ('e296',  'Ácido málico', 'none', 'Ácido presente en la fruta.'),
  ('e300',  'Ácido ascórbico', 'none', 'Vitamina C.'),
  ('e301',  'Ascorbato sódico', 'none', 'Forma de la vitamina C.'),
  ('e306',  'Extracto rico en tocoferoles', 'none', 'Vitamina E.'),
  ('e307',  'Alfa-tocoferol', 'none', 'Vitamina E.'),
  ('e310',  'Galato de propilo', 'moderate', 'Antioxidante sintético.'),
  ('e319',  'TBHQ', 'high', 'Antioxidante sintético; conviene evitarlo.'),
  ('e320',  'BHA (butilhidroxianisol)', 'high', 'Antioxidante sintético clasificado como posible cancerígeno.'),
  ('e321',  'BHT (butilhidroxitolueno)', 'moderate', 'Antioxidante sintético.'),
  ('e322',  'Lecitinas', 'none', 'Emulgente, normalmente de soja o girasol.'),
  ('e325',  'Lactato sódico', 'none', 'Sal del ácido láctico.'),
  ('e330',  'Ácido cítrico', 'none', 'Ácido presente en los cítricos.'),
  ('e331',  'Citratos de sodio', 'none', 'Sales del ácido cítrico.'),
  ('e332',  'Citratos de potasio', 'none', 'Sales del ácido cítrico.'),
  ('e333',  'Citratos de calcio', 'none', 'Sales del ácido cítrico.'),
  ('e334',  'Ácido tartárico', 'none', 'Ácido de la uva.'),
  ('e338',  'Ácido fosfórico', 'moderate', 'Típico de refrescos de cola. Fosfato añadido.'),
  ('e339',  'Fosfatos de sodio', 'moderate', 'Fosfato añadido; conviene limitar su consumo.'),
  ('e340',  'Fosfatos de potasio', 'moderate', 'Fosfato añadido; conviene limitar su consumo.'),
  ('e341',  'Fosfatos de calcio', 'low', 'Fosfato añadido.'),
  ('e385',  'EDTA cálcico disódico', 'moderate', 'Secuestrante sintético.'),
  ('e392',  'Extracto de romero', 'none', 'Antioxidante natural.'),
  ('e400',  'Ácido algínico', 'none', 'Espesante de algas.'),
  ('e401',  'Alginato sódico', 'none', 'Espesante de algas.'),
  ('e406',  'Agar-agar', 'none', 'Gelificante de algas.'),
  ('e407',  'Carragenanos', 'moderate', 'Espesante de algas; posible efecto irritante intestinal.'),
  ('e410',  'Goma garrofín', 'none', 'Espesante de la semilla de algarroba.'),
  ('e412',  'Goma guar', 'none', 'Espesante vegetal.'),
  ('e414',  'Goma arábiga', 'none', 'Espesante vegetal.'),
  ('e415',  'Goma xantana', 'low', 'Espesante de fermentación.'),
  ('e420',  'Sorbitol', 'low', 'Edulcorante poliol; en exceso, efecto laxante.'),
  ('e422',  'Glicerol', 'low', 'Humectante.'),
  ('e433',  'Polisorbato 80', 'moderate', 'Emulgente sintético; posible efecto sobre la microbiota.'),
  ('e440',  'Pectinas', 'none', 'Gelificante de la fruta.'),
  ('e450',  'Difosfatos', 'moderate', 'Fosfato añadido; conviene limitar su consumo.'),
  ('e451',  'Trifosfatos', 'moderate', 'Fosfato añadido; conviene limitar su consumo.'),
  ('e452',  'Polifosfatos', 'moderate', 'Fosfato añadido; conviene limitar su consumo.'),
  ('e460',  'Celulosa', 'none', 'Fibra vegetal.'),
  ('e466',  'Carboximetilcelulosa', 'moderate', 'Emulgente sintético; posible efecto sobre la microbiota.'),
  ('e471',  'Mono- y diglicéridos de ácidos grasos', 'moderate', 'Emulgente típico de ultraprocesados.'),
  ('e472e', 'Ésteres DATEM', 'low', 'Emulgente de panadería industrial.'),
  ('e476',  'Polirricinoleato de poliglicerol', 'low', 'Emulgente del chocolate industrial.'),
  ('e481',  'Estearoil-2-lactilato sódico', 'low', 'Emulgente de panadería industrial.'),
  ('e500',  'Carbonatos de sodio', 'none', 'Bicarbonato y gasificantes.'),
  ('e501',  'Carbonatos de potasio', 'none', 'Gasificante.'),
  ('e503',  'Carbonatos de amonio', 'low', 'Gasificante de galletas.'),
  ('e509',  'Cloruro cálcico', 'none', 'Mineral.'),
  ('e516',  'Sulfato cálcico', 'none', 'Mineral; se usa para cuajar el tofu.'),
  ('e621',  'Glutamato monosódico', 'moderate', 'Potenciador del sabor típico de ultraprocesados.'),
  ('e627',  'Guanilato disódico', 'low', 'Potenciador del sabor.'),
  ('e631',  'Inosinato disódico', 'low', 'Potenciador del sabor.'),
  ('e635',  'Ribonucleótidos disódicos', 'low', 'Potenciador del sabor.'),
  ('e900',  'Dimetilpolisiloxano', 'low', 'Antiespumante.'),
  ('e903',  'Cera de carnauba', 'none', 'Agente de recubrimiento vegetal.'),
  ('e950',  'Acesulfamo K', 'moderate', 'Edulcorante artificial.'),
  ('e951',  'Aspartamo', 'moderate', 'Edulcorante artificial clasificado como posible cancerígeno (grupo 2B).'),
  ('e952',  'Ciclamato', 'moderate', 'Edulcorante artificial.'),
  ('e954',  'Sacarina', 'moderate', 'Edulcorante artificial.'),
  ('e955',  'Sucralosa', 'moderate', 'Edulcorante artificial.'),
  ('e960',  'Glucósidos de esteviol', 'low', 'Edulcorante derivado de la stevia.'),
  ('e965',  'Maltitol', 'low', 'Edulcorante poliol; en exceso, efecto laxante.'),
  ('e967',  'Xilitol', 'low', 'Edulcorante poliol.'),
  ('e968',  'Eritritol', 'low', 'Edulcorante poliol.'),
  ('e1422', 'Almidón modificado (adipato de dialmidón acetilado)', 'low', 'Almidón modificado, típico de ultraprocesados.'),
  ('e1442', 'Fosfato de dialmidón hidroxipropilado', 'low', 'Almidón modificado, típico de ultraprocesados.'),
  ('e1520', 'Propilenglicol', 'low', 'Disolvente y humectante.')
on conflict (code) do nothing;
