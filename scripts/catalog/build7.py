"""Lote 7: recetas de cordero, cabrito y ternera.

Uso: python3 build7.py  → escribe out/catalog_7_meat.sql y out/manifest_7.json.
Añade 12 cortes de carne (cordero, cabrito, ternera) y el caldo de carne casero.
La carne roja se marca como limitada en la dieta mediterránea.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from build3 import q  # noqa: E402
from build4 import OUT, write  # noqa: E402
from fam_meat import all_meat  # noqa: E402
from kit import slug  # noqa: E402

R, M, PA = 'real_food', 'meat_fish', 'pantry'
# name, level, aisle, kcal, prot, fat, sat, carbs, sugar, fiber, salt, unit_g, density, default_unit, price/kg, vegan, vegetarian, notes, source, red_meat
ING7 = [
    ('Pierna de cordero', R, M, 180, 19, 11.5, 5.0, 0, 0, 0, 0.16, None, 1, 'g', 14.0, False, False, 'Peso de carne limpia, sin hueso', 'USDA', True),
    ('Paletilla de cordero lechal', R, M, 195, 18, 13.5, 6.0, 0, 0, 0, 0.16, None, 1, 'g', 19.0, False, False, 'Peso de carne limpia, sin hueso', 'USDA', True),
    ('Chuletillas de cordero', R, M, 250, 17, 20, 9.0, 0, 0, 0, 0.16, None, 1, 'g', 17.0, False, False, 'Peso de carne limpia, sin hueso', 'USDA', True),
    ('Cordero para guisar', R, M, 205, 18, 14.5, 6.5, 0, 0, 0, 0.16, None, 1, 'g', 12.0, False, False, 'Cuello o falda troceados; peso sin hueso', 'USDA', True),
    ('Cordero picado', R, M, 230, 17.5, 17.5, 7.5, 0, 0, 0, 0.17, None, 1, 'g', 12.0, False, False, None, 'USDA', True),
    ('Cabrito troceado', R, M, 120, 20.5, 4.0, 1.3, 0, 0, 0, 0.2, None, 1, 'g', 18.0, False, False, 'Carne de cabra joven, muy magra; peso sin hueso', 'USDA', True),
    ('Carrillera de ternera', R, M, 145, 20, 7.0, 2.9, 0, 0, 0, 0.15, None, 1, 'g', 14.0, False, False, None, 'USDA', True),
    ('Morcillo de ternera', R, M, 125, 21, 4.5, 1.8, 0, 0, 0, 0.15, None, 1, 'g', 11.0, False, False, 'Jarrete; peso sin hueso', 'USDA', True),
    ('Solomillo de ternera', R, M, 150, 21, 7.0, 2.8, 0, 0, 0, 0.13, None, 1, 'g', 35.0, False, False, None, 'USDA', True),
    ('Ternera para guisar', R, M, 160, 20, 9.0, 3.6, 0, 0, 0, 0.15, None, 1, 'g', 12.0, False, False, 'Aguja o llana troceada', 'USDA', True),
    ('Entrecot de ternera', R, M, 195, 20, 12.5, 5.2, 0, 0, 0, 0.14, None, 1, 'g', 25.0, False, False, 'Lomo alto o bajo', 'USDA', True),
    ('Rabo de ternera', R, M, 220, 19, 16, 6.8, 0, 0, 0, 0.18, None, 1, 'g', 13.0, False, False, 'Peso de carne aprovechable, sin hueso', 'USDA', True),
    ('Caldo de carne casero', R, PA, 15, 2.0, 0.6, 0.2, 0.4, 0.2, 0, 0.3, None, 1, 'ml', 3.0, False, False, 'Hecho en casa con hueso y verduras, sin pastillas', 'Estimación', False),
]


def ingredients_sql():
    rows, red = [], []
    for i in ING7:
        name, lvl, aisle, kcal, p, f, sf, c, su, fi, sa, uw, de, du, pr, vg, vt, notes, src, rm = i
        assert sf <= f and su <= c, name
        rows.append('  (' + ', '.join(q(x) for x in (name, lvl, aisle, kcal, p, f, sf, c, su, fi, sa, uw, de, du, pr, vg, vt, notes, src)) + ')')
        if rm:
            red.append(q(slug(name)))
    return ['-- Catálogo 7: cortes de cordero, cabrito y ternera y caldo de carne (idempotente).',
            'insert into public.ingredients\n  (name_es, processing_level, aisle, kcal_100g, protein_100g, fat_100g, sat_fat_100g, carbs_100g, sugar_100g, fiber_100g, salt_100g,\n   unit_weight_g, density_g_ml, default_unit, price_per_kg, is_vegan, is_vegetarian, notes_es, source)\nvalues\n'
            + ',\n'.join(rows) + '\non conflict do nothing;\n',
            '-- La carne roja cuenta como limitada en la dieta mediterránea, igual que la ternera ya existente.\n'
            f"update public.ingredients set is_mediterranean_limited = true\nwhere created_by is null and not is_mediterranean_limited\n  and slug in ({', '.join(red)});\n"]


def main():
    out, manifest = write(all_meat(), 'catalog_7_meat', 'Catálogo 7, recetas de cordero, cabrito y ternera')
    open(os.path.join(OUT, 'catalog_7_meat.sql'), 'w').write('\n'.join(ingredients_sql() + out))
    json.dump(manifest, open(os.path.join(OUT, 'manifest_7.json'), 'w'), ensure_ascii=False, indent=0)
    print(len(manifest), 'recetas')


if __name__ == '__main__':
    main()
