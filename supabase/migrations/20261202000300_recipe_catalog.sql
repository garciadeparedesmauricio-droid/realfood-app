-- =============================================================================
-- Fase 3 · Migración 14: catálogo inicial de recetas
--
-- 27 ingredientes y 21 recetas nuevas para que el plan automático tenga
-- opciones en cada comida, también para dietas vegetarianas, veganas, sin
-- lactosa, bajas en hidratos y altas en proteína.
-- Valores nutricionales por 100 g aproximados a BEDCA / USDA. Precios
-- orientativos de supermercado en España (2026).
-- Es idempotente: se puede volver a ejecutar sin duplicar nada.
-- =============================================================================

-- -----------------------------------------------------------------------------
-- Ingredientes
-- -----------------------------------------------------------------------------
insert into public.ingredients
  (name_es, processing_level, aisle, kcal_100g, protein_100g, fat_100g, sat_fat_100g, carbs_100g, sugar_100g, fiber_100g, salt_100g,
   unit_weight_g, density_g_ml, default_unit, price_per_kg, is_vegan, is_vegetarian, notes_es, source)
values
  ('Lentejas cocidas en bote',        'acceptable_processed', 'pantry',     116,  9,     0.4,  0.1, 16,    1.8,  8,    0.5,  null, 1,     'g',     3.00, true,  true,  'Escurrir y enjuagar. Que solo lleven agua y sal', 'BEDCA'),
  ('Alubias blancas cocidas en bote', 'acceptable_processed', 'pantry',     114,  7.5,   0.5,  0.1, 15,    0.5,  6.5,  0.5,  null, 1,     'g',     3.00, true,  true,  'Escurrir y enjuagar', 'BEDCA'),
  ('Tofu firme',                      'acceptable_processed', 'refrigerated',144, 15.5,  8.7,  1.3,  2.3,  0.6,  2.3,  0.03, null, 1,     'g',     8.00, true,  true,  'Solo soja, agua y coagulante', 'USDA'),
  ('Quinoa',                          'real_food',            'pantry',     368, 14,     6,    0.7, 64,    0,    7,    0.01, null, 1,     'g',     8.00, true,  true,  'Lavar antes de cocer', 'USDA'),
  ('Patata',                          'real_food',            'produce',     77,  2,     0.1,  0,   17,    0.8,  2.2,  0.01, 200,  1,     'unit',  1.20, true,  true,  null, 'BEDCA'),
  ('Boniato',                         'real_food',            'produce',     86,  1.6,   0.1,  0,   20,    4.2,  3,    0.06, 250,  1,     'unit',  2.00, true,  true,  null, 'USDA'),
  ('Zanahoria',                       'real_food',            'produce',     41,  0.9,   0.2,  0,    9.6,  4.7,  2.8,  0.07, 80,   1,     'unit',  1.20, true,  true,  null, 'BEDCA'),
  ('Brócoli',                         'real_food',            'produce',     34,  2.8,   0.4,  0.1,  6.6,  1.7,  2.6,  0.03, null, 1,     'g',     2.50, true,  true,  null, 'USDA'),
  ('Champiñones',                     'real_food',            'produce',     22,  3.1,   0.3,  0,    3.3,  2,    1,    0.01, null, 1,     'g',     4.00, true,  true,  null, 'USDA'),
  ('Aguacate',                        'real_food',            'produce',    160,  2,    14.7,  2.1,  8.5,  0.7,  6.7,  0.01, 150,  1,     'unit',  5.00, true,  true,  'Peso sin piel ni hueso', 'USDA'),
  ('Pepino',                          'real_food',            'produce',     15,  0.7,   0.1,  0,    3.6,  1.7,  0.5,  0.01, 250,  1,     'unit',  1.50, true,  true,  null, 'USDA'),
  ('Lechuga romana',                  'real_food',            'produce',     17,  1.2,   0.3,  0,    3.3,  1.2,  2.1,  0.02, null, 1,     'g',     3.00, true,  true,  null, 'USDA'),
  ('Fresas',                          'real_food',            'produce',     32,  0.7,   0.3,  0,    7.7,  4.9,  2,    0,    null, 1,     'g',     4.00, true,  true,  null, 'USDA'),
  ('Arándanos',                       'real_food',            'produce',     57,  0.7,   0.3,  0,   14.5, 10,    2.4,  0,    null, 1,     'g',    12.00, true,  true,  'Valen congelados', 'USDA'),
  ('Manzana',                         'real_food',            'produce',     52,  0.3,   0.2,  0,   13.8, 10.4,  2.4,  0,    180,  1,     'unit',  2.00, true,  true,  null, 'BEDCA'),
  ('Almendras naturales',             'real_food',            'pantry',     579, 21,    50,    3.8, 22,    4.4, 12.5,  0,    null, 1,     'g',    12.00, true,  true,  'Crudas o tostadas sin sal', 'USDA'),
  ('Semillas de chía',                'real_food',            'pantry',     486, 17,    31,    3.3, 42,    0,   34,    0.04, null, 1,     'g',    10.00, true,  true,  null, 'USDA'),
  ('Queso fresco batido desnatado',   'real_food',            'dairy_eggs',  46,  8,     0.1,  0.1,  3.5,  3.5,  0,    0.1,  null, 1.05,  'g',     4.00, false, true,  'Solo leche y fermentos', 'Etiqueta'),
  ('Bebida de soja sin azúcar',       'acceptable_processed', 'refrigerated', 33, 3.3,   1.8,  0.3,  0.6,  0.2,  0.6,  0.1,  null, 1.03,  'ml',    1.80, true,  true,  'Sin azúcares añadidos', 'Etiqueta'),
  ('Atún al natural en lata',         'acceptable_processed', 'pantry',     116, 26,     1,    0.3,  0,    0,    0,    0.8,  null, 1,     'g',    12.00, false, false, 'Peso escurrido', 'BEDCA'),
  ('Merluza',                         'real_food',            'meat_fish',   86, 17,     2,    0.4,  0,    0,    0,    0.2,  null, 1,     'g',    10.00, false, false, 'Vale congelada', 'BEDCA'),
  ('Pechuga de pavo',                 'real_food',            'meat_fish',  107, 24,     1,    0.3,  0,    0,    0,    0.15, null, 1,     'g',     9.00, false, false, 'Fresca, no fiambre', 'BEDCA'),
  ('Tomate triturado natural',        'acceptable_processed', 'pantry',      32,  1.6,   0.3,  0,    5,    3.5,  1.5,  0.1,  null, 1.03,  'g',     1.50, true,  true,  'Solo tomate, sin azúcar añadido', 'Etiqueta'),
  ('Pasta integral',                  'acceptable_processed', 'pantry',     348, 13,     2.5,  0.5, 64,    3,    9,    0.01, null, 1,     'g',     2.00, true,  true,  'Harina integral como único ingrediente', 'USDA'),
  ('Pimentón dulce',                  'real_food',            'pantry',     282, 14,    13,    2.1, 54,   10,   35,    0.07, null, 0.45,  'tsp',  25.00, true,  true,  null, 'USDA'),
  ('Orégano seco',                    'real_food',            'pantry',     265,  9,     4.3,  1.6, 69,    4,   42.5,  0.02, null, 0.3,   'tsp',  30.00, true,  true,  null, 'USDA'),
  ('Cúrcuma molida',                  'real_food',            'pantry',     312,  9.7,   3.3,  1.8, 67,    3.2, 22.7,  0.03, null, 0.5,   'tsp',  30.00, true,  true,  null, 'USDA'),
  ('Cacao puro en polvo',             'real_food',            'pantry',     228, 19.6,  13.7,  8,   58,    1.8, 37,    0.05, null, 0.5,   'tbsp', 15.00, true,  true,  'Desgrasado y sin azúcar', 'USDA')
