"""Genera la migración de precios de ingredientes a partir de prices_2026_12.py.

Uso: python3 scripts/prices/build_prices.py <old_prices.json> > supabase/migrations/<ts>_ingredient_prices_2026_12.sql
old_prices.json: {slug: {"name": ..., "price": ...}} con los precios anteriores (solo para comentarios).
"""
import json, sys, pathlib
exec(pathlib.Path(__file__).with_name('prices_2026_12.py').read_text())
OLD = json.load(open(sys.argv[1]))
SRC = {
    'F': 'Findit, precios online de supermercados (9-10 dic 2026)',
    'O': 'Oleista/El Demócrata: AOVE marca blanca 1 l, 4,35 €/l (31 oct 2026)',
    'C': 'Junta de Castilla-La Mancha, precios medios jun 2026, ajustado con IPC INE oct 2026',
    'E': 'Estimación: precio anterior ajustado con el IPC INE oct 2026 de su subclase',
    'M': 'Estimación con precios habituales de marca blanca (dic 2026)',
}
URL = {
    'F': 'https://finditapp.es/precios/',
    'O': 'https://www.democrata.es/agricultura-alimentacion/precio-aceite-oliva-mercadona-carrefour-supermercados-octubre-2026/',
    'C': 'https://consumo.castillalamancha.es/sites/default/files/2026-07/2026-06%20Informe%20mensual.pdf',
    'E': 'https://www.mapa.gob.es/ca/dam/jcr:a7bd2934-02fe-4a9d-93fd-097b8d5b5db3/ayp_serie_ipc_informe_n%C2%BA18_octubre_2026.66c6cc50185f07b040f380522e6036a8.pdf',
    'M': '',
}
items = sorted(N.items())
lines = []
for i, (slug, (p, s)) in enumerate(items):
    comma = ',' if i < len(items) - 1 else ''
    o = OLD[slug]
    lines.append(f"    ('{slug}', {p:.2f}, '{s}'){comma}".ljust(64) + f"-- {o['name']}: {o['price']:.2f} → {p:.2f}")
src_doc = "\n".join(f"--   {k} = {v}" + (f"\n--       {URL[k]}" if URL[k] else '') for k, v in SRC.items())
src_vals = ",\n".join(f"    ('{k}', '{v}')" for k, v in SRC.items())
print(f"""-- =============================================================================
-- Precios de ingredientes actualizados a diciembre de 2026
--
-- Los precios por kilo del catálogo venían de referencias antiguas: unos se
-- habían quedado cortos (fruta, verdura, cordero, pescado) y otros largos
-- (el AOVE seguía al precio récord de 2024). Aquí se actualizan {len(items)}
-- ingredientes con precios de supermercados españoles y el IPC del INE.
-- Al cambiar price_per_kg, el trigger ingredients_after_nutrition_change
-- recalcula solo el coste por ración de todas las recetas afectadas.
--
-- Fuentes (columna price_source):
{src_doc}
--
-- Idempotente. Sin DROP ni DELETE. Solo toca ingredientes del catálogo oficial
-- (created_by is null); los privados de cada usuario no se tocan.
-- =============================================================================

alter table public.ingredients
  add column if not exists price_updated_on date,
  add column if not exists price_source     text;

comment on column public.ingredients.price_updated_on is 'Fecha de la última revisión de price_per_kg.';
comment on column public.ingredients.price_source     is 'De dónde sale price_per_kg (supermercado, informe o estimación por IPC).';

with src(code, label) as (
  values
{src_vals}
),
new_prices(slug, price_per_kg, code) as (
  values
""" + "\n".join(lines) + """
)
update public.ingredients i
set price_per_kg     = np.price_per_kg,
    price_updated_on = date '2026-12-10',
    price_source     = s.label
from new_prices np
join src s on s.code = np.code
where i.created_by is null
  and i.slug = np.slug
  and (i.price_per_kg is distinct from np.price_per_kg
       or i.price_updated_on is distinct from date '2026-12-10');

-- El resto de ingredientes oficiales se revisó y su precio sigue siendo válido.
update public.ingredients i
set price_updated_on = date '2026-12-10',
    price_source     = 'Revisado dic 2026: precio vigente'
where i.created_by is null
  and i.price_updated_on is null;""")
