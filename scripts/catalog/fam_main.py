"""Familias de platos principales (comidas y cenas)."""
import itertools

from kit import AOVE, I, SEASON, cap, pick, recipe, scale, y
from pools import FISH, FISH_OVEN, FLAVOR, GRAIN, LEG, MEAT, V, VEG_PROT

LD = '{lunch,dinner}'


def ings_of(*comps):
    out = []
    for c in comps:
        out += c['ings']
    return out


# =============================================================================
# 1. Pescado al horno con guarnición
# =============================================================================
OVEN_SIDES = [
    ('patata y cebolla', [I('patata', 175, 'g', 'en rodajas finas'), I('cebolla', 0.5, 'unit', 'en juliana')], 20,
     'la patata y la cebolla'),
    ('verduras asadas', [I('calabacin', 100, 'g', 'en rodajas'), I('pimiento-rojo', 0.5, 'unit', 'en tiras'), I('cebolla', 0.5, 'unit', 'en juliana')], 15,
     'las verduras'),
    ('tomates cherry y aceitunas', [I('tomate-cherry', 120, 'g', 'en mitades'), I('aceitunas-verdes', 5, 'unit'), I('cebolla-morada', 0.25, 'unit', 'en juliana')], 5,
     'los tomates, las aceitunas y la cebolla'),
    ('brócoli y almendras', [I('brocoli', 150, 'g', 'en ramilletes'), I('almendras-naturales', 10, 'g', 'laminadas')], 8,
     'el brócoli'),
    ('boniato y romero', [I('boniato', 175, 'g', 'en gajos'), I('romero-fresco', 0.5, 'tbsp')], 20,
     'el boniato con el romero'),
    ('hinojo y naranja', [I('hinojo', 0.5, 'unit', 'en láminas'), I('naranja', 0.5, 'unit', 'en rodajas')], 15,
     'el hinojo y la naranja'),
    ('calabaza y tomillo', [I('calabaza', 175, 'g', 'en dados'), I('tomillo-seco', 0.25, 'tsp')], 18,
     'la calabaza con el tomillo'),
    ('alcachofas y patatitas', [I('alcachofa', 1.5, 'unit', 'en cuartos'), I('patata-nueva', 3, 'unit', 'en mitades')], 20,
     'las alcachofas y las patatitas'),
    ('pimientos del piquillo', [I('pimientos-del-piquillo', 3, 'unit'), I('ajo', 1, 'unit', 'laminado')], 5,
     'los piquillos y el ajo'),
    ('judías verdes y tomate', [I('judias-verdes', 150), I('tomate', 1, 'unit', 'en gajos')], 12,
     'las judías y el tomate'),
    ('coliflor especiada', [I('coliflor', 175, 'g', 'en ramilletes'), I('comino-molido', 0.25, 'tsp'), I('curcuma-molida', 0.25, 'tsp')], 18,
     'la coliflor con las especias'),
    ('espárragos y patata', [I('esparragos-verdes', 125), I('patata', 125, 'g', 'en rodajas finas')], 18,
     'la patata (los espárragos van después)'),
]


def fish_oven():
    out = []
    for f, (sn, side, smin, sen) in itertools.product(FISH_OVEN, OVEN_SIDES):
        if f['n'] == 'Salmón' and sn.startswith('espárragos'):
            continue
        title = f"{f['n']} al horno con {sn}"
        fl = pick(['limon', 'hierbas', 'pimenton', 'ajillo'], title)
        flav = FLAVOR[fl]
        steps = [
            ('Precalienta el horno a 200 °C.', 1),
            (f'Pon {sen} en una bandeja de horno con la mitad del AOVE y una pizca de sal, y hornea {smin} minutos.', smin),
            (f"Mientras, prepara {f['en']}: {flav['step'][0].lower() + flav['step'][1:]}", 3),
            (f"Coloca {f['en']} sobre la guarnición, riega con el resto del AOVE y hornea {f['oven']} minutos más.", f['oven']),
            (f"Sirve enseguida con {flav['fin']}.", 1),
        ]
        desc = pick([
            f"Una bandeja y listo: {f['en']} jugoso con {sn}, sin apenas manchar.",
            f"Pescado al horno con {sn}, ligero y con todo el sabor del Mediterráneo.",
            f"Cena completa en una sola bandeja: pescado, verdura y un buen chorro de AOVE.",
        ], title)
        ings = scale(f['ings'] + side + flav['ings'] + [I(AOVE, 1, 'tbsp'), I('sal', 1, 'pinch')], 2)
        tip = pick([None, 'Si el pescado es congelado, descongélalo en la nevera la noche antes y sécalo bien.',
                    'Está hecho cuando la carne se separa en láminas al tocarla con un tenedor.'], title)
        out.append(recipe(title, desc, steps, tip, 10, smin + f['oven'], 2, 'easy', LD, ['oven'], ings, 'fish_oven'))
    return out


