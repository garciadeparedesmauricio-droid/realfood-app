"""Postres de comida real sin azúcar añadido.

El dulzor sale de la fruta madura, los dátiles, las pasas o el boniato. Las
cantidades son las de la receta completa (no por ración).
"""
from kit import AOVE, I, merge, recipe

S = '{snack}'
CANELA = I('canela-molida', 1, 'tsp')
VAINILLA = I('esencia-de-vainilla', 1, 'tsp')
YEAST = I('levadura-quimica', 2, 'tsp')
PINCH = I('sal', 1, 'pinch')


def _r(title, desc, steps, tip, prep, cook, serv, eq, ings, diff='easy'):
    return recipe(title, desc, steps, tip, prep, cook, serv, diff, S, eq, merge(ings), 'dessert')


# -----------------------------------------------------------------------------
# Bizcochos (molde de 20-22 cm, 8 raciones)
# -----------------------------------------------------------------------------
CAKES = [
    ('Bizcocho de yogur y limón', 'El bizcocho de yogur de siempre, endulzado con dátiles.',
     [I('yogur-natural-sin-azucar', 1, 'unit'), I('limon', 1, 'unit', 'ralladura y zumo'), I('datiles', 8, 'unit', 'deshuesados')], 'la ralladura de limón'),
    ('Bizcocho de pera y jengibre', 'Jugoso, especiado y con trozos de pera.',
     [I('pera', 2, 'unit', 'una triturada y otra en dados'), I('jengibre-molido', 1, 'tsp'), I('datiles', 6, 'unit', 'deshuesados')], 'los dados de pera'),
    ('Bizcocho de frambuesa y almendra', 'Esponjoso, con frambuesas que se funden al hornear.',
     [I('harina-de-almendra', 80), I('frambuesas', 125), I('platano', 2, 'unit', 'maduros')], 'las frambuesas'),
    ('Bizcocho de boniato y canela', 'El boniato asado lo hace dulce y muy tierno.',
     [I('boniato', 300, 'g', 'asado y sin piel'), CANELA, I('datiles', 4, 'unit', 'deshuesados')], None),
    ('Bizcocho de higos y nueces', 'Bizcocho otoñal con higos frescos y nueces.',
     [I('higos', 6, 'unit', 'en cuartos'), I('nueces', 60, 'g', 'troceadas'), I('platano', 2, 'unit', 'maduros')], 'los higos y las nueces'),
    ('Bizcocho de chocolate negro y avellanas', 'Para los muy chocolateros, con chocolate 85 %.',
     [I('cacao-puro-en-polvo', 3, 'tbsp'), I('chocolate-negro-85', 50, 'g', 'picado'), I('avellanas-tostadas', 50, 'g', 'troceadas'), I('platano', 2, 'unit', 'maduros'), I('datiles', 4, 'unit', 'deshuesados')], 'el chocolate y las avellanas'),
    ('Bizcocho de coco y piña', 'Tropical y jugoso, con trozos de piña natural.',
     [I('coco-rallado', 50), I('pina', 200, 'g', 'en dados pequeños'), I('platano', 2, 'unit', 'maduros')], 'la piña'),
    ('Bizcocho de ciruelas y canela', 'Con ciruelas frescas que quedan melosas al hornear.',
     [I('ciruela', 5, 'unit', 'en gajos'), CANELA, I('datiles', 8, 'unit', 'deshuesados')], 'la mitad de las ciruelas (el resto, por encima)'),
    ('Bizcocho de manzana y pasas', 'Como el de la abuela, sin azúcar: lo endulzan la manzana y las pasas.',
     [I('manzana', 2, 'unit', 'una rallada y otra en láminas'), I('pasas', 60), CANELA, I('datiles', 4, 'unit', 'deshuesados')], 'las pasas'),
    ('Bizcocho de mandarina entera', 'Se tritura la mandarina con piel: aroma intenso y miga húmeda.',
     [I('mandarina', 3, 'unit', 'enteras, sin pepitas'), I('harina-de-almendra', 60), I('datiles', 8, 'unit', 'deshuesados')], None),
]


