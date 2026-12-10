-- =============================================================================
-- Recetas por región (comunidad autónoma)
--
-- Tabla de regiones y columna recipes.region_code para poder filtrar las
-- recetas tradicionales "de la abuela" por comunidad. Solo las recetas oficiales
-- llevan región: los usuarios no pueden escribir esta columna (no se les da
-- permiso de columna en insert/update, ver migración 6).
-- Idempotente y sin DROP ni DELETE.
-- =============================================================================

create table if not exists public.regions (
  code       text primary key check (code ~ '^[a-z0-9-]+$'),
  name_es    text not null,
  sort_order smallint not null default 0
);

comment on table public.regions is 'Comunidades y ciudades autónomas para etiquetar recetas tradicionales.';

insert into public.regions (code, name_es, sort_order) values
  ('andalucia',            'Andalucía',            1),
  ('aragon',               'Aragón',               2),
  ('asturias',             'Asturias',             3),
  ('baleares',             'Islas Baleares',       4),
  ('canarias',             'Canarias',             5),
  ('cantabria',            'Cantabria',            6),
  ('castilla-la-mancha',   'Castilla-La Mancha',   7),
  ('castilla-y-leon',      'Castilla y León',      8),
  ('cataluna',             'Cataluña',             9),
  ('comunidad-valenciana', 'Comunidad Valenciana', 10),
  ('extremadura',          'Extremadura',          11),
  ('galicia',              'Galicia',              12),
  ('madrid',               'Comunidad de Madrid',  13),
  ('murcia',               'Región de Murcia',     14),
  ('navarra',              'Navarra',              15),
  ('pais-vasco',           'País Vasco',           16),
  ('la-rioja',             'La Rioja',             17),
  ('ceuta',                'Ceuta',                18),
  ('melilla',              'Melilla',              19)
on conflict (code) do nothing;

alter table public.regions enable row level security;

do $$
begin
  if not exists (
    select 1 from pg_policies
    where schemaname = 'public' and tablename = 'regions' and policyname = 'regions_select_all'
  ) then
    create policy "regions_select_all" on public.regions
      for select to anon, authenticated using (true);
  end if;
end;
$$;

alter table public.recipes
  add column if not exists region_code text references public.regions (code);

comment on column public.recipes.region_code is 'Comunidad autónoma de la receta tradicional (null si no es un plato regional).';

create index if not exists recipes_region_code_idx
  on public.recipes (region_code)
  where region_code is not null;
