"""Desayunos, meriendas y postres saludables."""
import itertools

from kit import AOVE, I, cap, pick, recipe, scale, y

B = '{breakfast}'
BS = '{breakfast,snack}'
S = '{snack}'

FRUIT = [
    ('plátano', [I('platano', 1, 'unit', 'en rodajas')]), ('fresas', [I('fresas', 100, 'g', 'troceadas')]), ('arándanos', [I('arandanos', 70)]),
    ('frambuesas', [I('frambuesas', 70)]), ('kiwi', [I('kiwi', 1, 'unit', 'en dados')]), ('mango', [I('mango', 0.5, 'unit', 'en dados')]),
    ('manzana', [I('manzana', 0.5, 'unit', 'rallada')]), ('pera', [I('pera', 0.5, 'unit', 'en dados')]), ('melocotón', [I('melocoton', 1, 'unit', 'en dados')]),
    ('piña', [I('pina', 100, 'g', 'en dados')]), ('higos', [I('higos', 2, 'unit', 'en cuartos')]), ('granada', [I('granada', 0.25, 'unit', 'desgranada')]),
    ('cerezas', [I('cerezas', 80, 'g', 'deshuesadas')]), ('naranja', [I('naranja', 1, 'unit', 'en gajos')]), ('mandarina', [I('mandarina', 1, 'unit', 'en gajos')]),
    ('uvas', [I('uvas', 80, 'g', 'en mitades')]),
]
FR = dict(FRUIT)
TOP = [
    ('nueces', [I('nueces', 15)]), ('almendras', [I('almendras-naturales', 15)]), ('avellanas', [I('avellanas-tostadas', 15)]),
    ('pistachos', [I('pistachos-naturales', 12)]), ('pipas de calabaza', [I('pipas-de-calabaza', 10)]), ('semillas de chía', [I('semillas-de-chia', 8)]),
    ('lino molido', [I('semillas-de-lino-molidas', 8)]), ('cacao', [I('cacao-puro-en-polvo', 0.5, 'tbsp')]), ('canela', [I('canela-molida', 0.5, 'tsp')]),
    ('crema de cacahuete', [I('crema-de-cacahuete-100', 0.5, 'tbsp')]), ('crema de almendras', [I('crema-de-almendras-100', 0.5, 'tbsp')]),
    ('coco rallado', [I('coco-rallado', 6)]), ('copos de avena', [I('copos-de-avena-integral', 20)]),
]
TP = dict(TOP)


# =============================================================================
# 18. Boles de yogur, kéfir, queso batido y requesón
# =============================================================================
def yogurt_bowls():
    bases = [('Yogur natural', [I('yogur-natural-sin-azucar', 1, 'unit')]), ('Yogur griego', [I('yogur-griego-natural', 1, 'unit')]),
             ('Kéfir', [I('kefir-natural', 200, 'ml')]), ('Queso batido', [I('queso-fresco-batido-desnatado', 150)]), ('Requesón', [I('requeson', 120)])]
    out = []
    for (bn, bi), (f1, f1i), (t1, t1i), (t2, t2i) in itertools.product(bases, FRUIT, TOP[:7], TOP[7:]):
        title = f"{bn} con {f1}, {t1} y {t2}"
        steps = [(f"Pon {bn.lower()} en un bol.", 1), (f"Añade {f1} y reparte {t1} y {t2} por encima.", 3)]
        desc = pick(['Desayuno o merienda en 3 minutos, sin azúcar añadido.', f"Lácteo fermentado con {f1} y un toque crujiente.",
                     'Bol fresco con proteína, fruta y grasas buenas.'], title)
        ings = scale(bi + f1i + t1i + t2i, 1)
        out.append(recipe(title, desc, steps, None, 4, 0, 1, 'easy', BS, ['no_cook'], ings, 'yogurt'))
    return out