def cakes():
    out = []
    for title, desc, extra, fold in CAKES:
        steps = [('Precalienta el horno a 180 °C y forra un molde de 20-22 cm con papel de horno.', 3),
                 ('Tritura los huevos con los dátiles o el plátano, el aceite y la parte húmeda de la receta hasta que quede espumoso.', 5),
                 ('Añade la harina, la levadura y la sal y mezcla con una espátula sin batir de más.', 3)]
        if fold:
            steps.append((f"Incorpora {fold} con movimientos envolventes.", 2))
        steps += [('Vierte en el molde y hornea 35-40 minutos, hasta que un palillo salga limpio.', 40),
                  ('Deja templar 15 minutos antes de desmoldar.', 0)]
        ings = [I('huevo', 3, 'unit'), I('harina-integral-de-trigo', 150), I(AOVE, 60, 'ml'), YEAST, PINCH] + extra
        if not any(i[0] in ('datiles', 'platano', 'pasas') for i in extra):
            ings.append(I('datiles', 6, 'unit', 'deshuesados'))
        tip = 'Si los dátiles están secos, déjalos 10 minutos en agua caliente para que se trituren mejor.'
        out.append(_r(title, desc, steps, tip, 15, 40, 8, ['oven', 'blender'], ings))
    return out


# -----------------------------------------------------------------------------
# Natillas, flanes y arroz con leche
# -----------------------------------------------------------------------------
def creams():
    out = []
    natillas = [
        ('Natillas de vainilla', 'Natillas caseras espesadas solo con huevo.', [VAINILLA, I('limon', 0.5, 'unit', 'solo la piel'), I('canela-molida', 0.5, 'tsp', 'para decorar')]),
        ('Natillas de cacao', 'Natillas de chocolate con cacao puro.', [I('cacao-puro-en-polvo', 2, 'tbsp'), VAINILLA]),
        ('Natillas de canela y limón', 'Con el aroma de la crema catalana, sin azúcar quemado.', [I('limon', 1, 'unit', 'solo la piel'), I('canela-molida', 1, 'tsp')]),
        ('Natillas de plátano', 'Muy suaves, el plátano maduro aporta todo el dulzor.', [I('platano', 1, 'unit', 'muy maduro'), VAINILLA]),
        ('Natillas de calabaza y especias', 'Natillas otoñales con calabaza asada.', [I('calabaza', 200, 'g', 'asada'), CANELA, I('nuez-moscada-molida', 1, 'pinch')]),
        ('Natillas de coco', 'Con leche de coco, cremosas y exóticas.', [I('leche-de-coco', 200, 'ml'), I('coco-rallado', 10, 'g', 'para decorar')]),
    ]
    for title, desc, extra in natillas:
        steps = [('Calienta la leche con los aromas (piel de limón, canela o vainilla) sin que llegue a hervir y deja infusionar 10 minutos.', 12),
                 ('Tritura las yemas y los huevos con los dátiles y el resto de ingredientes hasta que no queden grumos.', 4),
                 ('Retira la piel de limón, añade la mezcla a la leche y cuece a fuego suave sin dejar de remover hasta que napé la cuchara, sin que hierva.', 10),
                 ('Reparte en cuencos, deja enfriar y guarda en la nevera al menos 2 horas.', 0)]
        ings = [I('leche-semidesnatada', 500, 'ml'), I('huevo', 4, 'unit'), I('datiles', 6, 'unit', 'deshuesados')] + extra
        out.append(_r(title, desc, steps, 'Si se corta, pásala por la batidora: vuelve a quedar fina.', 10, 15, 4, ['stovetop', 'blender'], ings))

    flans = [
        ('Flan de huevo', 'El flan de toda la vida, cuajado al baño maría y sin caramelo.', [VAINILLA]),
        ('Flan de coco', 'Con leche de coco y coco rallado.', [I('leche-de-coco', 200, 'ml'), I('coco-rallado', 20)]),
        ('Flan de café', 'Para los cafeteros: suave, con un toque de canela.', [I('cafe-espresso', 100, 'ml'), I('canela-molida', 0.5, 'tsp')]),
        ('Flan de calabaza', 'Cremoso y especiado, con calabaza asada.', [I('calabaza', 250, 'g', 'asada'), CANELA]),
        ('Flan de queso', 'Entre un flan y una tarta de queso.', [I('queso-fresco-batido-desnatado', 250), I('limon', 0.5, 'unit', 'ralladura')]),
    ]
    for title, desc, extra in flans:
        steps = [('Precalienta el horno a 160 °C y pon a calentar agua para el baño maría.', 3),
                 ('Tritura los huevos con la leche, los dátiles y el resto de ingredientes.', 4),
                 ('Reparte en flaneras, colócalas en una fuente con agua caliente y hornea 35-40 minutos.', 40),
                 ('Deja enfriar y refrigera al menos 3 horas antes de desmoldar.', 0)]
        ings = [I('huevo', 4, 'unit'), I('leche-semidesnatada', 350, 'ml'), I('datiles', 6, 'unit', 'deshuesados')] + extra
        out.append(_r(title, desc, steps, 'Sirve con fruta fresca troceada en lugar de caramelo.', 10, 40, 6, ['oven', 'blender'], ings))

    out.append(_r('Arroz con leche sin azúcar', 'Cremoso, con canela y limón, endulzado con dátiles.',
                  [('Cuece el arroz en la leche con la piel de limón y la rama de canela a fuego muy suave, removiendo a menudo.', 40),
                   ('Tritura los dátiles con un poco de la leche caliente y añádelos al final.', 3),
                   ('Retira la piel, reparte en cuencos y espolvorea canela.', 2)],
                  'Usa arroz redondo y remueve sin parar los últimos 10 minutos para que quede meloso.', 5, 45, 4, ['stovetop', 'blender'],
                  [I('arroz-redondo', 120), I('leche-entera', 1000, 'ml'), I('limon', 1, 'unit', 'solo la piel'), CANELA, I('datiles', 8, 'unit', 'deshuesados')], 'medium'))
    out.append(_r('Arroz con leche de coco y mango', 'Versión tropical del arroz con leche.',
                  [('Cuece el arroz en la leche de coco y la leche a fuego muy suave, removiendo a menudo.', 40),
                   ('Endulza con los dátiles triturados y deja templar.', 3),
                   ('Sírvelo con el mango en dados por encima.', 2)],
                  None, 10, 45, 4, ['stovetop', 'blender'],
                  [I('arroz-redondo', 120), I('leche-de-coco', 400, 'ml'), I('leche-semidesnatada', 400, 'ml'), I('datiles', 6, 'unit', 'deshuesados'), I('mango', 1, 'unit', 'en dados')], 'medium'))
    return out


