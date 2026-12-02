"""Helados, polos, sorbetes y semifríos de comida real, sin azúcar añadido.

El dulzor sale de la fruta madura (plátano, mango, dátiles...). Las cantidades
son por ración y se escalan con kit.scale.
"""
from kit import I, pick, recipe, scale

S = '{snack}'
FREEZE = 'Congela al menos 4 horas (mejor toda la noche).'


def _r(title, desc, steps, tip, prep, serv, eq, ings, family):
    return recipe(title, desc, steps, tip, prep, 0, serv, 'easy', S, eq, scale(ings, serv), family)


# -----------------------------------------------------------------------------
# Nice cream: plátano congelado triturado
# -----------------------------------------------------------------------------
NICE = [
    ('cacao', [I('cacao-puro-en-polvo', 1, 'tbsp')], 'Sabor a chocolate intenso sin azúcar.'),
    ('fresas', [I('fresas', 70, 'g', 'congeladas')], 'Rosa, cremoso y con todo el sabor de la fresa.'),
    ('mango', [I('mango', 0.25, 'unit', 'en dados y congelado')], 'Tropical y suave, como un helado de verano.'),
    ('crema de cacahuete', [I('crema-de-cacahuete-100', 1, 'tbsp')], 'Cremoso y con un punto salado que engancha.'),
    ('arándanos', [I('arandanos', 60, 'g', 'congelados')], 'Morado, fresco y lleno de antioxidantes.'),
    ('pistacho', [I('pistachos-naturales', 15, 'g', 'pelados')], 'Verde pálido, con trocitos de pistacho.'),
    ('avellanas y cacao', [I('avellanas-tostadas', 12), I('cacao-puro-en-polvo', 0.5, 'tbsp')], 'Recuerda a la crema de cacao, pero de verdad.'),
    ('frambuesas', [I('frambuesas', 60, 'g', 'congeladas')], 'Ácido y dulce a la vez.'),
    ('canela y nueces', [I('canela-molida', 0.5, 'tsp'), I('nueces', 12, 'g', 'troceadas')], 'Sabe a bizcocho casero, pero frío.'),
    ('coco', [I('leche-de-coco', 30, 'ml'), I('coco-rallado', 5)], 'Exótico y muy cremoso.'),
    ('crema de almendras y canela', [I('crema-de-almendras-100', 1, 'tbsp'), I('canela-molida', 0.25, 'tsp')], 'Suave, con sabor a turrón.'),
    ('cerezas y chocolate negro', [I('cerezas', 60, 'g', 'deshuesadas y congeladas'), I('chocolate-negro-85', 8, 'g', 'picado')], 'Como una selva negra en versión helado.'),
]


def nice_cream():
    out = []
    for name, extra, desc in NICE:
        title = f"Nice cream de plátano, {name}" if ' y ' in name else f"Nice cream de plátano y {name}"
        steps = [('Pela los plátanos maduros, córtalos en rodajas y congélalos al menos 4 horas.', 5),
                 ('Tritura el plátano congelado con el resto de ingredientes. Para y rasca las paredes un par de veces.', 4),
                 ('Sírvelo al momento si lo quieres suave, o congélalo 30 minutos más para hacer bolas.', 1)]
        tip = 'Cuanto más maduro esté el plátano (con motas negras), más dulce sale el helado.'
        ings = [I('platano', 1, 'unit', 'maduro, congelado'), I('bebida-de-avena-sin-azucar', 20, 'ml')] + extra
        out.append(_r(title, desc, steps, tip, 10, 2, ['blender'], ings, 'icecream'))
    return out


# -----------------------------------------------------------------------------
# Helado de yogur (frozen yogurt) con fruta
# -----------------------------------------------------------------------------
FROYO = [
    ('fresas', [I('fresas', 80)]), ('frambuesas', [I('frambuesas', 60)]), ('arándanos', [I('arandanos', 60)]),
    ('melocotón', [I('melocoton', 0.5, 'unit', 'pelado')]), ('cerezas', [I('cerezas', 70, 'g', 'deshuesadas')]),
    ('higos y nueces', [I('higos', 1, 'unit'), I('nueces', 8, 'g', 'troceadas')]), ('kiwi', [I('kiwi', 1, 'unit', 'pelado')]),
    ('piña y coco', [I('pina', 70), I('coco-rallado', 5)]), ('pistacho y frambuesa', [I('frambuesas', 40), I('pistachos-naturales', 10)]),
]