# =============================================================================
# 2. Pescado y marisco a la plancha con guarnición
# =============================================================================
GRILL_SIDES = [
    ('ensalada de tomate y cebolla', [I('tomate', 1, 'unit', 'en gajos'), I('cebolla-morada', 0.25, 'unit', 'en juliana'), I('oregano-seco', 0.25, 'tsp')],
     'Prepara la ensalada con el tomate, la cebolla, el orégano, sal y un hilo de AOVE.', 4, []),
    ('verduras salteadas', [I('calabacin', 100, 'g', 'en medias lunas'), I('pimiento-rojo', 0.5, 'unit', 'en tiras'), I('cebolla', 0.25, 'unit', 'en juliana')],
     'Saltea las verduras con la mitad del AOVE a fuego vivo 8 minutos.', 8, ['stovetop']),
    ('puré de coliflor', [I('coliflor', 200, 'g', 'en ramilletes'), I('ajo', 0.5, 'unit')],
     'Cuece la coliflor con el ajo 12 minutos, escurre y tritura con un hilo de AOVE y sal.', 14, ['stovetop', 'blender']),
    ('quinoa y espinacas', [I('quinoa', 50), I('espinacas-frescas', 60)],
     'Cuece la quinoa 12 minutos, escúrrela y mézclala con las espinacas para que se ablanden con el calor.', 14, ['stovetop']),
    ('arroz integral y brócoli', [I('arroz-integral', 60), I('brocoli', 120, 'g', 'en ramilletes')],
     'Cuece el arroz 30 minutos y añade el brócoli los últimos 5 minutos; escurre.', 30, ['stovetop']),
    ('pimientos asados', [I('pimiento-rojo', 1, 'unit'), I('ajo', 0.5, 'unit', 'laminado')],
     'Asa los pimientos en el horno o el microondas, pélalos, córtalos en tiras y alíñalos con el ajo y AOVE.', 20, ['oven']),
    ('calabacín a la plancha', [I('calabacin', 175, 'g', 'en rodajas')],
     'Haz el calabacín a la plancha con unas gotas de AOVE, 3 minutos por cada lado.', 6, []),
    ('cuscús con hierbas', [I('cuscus-integral', 50), I('perejil-fresco', 0.5, 'tbsp', 'picado'), I('hierbabuena-fresca', 0.5, 'tbsp', 'picada')],
     'Hidrata el cuscús con el mismo peso de agua hirviendo 5 minutos, desgrana y mezcla con las hierbas.', 6, []),
    ('patata y judías verdes', [I('patata', 150, 'g', 'en dados'), I('judias-verdes', 100)],
     'Cuece la patata y las judías verdes en agua con sal 15 minutos y escurre.', 15, ['stovetop']),
    ('ensalada de lombarda y manzana', [I('col-lombarda', 80, 'g', 'en juliana fina'), I('manzana', 0.5, 'unit', 'en bastones'), I('vinagre-de-manzana', 0.5, 'tbsp')],
     'Mezcla la lombarda con la manzana, el vinagre, sal y un hilo de AOVE.', 5, []),
    ('pisto rápido', [I('calabacin', 80), I('pimiento-verde', 0.5, 'unit'), I('cebolla', 0.25, 'unit'), I('tomate-triturado-natural', 80)],
     'Pocha la cebolla, el pimiento y el calabacín picados 10 minutos, añade el tomate y cuece 8 minutos más.', 18, []),
    ('espárragos trigueros', [I('esparragos-verdes', 125)],
     'Haz los espárragos a la plancha con unas gotas de AOVE y sal, 5 minutos.', 5, []),
]


def fish_grill():
    out = []
    for f, (sn, side, sstep, smin, seq) in itertools.product(FISH, GRILL_SIDES):
        fl = pick(['ajillo', 'limon', 'hierbas', 'chimichurri', 'yogur', 'pimenton'], f['n'] + sn)
        flav = FLAVOR[fl]
        title = f"{f['n']} a la plancha con {sn}"
        steps = [
            (sstep, smin),
            (flav['step'], 3),
            (f"Seca {f['en']} con papel de cocina y sálalo.", 1),
            (f"Haz {f['en']} a la plancha bien caliente con un hilo de AOVE, {f['grill']} minutos en total.", f['grill']),
            (f"Sirve con la guarnición y {flav['fin']}.", 1),
        ]
        desc = pick([
            f"Plato sencillo y rápido: {f['en']} a la plancha con {sn}.",
            f"Proteína de calidad y verdura en menos de media hora.",
            f"Un clásico de diario con {f['en']} en su punto y {sn}.",
        ], title)
        eq = sorted(set(['stovetop'] + seq))
        ings = scale(f['ings'] + side + flav['ings'] + [I(AOVE, 1, 'tbsp'), I('sal', 1, 'pinch')], 2)
        out.append(recipe(title, desc, steps, None, 10, smin + f['grill'], 2, 'easy', LD, eq, ings, 'fish_grill'))
    return out


