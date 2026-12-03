"""Lote 8: las carnes que faltaban (pollo con hueso, conejo, cerdo ibérico,
pato, codorniz y pintada, caza, vísceras, ternera picada y embutidos).

Uso: python3 build8.py  → escribe out/catalog_8_meat.sql y out/manifest_8.json.
Los embutidos (chorizo, morcilla, lacón) se marcan como procesado aceptable
(amarillo). Carnes rojas, caza, vísceras rojas y embutidos quedan limitados en
la dieta mediterránea.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from build3 import q  # noqa: E402
from build4 import OUT, write  # noqa: E402
from fam_meat2 import all_meat2  # noqa: E402
from kit import slug  # noqa: E402

R, A, M, PR, RF = 'real_food', 'acceptable_processed', 'meat_fish', 'produce', 'refrigerated'
# name, level, aisle, kcal, prot, fat, sat, carbs, sugar, fiber, salt, unit_g, density, default_unit, price/kg, vegan, vegetarian, notes, source, med_limited
ING8 = [
    ('Muslos de pollo', R, M, 175, 18, 11.5, 3.2, 0, 0, 0, 0.2, None, 1, 'g', 5.5, False, False, 'Con piel; peso de carne sin hueso', 'USDA', False),
    ('Alitas de pollo', R, M, 200, 18, 14, 3.9, 0, 0, 0, 0.2, None, 1, 'g', 5.0, False, False, 'Peso de carne aprovechable', 'USDA', False),
    ('Costillas de cerdo', R, M, 280, 16, 24, 8.8, 0, 0, 0, 0.2, None, 1, 'g', 8.0, False, False, 'Peso de carne aprovechable, sin hueso', 'USDA', True),
    ('Presa ibérica', R, M, 230, 18, 17.5, 5.5, 0, 0, 0, 0.15, None, 1, 'g', 22.0, False, False, 'Cerdo ibérico; grasa rica en ácido oleico', 'BEDCA', True),
    ('Secreto ibérico', R, M, 300, 15, 27, 8.5, 0, 0, 0, 0.15, None, 1, 'g', 20.0, False, False, 'Cerdo ibérico; corte con grasa infiltrada', 'BEDCA', True),
    ('Carrillada de cerdo', R, M, 190, 19, 12.5, 4.3, 0, 0, 0, 0.15, None, 1, 'g', 12.0, False, False, None, 'BEDCA', True),
    ('Codillo de cerdo', R, M, 240, 18, 18.5, 6.5, 0, 0, 0, 0.2, None, 1, 'g', 7.0, False, False, 'Peso de carne aprovechable, sin hueso', 'USDA', True),
    ('Magret de pato', R, M, 200, 19, 13.5, 4.3, 0, 0, 0, 0.18, None, 1, 'g', 22.0, False, False, 'Pechuga de pato con su piel', 'USDA', False),
    ('Muslo de pato', R, M, 210, 17, 15.5, 5.0, 0, 0, 0, 0.18, None, 1, 'g', 14.0, False, False, 'Peso de carne aprovechable, sin hueso', 'USDA', False),
    ('Codorniz', R, M, 190, 19.5, 12, 3.4, 0, 0, 0, 0.13, 100, 1, 'unit', 16.0, False, False, 'Unidad limpia, unos 100 g de carne aprovechable', 'USDA', False),
    ('Pintada troceada', R, M, 135, 21, 5.5, 1.6, 0, 0, 0, 0.2, None, 1, 'g', 13.0, False, False, 'Gallina de Guinea; peso sin hueso', 'USDA', False),
    ('Carne de ciervo', R, M, 120, 23, 2.5, 1.0, 0, 0, 0, 0.13, None, 1, 'g', 20.0, False, False, 'Venado; carne de caza muy magra', 'USDA', True),
    ('Carne de jabalí', R, M, 125, 21.5, 3.5, 1.1, 0, 0, 0, 0.15, None, 1, 'g', 16.0, False, False, 'Carne de caza para guisar', 'USDA', True),
    ('Perdiz', R, M, 210, 25, 12, 3.4, 0, 0, 0, 0.15, 250, 1, 'unit', 30.0, False, False, 'Unidad limpia, unos 250 g de carne aprovechable', 'USDA', False),
    ('Faisán', R, M, 180, 22.5, 9.5, 2.8, 0, 0, 0, 0.12, None, 1, 'g', 20.0, False, False, 'Peso de carne aprovechable, sin hueso', 'USDA', False),
    ('Hígado de ternera', R, M, 135, 20.5, 3.6, 1.2, 3.9, 0, 0, 0.18, None, 1, 'g', 8.0, False, False, 'Muy rico en hierro, vitamina A y B12', 'USDA', True),
    ('Hígados de pollo', R, M, 120, 17, 4.8, 1.6, 0.7, 0, 0, 0.18, None, 1, 'g', 5.0, False, False, 'Muy ricos en hierro, vitamina A y B12', 'USDA', False),
    ('Riñones de cordero', R, M, 100, 16, 3, 1.0, 0.8, 0, 0, 0.4, None, 1, 'g', 9.0, False, False, None, 'USDA', True),
    ('Callos de ternera', R, M, 85, 12, 3.7, 1.3, 0, 0, 0, 0.25, None, 1, 'g', 7.0, False, False, 'Limpios y precocidos', 'USDA', True),
    ('Mollejas de cordero', R, M, 145, 15, 9, 3.1, 0, 0, 0, 0.2, None, 1, 'g', 25.0, False, False, None, 'USDA', True),
    ('Chorizo curado', A, RF, 455, 24, 38, 14, 2, 1, 0, 3.7, None, 1, 'g', 14.0, False, False, 'Elige uno de pocos ingredientes: carne de cerdo, pimentón, ajo y sal', 'BEDCA', True),
    ('Morcilla', A, RF, 380, 14.5, 34, 12.5, 4, 1, 1, 1.5, None, 1, 'g', 9.0, False, False, 'De cebolla o de arroz, sin almidones añadidos', 'BEDCA', True),
    ('Lacón cocido', A, RF, 200, 20, 13, 4.5, 0.5, 0.5, 0, 2.5, None, 1, 'g', 13.0, False, False, 'Paleta de cerdo curada y cocida', 'BEDCA', True),
    ('Castañas', R, PR, 200, 2.5, 1.3, 0.3, 44, 11, 5, 0.01, None, 1, 'g', 6.0, True, True, 'Peladas y cocidas o asadas', 'USDA', False),
]


def ingredients_sql():
    rows, lim = [], []
    for i in ING8:
        name, lvl, aisle, kcal, p, f, sf, c, su, fi, sa, uw, de, du, pr, vg, vt, notes, src, ml = i
        assert sf <= f and su <= c, name
        rows.append('  (' + ', '.join(q(x) for x in (name, lvl, aisle, kcal, p, f, sf, c, su, fi, sa, uw, de, du, pr, vg, vt, notes, src)) + ')')
        if ml:
            lim.append(q(slug(name)))
    return ['-- Catálogo 8: carnes que faltaban, vísceras, embutidos y castañas (idempotente).',
            'insert into public.ingredients\n  (name_es, processing_level, aisle, kcal_100g, protein_100g, fat_100g, sat_fat_100g, carbs_100g, sugar_100g, fiber_100g, salt_100g,\n   unit_weight_g, density_g_ml, default_unit, price_per_kg, is_vegan, is_vegetarian, notes_es, source)\nvalues\n'
            + ',\n'.join(rows) + '\non conflict do nothing;\n',
            '-- Carnes rojas, caza, vísceras rojas y embutidos: limitados en la dieta mediterránea.\n'
            f"update public.ingredients set is_mediterranean_limited = true\nwhere created_by is null and not is_mediterranean_limited\n  and slug in ({', '.join(lim)});\n"]


def main():
    out, manifest = write(all_meat2(), 'catalog_8_meat', 'Catálogo 8, carnes que faltaban')
    open(os.path.join(OUT, 'catalog_8_meat.sql'), 'w').write('\n'.join(ingredients_sql() + out))
    json.dump(manifest, open(os.path.join(OUT, 'manifest_8.json'), 'w'), ensure_ascii=False, indent=0)
    print(len(manifest), 'recetas')


if __name__ == '__main__':
    main()
