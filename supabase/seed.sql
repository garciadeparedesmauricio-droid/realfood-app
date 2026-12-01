-- =============================================================================
-- Datos iniciales: tablas de referencia, ingredientes base y 4 recetas de ejemplo.
-- Se ejecuta con `supabase db reset` (entorno local) o a mano en el SQL Editor.
-- Valores nutricionales orientativos por 100 g (BEDCA / USDA). Revisar antes de producción.
-- =============================================================================

insert into public.allergens (code, name_es, sort_order) values
  ('gluten',      'Gluten',                       1),
  ('crustaceans', 'Crustáceos',                   2),
  ('eggs',        'Huevo',                        3),
  ('fish',        'Pescado',                      4),
  ('peanuts',     'Cacahuetes',                   5),
  ('soy',         'Soja',                         6),
  ('milk',        'Leche y lactosa',              7),
  ('tree_nuts',   'Frutos de cáscara',            8),
  ('celery',      'Apio',                         9),
  ('mustard',     'Mostaza',                     10),
  ('sesame',      'Sésamo',                      11),
  ('sulphites',   'Sulfitos',                    12),
  ('lupin',       'Altramuces',                  13),
  ('molluscs',    'Moluscos',                    14)
on conflict (code) do update set name_es = excluded.name_es, sort_order = excluded.sort_order;

insert into public.diets (code, name_es, sort_order) values
  ('omnivore',     'Omnívora',        1),
  ('vegetarian',   'Vegetariana',     2),
  ('vegan',        'Vegana',          3),
  ('pescatarian',  'Pescetariana',    4),
  ('gluten_free',  'Sin gluten',      5),
  ('lactose_free', 'Sin lactosa',     6),
  ('low_carb',     'Baja en hidratos',7),
  ('high_protein', 'Alta en proteína',8)
on conflict (code) do update set name_es = excluded.name_es, sort_order = excluded.sort_order;

insert into public.kitchen_equipment (code, name_es, icon, sort_order) values
  ('stovetop',        'Fogón / vitro',  'flame',        1),
  ('oven',            'Horno',          'oven',         2),
  ('airfryer',        'Airfryer',       'wind',         3),
  ('microwave',       'Microondas',     'microwave',    4),
  ('blender',         'Batidora',       'blend',        5),
  ('pressure_cooker', 'Olla exprés',    'cooking-pot',  6),
  ('no_cook',         'Sin cocción',    'salad',        7)
on conflict (code) do update set name_es = excluded.name_es, icon = excluded.icon, sort_order = excluded.sort_order;

-- -----------------------------------------------------------------------------
-- Ingredientes oficiales (created_by = null)
-- -----------------------------------------------------------------------------
insert into public.ingredients
  (name_es, processing_level, aisle, kcal_100g, protein_100g, fat_100g, sat_fat_100g, carbs_100g, sugar_100g, fiber_100g, salt_100g,
   unit_weight_g, density_g_ml, default_unit, price_per_kg, is_vegan, is_vegetarian, notes_es, source)