# =============================================================================
# 3. Carne (aves, cerdo, conejo, ternera) con sabor y guarnición
# =============================================================================
MEAT_SIDES = [
    ('patatas asadas', [I('patata', 200, 'g', 'en gajos')], 'Asa la patata en gajos con la mitad del AOVE a 200 °C 25 minutos (o 18 en airfryer).', 25, ['oven']),
    ('boniato asado', [I('boniato', 200, 'g', 'en gajos')], 'Asa el boniato en gajos con la mitad del AOVE a 200 °C 25 minutos (o 18 en airfryer).', 25, ['oven']),
    ('verduras al horno', [I('calabacin', 100), I('berenjena', 80), I('pimiento-rojo', 0.5, 'unit'), I('cebolla', 0.25, 'unit')], 'Asa las verduras troceadas con la mitad del AOVE a 200 °C 20 minutos.', 20, ['oven']),
    ('ensalada verde', [I('lechuga-romana', 70), I('tomate', 1, 'unit'), I('pepino', 0.25, 'unit')], 'Prepara la ensalada con la lechuga, el tomate y el pepino, y alíñala con AOVE y sal.', 5, []),
    ('arroz integral', [I('arroz-integral', 70)], 'Cuece el arroz integral 30 minutos y escúrrelo.', 30, ['stovetop']),
    ('quinoa y verduras', [I('quinoa', 55), I('zanahoria', 0.5, 'unit', 'en dados'), I('guisantes-congelados', 40)], 'Cuece la quinoa con la zanahoria y los guisantes 12 minutos y escurre.', 12, ['stovetop']),
    ('pimientos asados', [I('pimiento-rojo', 1, 'unit')], 'Asa los pimientos, pélalos y córtalos en tiras con un hilo de AOVE.', 25, ['oven']),
    ('champiñones salteados', [I('champinones', 150, 'g', 'laminados'), I('ajo', 0.5, 'unit', 'picado')], 'Saltea los champiñones con el ajo y la mitad del AOVE 6 minutos.', 6, ['stovetop']),
    ('brócoli al vapor', [I('brocoli', 175, 'g', 'en ramilletes')], 'Cuece el brócoli al vapor 6 minutos para que quede crujiente.', 6, ['stovetop']),
    ('puré de calabaza', [I('calabaza', 200), I('nuez-moscada-molida', 1, 'pinch', None, True)], 'Cuece la calabaza 15 minutos, escurre y tritura con un hilo de AOVE, sal y nuez moscada.', 15, ['stovetop', 'blender']),
    ('cuscús integral', [I('cuscus-integral', 60), I('pasas', 8, 'g', None, True)], 'Hidrata el cuscús con el mismo peso de agua hirviendo 5 minutos y desgrana.', 6, []),
    ('judías verdes salteadas', [I('judias-verdes', 150), I('ajo', 0.5, 'unit', 'laminado')], 'Cuece las judías 8 minutos y saltéalas con el ajo y la mitad del AOVE.', 10, ['stovetop']),
]
MEAT_FLAVORS = ['limon', 'pimenton', 'hierbas', 'mostaza', 'curry', 'soja', 'ajillo', 'moruno', 'chimichurri', 'yogur']


def meat():
    out = []
    for m, fl, (sn, side, sstep, smin, seq) in itertools.product(MEAT, MEAT_FLAVORS, MEAT_SIDES):
        flav = FLAVOR[fl]
        use_oven = m['oven'] and 'oven' in seq and m['n'] not in ('Ternera',)
        how = 'al horno' if use_oven else 'a la plancha'
        title = f"{m['n']} {flav['n']} con {sn}"
        if use_oven:
            steps = [('Precalienta el horno a 200 °C.', 1), (flav['step'], 3),
                     (sstep, smin),
                     (f"Hornea {m['en']} junto a la guarnición los últimos {m['oven']} minutos, hasta que esté dorado.", m['oven']),
                     (f"Sirve con {flav['fin']}.", 1)]
            cook = max(smin, m['oven']) + 2
        else:
            steps = [(flav['step'], 3), (sstep, smin),
                     (f"Haz {m['en']} {m['cut']} a la plancha con un hilo de AOVE, {m['grill']} minutos en total.", m['grill']),
                     (f"Sirve con la guarnición y {flav['fin']}.", 1)]
            cook = smin + m['grill']
        desc = pick([
            f"{cap(m['en'])} {how}, {flav['n']}, con {sn}. Fácil y muy completo.",
            f"Proteína magra con mucho sabor y {sn} como acompañamiento.",
            f"Un plato de diario que gusta a todos: {m['en']} {flav['n']}.",
        ], title)
        eq = sorted(set(['stovetop'] + seq)) if not use_oven else sorted(set(seq))
        ings = scale(m['ings'] + side + flav['ings'] + [I(AOVE, 1, 'tbsp'), I('sal', 1, 'pinch')], 2)
        out.append(recipe(title, desc, steps, None, 10, cook, 2, 'easy', LD, eq, ings, 'meat'))
    return out


# =============================================================================
# 4. Salteados y wok
# =============================================================================
WOK_PROT = [
    ('tofu', VEG_PROT[0]), ('tempeh', VEG_PROT[1]), ('pollo', MEAT[0]), ('pavo', MEAT[2]),
    ('gambas', FISH[10]), ('langostinos', FISH[9]), ('calamares', FISH[8]), ('ternera', MEAT[6]),
    ('edamame', VEG_PROT[3]), ('soja texturizada', VEG_PROT[2]), ('solomillo de cerdo', MEAT[3]),
]
WOK_VEG = [('brócoli', 'zanahoria'), ('pimientos', 'cebolla'), ('setas', 'espinacas'), ('calabacín', 'champiñones'),
           ('judías verdes', 'zanahoria'), ('brotes de soja', 'pimiento rojo'), ('repollo', 'zanahoria'), ('espárragos', 'champiñones'),
           ('kale', 'setas'), ('coliflor', 'guisantes'), ('berenjena', 'pimiento verde'), ('lombarda', 'cebolleta')]
WOK_BASE = [('', [], 0), (' con arroz integral', [I('arroz-integral', 60)], 30), (' con fideos de arroz', [I('fideos-de-arroz-integral', 60)], 5),
            (' con quinoa', [I('quinoa', 55)], 12)]
WOK_SAUCE = ['soja', 'miso', 'curry', 'ajillo']