def frozen_yogurt():
    out = []
    for name, extra in FROYO:
        title = f"Helado de yogur griego con {name}"
        desc = pick(['Helado cremoso con proteína del yogur y dulce solo con fruta.', f"Frozen yogurt casero de {name}, sin azúcar añadido.",
                     'Postre fresco y ligero para el verano.'], title)
        steps = [('Tritura el yogur con los dátiles deshuesados y la mitad de la fruta hasta que quede fino.', 4),
                 ('Mezcla el resto de la fruta troceada y pásalo a un recipiente.', 2),
                 ('Congela 3 o 4 horas, removiendo con un tenedor cada hora para que no cristalice.', 0),
                 ('Sácalo 10 minutos antes de servir para que se pueda hacer bolas.', 0)]
        tip = 'Si lo prefieres más ligero, cambia la mitad del yogur griego por queso batido desnatado.'
        ings = [I('yogur-griego-natural', 1, 'unit'), I('datiles', 1, 'unit', 'deshuesados')] + extra
        out.append(_r(title, desc, steps, tip, 10, 4, ['blender'], ings, 'icecream'))
    return out


# -----------------------------------------------------------------------------
# Polos de fruta
# -----------------------------------------------------------------------------
POPS_FRUIT = [
    ('sandía y lima', [I('sandia', 120, 'g', 'sin pepitas'), I('lima', 0.15, 'unit', 'su zumo')]),
    ('melón y limón', [I('melon', 120, 'g', 'en dados'), I('zumo-de-limon', 0.5, 'tbsp')]),
    ('fresa y naranja', [I('fresas', 70), I('naranja', 0.35, 'unit', 'su zumo')]),
    ('mango y lima', [I('mango', 0.35, 'unit'), I('lima', 0.15, 'unit', 'su zumo')]),
    ('piña y coco', [I('pina', 80), I('leche-de-coco', 30, 'ml')]),
    ('kiwi y manzana', [I('kiwi', 1, 'unit', 'pelado'), I('manzana', 0.25, 'unit')]),
    ('melocotón', [I('melocoton', 0.75, 'unit', 'pelado'), I('zumo-de-limon', 0.25, 'tbsp')]),
    ('cereza', [I('cerezas', 90, 'g', 'deshuesadas'), I('zumo-de-limon', 0.25, 'tbsp')]),
    ('uva y limón', [I('uvas', 90), I('zumo-de-limon', 0.5, 'tbsp')]),
    ('mandarina', [I('mandarina', 1.5, 'unit', 'su zumo')]),
    ('frutos rojos', [I('fresas', 40), I('frambuesas', 25), I('arandanos', 25)]),
]


def fruit_pops():
    out = []
    for name, ings in POPS_FRUIT:
        title = f"Polos de {name}"
        desc = pick(['Solo fruta triturada y congelada: el polo más sencillo.', f"Polos refrescantes de {name}, sin azúcar añadido.",
                     'Merienda de verano para pequeños y mayores.'], title)
        steps = [('Tritura la fruta hasta que quede un puré fino. Pruébalo: si está ácido, añade un dátil.', 4),
                 ('Rellena los moldes de polo, deja 1 cm libre y pon los palitos.', 3),
                 (FREEZE, 0),
                 ('Para desmoldar, pasa los moldes unos segundos bajo el grifo de agua templada.', 1)]
        tip = 'Si no tienes moldes, usa vasitos de yogur y un palito de madera.'
        out.append(_r(title, desc, steps, tip, 8, 6, ['blender'], ings, 'icecream'))
    return out


# -----------------------------------------------------------------------------
# Polos cremosos de yogur o kéfir
# -----------------------------------------------------------------------------
POPS_CREAM = [
    ('yogur y fresa', [I('yogur-natural-sin-azucar', 0.5, 'unit'), I('fresas', 50)]),
    ('yogur y arándanos', [I('yogur-natural-sin-azucar', 0.5, 'unit'), I('arandanos', 40)]),
    ('yogur y mango', [I('yogur-natural-sin-azucar', 0.5, 'unit'), I('mango', 0.25, 'unit')]),
    ('kéfir y frambuesa', [I('kefir-natural', 60, 'ml'), I('frambuesas', 40)]),
    ('plátano, cacao y yogur', [I('yogur-natural-sin-azucar', 0.5, 'unit'), I('platano', 0.35, 'unit'), I('cacao-puro-en-polvo', 0.25, 'tbsp')]),
    ('chocolate', [I('bebida-de-soja-sin-azucar', 50, 'ml'), I('platano', 0.35, 'unit'), I('cacao-puro-en-polvo', 0.5, 'tbsp'), I('datiles', 0.5, 'unit')]),
    ('yogur, melocotón y canela', [I('yogur-natural-sin-azucar', 0.5, 'unit'), I('melocoton', 0.35, 'unit'), I('canela-molida', 0.1, 'tsp')]),
]