values
  ('Huevo',                         'real_food',            'dairy_eggs', 143, 12.6,   9.5,  3.1,  0.7,  0.4,  0,    0.36, 60,   1,     'unit', 3.50,  false, true,  null, 'BEDCA'),
  ('Aceite de oliva virgen extra',  'real_food',            'pantry',     884, 0,    100,   14,    0,    0,    0,    0,    null, 0.916, 'tbsp', 9.00,  true,  true,  'Única grasa recomendada para cocinar y aliñar', 'BEDCA'),
  ('Copos de avena integral',       'real_food',            'pantry',     379, 13.2,   6.5,  1.1, 60,    1,   10,    0.01, null, 1,     'g',    2.00,  true,  true,  'Buscar avena certificada sin gluten si hay celiaquía', 'USDA'),
  ('Plátano',                       'real_food',            'produce',     89, 1.1,    0.3,  0.1, 20,   12,    2.6,  0,    120,  1,     'unit', 1.80,  true,  true,  null, 'BEDCA'),
  ('Tomate',                        'real_food',            'produce',     18, 0.9,    0.2,  0,    3.9,  2.6,  1.2,  0.01, 150,  1,     'unit', 2.20,  true,  true,  null, 'BEDCA'),
  ('Cebolla',                       'real_food',            'produce',     40, 1.1,    0.1,  0,    9.3,  4.2,  1.7,  0.01, 150,  1,     'unit', 1.50,  true,  true,  null, 'BEDCA'),
  ('Ajo',                           'real_food',            'produce',    149, 6.4,    0.5,  0.1, 33,    1,    2.1,  0.04, 5,    1,     'unit', 6.00,  true,  true,  null, 'USDA'),
  ('Calabacín',                     'real_food',            'produce',     17, 1.2,    0.3,  0.1,  3.1,  2.5,  1,    0.02, 250,  1,     'unit', 1.80,  true,  true,  null, 'BEDCA'),
  ('Pimiento rojo',                 'real_food',            'produce',     31, 1,      0.3,  0,    6,    4.2,  2.1,  0.01, 180,  1,     'unit', 2.50,  true,  true,  null, 'BEDCA'),
  ('Espinacas frescas',             'real_food',            'produce',     23, 2.9,    0.4,  0.1,  3.6,  0.4,  2.2,  0.2,  null, 1,     'g',    4.00,  true,  true,  null, 'USDA'),
  ('Limón',                         'real_food',            'produce',     29, 1.1,    0.3,  0,    9.3,  2.5,  2.8,  0,    100,  1,     'unit', 2.00,  true,  true,  null, 'USDA'),
  ('Pechuga de pollo',              'real_food',            'meat_fish',  110, 23,     1.5,  0.4,  0,    0,    0,    0.15, null, 1,     'g',    8.00,  false, false, null, 'BEDCA'),
  ('Salmón fresco',                 'real_food',            'meat_fish',  208, 20,    13,    3,    0,    0,    0,    0.15, null, 1,     'g',   15.00,  false, false, null, 'USDA'),
  ('Yogur natural sin azúcar',      'real_food',            'dairy_eggs',  61, 3.5,    3.3,  2.1,  4.7,  4.7,  0,    0.1,  125,  1.03,  'unit', 2.50,  false, true,  'Solo leche y fermentos', 'BEDCA'),
  ('Garbanzos cocidos en bote',     'acceptable_processed', 'pantry',     119, 7,      2,    0.2, 16,    0.5,  6,    0.6,  null, 1,     'g',    3.00,  true,  true,  'Escurrir y enjuagar. Elegir los que solo llevan agua y sal', 'BEDCA'),
  ('Arroz integral',                'real_food',            'pantry',     362, 7.5,    2.7,  0.5, 76,    0.9,  3.4,  0.01, null, 1,     'g',    2.20,  true,  true,  null, 'USDA'),
  ('Pan 100 % integral',            'acceptable_processed', 'bakery',     247, 13,     3.4,  0.7, 41,    4,    7,    1.1,  40,   1,     'g',    5.00,  true,  true,  'Que la harina integral sea el primer y único cereal', 'USDA'),
  ('Nueces',                        'real_food',            'pantry',     654, 15,    65,    6,   14,    2.6,  6.7,  0,    null, 1,     'g',   12.00,  true,  true,  'Naturales, sin sal ni tostar con aceites refinados', 'USDA'),
  ('Tahini',                        'real_food',            'pantry',     595, 17,    54,    7.5, 21,    0.5,  9,    0.1,  null, 1.05,  'tbsp',10.00,  true,  true,  '100 % sésamo', 'USDA'),
  ('Comino molido',                 'real_food',            'pantry',     375, 18,    22,    1.5, 44,    2.3, 10.5,  0.4,  null, 0.4,   'tsp', 30.00,  true,  true,  null, 'USDA'),
  ('Canela molida',                 'real_food',            'pantry',     247, 4,      1.2,  0.3, 81,    2.2, 53,    0.03, null, 0.5,   'tsp', 30.00,  true,  true,  null, 'USDA'),
  ('Sal',                           'real_food',            'pantry',       0, 0,      0,    0,    0,    0,    0,  100,    null, 1.2,   'pinch',0.60,  true,  true,  null, null),
  ('Galletas tipo María',           'ultra_processed',      'pantry',     436, 7,     12,    5,   73,   22,    2,    0.6,  6,    1,     'unit', 3.00,  false, true,  'Ejemplo de ultraprocesado: azúcar añadido y aceites refinados', 'Etiqueta')
on conflict do nothing;

insert into public.ingredient_allergens (ingredient_id, allergen_code)
select i.id, a.code
from (values
  ('huevo',                     'eggs'),
  ('copos-de-avena-integral',   'gluten'),
  ('salmon-fresco',             'fish'),
  ('yogur-natural-sin-azucar',  'milk'),
  ('pan-100-integral',          'gluten'),
  ('nueces',                    'tree_nuts'),
  ('tahini',                    'sesame'),
  ('galletas-tipo-maria',       'gluten'),
  ('galletas-tipo-maria',       'milk')
) as v(slug, code)
join public.ingredients i on i.slug = v.slug and i.created_by is null
join public.allergens a   on a.code = v.code
on conflict do nothing;