def wok():
    out = []
    for (pn, p), (v1, v2), (bn, bings, bmin), sauce in itertools.product(WOK_PROT, WOK_VEG, WOK_BASE, WOK_SAUCE):
        flav = FLAVOR[sauce]
        sname = {'soja': 'con soja y jengibre', 'miso': 'con miso', 'curry': 'al curry', 'ajillo': 'al ajillo'}[sauce]
        kind = pick(['Salteado', 'Wok'], pn + v1 + v2)
        if kind == 'Wok':
            title = f"Wok de {pn}, {V[v1]['n']} y {V[v2]['n']}{bn}"
        else:
            title = f"Salteado de {pn} {sname} con {y([V[v1]['n'], V[v2]['n']])}" if not bn else f"Salteado de {pn} y {V[v1]['n']}{bn}"
        steps = []
        if bmin:
            steps.append((f"Cuece la base{bn.replace(' con', '')} siguiendo los tiempos del paquete y escúrrela.", bmin))
        steps += [
            (flav['step'], 2),
            (f"Saltea {p['en']} {p.get('cut', '')} en el wok con el AOVE a fuego fuerte hasta que se dore.".replace('  ', ' '), 5),
            (f"Añade {V[v1]['n']} y {V[v2]['n']} troceados y saltea 5 minutos más, sin dejar de mover.", 5),
            ('Incorpora la salsa' + (' y la base' if bmin else '') + ', mezcla 1 minuto y sirve.', 1),
        ]
        desc = pick([
            'Salteado rápido de cena entre semana, con verdura crujiente y mucha proteína.',
            f"Todo en el wok en 15 minutos: {pn}, {V[v1]['n']} y {V[v2]['n']}.",
            'Cocina de wok sencilla, con poco aceite y mucho sabor.',
        ], title)
        ings = scale(p['ings'] + V[v1]['ings'] + V[v2]['ings'] + bings + flav['ings'] + [I(AOVE, 0.75, 'tbsp')], 2)
        out.append(recipe(title, desc, steps, None, 10, 11 + bmin, 2, 'easy', LD, ['stovetop'], ings, 'wok'))
    return out


# =============================================================================
# 5. Cremas y sopas calientes
# =============================================================================
CREAM_VEG = [
    ('calabacín y puerro', ['calabacín', 'puerro'], 'zucchini and leek'), ('calabaza y zanahoria', ['calabaza', 'zanahoria'], ''),
    ('zanahoria y jengibre', ['zanahoria'], ''), ('puerro y patata', ['puerro', 'patata'], ''), ('coliflor', ['coliflor'], ''),
    ('brócoli', ['brócoli'], ''), ('espinacas', ['espinacas', 'patata'], ''), ('guisantes y hierbabuena', ['guisantes'], ''),
    ('champiñones', ['champiñones', 'cebolla'], ''), ('setas', ['setas', 'puerro'], ''), ('boniato', ['boniato'], ''),
    ('calabaza y boniato', ['calabaza', 'boniato'], ''), ('lentejas rojas', [], ''), ('tomate asado', ['tomate'], ''),
    ('alcachofas', ['alcachofas', 'patata'], ''), ('acelgas', ['acelgas', 'patata'], ''), ('kale y alubias', ['kale'], ''),
    ('pimiento rojo', ['pimiento rojo', 'cebolla'], ''), ('hinojo', ['hinojo', 'patata'], ''), ('remolacha', ['remolacha', 'patata'], ''),
]
CREAM_TOP = [
    ('pipas de calabaza', [I('pipas-de-calabaza', 8)]), ('huevo cocido', [I('huevo', 0.5, 'unit', 'cocido y picado')]),
    ('garbanzos crujientes', [I('garbanzos-cocidos-en-bote', 50, 'g', 'tostados con pimentón'), I('pimenton-dulce', 0.25, 'tsp')]),
    ('queso fresco', [I('queso-fresco-de-burgos', 30, 'g', 'en dados')]), ('semillas de sésamo', [I('semillas-de-sesamo', 0.5, 'tsp')]),
    ('picatostes integrales', [I('pan-100-integral', 20, 'g', 'en dados y tostado')]), ('gambas salteadas', [I('gambas-peladas', 40)]),
    ('jamón crujiente', [I('jamon-serrano', 10, 'g', 'en tiras y tostado')]), ('yogur y eneldo', [I('yogur-natural-sin-azucar', 0.25, 'unit'), I('eneldo-fresco', 0.25, 'tbsp')]),
    ('almendras tostadas', [I('almendras-naturales', 8, 'g', 'laminadas')]),
]


