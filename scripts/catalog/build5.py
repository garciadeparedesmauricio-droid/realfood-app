"""Lote 5: postres de comida real sin azúcar añadido.

Uso: python3 build5.py  → escribe out/catalog_5_desserts.sql y out/manifest_5.json.
Añade 3 ingredientes nuevos (harina de almendra, café espresso y agar agar).
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from build3 import q  # noqa: E402
from build4 import OUT, write  # noqa: E402
from fam_desserts import all_desserts  # noqa: E402

R, A, PA = 'real_food', 'acceptable_processed', 'pantry'
# name, level, aisle, kcal, prot, fat, sat, carbs, sugar, fiber, salt, unit_g, density, default_unit, price/kg, vegan, vegetarian, notes, source, allergens
ING5 = [
    ('Harina de almendra', R, PA, 571, 21.4, 50, 3.8, 21.4, 4.4, 10.7, 0, None, 1, 'g', 14.0, True, True, 'Almendra molida, sin azúcar', 'USDA', ['tree_nuts']),
    ('Café espresso', R, PA, 9, 0.1, 0.2, 0.1, 1.7, 0, 0, 0.04, None, 1, 'ml', 3.0, True, True, 'Café recién hecho, sin azúcar', 'USDA', []),
    ('Agar agar en polvo', A, PA, 306, 6.2, 0.3, 0.1, 80.9, 2.9, 7.7, 0.25, None, 1, 'tsp', 90.0, True, True, 'Gelificante de algas', 'USDA', []),
]


def ingredients_sql():
    rows = []
    for i in ING5:
        name, lvl, aisle, kcal, p, f, sf, c, su, fi, sa, uw, de, du, pr, vg, vt, notes, src, al = i
        assert sf <= f and su <= c, name
        rows.append('  (' + ', '.join(q(x) for x in (name, lvl, aisle, kcal, p, f, sf, c, su, fi, sa, uw, de, du, pr, vg, vt, notes, src)) + ')')
    sql = ['-- Catálogo 5: ingredientes nuevos para postres (idempotente).',
           'insert into public.ingredients\n  (name_es, processing_level, aisle, kcal_100g, protein_100g, fat_100g, sat_fat_100g, carbs_100g, sugar_100g, fiber_100g, salt_100g,\n   unit_weight_g, density_g_ml, default_unit, price_per_kg, is_vegan, is_vegetarian, notes_es, source)\nvalues\n'
           + ',\n'.join(rows) + '\non conflict do nothing;\n',
           "insert into public.ingredient_allergens (ingredient_id, allergen_code)\nselect i.id, 'tree_nuts'\nfrom public.ingredients i\nwhere i.slug = 'harina-de-almendra' and i.created_by is null\non conflict do nothing;\n"]
    return sql


def main():
    out, manifest = write(all_desserts(), 'catalog_5_desserts', 'Catálogo 5, postres sin azúcar añadido')
    open(os.path.join(OUT, 'catalog_5_desserts.sql'), 'w').write('\n'.join(ingredients_sql() + out))
    json.dump(manifest, open(os.path.join(OUT, 'manifest_5.json'), 'w'), ensure_ascii=False, indent=0)
    print(len(manifest), 'recetas')


if __name__ == '__main__':
    main()
