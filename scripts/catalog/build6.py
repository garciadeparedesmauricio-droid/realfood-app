"""Lote 6: recetas con gulas.

Uso: python3 build6.py  → escribe out/catalog_6_gulas.sql y out/manifest_6.json.
Añade las gulas (surimi, ultraprocesado) y la guindilla seca como ingredientes.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from build3 import q  # noqa: E402
from build4 import OUT, write  # noqa: E402
from fam_gulas import all_gulas  # noqa: E402

R, U, P, F, PA = 'real_food', 'ultra_processed', 'produce', 'frozen', 'pantry'
# name, level, aisle, kcal, prot, fat, sat, carbs, sugar, fiber, salt, unit_g, density, default_unit, price/kg, vegan, vegetarian, notes, source, allergens
ING6 = [
    ('Gulas', U, F, 100, 11, 2.5, 0.5, 8, 2, 0, 1.8, None, 1, 'g', 14.0, False, False,
     'Surimi de pescado con forma de angula. Ultraprocesado: lleva almidón, aceites, aromas y aditivos.', 'Etiquetado comercial', ['fish', 'eggs', 'gluten']),
    ('Guindilla seca', R, PA, 318, 12, 17, 3.3, 57, 10, 27, 0.08, 1, 1, 'unit', 25.0, True, True, None, 'USDA', []),
]


def ingredients_sql():
    rows, al = [], []
    for i in ING6:
        name, lvl, aisle, kcal, p, f, sf, c, su, fi, sa, uw, de, du, pr, vg, vt, notes, src, a = i
        assert sf <= f and su <= c, name
        rows.append('  (' + ', '.join(q(x) for x in (name, lvl, aisle, kcal, p, f, sf, c, su, fi, sa, uw, de, du, pr, vg, vt, notes, src)) + ')')
    return ['-- Catálogo 6: ingredientes nuevos (idempotente).',
            'insert into public.ingredients\n  (name_es, processing_level, aisle, kcal_100g, protein_100g, fat_100g, sat_fat_100g, carbs_100g, sugar_100g, fiber_100g, salt_100g,\n   unit_weight_g, density_g_ml, default_unit, price_per_kg, is_vegan, is_vegetarian, notes_es, source)\nvalues\n'
            + ',\n'.join(rows) + '\non conflict do nothing;\n',
            "insert into public.ingredient_allergens (ingredient_id, allergen_code)\nselect i.id, v.code\nfrom (values ('fish'), ('eggs'), ('gluten')) as v(code)\njoin public.ingredients i on i.slug = 'gulas' and i.created_by is null\non conflict do nothing;\n",
            "update public.ingredients set is_mediterranean_limited = true\nwhere slug = 'gulas' and created_by is null and not is_mediterranean_limited;\n"]


def main():
    out, manifest = write(all_gulas(), 'catalog_6_gulas', 'Catálogo 6, recetas con gulas')
    open(os.path.join(OUT, 'catalog_6_gulas.sql'), 'w').write('\n'.join(ingredients_sql() + out))
    json.dump(manifest, open(os.path.join(OUT, 'manifest_6.json'), 'w'), ensure_ascii=False, indent=0)
    print(len(manifest), 'recetas', [m['slug'] for m in manifest])


if __name__ == '__main__':
    main()