def creams():
    out = []
    for (vn, vs, _), (tn, tings) in itertools.product(CREAM_VEG, CREAM_TOP):
        title = f"Crema de {vn} con {tn}"
        base = []
        for k in vs:
            base += V[k]['ings']
        extra = []
        if vn == 'lentejas rojas':
            extra = [I('lentejas-rojas-secas', 50), I('zanahoria', 0.5, 'unit'), I('comino-molido', 0.25, 'tsp')]
        if 'jengibre' in vn:
            extra = [I('jengibre-fresco', 4, 'g', 'rallado'), I('zanahoria', 1, 'unit')]
        if 'hierbabuena' in vn:
            extra = [I('hierbabuena-fresca', 0.5, 'tbsp'), I('cebolla', 0.25, 'unit')]
        if 'alubias' in vn:
            extra = [I('alubias-blancas-cocidas-en-bote', 80, 'g', 'escurridas'), I('cebolla', 0.25, 'unit')]
        if vn == 'tomate asado':
            extra = [I('tomate', 1, 'unit'), I('ajo', 0.5, 'unit'), I('albahaca-fresca', 0.5, 'tbsp', None, True)]
        if len(vs) == 1 and not extra:
            extra = [I('cebolla', 0.25, 'unit', 'picada')]
        steps = [
            ('Pocha la cebolla o el puerro, si lo lleva, con el AOVE 5 minutos.', 5),
            (f"Añade el resto de verduras troceadas, cubre con el caldo y cuece 20 minutos.", 20),
            ('Tritura hasta que quede fina y ajusta de sal; si está muy espesa, añade un poco más de caldo.', 2),
            (f"Sirve caliente con {tn} por encima.", 2),
        ]
        desc = pick([
            'Crema suave y reconfortante, perfecta para cenar ligero.',
            f"Cena de cuchara con verdura de temporada y el toque de {tn}.",
            'Se prepara en una sola olla y aguanta bien en la nevera 3 días.',
        ], title)
        ings = scale(base + extra + tings + [I('caldo-de-verduras-casero', 250, 'ml'), I(AOVE, 0.5, 'tbsp'), I('sal', 1, 'pinch')], 4)
        out.append(recipe(title, desc, steps, 'Congela en raciones sin el topping, que se añade al servir.', 10, 30, 4, 'easy', LD,
                          ['stovetop', 'blender'], ings, 'cream'))
    return out


# =============================================================================
# 6. Guisos de legumbre
# =============================================================================
STEW_ADD = [
    ('espinacas', [I('espinacas-frescas', 100)]), ('calabaza', [I('calabaza', 120)]), ('setas', [I('setas-variadas', 100)]),
    ('bacalao', [I('bacalao-fresco', 80, 'g', 'en tacos')]), ('sepia', [I('sepia', 100, 'g', 'en dados')]),
    ('pollo', [I('contramuslo-de-pollo-deshuesado', 90, 'g', 'en dados')]), ('acelgas', [I('acelgas', 120)]),
    ('alcachofas', [I('alcachofa', 1, 'unit', 'en cuartos')]), ('verduras', [I('calabacin', 80), I('pimiento-verde', 0.5, 'unit')]),
    ('boniato', [I('boniato', 120)]), ('gambas', [I('gambas-peladas', 70)]), ('kale', [I('kale', 50)]),
    ('arroz integral', [I('arroz-integral', 25)]), ('calamares', [I('calamar', 100, 'g', 'en anillas')]),
]
STEW_STYLE = [
    ('Guiso de {L} con {A}', 'Sofríe la cebolla, el pimiento y el ajo picados con el AOVE 8 minutos.', [I('cebolla', 0.25, 'unit'), I('pimiento-rojo', 0.25, 'unit'), I('ajo', 0.5, 'unit')]),
    ('{Lc} con {A} al pimentón', 'Sofríe la cebolla y el ajo picados con el AOVE 6 minutos y añade el pimentón fuera del fuego.', [I('cebolla', 0.25, 'unit'), I('ajo', 0.5, 'unit'), I('pimenton-dulce', 0.5, 'tsp')]),
    ('{Lc} al curry con {A}', 'Sofríe la cebolla, el ajo y el jengibre picados con el AOVE 5 minutos y añade el curry.', [I('cebolla', 0.25, 'unit'), I('ajo', 0.5, 'unit'), I('jengibre-fresco', 3), I('curry-en-polvo', 0.5, 'tsp'), I('tomate-triturado-natural', 60)]),
    ('Potaje de {L} con {A}', 'Sofríe la cebolla, la zanahoria y el ajo picados con el AOVE 8 minutos, con una hoja de laurel.', [I('cebolla', 0.25, 'unit'), I('zanahoria', 0.5, 'unit'), I('ajo', 0.5, 'unit'), I('laurel', 0.25, 'unit'), I('comino-molido', 0.25, 'tsp')]),
]


def stews():
    out = []
    for L, (an, aings), (tpl, sof, sings) in itertools.product(LEG, STEW_ADD, STEW_STYLE):
        if 'Potaje' in tpl and L['n'] not in ('garbanzos', 'alubias blancas'):
            continue
        title = tpl.format(L=L['n'], Lc=cap(L['n']), A=an)
        steps = [
            (sof, 8),
            (f"Añade {an} y rehoga 3 minutos.", 3),
            (f"Incorpora {L['en']} escurridas, cubre con el caldo y cuece a fuego suave 15 minutos.".replace('garbanzos escurridas', 'garbanzos escurridos'), 15),
            ('Aplasta unas cucharadas de legumbre para espesar el caldo, ajusta de sal y sirve.', 2),
        ]
        desc = pick([
            'Cuchara de las de siempre, lista en media hora gracias a la legumbre cocida.',
            f"Guiso completo y saciante con {L['n']} y {an}.",
            'Plato único con proteína vegetal, fibra y mucho sabor. Mejor aún al día siguiente.',
        ], title)
        ings = scale(L['ings'] + aings + sings + [I('caldo-de-verduras-casero', 200, 'ml'), I(AOVE, 0.5, 'tbsp'), I('sal', 1, 'pinch')], 4)
        out.append(recipe(title, desc, steps, 'Aguanta 4 días en la nevera y se congela muy bien.', 10, 28, 4, 'easy', LD, ['stovetop'], ings, 'stew'))
    return out