-- -----------------------------------------------------------------------------
-- Recetas oficiales de ejemplo
-- -----------------------------------------------------------------------------
insert into public.recipes
  (title, slug, description, steps, tips_es, prep_minutes, cook_minutes, servings, difficulty, meal_types, status, is_public)
values
  ('Gachas de avena con plátano y nueces', 'gachas-de-avena-con-platano-y-nueces',
   'Desayuno saciante en 5 minutos, sin azúcar añadido: el dulzor lo pone el plátano maduro.',
   '[{"step":1,"text":"Mezcla la avena con 300 ml de agua en un bol apto para microondas.","minutes":1},
     {"step":2,"text":"Calienta 2 minutos a máxima potencia, remueve y calienta 1 minuto más.","minutes":3},
     {"step":3,"text":"Machaca medio plátano e intégralo. Corona con el resto en rodajas, las nueces y la canela.","minutes":1}]'::jsonb,
   'Si usas bebida vegetal, que sea sin azúcares añadidos.',
   2, 3, 2, 'easy', '{breakfast,snack}', 'published', true),

  ('Hummus casero', 'hummus-casero',
   'Hummus cremoso con garbanzos, tahini y AOVE. Perfecto con crudités para la merienda.',
   '[{"step":1,"text":"Escurre y enjuaga los garbanzos.","minutes":2},
     {"step":2,"text":"Tritura todos los ingredientes con 3-4 cucharadas de agua fría hasta que quede cremoso.","minutes":5},
     {"step":3,"text":"Sirve con un chorrito de AOVE y una pizca de comino por encima.","minutes":1}]'::jsonb,
   'Aguanta 4 días en la nevera en un recipiente hermético.',
   10, 0, 4, 'easy', '{snack}', 'published', true),

  ('Salmón al horno con verduras', 'salmon-al-horno-con-verduras',
   'Cena completa en una sola bandeja: salmón jugoso con calabacín, pimiento y cebolla asados.',
   '[{"step":1,"text":"Precalienta el horno a 200 °C. Corta las verduras en trozos medianos.","minutes":8},
     {"step":2,"text":"Hornea las verduras con la mitad del AOVE y sal durante 15 minutos.","minutes":15},
     {"step":3,"text":"Añade el salmón, riega con el resto del aceite y zumo de limón y hornea 12 minutos más.","minutes":12}]'::jsonb,
   'En airfryer: 180 °C, 10 minutos las verduras y 8 con el salmón.',
   10, 27, 2, 'easy', '{lunch,dinner}', 'published', true),

  ('Pollo especiado en airfryer con arroz integral', 'pollo-especiado-en-airfryer-con-arroz-integral',
   'Pechuga jugosa con comino y ajo, con arroz integral y tomate fresco.',
   '[{"step":1,"text":"Cuece el arroz integral en abundante agua con sal unos 30 minutos y escurre.","minutes":30},
     {"step":2,"text":"Corta el pollo en tiras, mézclalo con el ajo picado, el comino, la sal y el AOVE.","minutes":5},
     {"step":3,"text":"Cocina el pollo en la airfryer a 190 °C durante 12 minutos, removiendo a mitad.","minutes":12},
     {"step":4,"text":"Sirve con el arroz y el tomate en dados.","minutes":2}]'::jsonb,
   'Cuece el doble de arroz y guárdalo para otro día de la semana.',
   10, 30, 2, 'easy', '{lunch,dinner}', 'published', true)
on conflict (slug) do nothing;