on conflict do nothing;

insert into public.ingredient_allergens (ingredient_id, allergen_code)
select i.id, v.code
from (values
  ('tofu-firme',                    'soy'),
  ('bebida-de-soja-sin-azucar',     'soy'),
  ('almendras-naturales',           'tree_nuts'),
  ('queso-fresco-batido-desnatado', 'milk'),
  ('atun-al-natural-en-lata',       'fish'),
  ('merluza',                       'fish'),
  ('pasta-integral',                'gluten')
) as v(slug, code)
join public.ingredients i on i.slug = v.slug and i.created_by is null
on conflict do nothing;

-- -----------------------------------------------------------------------------
-- Recetas
-- -----------------------------------------------------------------------------
insert into public.recipes
  (title, slug, description, steps, tips_es, prep_minutes, cook_minutes, servings, difficulty, meal_types, status, is_public)
values
  -- Desayunos
  ('Tostadas integrales con aguacate y tomate', 'tostadas-integrales-con-aguacate-y-tomate',
   'El desayuno de siempre, con pan de verdad, aguacate cremoso y tomate rallado.',
   '[{"step":1,"text":"Tuesta el pan.","minutes":3},
     {"step":2,"text":"Ralla el tomate y machaca el aguacate con un tenedor y una pizca de sal.","minutes":3},
     {"step":3,"text":"Unta el tomate, coloca el aguacate encima y termina con un hilo de AOVE.","minutes":1}]'::jsonb,
   'Si te sobra aguacate, guárdalo con unas gotas de limón para que no se oxide.',
   5, 3, 2, 'easy', '{breakfast,snack}', 'published', true),

  ('Revuelto de huevos con espinacas y champiñones', 'revuelto-de-huevos-con-espinacas-y-champinones',
   'Revuelto jugoso y saciante, con mucha proteína y casi sin hidratos.',
   '[{"step":1,"text":"Lamina los champiñones y saltéalos con el AOVE a fuego vivo 4 minutos.","minutes":5},
     {"step":2,"text":"Añade las espinacas y deja que reduzcan 1 minuto.","minutes":1},
     {"step":3,"text":"Baja el fuego, incorpora los huevos batidos con sal y remueve hasta que cuajen pero sigan jugosos.","minutes":3}]'::jsonb,
   'Sirve con una tostada integral si necesitas más energía.',
   5, 9, 2, 'easy', '{breakfast,dinner}', 'published', true),

  ('Bol de queso batido con frutos rojos y chía', 'bol-de-queso-batido-con-frutos-rojos-y-chia',
   'Bol frío y proteico con fruta fresca, chía y nueces. Listo en 3 minutos.',
   '[{"step":1,"text":"Reparte el queso batido en dos boles.","minutes":1},
     {"step":2,"text":"Añade las fresas troceadas y los arándanos.","minutes":2},
     {"step":3,"text":"Termina con la chía y las nueces troceadas.","minutes":1}]'::jsonb,
   'Si lo dejas preparado la noche anterior, la chía espesa el bol.',
   4, 0, 2, 'easy', '{breakfast,snack}', 'published', true),

  ('Porridge de avena con bebida de soja, manzana y canela', 'porridge-de-avena-con-bebida-de-soja-manzana-y-canela',
   'Porridge vegano y templado, con manzana rallada y almendras.',
   '[{"step":1,"text":"Calienta la bebida de soja con la avena a fuego medio, removiendo, 5 minutos.","minutes":5},
     {"step":2,"text":"Ralla la manzana e incorpórala con la canela.","minutes":2},
     {"step":3,"text":"Sirve con las almendras troceadas por encima.","minutes":1}]'::jsonb,
   null,
   3, 5, 2, 'easy', '{breakfast}', 'published', true),

  ('Tortitas de avena y plátano', 'tortitas-de-avena-y-platano',
   'Tortitas esponjosas sin harina refinada ni azúcar: avena, plátano y huevo.',
   '[{"step":1,"text":"Tritura la avena, el plátano, los huevos y la canela hasta tener una masa lisa.","minutes":3},
     {"step":2,"text":"Unta una sartén con unas gotas de AOVE y cocina cucharadas de masa 2 minutos por cada lado.","minutes":10}]'::jsonb,
   'Acompáñalas con fruta fresca en lugar de sirope.',
   5, 10, 2, 'easy', '{breakfast,snack}', 'published', true),

  -- Comidas y cenas
  ('Lentejas estofadas con verduras', 'lentejas-estofadas-con-verduras',
   'Lentejas de cuchara listas en 25 minutos, con sofrito de verduras y pimentón.',
   '[{"step":1,"text":"Pica la cebolla, el ajo, el pimiento y la zanahoria y sofríelos con el AOVE 8 minutos.","minutes":10},
     {"step":2,"text":"Añade el pimentón, remueve unos segundos y agrega el tomate triturado. Cocina 5 minutos.","minutes":5},
     {"step":3,"text":"Incorpora las lentejas escurridas y 300 ml de agua. Cuece 10 minutos y ajusta de sal.","minutes":10}]'::jsonb,
   'Están aún mejor al día siguiente. Congelan muy bien.',
   10, 25, 2, 'easy', '{lunch,dinner}', 'published', true),

  ('Tofu salteado con brócoli y arroz integral', 'tofu-salteado-con-brocoli-y-arroz-integral',
   'Salteado vegano con mucha proteína: tofu dorado, brócoli crujiente y arroz integral.',
   '[{"step":1,"text":"Cuece el arroz integral unos 30 minutos y escurre.","minutes":30},
     {"step":2,"text":"Corta el tofu en dados, sécalo bien y dóralo con el AOVE por todas sus caras.","minutes":8},
     {"step":3,"text":"Añade el brócoli en ramilletes y el ajo picado y saltea 5 minutos. Sirve con el arroz.","minutes":5}]'::jsonb,
   'Presiona el tofu entre papel de cocina 10 minutos antes para que quede más crujiente.',
   10, 35, 2, 'easy', '{lunch,dinner}', 'published', true),

  ('Ensalada de garbanzos con pepino, tomate y aguacate', 'ensalada-de-garbanzos-con-pepino-tomate-y-aguacate',
   'Ensalada completa y fresca, sin cocinar, perfecta para llevar en táper.',
   '[{"step":1,"text":"Escurre y enjuaga los garbanzos.","minutes":2},
     {"step":2,"text":"Trocea el pepino, el tomate, la cebolla y el aguacate.","minutes":6},
     {"step":3,"text":"Mezcla todo y aliña con el zumo de limón, el AOVE, el comino y la sal.","minutes":2}]'::jsonb,
   'Si la llevas en táper, añade el aguacate justo antes de comer.',
   10, 0, 2, 'easy', '{lunch,dinner}', 'published', true),

  ('Tortilla de patata y calabacín', 'tortilla-de-patata-y-calabacin',
   'Tortilla jugosa con menos aceite que la clásica: la patata se cuece al vapor en la sartén.',
   '[{"step":1,"text":"Corta la patata, el calabacín y la cebolla en láminas finas.","minutes":8},
     {"step":2,"text":"Pocha todo con el AOVE y medio vaso de agua, tapado, a fuego medio 15 minutos.","minutes":15},
     {"step":3,"text":"Mezcla con los huevos batidos y la sal, y cuaja la tortilla 3 minutos por cada lado.","minutes":6}]'::jsonb,
   null,
   10, 21, 3, 'medium', '{lunch,dinner}', 'published', true),

  ('Crema de calabacín', 'crema-de-calabacin',
   'Crema suave y ligera, sin nata: la patata le da la textura.',
   '[{"step":1,"text":"Pocha la cebolla con el AOVE 5 minutos.","minutes":5},
     {"step":2,"text":"Añade el calabacín y la patata troceados, cubre con agua justa y cuece 20 minutos.","minutes":20},
     {"step":3,"text":"Tritura hasta que quede fina y ajusta de sal.","minutes":3}]'::jsonb,
   'Para hacerla plato único, sírvela con un huevo cocido picado por encima.',
   8, 25, 3, 'easy', '{lunch,dinner}', 'published', true),

  ('Pasta integral con tomate y atún', 'pasta-integral-con-tomate-y-atun',
   'Plato de pasta rápido y completo, con salsa de tomate casera.',
   '[{"step":1,"text":"Cuece la pasta según el paquete.","minutes":10},
     {"step":2,"text":"Sofríe la cebolla y el ajo picados con el AOVE, añade el tomate triturado y el orégano y cocina 10 minutos.","minutes":12},
     {"step":3,"text":"Incorpora el atún escurrido y la pasta, mezcla y sirve.","minutes":2}]'::jsonb,
   null,
   5, 20, 2, 'easy', '{lunch}', 'published', true),

  ('Merluza al horno con patata y pimiento', 'merluza-al-horno-con-patata-y-pimiento',
   'Pescado blanco al horno sobre una cama de patata, cebolla y pimiento.',
   '[{"step":1,"text":"Precalienta el horno a 200 °C. Corta la patata en rodajas finas y la cebolla y el pimiento en tiras.","minutes":8},
     {"step":2,"text":"Hornea las verduras con el AOVE y sal 20 minutos.","minutes":20},
     {"step":3,"text":"Coloca la merluza encima, riega con el limón y hornea 10 minutos más.","minutes":10}]'::jsonb,
   null,
   10, 30, 2, 'easy', '{lunch,dinner}', 'published', true),

  ('Pavo a la plancha con boniato asado y ensalada', 'pavo-a-la-plancha-con-boniato-asado-y-ensalada',
   'Plato alto en proteína con boniato asado y una ensalada fresca.',
   '[{"step":1,"text":"Asa el boniato en dados con la mitad del AOVE a 200 °C durante 25 minutos.","minutes":25},
     {"step":2,"text":"Haz el pavo a la plancha con sal y pimentón, 3 minutos por cada lado.","minutes":6},
     {"step":3,"text":"Sirve con la lechuga y el tomate aliñados con el resto del AOVE.","minutes":3}]'::jsonb,
   null,
   10, 30, 2, 'easy', '{lunch,dinner}', 'published', true),

  ('Bol de quinoa, alubias, aguacate y zanahoria', 'bol-de-quinoa-alubias-aguacate-y-zanahoria',
   'Bol vegano y completo, con legumbre y cereal: ideal para llevar.',
   '[{"step":1,"text":"Lava la quinoa y cuécela 12 minutos. Escurre y deja templar.","minutes":14},
     {"step":2,"text":"Ralla la zanahoria, trocea el aguacate y escurre las alubias.","minutes":5},
     {"step":3,"text":"Monta el bol y aliña con el limón, el AOVE, el comino y la sal.","minutes":2}]'::jsonb,
   null,
   8, 12, 2, 'easy', '{lunch,dinner}', 'published', true),

  ('Salteado de tofu, champiñones y espinacas', 'salteado-de-tofu-champinones-y-espinacas',
   'Cena vegana rápida, alta en proteína y baja en hidratos.',
   '[{"step":1,"text":"Dora el tofu en dados con el AOVE 6 minutos.","minutes":6},
     {"step":2,"text":"Añade los champiñones laminados y el ajo y saltea 4 minutos.","minutes":4},
     {"step":3,"text":"Incorpora las espinacas y la sal, y saltea hasta que reduzcan.","minutes":2}]'::jsonb,
   null,
   5, 12, 2, 'easy', '{lunch,dinner}', 'published', true),

  ('Curry suave de garbanzos y espinacas', 'curry-suave-de-garbanzos-y-espinacas',
   'Curry de cuchara con especias, sin nata ni pastillas de caldo.',
   '[{"step":1,"text":"Sofríe la cebolla y el ajo picados con el AOVE 6 minutos.","minutes":6},
     {"step":2,"text":"Añade la cúrcuma y el comino, remueve unos segundos y agrega el tomate triturado. Cocina 8 minutos.","minutes":8},
     {"step":3,"text":"Incorpora los garbanzos escurridos y las espinacas y cocina 5 minutos más.","minutes":5}]'::jsonb,
   'Acompáñalo con arroz integral si quieres un plato más energético.',
   8, 19, 2, 'easy', '{lunch,dinner}', 'published', true),

  ('Ensalada templada de lentejas y huevo', 'ensalada-templada-de-lentejas-y-huevo',
   'Lentejas con verduras crujientes y huevo cocido: mucha proteína vegetariana.',
   '[{"step":1,"text":"Cuece los huevos 10 minutos, enfríalos y pélalos.","minutes":12},
     {"step":2,"text":"Escurre las lentejas y templa en una sartén con la mitad del AOVE.","minutes":3},
     {"step":3,"text":"Mezcla con el pimiento, la cebolla y el tomate picados, añade los huevos en cuartos y aliña.","minutes":5}]'::jsonb,
   null,
   10, 12, 2, 'easy', '{lunch,dinner}', 'published', true),

  ('Tofu al horno con pimiento y calabacín', 'tofu-al-horno-con-pimiento-y-calabacin',
   'Bandeja de horno vegana, con mucha proteína y pocos hidratos.',
   '[{"step":1,"text":"Precalienta el horno a 200 °C. Corta el tofu en dados y las verduras en trozos.","minutes":8},
     {"step":2,"text":"Mezcla todo con el AOVE, el pimentón y la sal en una bandeja.","minutes":2},
     {"step":3,"text":"Hornea 25 minutos, removiendo a mitad.","minutes":25}]'::jsonb,
   null,
   10, 25, 2, 'easy', '{lunch,dinner}', 'published', true),

  -- Meriendas
  ('Manzana con almendras', 'manzana-con-almendras',
   'La merienda más sencilla: fruta entera y un puñado de frutos secos.',
   '[{"step":1,"text":"Lava la manzana y córtala en gajos.","minutes":2},
     {"step":2,"text":"Sírvela con las almendras.","minutes":1}]'::jsonb,
   null,
   3, 0, 2, 'easy', '{snack}', 'published', true),

  ('Yogur natural con nueces y canela', 'yogur-natural-con-nueces-y-canela',
   'Yogur sin azúcar con nueces y canela, sin añadir nada más.',
   '[{"step":1,"text":"Pon el yogur en un bol.","minutes":1},
     {"step":2,"text":"Añade las nueces troceadas y la canela.","minutes":1}]'::jsonb,
   null,
   2, 0, 2, 'easy', '{snack,breakfast}', 'published', true),

  ('Batido de cacao, plátano y bebida de soja', 'batido-de-cacao-platano-y-bebida-de-soja',
   'Batido de chocolate sin azúcar añadido: el dulzor lo pone el plátano.',
   '[{"step":1,"text":"Tritura todos los ingredientes hasta que quede espumoso.","minutes":2}]'::jsonb,
   'Usa el plátano congelado en rodajas para que quede como un helado.',
   3, 0, 2, 'easy', '{snack,breakfast}', 'published', true)