# =============================================================================
# 19. Porridge, gachas y avena remojada
# =============================================================================
def porridge():
    liquids = [('leche', [I('leche-semidesnatada', 250, 'ml')]), ('bebida de soja', [I('bebida-de-soja-sin-azucar', 250, 'ml')]),
               ('bebida de avena', [I('bebida-de-avena-sin-azucar', 250, 'ml')]), ('bebida de almendras', [I('bebida-de-almendras-sin-azucar', 250, 'ml')])]
    out = []
    for (ln, li), (f1, f1i), (t1, t1i) in itertools.product(liquids, FRUIT, TOP):
        for kind in ('Porridge', 'Avena remojada'):
            title = f"{kind} con {ln}, {f1} y {t1}"
            if kind == 'Porridge':
                steps = [(f"Calienta la {ln} con la avena a fuego medio, removiendo, 5 minutos.", 6),
                         ('Retira del fuego y deja reposar 1 minuto para que espese.', 1), (f"Sirve con {f1} y {t1}.", 2)]
                eq, cook = ['stovetop'], 7
            else:
                steps = [(f"Mezcla la avena con la {ln} en un tarro.", 2), ('Tapa y deja en la nevera toda la noche.', 0),
                         (f"Por la mañana, añade {f1} y {t1}.", 2)]
                eq, cook = ['no_cook'], 0
            desc = pick(['Desayuno de avena saciante y sin azúcar añadido.', f"Avena cremosa con {f1}: energía para toda la mañana.",
                         'Cereal integral, fruta y un toque crujiente para empezar el día.'], title)
            ings = scale([I('copos-de-avena-integral', 45)] + li + f1i + t1i, 1)
            out.append(recipe(title, desc, steps, None, 3, cook, 1, 'easy', B, eq, ings, 'oats'))
    return out


# =============================================================================
# 20. Batidos y smoothie bowls
# =============================================================================
def smoothies():
    bases = [('leche', [I('leche-semidesnatada', 200, 'ml')]), ('kéfir', [I('kefir-natural', 200, 'ml')]), ('bebida de soja', [I('bebida-de-soja-sin-azucar', 200, 'ml')]),
             ('bebida de avena', [I('bebida-de-avena-sin-azucar', 200, 'ml')]), ('yogur', [I('yogur-natural-sin-azucar', 1, 'unit'), I('leche-semidesnatada', 80, 'ml')])]
    pairs = [('plátano', 'fresas'), ('plátano', 'arándanos'), ('mango', 'piña'), ('plátano', 'cacao'), ('kiwi', 'manzana'), ('melocotón', 'frambuesas'),
             ('pera', 'espinacas'), ('plátano', 'crema de cacahuete'), ('fresas', 'avena'), ('mango', 'naranja'), ('cerezas', 'plátano'), ('piña', 'kale')]
    extra = {'cacao': [I('cacao-puro-en-polvo', 1, 'tbsp')], 'espinacas': [I('espinacas-frescas', 30)], 'crema de cacahuete': [I('crema-de-cacahuete-100', 1, 'tbsp')],
             'avena': [I('copos-de-avena-integral', 25)], 'kale': [I('kale', 20)]}
    out = []
    for (bn, bi), (a, b), kind in itertools.product(bases, pairs, ('Batido', 'Smoothie bowl')):
        if kind == 'Smoothie bowl' and bn not in ('yogur', 'kéfir', 'bebida de soja'):
            continue
        title = f"{kind} de {a} y {b} con {bn}" if kind == 'Batido' else f"Smoothie bowl de {a} y {b}"
        if kind == 'Smoothie bowl' and bn != 'yogur':
            title += f" con {bn}"
        fi = FR.get(a, []) + (FR.get(b) or extra.get(b, []))
        steps = [('Pon todos los ingredientes en el vaso de la batidora.', 2), ('Tritura hasta que quede fino y cremoso.', 1)]
        if kind == 'Smoothie bowl':
            steps.append(('Sírvelo en un bol y decóralo con unas semillas y fruta troceada.', 2))
        ti = [I('semillas-de-chia', 5)] if kind == 'Smoothie bowl' else []
        desc = pick(['Desayuno para llevar en 3 minutos, sin azúcar añadido.', f"Batido cremoso de {a} y {b}, dulce solo con la fruta.",
                     'Perfecto después de entrenar o para un desayuno con prisas.'], title)
        ings = scale(bi + fi + ti, 1)
        out.append(recipe(title, desc, steps, 'Usa la fruta congelada para que quede más espeso y fresquito.', 4, 0, 1, 'easy', BS, ['blender'], ings, 'smoothie'))
    return out


