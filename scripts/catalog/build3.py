"""Genera el catálogo grande (lote 3) en ficheros SQL de unas 250 recetas.

Uso: python3 build3.py   → escribe out/catalog_3_ingredients.sql, out/catalog_3_NN.sql
y out/manifest.json (slug, título y descripción para las fotos).
"""
import json
import os
import random
import sys

sys.path.insert(0, os.path.dirname(__file__))
import fam_breakfast as FB
import fam_main as FM
import fam_more as FO
from ingredients import ING as ING2
from ingredients3 import ING as ING3, MEDITERRANEAN_LIMITED
from kit import slug

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')
BATCH = 250

QUOTA = [
    (FM.fish_oven, 70), (FM.fish_grill, 70), (FM.meat, 100), (FM.wok, 90), (FM.creams, 60), (FM.stews, 60),
    (FM.salads, 100), (FM.green_salads, 50), (FM.pasta, 70), (FM.rice, 36), (FO.eggs, 70), (FO.burgers, 50),
    (FO.skewers, 30), (FO.wraps, 50), (FO.bowls, 60), (FO.stuffed, 50), (FO.curries, 40), (FO.soups, 18),
    (FB.yogurt_bowls, 60), (FB.porridge, 60), (FB.smoothies, 60), (FB.chia, 30), (FB.toasts, 50),
    (FB.pancakes, 42), (FB.snacks, 100),
]

# Ingredientes que ya existían en la base de datos antes de este lote.
BASE_INGS = set(open(os.path.join(HERE, 'base_ingredients.txt')).read().split())


def q(v):
    if v is None:
        return 'null'
    if isinstance(v, bool):
        return 'true' if v else 'false'
    if isinstance(v, (int, float)):
        return repr(v)
    return "'" + str(v).replace("'", "''") + "'"


def main():
    rng = random.Random(20261202)
    existing = set(open(os.path.join(HERE, 'existing_slugs.txt')).read().split())
    known = BASE_INGS | {slug(i[0]) for i in ING2} | {slug(i[0]) for i in ING3}
    picked = []
    for fn, n in QUOTA:
        rows = fn()
        rng.shuffle(rows)
        took = 0
        for r in rows:
            s = slug(r['title'])
            if s in existing or len(s) > 120:
                continue
            missing = [i[0] for i in r['ings'] if i[0] not in known]
            assert not missing, (r['title'], missing)
            existing.add(s)
            r['slug'] = s
            picked.append(r)
            took += 1
            if took == n:
                break
        print(f'{fn.__name__:14s} {took}')
    rng.shuffle(picked)
    print('total', len(picked))

    os.makedirs(OUT, exist_ok=True)
    # Ingredientes nuevos
    sql = ['-- Catálogo 3: ingredientes nuevos (idempotente).',
           'insert into public.ingredients\n  (name_es, processing_level, aisle, kcal_100g, protein_100g, fat_100g, sat_fat_100g, carbs_100g, sugar_100g, fiber_100g, salt_100g,\n   unit_weight_g, density_g_ml, default_unit, price_per_kg, is_vegan, is_vegetarian, notes_es, source)\nvalues']
    rows = []
    for i in ING3:
        name, lvl, aisle, kcal, p, f, sf, c, su, fi, sa, uw, de, du, pr, vg, vt, notes, src, al = i
        assert sf <= f and su <= c, name
        rows.append('  (' + ', '.join(q(x) for x in (name, lvl, aisle, kcal, p, f, sf, c, su, fi, sa, uw, de, du, pr, vg, vt, notes, src)) + ')')
    sql.append(',\n'.join(rows) + '\non conflict do nothing;\n')
    al = [(slug(i[0]), a) for i in ING3 for a in i[19]]
    sql.append('insert into public.ingredient_allergens (ingredient_id, allergen_code)\nselect i.id, v.code\nfrom (values\n' + ',\n'.join(f'  ({q(s)}, {q(a)})' for s, a in al) + '\n) as v(slug, code)\njoin public.ingredients i on i.slug = v.slug and i.created_by is null\non conflict do nothing;\n')
    sql.append('update public.ingredients set is_mediterranean_limited = true\nwhere created_by is null and not is_mediterranean_limited\n  and (slug in (' + ', '.join(q(s) for s in sorted(MEDITERRANEAN_LIMITED)) + ") or processing_level = 'ultra_processed');\n")
    open(os.path.join(OUT, 'catalog_3_ingredients.sql'), 'w').write('\n'.join(sql))

    manifest = []
    for b in range(0, len(picked), BATCH):
        chunk = picked[b:b + BATCH]
        n = b // BATCH + 1
        rrows, irows, erows = [], [], []
        for r in chunk:
            s = r['slug']
            js = json.dumps([{'step': k + 1, 'text': t, 'minutes': m} for k, (t, m) in enumerate(r['steps'])], ensure_ascii=False)
            rrows.append(f"  ({q(r['title'])}, {q(s)},\n   {q(r['desc'])},\n   {q(js)}::jsonb,\n   {q(r['tip'])}, {r['prep']}, {r['cook']}, {r['serv']}, {q(r['diff'])}, {q(r['meals'])}, 'published', true)")
            for k, (ing, qty, unit, prp, opt) in enumerate(r['ings']):
                irows.append(f"  ({q(s)}, {q(ing)}, {k + 1}, {qty}, {q(unit)}, {q(prp)}, {q(opt)})")
            for e in sorted(set(r['eq'])):
                erows.append(f"  ({q(s)}, {q(e)})")
            manifest.append({'batch': n, 'slug': s, 'title': r['title'], 'desc': r['desc'], 'family': r['family']})
        out = [f'-- Catálogo 3, lote {n}: {len(chunk)} recetas (idempotente).',
               'insert into public.recipes\n  (title, slug, description, steps, tips_es, prep_minutes, cook_minutes, servings, difficulty, meal_types, status, is_public)\nvalues\n' + ',\n'.join(rrows) + '\non conflict (slug) do nothing;\n',
               '''insert into public.recipe_ingredients (recipe_id, ingredient_id, position, quantity, unit, preparation_es, is_optional)
select r.id, i.id, v.pos, v.qty, v.unit::public.measure_unit, v.prep, v.optional
from (values
''' + ',\n'.join(irows) + '''
) as v(recipe_slug, ingredient_slug, pos, qty, unit, prep, optional)
join public.recipes r     on r.slug = v.recipe_slug
join public.ingredients i on i.slug = v.ingredient_slug and i.created_by is null
where not exists (
  select 1 from public.recipe_ingredients x
  where x.recipe_id = r.id and x.ingredient_id = i.id
);
''',
               'insert into public.recipe_equipment (recipe_id, equipment_code)\nselect r.id, v.code\nfrom (values\n' + ',\n'.join(erows) + '\n) as v(slug, code)\njoin public.recipes r on r.slug = v.slug\non conflict do nothing;\n']
        open(os.path.join(OUT, f'catalog_3_{n:02d}.sql'), 'w').write('\n'.join(out))
    json.dump(manifest, open(os.path.join(OUT, 'manifest.json'), 'w'), ensure_ascii=False, indent=0)


if __name__ == '__main__':
    main()