# =============================================================================
# 7. Ensaladas completas (legumbre, cereal o patata + proteína + verdura)
# =============================================================================
SALAD_BASE = [
    ('garbanzos', [I('garbanzos-cocidos-en-bote', 150, 'g', 'escurridos')], 0), ('lentejas', [I('lentejas-cocidas-en-bote', 150, 'g', 'escurridas')], 0),
    ('alubias blancas', [I('alubias-blancas-cocidas-en-bote', 150, 'g', 'escurridas')], 0), ('alubias rojas', [I('alubias-rojas-cocidas-en-bote', 150, 'g', 'escurridas')], 0),
    ('quinoa', [I('quinoa', 55)], 12), ('bulgur', [I('bulgur', 55)], 12), ('cuscús', [I('cuscus-integral', 55)], 5),
    ('arroz integral', [I('arroz-integral', 55)], 30), ('trigo sarraceno', [I('trigo-sarraceno', 55)], 15),
    ('pasta integral', [I('pasta-integral', 60)], 11), ('patata', [I('patata', 200, 'g', 'en dados')], 15), ('mijo', [I('mijo', 55)], 20),
]
SALAD_PROT = [
    ('atún', [I('atun-al-natural-en-lata', 60, 'g', 'escurrido')]), ('huevo', [I('huevo', 1, 'unit', 'cocido')]),
    ('salmón ahumado', [I('salmon-ahumado', 40)]), ('queso feta', [I('queso-feta', 40)]), ('mozzarella', [I('mozzarella-fresca', 60)]),
    ('pollo', [I('pechuga-de-pollo', 100, 'g', 'a la plancha')]), ('gambas', [I('gambas-peladas', 80, 'g', 'cocidas')]),
    ('sardinas', [I('sardinas-en-lata-en-aove', 50, 'g', 'escurridas')]), ('tofu', [I('tofu-firme', 100, 'g', 'en dados')]),
    ('queso de cabra', [I('queso-de-cabra', 35)]), ('caballa', [I('melva-o-caballa-en-lata-en-aove', 60, 'g', 'escurrida')]),
    ('pulpo', [I('pulpo-cocido', 80)]), ('edamame', [I('edamame-congelado', 70)]), ('huevo y atún', [I('huevo', 1, 'unit', 'cocido'), I('atun-al-natural-en-lata', 40, 'g')]),
]
SALAD_VEG = [('tomate', 'pepino'), ('pimiento rojo', 'cebolla morada'), ('rúcula', 'tomate cherry'), ('aguacate', 'maíz'),
             ('zanahoria', 'lombarda'), ('espinacas', 'remolacha'), ('pepino', 'aceitunas'), ('piquillos', 'cebolleta'),
             ('canónigos', 'tomate cherry'), ('apio', 'aguacate')]
DRESS = [
    ('Vinagreta de mostaza', [I('mostaza', 0.5, 'tsp'), I('vinagre-de-manzana', 0.5, 'tbsp')]),
    ('Vinagreta de limón', [I('limon', 0.25, 'unit', 'zumo')]),
    ('Aliño de Jerez', [I('vinagre-de-jerez', 0.5, 'tbsp'), I('oregano-seco', 0.25, 'tsp')]),
]


def salads():
    out = []
    for (bn, bings, bmin), (pn, pings), (v1, v2) in itertools.product(SALAD_BASE, SALAD_PROT, SALAD_VEG):
        if pn == 'pollo' and bmin == 0:
            pass
        title = f"Ensalada de {bn} con {pn}, {V[v1]['n']} y {V[v2]['n']}"
        dn, dings = pick(DRESS, title)
        steps = []
        if bmin:
            steps.append((f"Cuece {('la ' if bn in ('quinoa', 'pasta integral', 'patata') else 'el ')}{bn} {bmin} minutos, escurre y deja templar.".replace('el cuscús 5 minutos', 'el cuscús con el mismo peso de agua hirviendo 5 minutos'), bmin))
        else:
            steps.append((f"Escurre y enjuaga {bn} en un colador.", 1))
        steps += [
            (f"Trocea {V[v1]['n']} y {V[v2]['n']}.", 5),
            (f"{dn}: mezcla los ingredientes del aliño con el AOVE y una pizca de sal.", 1),
            (f"Junta todo en una fuente, añade {pn} y aliña justo antes de servir.", 2),
        ]
        desc = pick([
            'Ensalada completa para el táper: lleva proteína, hidrato y verdura.',
            f"Fresca y saciante, con {bn}, {pn} y verdura crujiente.",
            'Plato único frío, ideal para llevar al trabajo o para los días de calor.',
        ], title)
        eq = ['stovetop'] if bmin else ['no_cook']
        ings = scale(bings + pings + V[v1]['ings'] + V[v2]['ings'] + dings + [I(AOVE, 0.75, 'tbsp'), I('sal', 1, 'pinch')], 2)
        out.append(recipe(title, desc, steps, 'Si la preparas para el táper, lleva el aliño aparte.', 10, bmin, 2, 'easy', LD, eq, ings, 'salad'))
    return out


GREEN = [('rúcula', [I('rucula', 40)]), ('canónigos', [I('canonigos', 40)]), ('espinacas', [I('espinacas-frescas', 50)]),
         ('kale', [I('kale', 40, 'g', 'masajeado con limón')]), ('lechuga variada', [I('hojas-de-lechuga-variada', 60)]), ('endivias', [I('endivias', 1, 'unit')])]