# -----------------------------------------------------------------------------
# Mousses y cremas frías
# -----------------------------------------------------------------------------
MOUSSES = [
    ('Mousse de chocolate y aguacate', 'Cremosa como la clásica, pero con aguacate.', [I('aguacate', 2, 'unit'), I('cacao-puro-en-polvo', 4, 'tbsp'), I('datiles', 8, 'unit', 'deshuesados'), I('bebida-de-almendras-sin-azucar', 80, 'ml'), VAINILLA]),
    ('Mousse de yogur griego y fresas', 'Ligera y muy fresca.', [I('yogur-griego-natural', 3, 'unit'), I('fresas', 250), I('datiles', 3, 'unit', 'deshuesados')]),
    ('Mousse de mango', 'Tropical, con yogur griego y mango maduro.', [I('mango', 2, 'unit'), I('yogur-griego-natural', 3, 'unit'), I('lima', 0.5, 'unit', 'su zumo')]),
    ('Mousse de queso batido y frambuesa', 'Alta en proteína y con mucho sabor.', [I('queso-fresco-batido-desnatado', 400), I('frambuesas', 200), I('datiles', 4, 'unit', 'deshuesados')]),
    ('Mousse de limón', 'Ácida y suave, sin nata ni azúcar.', [I('queso-fresco-batido-desnatado', 400), I('limon', 2, 'unit', 'ralladura y zumo'), I('datiles', 6, 'unit', 'deshuesados')]),
    ('Mousse de cacao y plátano', 'La más rápida: plátano, cacao y queso batido.', [I('platano', 2, 'unit', 'maduros'), I('cacao-puro-en-polvo', 2, 'tbsp'), I('queso-fresco-batido-desnatado', 250)]),
    ('Mousse de café', 'Suave, con café de verdad y un toque de cacao.', [I('queso-fresco-batido-desnatado', 400), I('cafe-espresso', 60, 'ml'), I('datiles', 6, 'unit', 'deshuesados'), I('cacao-puro-en-polvo', 1, 'tbsp', 'para espolvorear')]),
    ('Crema de ricotta con naranja y pistachos', 'Postre italiano exprés, sin horno.', [I('ricotta', 300), I('naranja', 1, 'unit', 'ralladura y gajos'), I('pistachos-naturales', 30, 'g', 'picados'), I('datiles', 3, 'unit', 'deshuesados')]),
]