# =============================================================================
# 21. Pudin de chía
# =============================================================================
def chia():
    out = []
    liqs = [('bebida de soja', [I('bebida-de-soja-sin-azucar', 150, 'ml')]), ('leche', [I('leche-semidesnatada', 150, 'ml')]),
            ('bebida de coco y avena', [I('bebida-de-avena-sin-azucar', 150, 'ml'), I('coco-rallado', 5)]), ('kéfir', [I('kefir-natural', 150, 'ml')])]
    for (ln, li), (fn, fi) in itertools.product(liqs, FRUIT):
        title = f"Pudin de chía con {ln} y {fn}"
        steps = [(f"Mezcla la chía con la {ln} y la canela.", 2), ('Remueve a los 10 minutos y deja en la nevera al menos 4 horas.', 0), (f"Sirve con {fn} por encima.", 2)]
        desc = pick(['Se deja hecho la noche antes: desayuno sin prisas.', f"Pudin cremoso con {fn}, rico en fibra y omega 3.", 'Merienda dulce sin azúcar añadido.'], title)
        ings = scale([I('semillas-de-chia', 25)] + li + fi + [I('canela-molida', 0.25, 'tsp', None, True)], 1)
        out.append(recipe(title, desc, steps, None, 5, 0, 1, 'easy', BS, ['no_cook'], ings, 'chia'))
    return out


# =============================================================================
# 22. Tostadas
# =============================================================================
TOASTS = [
    ('aguacate y huevo', [I('aguacate', 0.5, 'unit'), I('huevo', 1, 'unit', 'a la plancha')], True),
    ('tomate y AOVE', [I('tomate', 1, 'unit', 'rallado')], False), ('tomate y jamón', [I('tomate', 1, 'unit', 'rallado'), I('jamon-serrano', 20)], False),
    ('hummus y pepino', [I('garbanzos-cocidos-en-bote', 50), I('tahini', 0.5, 'tbsp'), I('pepino', 0.25, 'unit')], False),
    ('requesón y tomate', [I('requeson', 60), I('tomate', 0.5, 'unit')], False), ('queso fresco y tomate', [I('queso-fresco-de-burgos', 50), I('tomate', 0.5, 'unit')], False),
    ('salmón ahumado y aguacate', [I('salmon-ahumado', 30), I('aguacate', 0.5, 'unit')], False), ('atún y pimientos', [I('atun-en-lata-en-aove', 40), I('pimientos-del-piquillo', 1, 'unit')], False),
    ('sardinas y cebolla morada', [I('sardinas-en-lata-en-aove', 50), I('cebolla-morada', 0.1, 'unit')], False), ('caballa y tomate', [I('melva-o-caballa-en-lata-en-aove', 50), I('tomate', 0.5, 'unit')], False),
    ('crema de cacahuete y fresas', [I('crema-de-cacahuete-100', 1, 'tbsp'), I('fresas', 60)], False), ('crema de almendras y plátano', [I('crema-de-almendras-100', 1, 'tbsp'), I('platano', 0.5, 'unit')], False),
    ('ricotta e higos', [I('ricotta', 50), I('higos', 1, 'unit')], False), ('queso de cabra y pera', [I('queso-de-cabra', 30), I('pera', 0.5, 'unit')], False),
    ('revuelto de espinacas', [I('huevo', 1.5, 'unit'), I('espinacas-frescas', 30)], True), ('champiñones y huevo', [I('champinones', 60), I('huevo', 1, 'unit')], True),
    ('aguacate y tomate cherry', [I('aguacate', 0.5, 'unit'), I('tomate-cherry', 50)], False), ('pavo y aguacate', [I('pechuga-de-pavo', 50, 'g', 'a la plancha'), I('aguacate', 0.35, 'unit')], True),
    ('tomate, aguacate y feta', [I('tomate', 0.5, 'unit'), I('aguacate', 0.35, 'unit'), I('queso-feta', 20)], False), ('mozzarella y tomate', [I('mozzarella-fresca', 40), I('tomate', 0.5, 'unit'), I('albahaca-fresca', 0.5, 'tbsp')], False),
    ('hummus de remolacha', [I('remolacha-cocida', 0.5, 'unit'), I('garbanzos-cocidos-en-bote', 40), I('tahini', 0.5, 'tbsp')], False),
    ('tortilla francesa y tomate', [I('huevo', 1.5, 'unit'), I('tomate', 0.5, 'unit')], True), ('requesón y mermelada de frutos rojos casera', [I('requeson', 50), I('frambuesas', 50), I('semillas-de-chia', 4)], False),
    ('queso batido y kiwi', [I('queso-fresco-batido-desnatado', 60), I('kiwi', 1, 'unit')], False), ('tofu revuelto', [I('tofu-firme', 80), I('curcuma-molida', 0.25, 'tsp')], True),
]


