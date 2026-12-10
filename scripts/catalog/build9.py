"""Lote 9: recetas de la abuela por comunidad autónoma.

Uso: python3 build9.py  → escribe out/catalog_9_regional.sql y out/manifest_9.json.
Añade 20 ingredientes (legumbres secas, verduras de temporada, pescados,
pimientos secos, gofio, almortas...), 51 recetas (3 por comunidad) y guarda la
región de cada una en recipes.region_code. También etiqueta con su región
algunas recetas tradicionales que ya estaban en el catálogo.
Requiere la migración 20261210191000_recipe_regions.sql (tabla regions).
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from build3 import q  # noqa: E402
from build4 import OUT, write  # noqa: E402
from fam_regional import all_regional  # noqa: E402
from kit import slug  # noqa: E402

R, A, M, PR, PA = 'real_food', 'acceptable_processed', 'meat_fish', 'produce', 'pantry'
# name, level, aisle, kcal, prot, fat, sat, carbs, sugar, fiber, salt, unit_g, density, default_unit, price/kg, vegan, vegetarian, notes, source, allergens
ING9 = [
    ('Bacalao desalado', R, M, 82, 18.5, 0.7, 0.1, 0, 0, 0, 1.2, None, 1, 'g', 16.0, False, False, 'Bacalao en salazón ya desalado', 'BEDCA', ['fish']),
    ('Alubias blancas secas', R, PA, 300, 21, 1.6, 0.3, 44, 2.5, 17, 0.02, None, 1, 'g', 5.0, True, True, 'Fabes o alubia de granja; remojo de 12 horas', 'BEDCA', []),
    ('Judiones secos', R, PA, 295, 21, 1.5, 0.3, 42, 3, 19, 0.02, None, 1, 'g', 14.0, True, True, 'Judión de La Granja; remojo de 12 horas', 'BEDCA', []),
    ('Alubias rojas secas', R, PA, 300, 22, 1.2, 0.2, 45, 2, 16, 0.02, None, 1, 'g', 6.0, True, True, 'Caparrón o alubia roja; remojo de 12 horas', 'BEDCA', []),
    ('Pochas frescas', R, PR, 140, 9, 0.5, 0.1, 21, 1, 7, 0.01, None, 1, 'g', 9.0, True, True, 'Alubias blancas tiernas desgranadas; también congeladas', 'BEDCA', []),
    ('Habas secas', R, PA, 340, 26, 1.5, 0.25, 43, 5, 25, 0.03, None, 1, 'g', 4.0, True, True, 'Peladas (michirones); remojo de 24 horas', 'BEDCA', []),
    ('Borraja', R, PR, 21, 1.8, 0.7, 0.2, 1.5, 0.5, 1.5, 0.2, None, 1, 'g', 6.0, True, True, 'Tallos limpios, sin hilos', 'USDA', []),
    ('Cardo', R, PR, 17, 0.7, 0.1, 0, 2.5, 1, 1.6, 0.4, None, 1, 'g', 4.0, True, True, 'Pencas limpias, sin hilos', 'USDA', []),
    ('Berros', R, PR, 11, 2.3, 0.1, 0, 0.8, 0.2, 0.5, 0.1, None, 1, 'g', 12.0, True, True, None, 'USDA', []),
    ('Grelos', R, PR, 22, 2.6, 0.4, 0.1, 1.2, 0.4, 2.5, 0.05, None, 1, 'g', 5.0, True, True, 'Brotes tiernos del nabo', 'BEDCA', []),
    ('Ñora seca', R, PA, 280, 11, 6, 1, 30, 20, 25, 0.1, 5, 1, 'unit', 40.0, True, True, 'Pimiento rojo redondo seco; se hidrata en agua caliente', 'USDA', []),
    ('Pimiento choricero seco', R, PA, 280, 11, 6, 1, 30, 20, 25, 0.1, 8, 1, 'unit', 40.0, True, True, 'Se hidrata en agua caliente y se usa su carne', 'USDA', []),
    ('Harina de almortas', R, PA, 340, 24, 1.5, 0.2, 50, 2, 12, 0.02, None, 1, 'g', 6.0, True, True, 'Harina de guijas; tómala solo de vez en cuando', 'BEDCA', []),
    ('Bonito del norte', R, M, 138, 21, 6, 1.5, 0, 0, 0, 0.1, None, 1, 'g', 14.0, False, False, 'Fresco, en tacos o rodajas', 'BEDCA', ['fish']),
    ('Anguila', R, M, 185, 18.5, 11.7, 2.4, 0, 0, 0, 0.13, None, 1, 'g', 25.0, False, False, 'Limpia y troceada', 'USDA', ['fish']),
    ('Besugo', R, M, 100, 18, 3, 0.8, 0, 0, 0, 0.2, None, 1, 'g', 18.0, False, False, 'Peso del pescado limpio', 'BEDCA', ['fish']),
    ('Gofio', R, PA, 370, 11, 3, 0.5, 70, 1.5, 10, 0.02, None, 1, 'g', 4.0, True, True, 'Harina de cereales tostados (trigo y millo)', 'BEDCA', ['gluten']),
    ('Cogollos de lechuga', R, PR, 15, 1.3, 0.2, 0, 1.5, 1, 1.3, 0.02, 120, 1, 'unit', 5.0, True, True, 'Como los de Tudela', 'USDA', []),
    ('Aceitunas negras', A, PA, 120, 1, 11, 1.5, 3, 0, 3, 2.2, 3, 1, 'unit', 7.0, True, True, None, 'USDA', []),
    ('Almejas', R, M, 19, 3.3, 0.25, 0.05, 0.65, 0, 0, 0.2, None, 1, 'g', 15.0, False, False, 'Peso con concha; valores por peso total', 'USDA', ['molluscs']),
]

# Recetas tradicionales que ya estaban en el catálogo y se etiquetan con su región.
EXISTING = {
    'gazpacho-andaluz': 'andalucia', 'salmorejo-con-huevo': 'andalucia', 'ajoblanco-con-uvas': 'andalucia',
    'pollo-al-chilindron': 'aragon', 'cordero-al-chilindron': 'aragon',
    'arroz-con-leche-sin-azucar': 'asturias',
    'conejo-al-salmorejo-canario': 'canarias', 'secreto-iberico-con-mojo-verde-y-papas': 'canarias',
    'perdiz-estofada-a-la-toledana': 'castilla-la-mancha',
    'sopa-de-ajo-con-huevo': 'castilla-y-leon',
    'lacon-con-grelos-y-patatas': 'galicia',
    'callos-de-ternera-a-la-madrilena': 'madrid',
    'patatas-a-la-riojana': 'la-rioja',
}


def ingredients_sql():
    rows, alg = [], []
    for i in ING9:
        name, lvl, aisle, kcal, p, f, sf, c, su, fi, sa, uw, de, du, pr, vg, vt, notes, src, allergens = i
        assert sf <= f and su <= c, name
        rows.append('  (' + ', '.join(q(x) for x in (name, lvl, aisle, kcal, p, f, sf, c, su, fi, sa, uw, de, du, pr, vg, vt, notes, src)) + ')')
        alg += [f'  ({q(slug(name))}, {q(a)})' for a in allergens]
    return ['-- Catálogo 9: ingredientes de la cocina tradicional de cada región (idempotente).',
            'insert into public.ingredients\n  (name_es, processing_level, aisle, kcal_100g, protein_100g, fat_100g, sat_fat_100g, carbs_100g, sugar_100g, fiber_100g, salt_100g,\n   unit_weight_g, density_g_ml, default_unit, price_per_kg, is_vegan, is_vegetarian, notes_es, source)\nvalues\n'
            + ',\n'.join(rows) + '\non conflict do nothing;\n',
            'insert into public.ingredient_allergens (ingredient_id, allergen_code)\nselect i.id, v.code\nfrom (values\n' + ',\n'.join(alg)
            + '\n) as v(slug, code)\njoin public.ingredients i on i.slug = v.slug and i.created_by is null\non conflict do nothing;\n']


def regions_sql(recipes):
    pairs = [(slug(r['title']), r['region']) for r in recipes] + sorted(EXISTING.items())
    rows = ',\n'.join(f'  ({q(s)}, {q(g)})' for s, g in pairs)
    return ['-- Región de cada receta (las 51 nuevas y algunas tradicionales que ya estaban).',
            f'update public.recipes r set region_code = v.region\nfrom (values\n{rows}\n) as v(slug, region)\n'
            'where r.slug = v.slug and r.author_id is null and r.region_code is distinct from v.region;\n']


def main():
    recipes = all_regional()
    out, manifest = write(recipes, 'catalog_9_regional', 'Catálogo 9, recetas de la abuela por comunidad autónoma')
    by_slug = {slug(r['title']): r['region'] for r in recipes}
    for m in manifest:
        m['region'] = by_slug[m['slug']]
    open(os.path.join(OUT, 'catalog_9_regional.sql'), 'w').write('\n'.join(ingredients_sql() + out + regions_sql(recipes)))
    json.dump(manifest, open(os.path.join(OUT, 'manifest_9.json'), 'w'), ensure_ascii=False, indent=0)
    print(len(manifest), 'recetas')


if __name__ == '__main__':
    main()