def mousses():
    out = []
    for title, desc, ings in MOUSSES:
        steps = [('Tritura todos los ingredientes (salvo los de decorar) hasta que quede una crema lisa y esponjosa.', 5),
                 ('Reparte en vasitos y refrigera al menos 1 hora.', 0),
                 ('Decora justo antes de servir.', 2)]
        out.append(_r(title, desc, steps, 'Con la fruta y los lácteos bien fríos la mousse queda más firme.', 10, 0, 4, ['blender'], ings))
    out.append(_r('Tiramisú saludable', 'Capas de bizcocho de avena, café y crema de queso batido.',
                  [('Tritura el queso batido con los dátiles y la vainilla.', 4),
                   ('Mezcla los copos de avena con el huevo, el plátano y la levadura y hornea 15 minutos a 180 °C en una bandeja fina.', 20),
                   ('Corta el bizcocho, empápalo en café y alterna capas de bizcocho y crema en una fuente.', 8),
                   ('Espolvorea cacao y deja en la nevera al menos 4 horas.', 0)],
                  'Mejor de un día para otro.', 20, 15, 6, ['oven', 'blender'],
                  [I('queso-fresco-batido-desnatado', 500), I('datiles', 6, 'unit', 'deshuesados'), VAINILLA, I('copos-de-avena-integral', 120),
                   I('huevo', 2, 'unit'), I('platano', 1, 'unit', 'maduro'), I('levadura-quimica', 1, 'tsp'), I('cafe-espresso', 150, 'ml'),
                   I('cacao-puro-en-polvo', 2, 'tbsp')], 'medium'))
    return out


# -----------------------------------------------------------------------------
# Tartas de queso (molde de 20 cm, 8 raciones)
# -----------------------------------------------------------------------------
CHEESE = [
    ('Tarta de queso al horno', 'Cremosa por dentro y dorada por fuera.', [VAINILLA]),
    ('Tarta de queso y frambuesas', 'Con frambuesas por dentro y por encima.', [I('frambuesas', 200)]),
    ('Tarta de queso y arándanos', 'Con arándanos frescos que explotan al hornear.', [I('arandanos', 150)]),
    ('Tarta de queso al limón', 'Fresca y aromática, con ralladura de limón.', [I('limon', 1, 'unit', 'ralladura y zumo')]),
    ('Tarta de queso y calabaza', 'Ideal en otoño, con canela y calabaza asada.', [I('calabaza', 250, 'g', 'asada'), CANELA]),
    ('Tarta de queso y chocolate', 'Mitad tarta de queso, mitad bombón.', [I('cacao-puro-en-polvo', 3, 'tbsp'), I('chocolate-negro-85', 40, 'g', 'fundido')]),
    ('Tarta de ricotta y naranja', 'Inspirada en la pastiera italiana.', [I('naranja', 1, 'unit', 'ralladura y zumo'), I('ricotta', 250)]),
]


def cheesecakes():
    out = []
    for title, desc, extra in CHEESE:
        steps = [('Precalienta el horno a 180 °C. Tritura las almendras con 4 dátiles y aplasta la masa en el fondo de un molde de 20 cm.', 8),
                 ('Tritura el queso batido, el requesón, los huevos y el resto de dátiles hasta que quede fino.', 5),
                 ('Añade el sabor de la tarta y vierte sobre la base.', 3),
                 ('Hornea 40-45 minutos: el centro debe temblar un poco. Deja enfriar dentro del horno con la puerta entreabierta.', 45),
                 ('Refrigera al menos 4 horas antes de cortar.', 0)]
        ings = [I('almendras-naturales', 100), I('datiles', 12, 'unit', 'deshuesados'), I('queso-fresco-batido-desnatado', 400),
                I('requeson', 250), I('huevo', 3, 'unit')] + extra
        out.append(_r(title, desc, steps, 'No abras el horno durante los primeros 30 minutos o se agrietará.', 20, 45, 8, ['oven', 'blender'], ings, 'medium'))
    out.append(_r('Tarta de queso sin horno con fresas', 'Se cuaja con agar agar en la nevera, sin encender el horno.',
                  [('Tritura las almendras con los dátiles y aplasta la base en un molde de 20 cm.', 8),
                   ('Hierve la leche con el agar agar 2 minutos removiendo.', 4),
                   ('Tritura el queso batido, el requesón, los dátiles restantes y la leche con agar, y vierte sobre la base.', 4),
                   ('Refrigera 4 horas y cubre con las fresas laminadas.', 0)],
                  None, 20, 5, 8, ['stovetop', 'blender'],
                  [I('almendras-naturales', 100), I('datiles', 10, 'unit', 'deshuesados'), I('leche-semidesnatada', 150, 'ml'), I('agar-agar-en-polvo', 2, 'tsp'),
                   I('queso-fresco-batido-desnatado', 400), I('requeson', 200), I('fresas', 250)], 'medium'))
    return out