GREEN_FRUIT = [('pera', [I('pera', 0.5, 'unit')]), ('manzana', [I('manzana', 0.5, 'unit')]), ('fresas', [I('fresas', 80)]),
               ('naranja', [I('naranja', 0.5, 'unit')]), ('mango', [I('mango', 0.25, 'unit')]), ('granada', [I('granada', 0.25, 'unit')]),
               ('higos', [I('higos', 1, 'unit')]), ('uvas', [I('uvas', 60)]), ('melocotón', [I('melocoton', 0.5, 'unit')])]
GREEN_TOP = [('nueces y queso de cabra', [I('nueces', 10), I('queso-de-cabra', 30)]), ('almendras y feta', [I('almendras-naturales', 10), I('queso-feta', 30)]),
             ('pistachos y requesón', [I('pistachos-naturales', 10), I('requeson', 50)]), ('pipas y mozzarella', [I('pipas-de-calabaza', 8), I('mozzarella-fresca', 50)]),
             ('avellanas y parmesano', [I('avellanas-tostadas', 10), I('queso-parmesano', 12)]), ('pollo y anacardos', [I('pechuga-de-pollo', 90), I('anacardos-naturales', 10)])]


def green_salads():
    out = []
    for (gn, gi), (fn, fi), (tn, ti) in itertools.product(GREEN, GREEN_FRUIT, GREEN_TOP):
        title = f"Ensalada de {gn} con {fn}, {tn}"
        steps = [('Lava y escurre bien las hojas.', 3), (f"Trocea {fn} y repártela sobre las hojas.", 3),
                 (f"Añade {tn}.", 2), ('Aliña con AOVE, vinagre de Jerez, sal y pimienta justo al servir.', 1)]
        if 'pollo' in tn:
            steps.insert(0, ('Haz el pollo a la plancha con unas gotas de AOVE y córtalo en tiras.', 8))
        desc = pick(['Ensalada con contraste dulce y salado, lista en 10 minutos.',
                     f"Hojas verdes, {fn} de temporada y {tn}: una cena ligera y resultona.",
                     'Primer plato fresco con fruta, frutos secos y queso.'], title)
        eq = ['stovetop'] if 'pollo' in tn else ['no_cook']
        ings = scale(gi + fi + ti + [I('vinagre-de-jerez', 0.5, 'tbsp'), I(AOVE, 0.75, 'tbsp'), I('sal', 1, 'pinch'), I('pimienta-negra-molida', 1, 'pinch', None, True)], 2)
        out.append(recipe(title, desc, steps, None, 10, 8 if 'pollo' in tn else 0, 2, 'easy', LD, eq, ings, 'green'))
    return out


# =============================================================================
# 8. Pasta integral
# =============================================================================
PASTA_PROT = [('atún', [I('atun-en-lata-en-aove', 60, 'g', 'escurrido')]), ('gambas', [I('gambas-peladas', 90)]), ('pollo', [I('pechuga-de-pollo', 100, 'g', 'en dados')]),
              ('salmón', [I('salmon-fresco', 100, 'g', 'en dados')]), ('garbanzos', [I('garbanzos-cocidos-en-bote', 100)]), ('boloñesa de lentejas', [I('lentejas-cocidas-en-bote', 120), I('tomate-triturado-natural', 100), I('zanahoria', 0.5, 'unit')]),
              ('boloñesa de pavo', [I('pavo-picado', 100), I('tomate-triturado-natural', 100), I('zanahoria', 0.5, 'unit')]), ('tofu', [I('tofu-firme', 100)]),
              ('feta', [I('queso-feta', 40)]), ('ricotta', [I('ricotta', 60)]), ('sardinas', [I('sardinas-en-lata-en-aove', 60)]), ('caballa', [I('melva-o-caballa-en-lata-en-aove', 60)]),
              ('almejas y berberechos', [I('berberechos-al-natural', 60)]), ('calamares', [I('calamar', 100)])]
PASTA_VEG = ['calabacín', 'espinacas', 'tomate cherry', 'setas', 'brócoli', 'berenjena', 'pimientos', 'espárragos', 'kale', 'guisantes', 'alcachofas', 'champiñones']


def pasta():
    out = []
    for (pn, pi), vk in itertools.product(PASTA_PROT, PASTA_VEG):
        v = V[vk]
        title = f"Pasta integral con {pn} y {v['n']}" if not pn.startswith('boloñesa') else f"Pasta integral con {pn} y {v['n']}"
        fl = pick(['ajillo', 'limon', 'pesto', 'hierbas'], title) if 'boloñesa' not in pn else 'hierbas'
        flav = FLAVOR[fl]
        steps = [('Cuece la pasta en agua con sal el tiempo del paquete, menos 1 minuto.', 10),
                 (flav['step'], 3),
                 (f"Saltea {v['n']} con el AOVE 5 minutos y añade {pn}; cocina hasta que esté hecho.", 8),
                 ('Mezcla con la pasta escurrida y un chorrito del agua de cocción, y sirve.', 1)]
        desc = pick(['Pasta integral con verdura y proteína: plato único en 20 minutos.',
                     f"Un plato de pasta completo, con {pn} y {v['n']}.",
                     'La pasta de toda la vida, en versión integral y con mucha verdura.'], title)
        ings = scale([I('pasta-integral', 75)] + pi + v['ings'] + flav['ings'] + [I(AOVE, 0.75, 'tbsp'), I('sal', 1, 'pinch')], 2)
        out.append(recipe(title, desc, steps, 'Guarda un vaso del agua de cocción: el almidón liga la salsa.', 10, 18, 2, 'easy', LD, ['stovetop'], ings, 'pasta'))
    return out