on conflict (slug) do nothing;

-- -----------------------------------------------------------------------------
-- Ingredientes de cada receta (solo si la receta aún no tiene ninguno)
-- -----------------------------------------------------------------------------
insert into public.recipe_ingredients (recipe_id, ingredient_id, position, quantity, unit, preparation_es, is_optional)
select r.id, i.id, v.pos, v.qty, v.unit::public.measure_unit, v.prep, v.optional
from (values
  ('tostadas-integrales-con-aguacate-y-tomate', 'pan-100-integral',              1,  80, 'g',     'en 2 rebanadas',   false),
  ('tostadas-integrales-con-aguacate-y-tomate', 'aguacate',                      2,   1, 'unit',  null,               false),
  ('tostadas-integrales-con-aguacate-y-tomate', 'tomate',                        3,   1, 'unit',  'rallado',          false),
  ('tostadas-integrales-con-aguacate-y-tomate', 'aceite-de-oliva-virgen-extra',  4,   1, 'tsp',   null,               false),
  ('tostadas-integrales-con-aguacate-y-tomate', 'sal',                           5,   1, 'pinch', null,               false),

  ('revuelto-de-huevos-con-espinacas-y-champinones', 'huevo',                        1,   6, 'unit',  'batidos',      false),
  ('revuelto-de-huevos-con-espinacas-y-champinones', 'espinacas-frescas',            2, 100, 'g',     null,           false),
  ('revuelto-de-huevos-con-espinacas-y-champinones', 'champinones',                  3, 150, 'g',     'laminados',    false),
  ('revuelto-de-huevos-con-espinacas-y-champinones', 'aceite-de-oliva-virgen-extra', 4,   1, 'tbsp',  null,           false),
  ('revuelto-de-huevos-con-espinacas-y-champinones', 'sal',                          5,   1, 'pinch', null,           false),

  ('bol-de-queso-batido-con-frutos-rojos-y-chia', 'queso-fresco-batido-desnatado', 1, 400, 'g', null,          false),
  ('bol-de-queso-batido-con-frutos-rojos-y-chia', 'fresas',                        2, 150, 'g', 'troceadas',   false),
  ('bol-de-queso-batido-con-frutos-rojos-y-chia', 'arandanos',                     3, 100, 'g', null,          false),
  ('bol-de-queso-batido-con-frutos-rojos-y-chia', 'semillas-de-chia',              4,  20, 'g', null,          false),
  ('bol-de-queso-batido-con-frutos-rojos-y-chia', 'nueces',                        5,  20, 'g', 'troceadas',   false),

  ('porridge-de-avena-con-bebida-de-soja-manzana-y-canela', 'copos-de-avena-integral',   1,  80, 'g',    null,        false),
  ('porridge-de-avena-con-bebida-de-soja-manzana-y-canela', 'bebida-de-soja-sin-azucar', 2, 400, 'ml',   null,        false),
  ('porridge-de-avena-con-bebida-de-soja-manzana-y-canela', 'manzana',                   3,   1, 'unit', 'rallada',   false),
  ('porridge-de-avena-con-bebida-de-soja-manzana-y-canela', 'canela-molida',             4,   1, 'tsp',  null,        false),
  ('porridge-de-avena-con-bebida-de-soja-manzana-y-canela', 'almendras-naturales',       5,  20, 'g',    'troceadas', false),

  ('tortitas-de-avena-y-platano', 'copos-de-avena-integral',      1,  80, 'g',    null,          false),
  ('tortitas-de-avena-y-platano', 'platano',                      2,   1, 'unit', 'maduro',      false),
  ('tortitas-de-avena-y-platano', 'huevo',                        3,   2, 'unit', null,          false),
  ('tortitas-de-avena-y-platano', 'canela-molida',                4,   1, 'tsp',  null,          false),
  ('tortitas-de-avena-y-platano', 'aceite-de-oliva-virgen-extra', 5,   1, 'tsp',  'para la sartén', false),

  ('lentejas-estofadas-con-verduras', 'lentejas-cocidas-en-bote',      1, 400, 'g',     'escurridas', false),
  ('lentejas-estofadas-con-verduras', 'zanahoria',                     2,   2, 'unit',  'en dados',   false),
  ('lentejas-estofadas-con-verduras', 'cebolla',                       3,   1, 'unit',  'picada',     false),
  ('lentejas-estofadas-con-verduras', 'pimiento-rojo',                 4,   1, 'unit',  'picado',     false),
  ('lentejas-estofadas-con-verduras', 'ajo',                           5,   2, 'unit',  'picados',    false),
  ('lentejas-estofadas-con-verduras', 'tomate-triturado-natural',      6, 200, 'g',     null,         false),
  ('lentejas-estofadas-con-verduras', 'pimenton-dulce',                7,   1, 'tsp',   null,         false),
  ('lentejas-estofadas-con-verduras', 'aceite-de-oliva-virgen-extra',  8,   1, 'tbsp',  null,         false),
  ('lentejas-estofadas-con-verduras', 'sal',                           9,   1, 'pinch', null,         false),

  ('tofu-salteado-con-brocoli-y-arroz-integral', 'tofu-firme',                   1, 400, 'g',    'en dados',     false),
  ('tofu-salteado-con-brocoli-y-arroz-integral', 'brocoli',                      2, 300, 'g',    'en ramilletes', false),
  ('tofu-salteado-con-brocoli-y-arroz-integral', 'arroz-integral',               3, 120, 'g',    'en crudo',     false),
  ('tofu-salteado-con-brocoli-y-arroz-integral', 'ajo',                          4,   2, 'unit', 'picados',      false),
  ('tofu-salteado-con-brocoli-y-arroz-integral', 'aceite-de-oliva-virgen-extra', 5,   1, 'tbsp', null,           false),
  ('tofu-salteado-con-brocoli-y-arroz-integral', 'sal',                          6,   1, 'pinch', null,          false),

  ('ensalada-de-garbanzos-con-pepino-tomate-y-aguacate', 'garbanzos-cocidos-en-bote',    1, 400, 'g',     'escurridos',  false),
  ('ensalada-de-garbanzos-con-pepino-tomate-y-aguacate', 'pepino',                       2,   1, 'unit',  'en dados',    false),
  ('ensalada-de-garbanzos-con-pepino-tomate-y-aguacate', 'tomate',                       3,   2, 'unit',  'en dados',    false),
  ('ensalada-de-garbanzos-con-pepino-tomate-y-aguacate', 'cebolla',                      4, 0.5, 'unit',  'picada fina', false),
  ('ensalada-de-garbanzos-con-pepino-tomate-y-aguacate', 'aguacate',                     5,   1, 'unit',  'en dados',    false),
  ('ensalada-de-garbanzos-con-pepino-tomate-y-aguacate', 'limon',                        6,   1, 'unit',  'el zumo',     false),
  ('ensalada-de-garbanzos-con-pepino-tomate-y-aguacate', 'aceite-de-oliva-virgen-extra', 7,   1, 'tbsp',  null,          false),
  ('ensalada-de-garbanzos-con-pepino-tomate-y-aguacate', 'comino-molido',                8,   1, 'tsp',   null,          true),
  ('ensalada-de-garbanzos-con-pepino-tomate-y-aguacate', 'sal',                          9,   1, 'pinch', null,          false),

  ('tortilla-de-patata-y-calabacin', 'huevo',                        1,   5, 'unit',  'batidos',  false),
  ('tortilla-de-patata-y-calabacin', 'patata',                       2,   2, 'unit',  'en láminas', false),
  ('tortilla-de-patata-y-calabacin', 'calabacin',                    3,   1, 'unit',  'en láminas', false),
  ('tortilla-de-patata-y-calabacin', 'cebolla',                      4,   1, 'unit',  'en juliana', false),
  ('tortilla-de-patata-y-calabacin', 'aceite-de-oliva-virgen-extra', 5,   2, 'tbsp',  null,       false),
  ('tortilla-de-patata-y-calabacin', 'sal',                          6,   1, 'pinch', null,       false),

  ('crema-de-calabacin', 'calabacin',                    1,   2, 'unit',  'troceado', false),
  ('crema-de-calabacin', 'patata',                       2,   1, 'unit',  'troceada', false),
  ('crema-de-calabacin', 'cebolla',                      3,   1, 'unit',  'picada',   false),
  ('crema-de-calabacin', 'aceite-de-oliva-virgen-extra', 4,   1, 'tbsp',  null,       false),
  ('crema-de-calabacin', 'sal',                          5,   1, 'pinch', null,       false),

  ('pasta-integral-con-tomate-y-atun', 'pasta-integral',               1, 160, 'g',     'en crudo',  false),
  ('pasta-integral-con-tomate-y-atun', 'atun-al-natural-en-lata',      2, 160, 'g',     'escurrido', false),
  ('pasta-integral-con-tomate-y-atun', 'tomate-triturado-natural',     3, 300, 'g',     null,        false),
  ('pasta-integral-con-tomate-y-atun', 'cebolla',                      4,   1, 'unit',  'picada',    false),
  ('pasta-integral-con-tomate-y-atun', 'ajo',                          5,   1, 'unit',  'picado',    false),
  ('pasta-integral-con-tomate-y-atun', 'oregano-seco',                 6,   1, 'tsp',   null,        false),
  ('pasta-integral-con-tomate-y-atun', 'aceite-de-oliva-virgen-extra', 7,   1, 'tbsp',  null,        false),
  ('pasta-integral-con-tomate-y-atun', 'sal',                          8,   1, 'pinch', null,        false),

  ('merluza-al-horno-con-patata-y-pimiento', 'merluza',                      1, 350, 'g',     'en lomos',  false),
  ('merluza-al-horno-con-patata-y-pimiento', 'patata',                       2,   2, 'unit',  'en rodajas', false),
  ('merluza-al-horno-con-patata-y-pimiento', 'pimiento-rojo',                3,   1, 'unit',  'en tiras',  false),
  ('merluza-al-horno-con-patata-y-pimiento', 'cebolla',                      4,   1, 'unit',  'en tiras',  false),
  ('merluza-al-horno-con-patata-y-pimiento', 'aceite-de-oliva-virgen-extra', 5,   1, 'tbsp',  null,        false),
  ('merluza-al-horno-con-patata-y-pimiento', 'limon',                        6,   1, 'unit',  'el zumo',   true),
  ('merluza-al-horno-con-patata-y-pimiento', 'sal',                          7,   1, 'pinch', null,        false),

  ('pavo-a-la-plancha-con-boniato-asado-y-ensalada', 'pechuga-de-pavo',              1, 300, 'g',     'en filetes', false),
  ('pavo-a-la-plancha-con-boniato-asado-y-ensalada', 'boniato',                      2,   1, 'unit',  'en dados',   false),
  ('pavo-a-la-plancha-con-boniato-asado-y-ensalada', 'lechuga-romana',               3, 100, 'g',     null,         false),
  ('pavo-a-la-plancha-con-boniato-asado-y-ensalada', 'tomate',                       4,   1, 'unit',  null,         false),
  ('pavo-a-la-plancha-con-boniato-asado-y-ensalada', 'pimenton-dulce',               5,   1, 'tsp',   null,         true),
  ('pavo-a-la-plancha-con-boniato-asado-y-ensalada', 'aceite-de-oliva-virgen-extra', 6,   1, 'tbsp',  null,         false),
  ('pavo-a-la-plancha-con-boniato-asado-y-ensalada', 'sal',                          7,   1, 'pinch', null,         false),

  ('bol-de-quinoa-alubias-aguacate-y-zanahoria', 'quinoa',                          1, 120, 'g',     'en crudo',    false),
  ('bol-de-quinoa-alubias-aguacate-y-zanahoria', 'alubias-blancas-cocidas-en-bote', 2, 250, 'g',     'escurridas',  false),
  ('bol-de-quinoa-alubias-aguacate-y-zanahoria', 'aguacate',                        3,   1, 'unit',  'en dados',    false),
  ('bol-de-quinoa-alubias-aguacate-y-zanahoria', 'zanahoria',                       4,   1, 'unit',  'rallada',     false),
  ('bol-de-quinoa-alubias-aguacate-y-zanahoria', 'limon',                           5,   1, 'unit',  'el zumo',     false),
  ('bol-de-quinoa-alubias-aguacate-y-zanahoria', 'aceite-de-oliva-virgen-extra',    6,   1, 'tbsp',  null,          false),
  ('bol-de-quinoa-alubias-aguacate-y-zanahoria', 'comino-molido',                   7,   1, 'tsp',   null,          true),
  ('bol-de-quinoa-alubias-aguacate-y-zanahoria', 'sal',                             8,   1, 'pinch', null,          false),

  ('salteado-de-tofu-champinones-y-espinacas', 'tofu-firme',                   1, 400, 'g',     'en dados',  false),
  ('salteado-de-tofu-champinones-y-espinacas', 'champinones',                  2, 250, 'g',     'laminados', false),
  ('salteado-de-tofu-champinones-y-espinacas', 'espinacas-frescas',            3, 150, 'g',     null,        false),
  ('salteado-de-tofu-champinones-y-espinacas', 'ajo',                          4,   2, 'unit',  'laminados', false),
  ('salteado-de-tofu-champinones-y-espinacas', 'aceite-de-oliva-virgen-extra', 5,   1, 'tbsp',  null,        false),
  ('salteado-de-tofu-champinones-y-espinacas', 'sal',                          6,   1, 'pinch', null,        false),

  ('curry-suave-de-garbanzos-y-espinacas', 'garbanzos-cocidos-en-bote',    1, 400, 'g',     'escurridos', false),
  ('curry-suave-de-garbanzos-y-espinacas', 'espinacas-frescas',            2, 150, 'g',     null,         false),
  ('curry-suave-de-garbanzos-y-espinacas', 'tomate-triturado-natural',     3, 300, 'g',     null,         false),
  ('curry-suave-de-garbanzos-y-espinacas', 'cebolla',                      4,   1, 'unit',  'picada',     false),
  ('curry-suave-de-garbanzos-y-espinacas', 'ajo',                          5,   2, 'unit',  'picados',    false),
  ('curry-suave-de-garbanzos-y-espinacas', 'curcuma-molida',               6,   1, 'tsp',   null,         false),
  ('curry-suave-de-garbanzos-y-espinacas', 'comino-molido',                7,   1, 'tsp',   null,         false),
  ('curry-suave-de-garbanzos-y-espinacas', 'aceite-de-oliva-virgen-extra', 8,   1, 'tbsp',  null,         false),
  ('curry-suave-de-garbanzos-y-espinacas', 'sal',                          9,   1, 'pinch', null,         false),

  ('ensalada-templada-de-lentejas-y-huevo', 'lentejas-cocidas-en-bote',     1, 400, 'g',     'escurridas', false),
  ('ensalada-templada-de-lentejas-y-huevo', 'huevo',                        2,   4, 'unit',  'cocidos',    false),
  ('ensalada-templada-de-lentejas-y-huevo', 'pimiento-rojo',                3,   1, 'unit',  'picado',     false),
  ('ensalada-templada-de-lentejas-y-huevo', 'cebolla',                      4, 0.5, 'unit',  'picada fina', false),
  ('ensalada-templada-de-lentejas-y-huevo', 'tomate',                       5,   2, 'unit',  'en dados',   false),
  ('ensalada-templada-de-lentejas-y-huevo', 'aceite-de-oliva-virgen-extra', 6,   1, 'tbsp',  null,         false),
  ('ensalada-templada-de-lentejas-y-huevo', 'sal',                          7,   1, 'pinch', null,         false),

  ('tofu-al-horno-con-pimiento-y-calabacin', 'tofu-firme',                   1, 400, 'g',     'en dados',   false),
  ('tofu-al-horno-con-pimiento-y-calabacin', 'pimiento-rojo',                2,   1, 'unit',  'en trozos',  false),
  ('tofu-al-horno-con-pimiento-y-calabacin', 'calabacin',                    3,   1, 'unit',  'en trozos',  false),
  ('tofu-al-horno-con-pimiento-y-calabacin', 'cebolla',                      4, 0.5, 'unit',  'en gajos',   false),
  ('tofu-al-horno-con-pimiento-y-calabacin', 'pimenton-dulce',               5,   1, 'tsp',   null,         false),
  ('tofu-al-horno-con-pimiento-y-calabacin', 'aceite-de-oliva-virgen-extra', 6,   1, 'tbsp',  null,         false),
  ('tofu-al-horno-con-pimiento-y-calabacin', 'sal',                          7,   1, 'pinch', null,         false),

  ('manzana-con-almendras', 'manzana',             1,  2, 'unit', null, false),
  ('manzana-con-almendras', 'almendras-naturales', 2, 30, 'g',    null, false),

  ('yogur-natural-con-nueces-y-canela', 'yogur-natural-sin-azucar', 1,  2, 'unit', null,        false),
  ('yogur-natural-con-nueces-y-canela', 'nueces',                   2, 20, 'g',    'troceadas', false),
  ('yogur-natural-con-nueces-y-canela', 'canela-molida',            3,  1, 'tsp',  null,        false),

  ('batido-de-cacao-platano-y-bebida-de-soja', 'bebida-de-soja-sin-azucar', 1, 400, 'ml',   null,      false),
  ('batido-de-cacao-platano-y-bebida-de-soja', 'platano',                   2,   2, 'unit', 'maduros', false),
  ('batido-de-cacao-platano-y-bebida-de-soja', 'cacao-puro-en-polvo',       3,   1, 'tbsp', null,      false)
) as v(recipe_slug, ingredient_slug, pos, qty, unit, prep, optional)
join public.recipes r     on r.slug = v.recipe_slug
join public.ingredients i on i.slug = v.ingredient_slug and i.created_by is null
where not exists (
  select 1 from public.recipe_ingredients x
  where x.recipe_id = r.id and x.ingredient_id = i.id and x.position = v.pos
);