# -----------------------------------------------------------------------------
# Galletas (12 galletas, 6 raciones)
# -----------------------------------------------------------------------------
COOKIES = [
    ('Galletas de avena, plátano y chocolate', [I('platano', 2, 'unit', 'maduros'), I('chocolate-negro-85', 30, 'g', 'picado')]),
    ('Galletas de avena y pasas', [I('platano', 1, 'unit', 'maduro'), I('pasas', 50), CANELA]),
    ('Galletas de almendra y naranja', [I('harina-de-almendra', 100), I('naranja', 1, 'unit', 'ralladura'), I('datiles', 6, 'unit', 'deshuesados'), I('huevo', 1, 'unit')]),
    ('Galletas de crema de cacahuete', [I('crema-de-cacahuete-100', 120), I('platano', 1, 'unit', 'maduro'), I('huevo', 1, 'unit')]),
    ('Galletas de coco y avena', [I('coco-rallado', 50), I('platano', 2, 'unit', 'maduros')]),
    ('Galletas de avena y manzana', [I('manzana', 1, 'unit', 'rallada'), I('datiles', 4, 'unit', 'deshuesados'), CANELA]),
    ('Galletas de jengibre y especias', [I('jengibre-molido', 1, 'tsp'), CANELA, I('nuez-moscada-molida', 1, 'pinch'), I('datiles', 8, 'unit', 'deshuesados'), I('huevo', 1, 'unit')]),
    ('Galletas de tahini y sésamo', [I('tahini', 80), I('semillas-de-sesamo', 20), I('datiles', 6, 'unit', 'deshuesados')]),
    ('Galletas de cacao y avellana', [I('cacao-puro-en-polvo', 2, 'tbsp'), I('avellanas-tostadas', 40, 'g', 'picadas'), I('platano', 2, 'unit', 'maduros')]),
    ('Galletas de avena y arándanos', [I('arandanos', 80), I('platano', 2, 'unit', 'maduros')]),
]


def cookies():
    out = []
    for title, extra in COOKIES:
        desc = 'Galletas crujientes por fuera y tiernas por dentro, sin azúcar añadido.'
        steps = [('Precalienta el horno a 180 °C y forra una bandeja con papel.', 3),
                 ('Chafa o tritura la parte dulce (plátano o dátiles) y mézclala con el resto de ingredientes hasta tener una masa pegajosa.', 6),
                 ('Haz 12 bolitas, aplánalas en la bandeja y hornea 15-18 minutos.', 18),
                 ('Deja que se enfríen en la bandeja: se endurecen al enfriar.', 0)]
        base = [I('copos-de-avena-integral', 150), I(AOVE, 2, 'tbsp'), PINCH]
        if 'harina-de-almendra' in [i[0] for i in extra]:
            base = [I(AOVE, 1, 'tbsp'), PINCH]
        out.append(_r(title, desc, steps, 'Guárdalas en un bote de cristal: aguantan una semana.', 10, 18, 6, ['oven'], base + extra))
    return out