def cream_pops():
    out = []
    for name, ings in POPS_CREAM:
        title = f"Polos de {name}"
        desc = pick(['Polos cremosos con lácteo fermentado y fruta.', f"Polos de {name}: cremosos y sin azúcar añadido.",
                     'Un helado de palo de toda la vida, pero con ingredientes reales.'], title)
        steps = [('Tritura todos los ingredientes hasta que quede una crema lisa.', 4),
                 ('Reparte la mezcla en los moldes y coloca los palitos.', 3),
                 (FREEZE, 0)]
        tip = 'Deja algún trozo de fruta sin triturar dentro del molde: queda más bonito al morder.'
        out.append(_r(title, desc, steps, tip, 8, 6, ['blender'], ings, 'icecream'))
    return out


# -----------------------------------------------------------------------------
# Sorbetes y granizados de fruta
# -----------------------------------------------------------------------------
SORBETS = [
    ('Sorbete de mango y lima', [I('mango', 0.5, 'unit', 'congelado en dados'), I('lima', 0.25, 'unit', 'su zumo')]),
    ('Sorbete de fresa y naranja', [I('fresas', 120, 'g', 'congeladas'), I('naranja', 0.5, 'unit', 'su zumo')]),
    ('Sorbete de piña y lima', [I('pina', 130, 'g', 'congelada'), I('lima', 0.25, 'unit', 'su zumo')]),
    ('Sorbete de melón', [I('melon', 150, 'g', 'congelado en dados'), I('zumo-de-limon', 0.5, 'tbsp')]),
    ('Sorbete de frambuesa', [I('frambuesas', 110, 'g', 'congeladas'), I('datiles', 1, 'unit', 'deshuesado')]),
    ('Granizado de sandía', [I('sandia', 200, 'g', 'sin pepitas'), I('lima', 0.25, 'unit', 'su zumo')]),
    ('Granizado de melocotón', [I('melocoton', 1, 'unit', 'pelado'), I('zumo-de-limon', 0.5, 'tbsp')]),
]


def sorbets():
    out = []
    for title, ings in SORBETS:
        granita = title.startswith('Granizado')
        if granita:
            steps = [('Tritura la fruta con el zumo y viértelo en una fuente ancha.', 4),
                     ('Congela y rasca con un tenedor cada 30 minutos durante unas 3 horas, hasta tener cristales sueltos.', 0),
                     ('Sírvelo en vasos fríos.', 1)]
            desc = 'Granizado de pura fruta, muy refrescante para los días de calor.'
        else:
            steps = [('Tritura la fruta congelada con el zumo hasta que quede como un helado suave.', 4),
                     ('Sírvelo al momento o congélalo 30 minutos en un recipiente para que coja cuerpo.', 1)]
            desc = 'Sorbete instantáneo hecho solo con fruta congelada.'
        tip = 'Congela la fruta ya troceada en una bolsa: así siempre tienes base para un sorbete.'
        out.append(_r(title, desc, steps, tip, 6, 2, ['blender'], ings, 'icecream'))
    return out