def toasts():
    out = []
    for (tn, ti, cooked), (bn, bslug) in itertools.product(TOASTS, [('integral', 'pan-100-integral'), ('de centeno', 'pan-de-centeno-integral')]):
        title = f"Tostada {bn} con {tn}"
        steps = [('Tuesta el pan.', 3)]
        if cooked:
            steps.append(('Prepara la parte caliente en una sartén con unas gotas de AOVE: 2 o 3 minutos.', 3))
        steps += [(f"Reparte {tn} sobre el pan y termina con un hilo de AOVE y una pizca de sal.", 2)]
        desc = pick(['Tostada completa para desayunar o merendar en 5 minutos.', f"Pan {bn} crujiente con {tn}.",
                     'Desayuno salado o dulce, con pan de verdad y buenos ingredientes.'], title)
        meals = BS if not cooked else '{breakfast,dinner}'
        ings = scale([I(bslug, 60, 'g', 'en 2 rebanadas')] + ti + [I(AOVE, 0.25, 'tbsp'), I('sal', 1, 'pinch')], 1)
        out.append(recipe(title, desc, steps, None, 4, 3 + (3 if cooked else 0), 1, 'easy', meals, ['stovetop'] if cooked else ['no_cook'], ings, 'toast'))
    return out


# =============================================================================
# 23. Tortitas, crepes y bizcochos
# =============================================================================
def pancakes():
    out = []
    flav = [('plátano', [I('platano', 1, 'unit')]), ('manzana a la canela', [I('manzana', 0.5, 'unit'), I('canela-molida', 0.5, 'tsp')]),
            ('cacao', [I('cacao-puro-en-polvo', 1, 'tbsp'), I('platano', 0.5, 'unit')]), ('arándanos', [I('arandanos', 60), I('platano', 0.5, 'unit')]),
            ('calabaza especiada', [I('calabaza', 60), I('canela-molida', 0.5, 'tsp'), I('jengibre-molido', 1, 'pinch')]),
            ('zanahoria', [I('zanahoria', 0.5, 'unit', 'rallada'), I('canela-molida', 0.25, 'tsp')]), ('queso batido', [I('queso-fresco-batido-desnatado', 60), I('esencia-de-vainilla', 0.25, 'tsp')])]
    tops = [('fresas', FR['fresas']), ('yogur y nueces', [I('yogur-natural-sin-azucar', 0.5, 'unit'), I('nueces', 10)]),
            ('crema de cacahuete', [I('crema-de-cacahuete-100', 0.5, 'tbsp')]), ('frutos rojos', [I('frambuesas', 40), I('arandanos', 30)])]
    for (fn, fi), (tn, ti) in itertools.product(flav, tops):
        title = f"Tortitas de avena y {fn} con {tn}"
        steps = [('Tritura la avena con el huevo, la leche y el resto de ingredientes de la masa.', 3),
                 ('Haz las tortitas en una sartén antiadherente con unas gotas de AOVE, 2 minutos por cada lado.', 10), (f"Sirve con {tn}.", 1)]
        desc = pick(['Tortitas esponjosas sin harina refinada ni azúcar añadido.', f"Desayuno de fin de semana con {fn}.", 'Gustan a los peques y se pueden congelar.'], title)
        ings = scale([I('copos-de-avena-integral', 40), I('huevo', 1, 'unit'), I('leche-semidesnatada', 50, 'ml')] + fi + ti + [I(AOVE, 0.25, 'tbsp')], 1)
        out.append(recipe(title, desc, steps, None, 5, 10, 1, 'easy', B, ['stovetop', 'blender'], ings, 'pancake'))
    for fn, fi in [('plátano y nueces', [I('platano', 3, 'unit'), I('nueces', 40)]), ('manzana y canela', [I('manzana', 2, 'unit'), I('canela-molida', 1, 'tsp')]),
                   ('zanahoria y especias', [I('zanahoria', 2, 'unit'), I('canela-molida', 1, 'tsp'), I('nuez-moscada-molida', 1, 'pinch')]),
                   ('cacao y plátano', [I('cacao-puro-en-polvo', 2, 'tbsp'), I('platano', 2, 'unit')]), ('arándanos y limón', [I('arandanos', 120), I('limon', 1, 'unit', 'ralladura'), I('platano', 2, 'unit')]),
                   ('calabaza', [I('calabaza', 250), I('canela-molida', 1, 'tsp'), I('datiles', 4, 'unit')]), ('naranja y almendra', [I('naranja', 1, 'unit'), I('almendras-naturales', 40), I('datiles', 4, 'unit')])]:
        for kind in ('Bizcocho', 'Muffins'):
            title = f"{kind} de {fn}"
            steps = [('Precalienta el horno a 180 °C.', 1), ('Tritura la avena hasta hacer harina y mézclala con la levadura.', 2),
                     ('Bate los huevos con la fruta machacada, el AOVE y el resto de ingredientes, y únelo con la harina.', 5),
                     ('Vierte en un molde (o en cápsulas) y hornea ' + ('35 minutos.' if kind == 'Bizcocho' else '20 minutos.'), 35 if kind == 'Bizcocho' else 20)]
            desc = pick(['Hecho con harina de avena y endulzado solo con fruta.', 'Para desayunos y meriendas de toda la semana.', 'Sin azúcar ni harina refinada, y esponjoso.'], title)
            ings = scale([I('copos-de-avena-integral', 50), I('huevo', 0.5, 'unit'), I('levadura-quimica', 0.25, 'tsp'), I(AOVE, 0.5, 'tbsp')] + [(s, q / 8, u, p, o) for s, q, u, p, o in fi], 8)
            out.append(recipe(title, desc, steps, 'Guárdalo en la nevera en un recipiente cerrado hasta 5 días.', 10, 35 if kind == 'Bizcocho' else 20, 8, 'easy', BS, ['oven', 'blender'], ings, 'bake'))
    return out