# -----------------------------------------------------------------------------
# Trufas, bombones y bolitas (unas 16 piezas, 8 raciones)
# -----------------------------------------------------------------------------
TRUFFLES = [
    ('Trufas de dátiles y cacao', [I('datiles', 15, 'unit', 'deshuesados'), I('almendras-naturales', 80), I('cacao-puro-en-polvo', 3, 'tbsp')], 'cacao'),
    ('Trufas de aguacate y chocolate', [I('aguacate', 1, 'unit'), I('chocolate-negro-85', 100, 'g', 'fundido'), I('datiles', 4, 'unit', 'deshuesados')], 'cacao'),
    ('Trufas de coco y almendra', [I('coco-rallado', 80), I('almendras-naturales', 80), I('datiles', 12, 'unit', 'deshuesados')], 'coco rallado'),
    ('Trufas de boniato y cacao', [I('boniato', 250, 'g', 'asado y sin piel'), I('cacao-puro-en-polvo', 3, 'tbsp'), I('harina-de-almendra', 60)], 'cacao'),
    ('Trufas de avellana y chocolate', [I('avellanas-tostadas', 120), I('datiles', 12, 'unit', 'deshuesados'), I('cacao-puro-en-polvo', 2, 'tbsp')], 'avellana picada'),
    ('Bolitas de tahini y sésamo', [I('tahini', 80), I('datiles', 10, 'unit', 'deshuesados'), I('copos-de-avena-integral', 60), I('semillas-de-sesamo', 30)], 'sésamo'),
    ('Bolitas de zanahoria y nueces', [I('zanahoria', 2, 'unit', 'rallada'), I('nueces', 80), I('datiles', 10, 'unit', 'deshuesados'), CANELA], 'coco rallado'),
    ('Bolitas de limón y coco', [I('coco-rallado', 100), I('anacardos-naturales', 80), I('datiles', 10, 'unit', 'deshuesados'), I('limon', 1, 'unit', 'ralladura y zumo')], 'coco rallado'),
    ('Bombones de chocolate negro y frutos secos', [I('chocolate-negro-85', 150), I('almendras-naturales', 30), I('pistachos-naturales', 20), I('arandanos-rojos-deshidratados', 20)], None),
    ('Bolitas de pistacho y dátiles', [I('pistachos-naturales', 100), I('datiles', 12, 'unit', 'deshuesados'), I('coco-rallado', 30)], 'pistacho picado'),
]


def truffles():
    out = []
    for title, ings, coat in TRUFFLES:
        if coat is None:
            steps = [('Funde el chocolate al baño maría o en el microondas a golpes de 20 segundos.', 5),
                     ('Reparte en moldes de bombón o en montoncitos sobre papel de horno y pon encima los frutos secos.', 6),
                     ('Deja en la nevera 1 hora hasta que endurezcan.', 0)]
            eq = ['microwave']
        else:
            steps = [('Tritura todos los ingredientes en la picadora hasta tener una masa que se pegue al apretarla.', 6),
                     ('Haz unas 16 bolitas con las manos y rebózalas en ' + coat + '.', 10),
                     ('Guárdalas en la nevera al menos 30 minutos antes de comer.', 0)]
            eq = ['blender']
        out.append(_r(title, 'Un capricho dulce de comida real, sin azúcar añadido.', steps,
                      'Aguantan una semana en la nevera y se pueden congelar.', 15, 0, 8, eq, ings))
    return out


# -----------------------------------------------------------------------------
# Crumbles (4 raciones)
# -----------------------------------------------------------------------------
CRUMBLES = [
    ('Crumble de manzana', [I('manzana', 4, 'unit', 'en dados'), CANELA]),
    ('Crumble de pera y jengibre', [I('pera', 4, 'unit', 'en dados'), I('jengibre-fresco', 5, 'g', 'rallado')]),
    ('Crumble de frutos rojos', [I('fresas', 200, 'g', 'troceadas'), I('frambuesas', 125), I('arandanos', 125)]),
    ('Crumble de melocotón', [I('melocoton', 4, 'unit', 'en gajos'), VAINILLA]),
    ('Crumble de ciruelas', [I('ciruela', 8, 'unit', 'en cuartos'), CANELA]),
    ('Crumble de manzana y arándanos', [I('manzana', 3, 'unit', 'en dados'), I('arandanos', 125)]),
]


def crumbles():
    out = []
    for title, fruit in CRUMBLES:
        steps = [('Precalienta el horno a 190 °C y reparte la fruta en una fuente con el zumo de limón.', 8),
                 ('Mezcla los copos de avena, las almendras picadas, los dátiles picados, el aceite y una pizca de sal hasta formar migas.', 5),
                 ('Cubre la fruta con las migas y hornea 30 minutos, hasta que esté dorado.', 30),
                 ('Sírvelo templado, solo o con una cucharada de yogur griego.', 0)]
        ings = fruit + [I('zumo-de-limon', 1, 'tbsp'), I('copos-de-avena-integral', 80), I('almendras-naturales', 40, 'g', 'picadas'),
                        I('datiles', 4, 'unit', 'picados'), I(AOVE, 2, 'tbsp'), PINCH]
        out.append(_r(title, 'Fruta asada con una capa crujiente de avena y almendra.', steps,
                      'Prepara las migas de más y congélalas: tendrás crumble en un momento.', 15, 30, 4, ['oven'], ings))
    return out