# -----------------------------------------------------------------------------
# Especiales
# -----------------------------------------------------------------------------
def specials():
    out = []
    out.append(_r('Helado de aguacate y cacao', 'Cremosísimo gracias al aguacate, con sabor a chocolate negro.',
                  [('Tritura el aguacate, los dátiles, el cacao y la bebida vegetal hasta que quede una crema lisa.', 5),
                   ('Pásalo a un recipiente y congela 3 horas, removiendo cada hora.', 0)],
                  'Nadie adivina que lleva aguacate.', 10, 4, ['blender'],
                  [I('aguacate', 0.5, 'unit'), I('datiles', 2, 'unit', 'deshuesados'), I('cacao-puro-en-polvo', 1, 'tbsp'),
                   I('bebida-de-almendras-sin-azucar', 50, 'ml')], 'icecream'))
    out.append(_r('Helado de dátiles y crema de almendras', 'Sabe a turrón helado y no lleva azúcar.',
                  [('Deja los dátiles 10 minutos en agua caliente y escúrrelos.', 10),
                   ('Tritúralos con la crema de almendras, el yogur y la vainilla.', 4),
                   ('Congela 4 horas, removiendo cada hora.', 0)],
                  None, 15, 4, ['blender'],
                  [I('datiles', 2, 'unit', 'deshuesados'), I('crema-de-almendras-100', 1, 'tbsp'), I('yogur-griego-natural', 0.75, 'unit'),
                   I('esencia-de-vainilla', 0.25, 'tsp')], 'icecream'))
    out.append(_r('Helado de coco y piña', 'Inspirado en la piña colada, sin alcohol ni azúcar.',
                  [('Tritura la piña congelada con la leche de coco y el zumo de lima.', 4),
                   ('Sírvelo con coco rallado por encima o congélalo 1 hora para que endurezca.', 1)],
                  None, 6, 3, ['blender'],
                  [I('pina', 120, 'g', 'congelada'), I('leche-de-coco', 50, 'ml'), I('lima', 0.15, 'unit', 'su zumo'), I('coco-rallado', 4)], 'icecream'))
    out.append(_r('Semifrío de queso batido y frutos rojos', 'Postre helado tipo tarta, alto en proteína.',
                  [('Tritura el queso batido con los dátiles y la vainilla.', 4),
                   ('Mezcla con los frutos rojos y vierte en un molde forrado con film.', 3),
                   ('Congela 4 horas y desmolda 15 minutos antes de cortar.', 0)],
                  None, 12, 6, ['blender'],
                  [I('queso-fresco-batido-desnatado', 100), I('datiles', 1, 'unit', 'deshuesados'), I('esencia-de-vainilla', 0.15, 'tsp'),
                   I('fresas', 30), I('frambuesas', 20), I('arandanos', 20)], 'icecream'))
    out.append(_r('Bombones helados de plátano y chocolate negro', 'Rodajas de plátano bañadas en chocolate 85 % y congeladas.',
                  [('Corta el plátano en rodajas gruesas y congélalas 1 hora en una bandeja con papel.', 5),
                   ('Funde el chocolate al baño maría o en el microondas a golpes de 20 segundos.', 4),
                   ('Baña cada rodaja, espolvorea los pistachos picados y vuelve a congelar 1 hora.', 6)],
                  'Guárdalos en un táper en el congelador: duran semanas.', 15, 4, ['microwave'],
                  [I('platano', 0.5, 'unit'), I('chocolate-negro-85', 12), I('pistachos-naturales', 5, 'g', 'picados')], 'icecream'))
    out.append(_r('Polos de plátano con chocolate negro y avellanas', 'Medio plátano pinchado en un palo, bañado en chocolate y avellanas.',
                  [('Pela los plátanos, pártelos por la mitad y clava un palito en cada mitad. Congela 1 hora.', 5),
                   ('Funde el chocolate al baño maría o en el microondas.', 4),
                   ('Baña el plátano, rebózalo en avellana picada y congela 1 hora más.', 5)],
                  None, 15, 4, ['microwave'],
                  [I('platano', 0.5, 'unit'), I('chocolate-negro-85', 12), I('avellanas-tostadas', 8, 'g', 'picadas')], 'icecream'))
    out.append(_r('Helado de kéfir, mango y jengibre', 'Fresco, ácido y con un toque picante de jengibre.',
                  [('Tritura el mango congelado con el kéfir, los dátiles y el jengibre rallado.', 4),
                   ('Sírvelo al momento o congela 1 hora para que tenga más cuerpo.', 1)],
                  None, 8, 3, ['blender'],
                  [I('mango', 0.35, 'unit', 'congelado en dados'), I('kefir-natural', 70, 'ml'), I('datiles', 0.5, 'unit'),
                   I('jengibre-fresco', 2, 'g', 'rallado')], 'icecream'))
    return out


def all_icecreams():
    return nice_cream() + frozen_yogurt() + fruit_pops() + cream_pops() + sorbets() + specials()