# =============================================================================
# 24. Meriendas: fruta con frutos secos, untables y bocados
# =============================================================================
def snacks():
    out = []
    nuts = [('nueces', [I('nueces', 20)]), ('almendras', [I('almendras-naturales', 20)]), ('avellanas', [I('avellanas-tostadas', 20)]),
            ('pistachos', [I('pistachos-naturales', 20)]), ('anacardos', [I('anacardos-naturales', 20)]), ('queso fresco', [I('queso-fresco-de-burgos', 50)]),
            ('yogur griego', [I('yogur-griego-natural', 1, 'unit')]), ('crema de cacahuete', [I('crema-de-cacahuete-100', 1, 'tbsp')])]
    for (fn, fi), (nn, ni) in itertools.product(FRUIT, nuts):
        title = f"{cap(fn)} con {nn}"
        steps = [(f"Lava y trocea {fn}.", 2), (f"Sirve con {nn}.", 1)]
        desc = pick(['Merienda de bolsillo: fruta y un poco de grasa buena para que sacie.', f"{cap(fn)} con {nn}, la merienda más sencilla.", 'Picoteo sano que se prepara en un minuto.'], title)
        out.append(recipe(title, desc, steps, None, 3, 0, 1, 'easy', S, ['no_cook'], scale(fi + ni, 1), 'snack'))
    spreads = [('Hummus clásico', [I('garbanzos-cocidos-en-bote', 200), I('tahini', 1, 'tbsp'), I('limon', 0.5, 'unit'), I('ajo', 0.5, 'unit')]),
               ('Hummus de remolacha', [I('garbanzos-cocidos-en-bote', 150), I('remolacha-cocida', 1, 'unit'), I('tahini', 1, 'tbsp'), I('limon', 0.5, 'unit')]),
               ('Hummus de pimiento asado', [I('garbanzos-cocidos-en-bote', 150), I('pimientos-del-piquillo', 3, 'unit'), I('tahini', 1, 'tbsp'), I('pimenton-dulce', 0.5, 'tsp')]),
               ('Hummus de calabaza', [I('garbanzos-cocidos-en-bote', 150), I('calabaza', 120), I('tahini', 1, 'tbsp'), I('comino-molido', 0.5, 'tsp')]),
               ('Hummus de alubias y albahaca', [I('alubias-blancas-cocidas-en-bote', 200), I('albahaca-fresca', 2, 'tbsp'), I('limon', 0.5, 'unit'), I('ajo', 0.5, 'unit')]),
               ('Hummus de lentejas', [I('lentejas-cocidas-en-bote', 200), I('tahini', 1, 'tbsp'), I('comino-molido', 0.5, 'tsp'), I('limon', 0.5, 'unit')]),
               ('Hummus de aguacate', [I('garbanzos-cocidos-en-bote', 150), I('aguacate', 1, 'unit'), I('lima', 1, 'unit'), I('cilantro-fresco', 1, 'tbsp')]),
               ('Paté de berenjena', [I('berenjena', 1, 'unit'), I('tahini', 1, 'tbsp'), I('limon', 0.5, 'unit'), I('ajo', 0.5, 'unit')]),
               ('Paté de sardinas y queso fresco', [I('sardinas-en-lata-en-aove', 100), I('queso-fresco-batido-desnatado', 100), I('limon', 0.25, 'unit')]),
               ('Paté de atún y huevo', [I('atun-al-natural-en-lata', 120), I('huevo', 2, 'unit', 'cocidos'), I('yogur-natural-sin-azucar', 1, 'unit')]),
               ('Guacamole', [I('aguacate', 2, 'unit'), I('tomate', 1, 'unit'), I('cebolla-morada', 0.25, 'unit'), I('lima', 1, 'unit'), I('cilantro-fresco', 1, 'tbsp')]),
               ('Tzatziki', [I('yogur-griego-natural', 2, 'unit'), I('pepino', 0.5, 'unit'), I('ajo', 0.5, 'unit'), I('eneldo-fresco', 1, 'tbsp')])]
    crud = [('con crudités', [I('zanahoria', 2, 'unit'), I('pepino', 0.5, 'unit'), I('apio', 2, 'unit')]),
            ('con palitos de pan integral', [I('pan-100-integral', 120)])]
    for (sn, si), (cn, ci) in itertools.product(spreads, crud):
        title = f"{sn} {cn}"
        steps = [('Tritura todos los ingredientes del untable con el AOVE, la sal y un poco de agua fría hasta que quede cremoso.', 4),
                 ('Corta las verduras en bastones (o tuesta el pan) para mojar.', 5)]
        desc = pick(['Untable casero para picar sano.', 'Para mojar en el aperitivo o en la merienda.', 'Aguanta 4 días en la nevera en un recipiente cerrado.'], title)
        ings = scale(si + ci + [I(AOVE, 1, 'tbsp'), I('sal', 1, 'pinch')], 1)
        out.append(recipe(title, desc, steps, None, 10, 0, 4, 'easy', S, ['blender'], ings, 'spread'))
    bites = [
        ('Bolitas de avena, dátiles y cacao', [I('copos-de-avena-integral', 80), I('datiles', 8, 'unit'), I('cacao-puro-en-polvo', 2, 'tbsp')]),
        ('Bolitas de almendra y coco', [I('almendras-naturales', 100), I('datiles', 8, 'unit'), I('coco-rallado', 20)]),
        ('Bolitas de cacahuete y avena', [I('crema-de-cacahuete-100', 3, 'tbsp'), I('copos-de-avena-integral', 80), I('datiles', 6, 'unit')]),
        ('Barritas de avena y frutos secos', [I('copos-de-avena-integral', 150), I('platano', 2, 'unit'), I('nueces', 40), I('almendras-naturales', 40)]),
        ('Garbanzos crujientes al pimentón', [I('garbanzos-cocidos-en-bote', 400), I('pimenton-de-la-vera-picante', 1, 'tsp')]),
        ('Garbanzos crujientes al curry', [I('garbanzos-cocidos-en-bote', 400), I('curry-en-polvo', 1, 'tsp')]),
        ('Chips de kale al horno', [I('kale', 150), I('levadura-nutricional', 1, 'tbsp')]),
        ('Chips de boniato en airfryer', [I('boniato', 2, 'unit'), I('pimenton-dulce', 0.5, 'tsp')]),
        ('Edamame con sésamo y lima', [I('edamame-congelado', 300), I('semillas-de-sesamo', 2, 'tsp'), I('lima', 1, 'unit')]),
        ('Huevos rellenos de atún', [I('huevo', 6, 'unit'), I('atun-al-natural-en-lata', 80), I('yogur-natural-sin-azucar', 1, 'unit')]),
        ('Huevos rellenos de aguacate', [I('huevo', 6, 'unit'), I('aguacate', 1, 'unit'), I('lima', 0.5, 'unit')]),
        ('Brochetas de fruta con yogur', [I('fresas', 150), I('kiwi', 2, 'unit'), I('pina', 150), I('yogur-griego-natural', 1, 'unit')]),
        ('Chocolate negro con almendras', [I('chocolate-negro-85', 40), I('almendras-naturales', 40)]),
        ('Mix de frutos secos y pasas', [I('nueces', 40), I('almendras-naturales', 40), I('avellanas-tostadas', 40), I('pasas', 40)]),
        ('Rollitos de pavo y queso fresco', [I('pechuga-de-pavo', 150, 'g', 'a la plancha en filetes finos'), I('queso-fresco-de-burgos', 120)]),
        ('Pepino relleno de atún', [I('pepino', 2, 'unit'), I('atun-al-natural-en-lata', 120), I('cebolleta', 0.5, 'unit')]),
        ('Tomates cherry con mozzarella y albahaca', [I('tomate-cherry', 250), I('mozzarella-fresca', 125), I('albahaca-fresca', 2, 'tbsp')]),
        ('Manzana asada con canela', [I('manzana', 4, 'unit'), I('canela-molida', 1, 'tsp'), I('nueces', 30)]),
        ('Pera asada con canela y yogur', [I('pera', 4, 'unit'), I('canela-molida', 1, 'tsp'), I('yogur-griego-natural', 2, 'unit')]),
        ('Helado de plátano y cacao', [I('platano', 4, 'unit', 'congelado'), I('cacao-puro-en-polvo', 2, 'tbsp')]),
        ('Helado de mango y yogur', [I('mango', 2, 'unit', 'congelado'), I('yogur-griego-natural', 2, 'unit')]),
        ('Mousse de chocolate y aguacate', [I('aguacate', 2, 'unit'), I('cacao-puro-en-polvo', 3, 'tbsp'), I('platano', 1, 'unit'), I('datiles', 4, 'unit')]),
        ('Natillas de chía y vainilla', [I('semillas-de-chia', 60), I('leche-semidesnatada', 400, 'ml'), I('esencia-de-vainilla', 1, 'tsp'), I('canela-molida', 0.5, 'tsp')]),
        ('Compota de manzana y pera', [I('manzana', 2, 'unit'), I('pera', 2, 'unit'), I('canela-molida', 0.5, 'tsp')]),
    ]
    for name, bi in bites:
        oven = any(k in name for k in ('crujientes', 'Chips', 'asada', 'Barritas'))
        eq = ['oven'] if oven else (['blender'] if any(k in name for k in ('Bolitas', 'Helado', 'Mousse', 'Compota')) else ['no_cook'])
        if 'Huevos' in name or 'Edamame' in name or 'Compota' in name or 'Rollitos' in name:
            eq = ['stovetop']
        steps = [('Prepara y trocea los ingredientes.', 5),
                 ('Hornea a 200 °C hasta que esté dorado y crujiente (15-25 minutos), vigilando el final.' if oven else
                  'Mezcla (o tritura) los ingredientes y forma o reparte las porciones.', 20 if oven else 5),
                 ('Deja enfriar y guarda en un recipiente cerrado.', 0)]
        desc = pick(['Merienda casera para tener siempre a mano.', 'Un capricho saludable, sin azúcar añadido.', 'Picoteo para compartir hecho con ingredientes de verdad.'], name)
        ings = scale(bi + ([I(AOVE, 0.5, 'tbsp'), I('sal', 1, 'pinch')] if any(k in name for k in ('crujientes', 'Chips', 'Edamame', 'Huevos', 'Pepino', 'Tomates', 'Rollitos')) else []), 1)
        out.append(recipe(name, desc, steps, None, 10, 20 if oven else 5, 4, 'easy', S, eq, ings, 'bite'))
    return out