# -----------------------------------------------------------------------------
# Fruta al horno y otros
# -----------------------------------------------------------------------------
def others():
    o = []
    o.append(_r('Peras al horno con canela y nueces', 'Peras asadas que quedan melosas, con nueces por encima.',
                [('Precalienta el horno a 190 °C. Parte las peras por la mitad y quita el corazón.', 5),
                 ('Espolvorea canela, riega con el zumo de naranja y hornea 25 minutos.', 25),
                 ('Sírvelas con las nueces troceadas.', 1)], None, 6, 25, 4, ['oven'],
                [I('pera', 4, 'unit'), CANELA, I('naranja', 1, 'unit', 'su zumo'), I('nueces', 40)]))
    o.append(_r('Peras en almíbar de naranja', 'Peras pochadas en zumo de naranja con canela y jengibre.',
                [('Pela las peras dejando el rabito.', 5),
                 ('Cuécelas a fuego suave en el zumo de naranja con la canela y el jengibre 20 minutos, dándoles la vuelta.', 20),
                 ('Reduce el líquido hasta que espese un poco y sírvelo por encima.', 5)], None, 6, 25, 4, ['stovetop'],
                [I('pera', 4, 'unit'), I('naranja', 4, 'unit', 'su zumo'), CANELA, I('jengibre-fresco', 5, 'g', 'en láminas')]))
    o.append(_r('Higos asados con yogur y nueces', 'Higos calientes y yogur frío: contraste perfecto.',
                [('Corta los higos en cruz y ásalos 10 minutos a 200 °C con un poco de canela.', 12),
                 ('Sírvelos sobre el yogur con las nueces.', 2)], None, 4, 10, 2, ['oven'],
                [I('higos', 6, 'unit'), I('canela-molida', 0.5, 'tsp'), I('yogur-griego-natural', 2, 'unit'), I('nueces', 20)]))
    o.append(_r('Plátano asado con cacao y avellanas', 'Postre caliente listo en 15 minutos.',
                [('Abre los plátanos a lo largo sin pelar y hornéalos 12 minutos a 200 °C.', 12),
                 ('Espolvorea cacao y avellanas picadas y sirve caliente.', 2)], None, 3, 12, 2, ['oven'],
                [I('platano', 2, 'unit'), I('cacao-puro-en-polvo', 1, 'tsp'), I('avellanas-tostadas', 20, 'g', 'picadas')]))
    o.append(_r('Melocotones asados con ricotta', 'Melocotón caramelizado en su jugo con ricotta y pistacho.',
                [('Parte los melocotones por la mitad, quita el hueso y ásalos 15 minutos a 200 °C.', 15),
                 ('Rellena el hueco con ricotta y espolvorea pistacho picado.', 3)], None, 5, 15, 4, ['oven'],
                [I('melocoton', 4, 'unit'), I('ricotta', 150), I('pistachos-naturales', 20, 'g', 'picados'), I('canela-molida', 0.5, 'tsp')]))
    o.append(_r('Manzanas asadas rellenas de nueces y pasas', 'Un clásico de otoño, relleno de frutos secos.',
                [('Vacía el corazón de las manzanas sin atravesarlas.', 8),
                 ('Rellénalas con las nueces, las pasas y la canela y hornea 35 minutos a 180 °C.', 35)], None, 10, 35, 4, ['oven'],
                [I('manzana', 4, 'unit'), I('nueces', 40), I('pasas', 40), CANELA]))
    o.append(_r('Compota de frutos rojos', 'Para yogures, tortitas o tal cual.',
                [('Cuece los frutos rojos con el zumo de naranja 10 minutos a fuego suave.', 10),
                 ('Añade la chía, remueve y deja enfriar: espesará en la nevera.', 2)], None, 3, 10, 4, ['stovetop'],
                [I('fresas', 250, 'g', 'troceadas'), I('frambuesas', 125), I('arandanos', 125), I('naranja', 0.5, 'unit', 'su zumo'), I('semillas-de-chia', 1, 'tbsp')]))
    o.append(_r('Brownie de boniato y cacao', 'Denso, húmedo y muy chocolateado, sin harina refinada.',
                [('Precalienta el horno a 180 °C. Tritura el boniato asado con los huevos, los dátiles y el aceite.', 6),
                 ('Añade el cacao, la harina de almendra y la sal y mezcla. Incorpora las nueces.', 3),
                 ('Hornea en un molde cuadrado 25 minutos y deja enfriar antes de cortar.', 25)], 'Mejor al día siguiente.', 15, 25, 9, ['oven', 'blender'],
                [I('boniato', 400, 'g', 'asado y sin piel'), I('huevo', 2, 'unit'), I('datiles', 8, 'unit', 'deshuesados'), I(AOVE, 2, 'tbsp'),
                 I('cacao-puro-en-polvo', 4, 'tbsp'), I('harina-de-almendra', 80), PINCH, I('nueces', 50, 'g', 'troceadas')]))
    o.append(_r('Brownie de dátiles y nueces', 'Brownie rápido con harina de almendra y chocolate 85 %.',
                [('Precalienta el horno a 180 °C. Tritura los dátiles con los huevos y el aceite.', 6),
                 ('Añade el cacao, la harina de almendra, la levadura y el chocolate picado y mezcla con las nueces.', 3),
                 ('Hornea 20 minutos en un molde cuadrado: debe quedar jugoso por dentro.', 20)], None, 12, 20, 9, ['oven', 'blender'],
                [I('datiles', 15, 'unit', 'deshuesados'), I('huevo', 3, 'unit'), I(AOVE, 3, 'tbsp'), I('cacao-puro-en-polvo', 4, 'tbsp'),
                 I('harina-de-almendra', 100), I('levadura-quimica', 1, 'tsp'), I('chocolate-negro-85', 40, 'g', 'picado'), I('nueces', 60, 'g', 'troceadas')]))
    o.append(_r('Crepes integrales con fresas y yogur', 'Crepes finos de harina integral, rellenos de fruta.',
                [('Bate los huevos con la leche, la harina y una pizca de sal y deja reposar 10 minutos.', 12),
                 ('Haz los crepes en una sartén antiadherente apenas engrasada, 1 minuto por lado.', 15),
                 ('Rellénalos con yogur y fresas laminadas.', 3)], None, 15, 15, 4, ['stovetop'],
                [I('huevo', 2, 'unit'), I('leche-semidesnatada', 300, 'ml'), I('harina-integral-de-trigo', 100), PINCH, I(AOVE, 1, 'tsp'),
                 I('yogur-griego-natural', 2, 'unit'), I('fresas', 250)], 'medium'))
    o.append(_r('Panna cotta de yogur y frutos rojos', 'Cuajada con agar agar y cubierta de compota.',
                [('Hierve la leche con el agar agar y los dátiles triturados 2 minutos, removiendo.', 5),
                 ('Fuera del fuego, mezcla con el yogur y la vainilla y reparte en vasitos.', 3),
                 ('Refrigera 3 horas y cubre con los frutos rojos aplastados.', 2)], None, 10, 5, 4, ['stovetop', 'blender'],
                [I('leche-semidesnatada', 250, 'ml'), I('agar-agar-en-polvo', 1, 'tsp'), I('datiles', 4, 'unit', 'deshuesados'),
                 I('yogur-griego-natural', 2, 'unit'), VAINILLA, I('frambuesas', 100), I('arandanos', 100)]))
    o.append(_r('Panna cotta de coco y mango', 'Tropical y muy suave, sin nata.',
                [('Hierve la leche de coco con el agar agar y los dátiles triturados 2 minutos.', 5),
                 ('Reparte en vasitos y refrigera 3 horas.', 2),
                 ('Cubre con el mango triturado con la lima.', 3)], None, 10, 5, 4, ['stovetop', 'blender'],
                [I('leche-de-coco', 400, 'ml'), I('agar-agar-en-polvo', 1, 'tsp'), I('datiles', 4, 'unit', 'deshuesados'), I('mango', 1, 'unit'), I('lima', 0.5, 'unit', 'su zumo')]))
    o.append(_r('Gelatina de naranja natural', 'Hecha con zumo de naranja recién exprimido y agar agar.',
                [('Calienta el zumo con el agar agar y hierve 2 minutos sin dejar de remover.', 5),
                 ('Reparte en moldes con unos gajos de naranja y deja cuajar en la nevera 2 horas.', 3)], None, 10, 5, 4, ['stovetop'],
                [I('naranja', 6, 'unit', 'su zumo y unos gajos'), I('agar-agar-en-polvo', 1, 'tsp')]))
    return o


def all_desserts():
    return cakes() + creams() + mousses() + cheesecakes() + cookies() + truffles() + crumbles() + others()