# =============================================================================
# 9. Arroces
# =============================================================================
RICE = [
    ('Paella de verduras', [I('judias-verdes', 60), I('pimiento-rojo', 0.25, 'unit'), I('alcachofa', 0.5, 'unit'), I('tomate', 0.5, 'unit')]),
    ('Paella de pollo y verduras', [I('contramuslo-de-pollo-deshuesado', 100), I('judias-verdes', 60), I('pimiento-rojo', 0.25, 'unit'), I('tomate', 0.5, 'unit')]),
    ('Paella de marisco', [I('gambas-peladas', 60), I('calamar', 60), I('mejillones', 80), I('tomate', 0.5, 'unit')]),
    ('Paella de conejo y alcachofas', [I('conejo-troceado', 120), I('alcachofa', 1, 'unit'), I('tomate', 0.5, 'unit')]),
    ('Arroz con bacalao y coliflor', [I('bacalao-fresco', 90), I('coliflor', 80), I('tomate', 0.5, 'unit')]),
    ('Arroz con sepia y alcachofas', [I('sepia', 100), I('alcachofa', 1, 'unit'), I('tomate', 0.5, 'unit')]),
    ('Arroz caldoso de gambas', [I('gambas-peladas', 90), I('pimiento-verde', 0.25, 'unit'), I('tomate', 0.5, 'unit')]),
    ('Arroz caldoso de pollo y setas', [I('contramuslo-de-pollo-deshuesado', 100), I('setas-variadas', 80), I('tomate', 0.5, 'unit')]),
    ('Arroz caldoso de verduras', [I('calabacin', 80), I('pimiento-rojo', 0.25, 'unit'), I('alcachofa', 0.5, 'unit'), I('tomate', 0.5, 'unit')]),
    ('Arroz con calamares y guisantes', [I('calamar', 100), I('guisantes-congelados', 50), I('tomate', 0.5, 'unit')]),
    ('Arroz meloso de setas', [I('setas-variadas', 120), I('cebolla', 0.25, 'unit'), I('queso-parmesano', 8)]),
    ('Arroz meloso de calabaza', [I('calabaza', 120), I('cebolla', 0.25, 'unit'), I('queso-parmesano', 8)]),
    ('Arroz con garbanzos y espinacas', [I('garbanzos-cocidos-en-bote', 80), I('espinacas-frescas', 60), I('tomate', 0.5, 'unit')]),
    ('Arroz con alubias y nabos', [I('alubias-blancas-cocidas-en-bote', 80), I('nabo', 0.5, 'unit'), I('acelgas', 60)]),
    ('Arroz negro con sepia', [I('sepia', 110), I('tomate', 0.5, 'unit'), I('ajo', 0.5, 'unit')]),
    ('Arroz con mejillones', [I('mejillones', 150), I('pimiento-rojo', 0.25, 'unit'), I('tomate', 0.5, 'unit')]),
    ('Arroz con pavo y verduras', [I('pechuga-de-pavo', 100), I('calabacin', 60), I('pimiento-verde', 0.25, 'unit'), I('tomate', 0.5, 'unit')]),
    ('Arroz con atún fresco y pimientos', [I('atun-fresco', 90), I('pimiento-rojo', 0.5, 'unit'), I('tomate', 0.5, 'unit')]),
]


def rice():
    out = []
    for name, ings in RICE:
        for grain, gslug, gmin in [('', 'arroz-redondo', 18), (' con arroz integral', 'arroz-integral', 35)]:
            title = name + grain
            caldoso = 'caldoso' in name or 'meloso' in name
            steps = [('Sofríe los ingredientes principales con el AOVE en una paella o cazuela ancha hasta que se doren.', 8),
                     ('Añade el tomate rallado y el pimentón y sofríe 3 minutos.', 3),
                     ('Incorpora el arroz, nácaralo 1 minuto y vierte el caldo caliente con el azafrán.', 2),
                     (f"Cuece {gmin} minutos{' removiendo de vez en cuando' if caldoso else ' sin remover'} y deja reposar 5 minutos.", gmin)]
            liq = 3.5 if caldoso else 2.6
            fish = any(s in ('gambas-peladas', 'calamar', 'sepia', 'mejillones', 'bacalao-fresco', 'atun-fresco') for s, *_ in ings)
            broth = 'caldo-de-pescado-casero' if fish else 'caldo-de-verduras-casero'
            desc = pick(['Arroz de domingo con ingredientes sencillos y mucho sabor.',
                         'Plato único que se comparte en la mesa y se hace en una sola cazuela.',
                         'Receta de arroz tradicional, con buena cantidad de verdura y proteína.'], title)
            all_ings = scale([I(gslug, 75)] + ings + [I('pimenton-dulce', 0.25, 'tsp'), I('azafran', 1, 'pinch', None, True), I(broth, 75 * liq, 'ml'), I(AOVE, 1, 'tbsp'), I('sal', 1, 'pinch')], 4)
            out.append(recipe(title, desc, steps, 'El caldo tiene que estar caliente al añadirlo.', 15, gmin + 13, 4, 'medium', LD, ['stovetop'], all_ings, 'rice'))
    return out
