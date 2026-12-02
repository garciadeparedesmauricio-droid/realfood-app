"""Lote 4: helados, polos, sorbetes y semifríos sin azúcar añadido.

Uso: python3 build4.py  → escribe out/catalog_4_icecream.sql y out/manifest_4.json.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from build3 import q  # noqa: E402
from fam_icecream import all_icecreams  # noqa: E402
from kit import slug  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')


def write(rows, name, header):
    """Escribe out/<name>.sql y out/manifest_<name>.json para una lista de recetas."""
    seen = set()
    rrows, irows, erows, manifest = [], [], [], []
    for r in rows:
        s = slug(r['title'])
        assert s not in seen, s
        seen.add(s)
        js = json.dumps([{'step': k + 1, 'text': t, 'minutes': m} for k, (t, m) in enumerate(r['steps'])], ensure_ascii=False)
        rrows.append(f"  ({q(r['title'])}, {q(s)},\n   {q(r['desc'])},\n   {q(js)}::jsonb,\n   {q(r['tip'])}, {r['prep']}, {r['cook']}, {r['serv']}, {q(r['diff'])}, {q(r['meals'])}, 'published', true)")
        for k, (ing, qty, unit, prp, opt) in enumerate(r['ings']):
            irows.append(f"  ({q(s)}, {q(ing)}, {k + 1}, {qty}, {q(unit)}, {q(prp)}, {q(opt)})")
        for e in sorted(set(r['eq'])):
            erows.append(f"  ({q(s)}, {q(e)})")
        manifest.append({'slug': s, 'title': r['title'], 'desc': r['desc'], 'family': r['family']})
    out = [f'-- {header}: {len(rows)} recetas (idempotente).',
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
    return out, manifest


def main():
    out, manifest = write(all_icecreams(), 'catalog_4_icecream', 'Catálogo 4, helados, polos y sorbetes sin azúcar añadido')
    open(os.path.join(OUT, 'catalog_4_icecream.sql'), 'w').write('\n'.join(out))
    json.dump(manifest, open(os.path.join(OUT, 'manifest_4.json'), 'w'), ensure_ascii=False, indent=0)
    print(len(manifest), 'recetas')


if __name__ == '__main__':
    main()