-- -----------------------------------------------------------------------------
-- Equipamiento
-- -----------------------------------------------------------------------------
insert into public.recipe_equipment (recipe_id, equipment_code)
select r.id, v.code
from (values
  ('tostadas-integrales-con-aguacate-y-tomate',              'no_cook'),
  ('revuelto-de-huevos-con-espinacas-y-champinones',         'stovetop'),
  ('bol-de-queso-batido-con-frutos-rojos-y-chia',            'no_cook'),
  ('porridge-de-avena-con-bebida-de-soja-manzana-y-canela',  'stovetop'),
  ('tortitas-de-avena-y-platano',                            'blender'),
  ('tortitas-de-avena-y-platano',                            'stovetop'),
  ('lentejas-estofadas-con-verduras',                        'stovetop'),
  ('tofu-salteado-con-brocoli-y-arroz-integral',             'stovetop'),
  ('ensalada-de-garbanzos-con-pepino-tomate-y-aguacate',     'no_cook'),
  ('tortilla-de-patata-y-calabacin',                         'stovetop'),
  ('crema-de-calabacin',                                     'stovetop'),
  ('crema-de-calabacin',                                     'blender'),
  ('pasta-integral-con-tomate-y-atun',                       'stovetop'),
  ('merluza-al-horno-con-patata-y-pimiento',                 'oven'),
  ('pavo-a-la-plancha-con-boniato-asado-y-ensalada',         'oven'),
  ('pavo-a-la-plancha-con-boniato-asado-y-ensalada',         'stovetop'),
  ('bol-de-quinoa-alubias-aguacate-y-zanahoria',             'stovetop'),
  ('salteado-de-tofu-champinones-y-espinacas',               'stovetop'),
  ('curry-suave-de-garbanzos-y-espinacas',                   'stovetop'),
  ('ensalada-templada-de-lentejas-y-huevo',                  'stovetop'),
  ('tofu-al-horno-con-pimiento-y-calabacin',                 'oven'),
  ('manzana-con-almendras',                                  'no_cook'),
  ('yogur-natural-con-nueces-y-canela',                      'no_cook'),
  ('batido-de-cacao-platano-y-bebida-de-soja',               'blender')
) as v(slug, code)
join public.recipes r on r.slug = v.slug
on conflict do nothing;