insert into public.recipe_ingredients (recipe_id, ingredient_id, position, quantity, unit, preparation_es, is_optional)
select r.id, i.id, v.pos, v.qty, v.unit::public.measure_unit, v.prep, v.optional
from (values
  ('gachas-de-avena-con-platano-y-nueces', 'copos-de-avena-integral',      1,  80,   'g',     null,                false),
  ('gachas-de-avena-con-platano-y-nueces', 'platano',                      2,   1,   'unit',  'bien maduro',       false),
  ('gachas-de-avena-con-platano-y-nueces', 'nueces',                       3,  20,   'g',     'troceadas',         false),
  ('gachas-de-avena-con-platano-y-nueces', 'canela-molida',                4,   1,   'tsp',   null,                false),

  ('hummus-casero',                        'garbanzos-cocidos-en-bote',    1, 400,   'g',     'escurridos',        false),
  ('hummus-casero',                        'tahini',                       2,   2,   'tbsp',  null,                false),
  ('hummus-casero',                        'limon',                        3,   1,   'unit',  'solo el zumo',      false),
  ('hummus-casero',                        'ajo',                          4,   1,   'unit',  'sin germen',        false),
  ('hummus-casero',                        'aceite-de-oliva-virgen-extra', 5,   2,   'tbsp',  null,                false),
  ('hummus-casero',                        'comino-molido',                6,   1,   'tsp',   null,                false),
  ('hummus-casero',                        'sal',                          7,   1,   'pinch', null,                false),

  ('salmon-al-horno-con-verduras',         'salmon-fresco',                1, 300,   'g',     'en dos lomos',      false),
  ('salmon-al-horno-con-verduras',         'calabacin',                    2,   1,   'unit',  'en medias lunas',   false),
  ('salmon-al-horno-con-verduras',         'pimiento-rojo',                3,   1,   'unit',  'en tiras',          false),
  ('salmon-al-horno-con-verduras',         'cebolla',                      4,   1,   'unit',  'en gajos',          false),
  ('salmon-al-horno-con-verduras',         'aceite-de-oliva-virgen-extra', 5,   1,   'tbsp',  null,                false),
  ('salmon-al-horno-con-verduras',         'limon',                        6,   1,   'unit',  'el zumo',           true),
  ('salmon-al-horno-con-verduras',         'sal',                          7,   1,   'pinch', null,                false),

  ('pollo-especiado-en-airfryer-con-arroz-integral', 'pechuga-de-pollo',             1, 300, 'g',     'en tiras',    false),
  ('pollo-especiado-en-airfryer-con-arroz-integral', 'arroz-integral',               2, 150, 'g',     'en crudo',    false),
  ('pollo-especiado-en-airfryer-con-arroz-integral', 'tomate',                       3,   2, 'unit',  'en dados',    false),
  ('pollo-especiado-en-airfryer-con-arroz-integral', 'ajo',                          4,   2, 'unit',  'picados',     false),
  ('pollo-especiado-en-airfryer-con-arroz-integral', 'comino-molido',                5,   1, 'tsp',   null,          false),
  ('pollo-especiado-en-airfryer-con-arroz-integral', 'aceite-de-oliva-virgen-extra', 6,   1, 'tbsp',  null,          false),
  ('pollo-especiado-en-airfryer-con-arroz-integral', 'sal',                          7,   1, 'pinch', null,          false)
) as v(recipe_slug, ingredient_slug, pos, qty, unit, prep, optional)
join public.recipes r     on r.slug = v.recipe_slug
join public.ingredients i on i.slug = v.ingredient_slug and i.created_by is null
where not exists (select 1 from public.recipe_ingredients x where x.recipe_id = r.id);

insert into public.recipe_equipment (recipe_id, equipment_code)
select r.id, v.code
from (values
  ('gachas-de-avena-con-platano-y-nueces',            'microwave'),
  ('hummus-casero',                                   'blender'),
  ('hummus-casero',                                   'no_cook'),
  ('salmon-al-horno-con-verduras',                    'oven'),
  ('pollo-especiado-en-airfryer-con-arroz-integral',  'airfryer'),
  ('pollo-especiado-en-airfryer-con-arroz-integral',  'stovetop')
) as v(slug, code)
join public.recipes r on r.slug = v.slug
on conflict do nothing;

insert into public.recipe_diets (recipe_id, diet_code)
select r.id, v.code
from (values
  ('hummus-casero',                                   'gluten_free'),
  ('hummus-casero',                                   'lactose_free'),
  ('salmon-al-horno-con-verduras',                    'gluten_free'),
  ('salmon-al-horno-con-verduras',                    'lactose_free'),
  ('salmon-al-horno-con-verduras',                    'pescatarian'),
  ('salmon-al-horno-con-verduras',                    'low_carb'),
  ('pollo-especiado-en-airfryer-con-arroz-integral',  'gluten_free'),
  ('pollo-especiado-en-airfryer-con-arroz-integral',  'lactose_free'),
  ('pollo-especiado-en-airfryer-con-arroz-integral',  'high_protein')
) as v(slug, code)
join public.recipes r on r.slug = v.slug
on conflict do nothing;
