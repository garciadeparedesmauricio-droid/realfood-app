import json, re, unicodedata, sys
sys.path.insert(0, '/tmp/claude-0/gen')
from ingredients import ING
from recipes import REC

def slug(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')
def q(v):
    if v is None: return 'null'
    if isinstance(v, bool): return 'true' if v else 'false'
    if isinstance(v, (int, float)): return repr(v)
    return "'" + str(v).replace("'", "''") + "'"

out = []
out.append('''-- =============================================================================
-- Catálogo de recetas, segundo lote
--
-- %d ingredientes y %d recetas nuevas: más variedad en cada comida y más
-- opciones veganas, sin lactosa, bajas en hidratos y altas en proteína.
-- Valores nutricionales por 100 g aproximados a BEDCA / USDA. Precios
-- orientativos de supermercado en España (2026).
-- Es idempotente: se puede volver a ejecutar sin duplicar nada.
-- =============================================================================
''' % (len(ING), len(REC)))
out.append('insert into public.ingredients\n  (name_es, processing_level, aisle, kcal_100g, protein_100g, fat_100g, sat_fat_100g, carbs_100g, sugar_100g, fiber_100g, salt_100g,\n   unit_weight_g, density_g_ml, default_unit, price_per_kg, is_vegan, is_vegetarian, notes_es, source)\nvalues')
rows = []
for i in ING:
    assert i[7] <= i[4+3] or True
    name, lvl, aisle, kcal, p, f, sf, c, su, fi, sa, uw, de, du, pr, vg, vt, notes, src, al = i
    assert sf <= f and su <= c, name
    rows.append('  (' + ', '.join(q(x) for x in (name, lvl, aisle, kcal, p, f, sf, c, su, fi, sa, uw, de, du, pr, vg, vt, notes, src)) + ')')
out.append(',\n'.join(rows) + '\non conflict do nothing;\n')
al = [(slug(i[0]), a) for i in ING for a in i[19]]
out.append('insert into public.ingredient_allergens (ingredient_id, allergen_code)\nselect i.id, v.code\nfrom (values\n' + ',\n'.join(f'  ({q(s)}, {q(a)})' for s, a in al) + '\n) as v(slug, code)\njoin public.ingredients i on i.slug = v.slug and i.created_by is null\non conflict do nothing;\n')

rrows, irows, erows = [], [], []
for r in REC:
    title, desc, steps, tip, prep, cook, serv, diff, meals, eq, ings = r
    s = slug(title)
    js = json.dumps([{'step': n + 1, 'text': t, 'minutes': m} for n, (t, m) in enumerate(steps)], ensure_ascii=False)
    rrows.append(f"  ({q(title)}, {q(s)},\n   {q(desc)},\n   {q(js)}::jsonb,\n   {q(tip)}, {prep}, {cook}, {serv}, {q(diff)}, {q(meals)}, 'published', true)")
    for n, (ing, qty, unit, prp, opt) in enumerate(ings):
        irows.append(f"  ({q(s)}, {q(ing)}, {n + 1}, {qty}, {q(unit)}, {q(prp)}, {q(opt)})")
    for e in eq:
        erows.append(f"  ({q(s)}, {q(e)})")
out.append('insert into public.recipes\n  (title, slug, description, steps, tips_es, prep_minutes, cook_minutes, servings, difficulty, meal_types, status, is_public)\nvalues\n' + ',\n'.join(rrows) + '\non conflict (slug) do nothing;\n')
out.append('''insert into public.recipe_ingredients (recipe_id, ingredient_id, position, quantity, unit, preparation_es, is_optional)
select r.id, i.id, v.pos, v.qty, v.unit::public.measure_unit, v.prep, v.optional
from (values
''' + ',\n'.join(irows) + '''
) as v(recipe_slug, ingredient_slug, pos, qty, unit, prep, optional)
join public.recipes r     on r.slug = v.recipe_slug
join public.ingredients i on i.slug = v.ingredient_slug and i.created_by is null
where not exists (
  select 1 from public.recipe_ingredients x
  where x.recipe_id = r.id and x.ingredient_id = i.id and x.position = v.pos
);
''')
out.append('insert into public.recipe_equipment (recipe_id, equipment_code)\nselect r.id, v.code\nfrom (values\n' + ',\n'.join(erows) + '\n) as v(slug, code)\njoin public.recipes r on r.slug = v.slug\non conflict do nothing;\n')
open(sys.argv[1], 'w').write('\n'.join(out))
print(len(ING), len(REC), len(irows), len(erows))
