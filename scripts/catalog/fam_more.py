"""Más familias de platos principales."""
import itertools

from kit import AOVE, I, cap, pick, recipe, scale, y
from pools import FLAVOR, GRAIN, V

LD = '{lunch,dinner}'


# =============================================================================
# 10. Tortillas, frittatas y revueltos
# =============================================================================
EGG_VEG = ['calabacín', 'espinacas', 'champiñones', 'setas', 'espárragos', 'pimientos', 'alcachofas', 'puerro', 'cebolla',
           'calabaza', 'acelgas', 'brócoli', 'tomate cherry', 'kale', 'guisantes', 'berenjena']
EGG_EXTRA = [('', []), ('queso de cabra', [I('queso-de-cabra', 25)]), ('feta', [I('queso-feta', 25)]), ('gambas', [I('gambas-peladas', 50)]),
             ('atún', [I('atun-al-natural-en-lata', 40)]), ('jamón', [I('jamon-serrano', 15)]), ('parmesano', [I('queso-parmesano', 10)]),
             ('patata', [I('patata', 100, 'g', 'en láminas finas')])]


def eggs():
    out = []
    for vk, (en, ei) in itertools.product(EGG_VEG, EGG_EXTRA):
        v = V[vk]
        for kind in ('Tortilla', 'Revuelto', 'Frittata'):
            if kind == 'Frittata' and not en:
                continue
            if kind == 'Revuelto' and en == 'patata':
                continue
            parts = [v['n']] + ([en] if en else [])
            title = f"{kind} de {y(parts)}" if kind != 'Revuelto' else f"Revuelto de {y(parts)}"
            if kind == 'Tortilla':
                steps = [(f"Pocha {v['n']} troceado con el AOVE a fuego medio 8 minutos.", 8),
                         ('Bate los huevos con la sal y mézclalos con la verdura' + (f' y {en}' if en else '') + '.', 2),
                         ('Cuaja la tortilla en una sartén antiadherente 3 minutos por cada lado.', 6)]
                serv, eq, cook, meals = 2, ['stovetop'], 14, '{breakfast,lunch,dinner}'
                n_eggs = 2
            elif kind == 'Revuelto':
                steps = [(f"Saltea {v['n']} con el AOVE 5 minutos" + (f' y añade {en}' if en else '') + '.', 6),
                         ('Baja el fuego, añade los huevos batidos con sal y remueve sin parar hasta que cuajen pero sigan jugosos.', 3)]
                serv, eq, cook, meals = 1, ['stovetop'], 9, '{breakfast,dinner}'
                n_eggs = 2
            else:
                steps = [('Precalienta el horno a 180 °C.', 1),
                         (f"Saltea {v['n']} con el AOVE 5 minutos y pásalo a una fuente pequeña.", 5),
                         (f"Bate los huevos con la sal, viértelos por encima y reparte {en}.", 2),
                         ('Hornea 18 minutos, hasta que esté cuajada y dorada.', 18)]
                serv, eq, cook, meals = 2, ['oven'], 25, '{lunch,dinner}'
                n_eggs = 2
            desc = pick(['Huevo y verdura: cena rápida, barata y muy completa.',
                         f"Receta de aprovechamiento con {v['n']}, lista en un momento.",
                         'Un clásico de nevera vacía que siempre sale bien.'], title)
            ings = scale([I('huevo', n_eggs, 'unit')] + v['ings'] + ei + [I(AOVE, 0.5, 'tbsp'), I('sal', 1, 'pinch')], serv)
            out.append(recipe(title, desc, steps, None, 5, cook, serv, 'easy', meals, eq, ings, 'eggs'))
    return out


# =============================================================================
# 11. Hamburguesas y albóndigas caseras
# =============================================================================
BURGER = [
    ('lentejas', [I('lentejas-cocidas-en-bote', 120), I('copos-de-avena-integral', 25), I('cebolla', 0.25, 'unit')], True),
    ('garbanzos', [I('garbanzos-cocidos-en-bote', 120), I('harina-de-garbanzo', 15), I('cebolla', 0.25, 'unit')], True),
    ('alubias rojas', [I('alubias-rojas-cocidas-en-bote', 120), I('copos-de-avena-integral', 25), I('pimiento-rojo', 0.25, 'unit')], True),
    ('quinoa y alubias', [I('quinoa', 30), I('alubias-blancas-cocidas-en-bote', 90), I('copos-de-avena-integral', 15)], True),
    ('pollo', [I('pechuga-de-pollo', 130), I('huevo', 0.25, 'unit'), I('cebolla', 0.25, 'unit')], False),
    ('pavo', [I('pavo-picado', 130), I('copos-de-avena-integral', 10), I('cebolla', 0.25, 'unit')], False),
    ('salmón', [I('salmon-fresco', 130), I('cebolleta', 0.25, 'unit'), I('limon', 0.25, 'unit')], False),
    ('merluza', [I('merluza', 140), I('huevo', 0.25, 'unit'), I('perejil-fresco', 0.5, 'tbsp')], False),
    ('atún', [I('atun-fresco', 130), I('cebolleta', 0.25, 'unit'), I('salsa-de-soja', 0.25, 'tbsp')], False),
    ('tofu y setas', [I('tofu-firme', 100), I('setas-variadas', 60), I('copos-de-avena-integral', 15)], True),
    ('boniato y garbanzos', [I('boniato', 100), I('garbanzos-cocidos-en-bote', 80), I('harina-de-garbanzo', 10)], True),
]
BURGER_FLAV = [('con especias', [I('comino-molido', 0.25, 'tsp'), I('pimenton-dulce', 0.25, 'tsp')]),
               ('con espinacas', [I('espinacas-frescas', 30)]), ('con zanahoria', [I('zanahoria', 0.5, 'unit', 'rallada')]),
               ('al curry', [I('curry-en-polvo', 0.5, 'tsp')]), ('con hierbas', [I('perejil-fresco', 0.5, 'tbsp'), I('oregano-seco', 0.25, 'tsp')])]
BURGER_SIDE = [('ensalada', [I('hojas-de-lechuga-variada', 40), I('tomate', 0.5, 'unit')]), ('boniato al horno', [I('boniato', 150)]),
               ('pan integral', [I('pan-100-integral', 60), I('tomate', 0.5, 'unit'), I('lechuga-romana', 20)])]


def burgers():
    out = []
    for (bn, bi, veg), (fn, fi), (sn, si) in itertools.product(BURGER, BURGER_FLAV, BURGER_SIDE):
        if 'boniato' in bn and 'boniato' in sn:
            continue
        joiner = ' y ' if fn.startswith('con ') else ' con '
        title = f"Hamburguesas de {bn} {fn}{joiner}{sn}" if sn != 'pan integral' else f"Hamburguesa de {bn} {fn} en pan integral"
        steps = [('Tritura o pica todos los ingredientes de la hamburguesa hasta tener una masa que se pueda moldear.', 6),
                 ('Forma las hamburguesas con las manos húmedas y deja que reposen 10 minutos en la nevera.', 2),
                 ('Hazlas en la sartén con el AOVE a fuego medio, 4 minutos por cada lado.', 8),
                 (f"Sirve con {sn}" + (' (asa el boniato en dados 20 minutos a 200 °C mientras tanto).' if 'boniato' in sn else '.'), 2)]
        eq = ['stovetop', 'blender'] + (['oven'] if 'boniato' in sn else [])
        desc = pick(['Hamburguesas caseras, sin aditivos y con ingredientes que reconoces.',
                     f"Hamburguesas de {bn} jugosas que no se rompen en la sartén.",
                     'Para comer con las manos sin renunciar a comer bien.'], title)
        ings = scale(bi + fi + si + [I(AOVE, 0.5, 'tbsp'), I('sal', 1, 'pinch')], 2)
        out.append(recipe(title, desc, steps, 'Se congelan crudas, separadas con papel de horno.', 15, 12 + (20 if 'boniato' in sn else 0), 2, 'easy', LD, sorted(set(eq)), ings, 'burger'))
    # Albóndigas
    for (an, ai), (sn, si, sstep) in itertools.product(
            [('pollo', [I('pechuga-de-pollo', 130), I('huevo', 0.25, 'unit')]), ('pavo', [I('pavo-picado', 130), I('copos-de-avena-integral', 10)]),
             ('merluza', [I('merluza', 140), I('huevo', 0.25, 'unit')]), ('garbanzos', [I('garbanzos-cocidos-en-bote', 120), I('harina-de-garbanzo', 15)]),
             ('lentejas', [I('lentejas-cocidas-en-bote', 120), I('copos-de-avena-integral', 20)]), ('ternera y verduras', [I('ternera-picada-magra', 100), I('zanahoria', 0.5, 'unit'), I('calabacin', 40)])],
            [('en salsa de tomate', [I('tomate-triturado-natural', 150), I('cebolla', 0.25, 'unit')], 'Sofríe la cebolla picada y añade el tomate; cuece 10 minutos.'),
             ('en salsa de almendras', [I('almendras-naturales', 15), I('ajo', 0.5, 'unit'), I('caldo-de-verduras-casero', 120, 'ml'), I('azafran', 1, 'pinch', None, True)], 'Tritura las almendras con el ajo dorado y el caldo, y lleva a ebullición.'),
             ('al curry', [I('curry-en-polvo', 0.5, 'tsp'), I('tomate-triturado-natural', 100), I('yogur-natural-sin-azucar', 0.5, 'unit')], 'Cuece el tomate con el curry 8 minutos y añade el yogur fuera del fuego.'),
             ('con verduras', [I('zanahoria', 0.5, 'unit'), I('guisantes-congelados', 50), I('tomate-triturado-natural', 100)], 'Rehoga la zanahoria y los guisantes y añade el tomate; cuece 10 minutos.')]):
        title = f"Albóndigas de {an} {sn}"
        steps = [('Pica o tritura los ingredientes de las albóndigas con la sal y forma bolitas.', 10),
                 ('Dóralas en la cazuela con el AOVE y resérvalas.', 6), (sstep, 10),
                 ('Vuelve a poner las albóndigas en la salsa y cuece 8 minutos más a fuego suave.', 8)]
        desc = pick(['Albóndigas caseras en salsa, sin pan rallado ni harinas refinadas.', 'Plato de cuchara para toda la familia.',
                     'Se preparan de una vez y sirven para dos o tres comidas.'], title)
        ings = scale(ai + si + [I('ajo', 0.25, 'unit'), I('perejil-fresco', 0.5, 'tbsp'), I(AOVE, 0.75, 'tbsp'), I('sal', 1, 'pinch')], 4)
        out.append(recipe(title, desc, steps, 'Acompáñalas con arroz integral, patata cocida o ensalada.', 20, 25, 4, 'medium', LD, ['stovetop', 'blender'], ings, 'meatball'))
    return out


# =============================================================================
# 12. Brochetas
# =============================================================================
def skewers():
    out = []
    prots = [('pollo', [I('pechuga-de-pollo', 150)]), ('pavo', [I('pechuga-de-pavo', 150)]), ('langostinos', [I('langostinos-pelados', 150)]),
             ('salmón', [I('salmon-fresco', 140)]), ('tofu', [I('tofu-firme', 150)]), ('rape o merluza', [I('merluza', 160)]),
             ('solomillo de cerdo', [I('solomillo-de-cerdo', 150)]), ('sepia', [I('sepia', 160)])]
    vegs = [('pimiento y cebolla', ['pimientos', 'cebolla']), ('calabacín y tomate cherry', ['calabacín', 'tomate cherry']),
            ('champiñones y pimiento', ['champiñones', 'pimiento rojo']), ('piña y pimiento', None)]
    for (pn, pi), (vn, vks), fl in itertools.product(prots, vegs, ['moruno', 'limon', 'soja', 'hierbas']):
        flav = FLAVOR[fl]
        title = f"Brochetas de {pn} con {vn} {flav['n']}"
        vi = [I('pina', 80), I('pimiento-rojo', 0.5, 'unit')] if vks is None else sum((V[k]['ings'] for k in vks), [])
        steps = [(flav['step'], 3), (f"Ensarta {pn} en dados alternando con {vn} en las brochetas.", 8),
                 ('Hazlas a la plancha, en el horno a 220 °C o en la airfryer, dándoles la vuelta a mitad, 10 minutos en total.', 10)]
        desc = pick(['Brochetas coloridas para la plancha, el horno o la barbacoa.', 'Proteína y verdura pinchadas en un palo: gusta a mayores y pequeños.',
                     f"Brochetas {flav['n']} listas en 20 minutos."], title)
        ings = scale(pi + vi + flav['ings'] + [I(AOVE, 0.75, 'tbsp'), I('sal', 1, 'pinch')], 2)
        out.append(recipe(title, desc, steps, 'Si los palos son de madera, remójalos 15 minutos para que no se quemen.', 15, 10, 2, 'easy', LD, ['stovetop'], ings, 'skewer'))
    return out


# =============================================================================
# 13. Wraps, tacos y fajitas
# =============================================================================
def wraps():
    out = []
    fills = [('pollo', [I('pechuga-de-pollo', 120, 'g', 'en tiras')]), ('pavo', [I('pechuga-de-pavo', 120, 'g', 'en tiras')]),
             ('gambas', [I('gambas-peladas', 110)]), ('atún', [I('atun-al-natural-en-lata', 80)]), ('tofu', [I('tofu-firme', 120)]),
             ('alubias rojas', [I('alubias-rojas-cocidas-en-bote', 130)]), ('garbanzos especiados', [I('garbanzos-cocidos-en-bote', 130)]),
             ('salmón', [I('salmon-fresco', 110)]), ('huevo y espinacas', [I('huevo', 2, 'unit'), I('espinacas-frescas', 40)]),
             ('soja texturizada', [I('soja-texturizada', 40, 'g', 'hidratada'), I('tomate-triturado-natural', 50)])]
    vegs = [('pimientos y cebolla', ['pimientos', 'cebolla']), ('aguacate y tomate', ['aguacate', 'tomate']), ('lombarda y zanahoria', ['lombarda', 'zanahoria']),
            ('lechuga y pepino', ['lechuga', 'pepino']), ('maíz y pimiento', ['maíz', 'pimiento rojo'])]
    wraps_ = [('Wrap integral', 'tortillas-de-trigo-integral', 1, 'tortilla integral'), ('Tacos de maíz', 'tortillas-de-maiz', 2, 'tortillas de maíz'),
              ('Wraps de lechuga', 'lechuga-romana', 60, 'hojas de lechuga')]
    for (fn, fi), (vn, vks), (wn, ws, wq, wen) in itertools.product(fills, vegs, wraps_):
        title = {'Wrap integral': f"Wrap integral de {fn} con {vn}", 'Tacos de maíz': f"Tacos de {fn} con {vn}",
                 'Wraps de lechuga': f"Wraps de lechuga con {fn}, {vn}"}[wn]
        fl = pick(['moruno', 'pimenton', 'yogur', 'chimichurri'], title)
        flav = FLAVOR[fl]
        steps = [(flav['step'], 3), (f"Saltea {fn} con el AOVE a fuego fuerte hasta que esté hecho.", 7),
                 (f"Calienta las {wen} en una sartén sin aceite" if 'lechuga' not in wn else 'Lava y seca las hojas de lechuga.', 2),
                 (f"Rellena con {fn}, {vn} y {flav['fin']}, y enrolla.", 3)]
        wi = [I(ws, wq, 'unit' if 'lechuga' not in wn else 'g')]
        desc = pick(['Cena para comer con las manos, rápida y muy completa.', f"Relleno de {fn} con verdura fresca y crujiente.",
                     'Ideal para el viernes: cada uno se monta el suyo.'], title)
        ings = scale(wi + fi + sum((V[k]['ings'] for k in vks), []) + flav['ings'] + [I(AOVE, 0.5, 'tbsp'), I('sal', 1, 'pinch')], 2)
        out.append(recipe(title, desc, steps, None, 10, 10, 2, 'easy', LD, ['stovetop'], ings, 'wrap'))
    return out


# =============================================================================
# 14. Boles completos
# =============================================================================
def bowls():
    out = []
    prots = [('pollo', [I('pechuga-de-pollo', 120)], 'Haz el pollo a la plancha y córtalo en tiras.'),
             ('salmón', [I('salmon-fresco', 120)], 'Haz el salmón a la plancha 4 minutos por lado y desmígalo.'),
             ('tofu', [I('tofu-firme', 130)], 'Dora el tofu en dados en la sartén con unas gotas de AOVE.'),
             ('garbanzos', [I('garbanzos-cocidos-en-bote', 130)], 'Tuesta los garbanzos en la sartén con el pimentón 5 minutos.'),
             ('huevo', [I('huevo', 1.5, 'unit')], 'Cuece los huevos 8 minutos, enfríalos y pártelos.'),
             ('langostinos', [I('langostinos-pelados', 120)], 'Saltea los langostinos 3 minutos con ajo.'),
             ('tempeh', [I('tempeh', 100)], 'Dora el tempeh en láminas con la salsa de soja.'),
             ('atún', [I('atun-fresco', 120)], 'Marca el atún a la plancha 1 minuto por lado y córtalo en dados.'),
             ('lentejas', [I('lentejas-cocidas-en-bote', 130)], 'Escurre y enjuaga las lentejas.'),
             ('pavo', [I('pechuga-de-pavo', 120)], 'Haz el pavo a la plancha y córtalo en tiras.')]
    vegpairs = [('aguacate', 'tomate cherry'), ('zanahoria', 'lombarda'), ('pepino', 'edamame'), ('espinacas', 'boniato'),
                ('brócoli', 'maíz'), ('remolacha', 'rúcula'), ('calabaza', 'kale'), ('pimiento rojo', 'pepino')]
    for g, (pn, pi, pstep), (v1, v2) in itertools.product(GRAIN, prots, vegpairs):
        dressing = pick(['tahini', 'yogur', 'miso', 'limon'], g['n'] + pn + v1)
        flav = FLAVOR[dressing]
        v2c = V.get(v2) or {'n': 'edamame', 'ings': [I('edamame-congelado', 50)]}
        title = f"Bol de {g['n']} con {pn}, {V[v1]['n']} y {v2c['n']}"
        steps = [(f"Cuece el {g['n']} siguiendo el paquete ({g['cook']} minutos aprox.) y escúrrelo.", g['cook']),
                 (pstep, 8), (flav['step'], 2),
                 (f"Monta el bol con el cereal, {pn}, {V[v1]['n']} y {v2c['n']}, y riega con la salsa.", 4)]
        if 'boniato' in (v1, v2) or 'calabaza' in (v1, v2):
            steps.insert(1, ('Asa el boniato o la calabaza en dados en el horno o la airfryer 18 minutos.', 18))
        desc = pick(['Bol equilibrado: cereal integral, proteína, verdura y una buena salsa.',
                     f"Todo en un bol: {g['n']}, {pn} y verdura de colores.", 'Perfecto para preparar en táper los domingos.'], title)
        extra = [I('pimenton-dulce', 0.25, 'tsp')] if pn == 'garbanzos' else ([I('salsa-de-soja', 0.5, 'tbsp')] if pn == 'tempeh' else [])
        ings = scale(g['ings'] + pi + V[v1]['ings'] + v2c['ings'] + flav['ings'] + extra + [I(AOVE, 0.5, 'tbsp'), I('sal', 1, 'pinch')], 2)
        eq = ['stovetop'] + (['oven'] if len(steps) == 5 else [])
        out.append(recipe(title, desc, steps, 'Prepara el cereal y la salsa el domingo y monta los boles en 5 minutos.', 10, g['cook'] + 10, 2, 'easy', LD, eq, ings, 'bowl'))
    return out


# =============================================================================
# 15. Verduras rellenas
# =============================================================================
def stuffed():
    out = []
    vessels = [('Calabacines rellenos', [I('calabacin', 1, 'unit')], 'Corta los calabacines a lo largo, vacíalos y pica la pulpa.', 20),
               ('Berenjenas rellenas', [I('berenjena', 0.75, 'unit')], 'Corta las berenjenas por la mitad, ásalas 15 minutos y saca la pulpa.', 30),
               ('Pimientos rellenos', [I('pimiento-rojo', 1, 'unit')], 'Corta la tapa de los pimientos y quita las semillas.', 30),
               ('Tomates rellenos', [I('tomate', 2, 'unit')], 'Corta la tapa de los tomates, vacíalos con una cuchara y pica la pulpa.', 15),
               ('Boniatos rellenos', [I('boniato', 1, 'unit')], 'Asa los boniatos enteros 40 minutos, ábrelos y aplasta un poco la pulpa.', 45),
               ('Champiñones rellenos', [I('champinones', 180)], 'Quita los pies a los champiñones y pícalos.', 15)]
    fills = [('de atún y tomate', [I('atun-al-natural-en-lata', 60), I('tomate-triturado-natural', 60), I('cebolla', 0.25, 'unit')]),
             ('de quinoa y verduras', [I('quinoa', 35), I('zanahoria', 0.5, 'unit'), I('cebolla', 0.25, 'unit')]),
             ('de pollo', [I('pechuga-de-pollo', 100), I('cebolla', 0.25, 'unit'), I('tomate-triturado-natural', 50)]),
             ('de pavo y setas', [I('pavo-picado', 100), I('setas-variadas', 50)]),
             ('de espinacas y queso de cabra', [I('espinacas-frescas', 60), I('queso-de-cabra', 30), I('pinones', 6)]),
             ('de gambas', [I('gambas-peladas', 80), I('ajo', 0.5, 'unit'), I('cebolla', 0.25, 'unit')]),
             ('de garbanzos especiados', [I('garbanzos-cocidos-en-bote', 100), I('comino-molido', 0.25, 'tsp'), I('pimenton-dulce', 0.25, 'tsp')]),
             ('de tofu y verduras', [I('tofu-firme', 100), I('pimiento-verde', 0.25, 'unit'), I('cebolla', 0.25, 'unit')]),
             ('de soja texturizada', [I('soja-texturizada', 30, 'g', 'hidratada'), I('tomate-triturado-natural', 60), I('cebolla', 0.25, 'unit')]),
             ('de requesón y hierbas', [I('requeson', 80), I('perejil-fresco', 0.5, 'tbsp'), I('huevo', 0.25, 'unit')])]
    for (vn, vi, vstep, vmin), (fn, fi) in itertools.product(vessels, fills):
        title = f"{vn} {fn}"
        steps = [('Precalienta el horno a 190 °C.', 1), (vstep, 5),
                 ('Sofríe los ingredientes del relleno con el AOVE (y la pulpa, si la hay) 8 minutos y sazona.', 8),
                 ('Rellena, espolvorea un poco de queso o pan rallado integral si quieres y hornea.', vmin)]
        desc = pick(['Verdura rellena al horno, un plato vistoso y fácil.', 'Ideal para aprovechar restos y cocinar para varios días.',
                     f"Relleno {fn.replace('de ', '')} jugoso dentro de verdura asada."], title)
        ings = scale(vi + fi + [I(AOVE, 0.5, 'tbsp'), I('sal', 1, 'pinch'), I('queso-parmesano', 5, 'g', 'rallado', True)], 2)
        out.append(recipe(title, desc, steps, None, 15, vmin + 8, 2, 'medium', LD, ['oven', 'stovetop'], ings, 'stuffed'))
    return out


# =============================================================================
# 16. Curris
# =============================================================================
def curries():
    out = []
    prots = [('pollo', [I('contramuslo-de-pollo-deshuesado', 130)]), ('garbanzos', [I('garbanzos-cocidos-en-bote', 150)]),
             ('lentejas rojas', [I('lentejas-rojas-secas', 60)]), ('tofu', [I('tofu-firme', 140)]), ('gambas', [I('gambas-peladas', 120)]),
             ('merluza', [I('merluza', 150)]), ('alubias blancas', [I('alubias-blancas-cocidas-en-bote', 150)]), ('pavo', [I('pechuga-de-pavo', 130)])]
    vegs = [('espinacas', ['espinacas']), ('calabaza', ['calabaza']), ('coliflor', ['coliflor']), ('boniato', ['boniato']),
            ('berenjena', ['berenjena']), ('brócoli y zanahoria', ['brócoli', 'zanahoria'])]
    for (pn, pi), (vn, vks), base in itertools.product(prots, vegs, ['tomate', 'coco']):
        title = f"Curry de {pn} y {vn}" + (' con leche de coco' if base == 'coco' else '')
        bi = [I('leche-de-coco', 80, 'ml'), I('tomate-triturado-natural', 50)] if base == 'coco' else [I('tomate-triturado-natural', 120), I('yogur-natural-sin-azucar', 0.5, 'unit', None, True)]
        steps = [('Sofríe la cebolla, el ajo y el jengibre picados con el AOVE 5 minutos.', 5),
                 ('Añade el curry y la cúrcuma y remueve 30 segundos.', 1),
                 (f"Incorpora {vn}, {pn} y la base de la salsa; cuece tapado 15 minutos.", 15),
                 ('Sirve con cilantro o perejil y, si quieres, con arroz integral.', 1)]
        desc = pick(['Curry casero, aromático y sin pastillas de caldo.', f"Curry suave de {pn} con {vn}, para mojar.",
                     'Plato especiado y reconfortante que gana de un día para otro.'], title)
        ings = scale(pi + sum((V[k]['ings'] for k in vks), []) + bi + [I('cebolla', 0.25, 'unit'), I('ajo', 0.5, 'unit'), I('jengibre-fresco', 4), I('curry-en-polvo', 0.75, 'tsp'),
                                                                     I('curcuma-molida', 0.25, 'tsp'), I('cilantro-fresco', 0.5, 'tbsp', None, True), I(AOVE, 0.5, 'tbsp'), I('sal', 1, 'pinch')], 4)
        out.append(recipe(title, desc, steps, None, 10, 22, 4, 'easy', LD, ['stovetop'], ings, 'curry'))
    return out


# =============================================================================
# 17. Sopas frías y sopas ligeras
# =============================================================================
def soups():
    S = [
        ('Gazpacho andaluz', [I('tomate', 2, 'unit'), I('pepino', 0.25, 'unit'), I('pimiento-verde', 0.25, 'unit'), I('ajo', 0.25, 'unit'), I('vinagre-de-jerez', 0.5, 'tbsp')], 'blender'),
        ('Gazpacho de sandía', [I('sandia', 200), I('tomate', 1, 'unit'), I('pepino', 0.25, 'unit'), I('vinagre-de-jerez', 0.25, 'tbsp')], 'blender'),
        ('Gazpacho de remolacha', [I('remolacha-cocida', 1, 'unit'), I('tomate', 1, 'unit'), I('pepino', 0.25, 'unit'), I('vinagre-de-jerez', 0.25, 'tbsp')], 'blender'),
        ('Gazpacho de fresas', [I('fresas', 120), I('tomate', 1.5, 'unit'), I('pimiento-rojo', 0.25, 'unit'), I('vinagre-de-jerez', 0.25, 'tbsp')], 'blender'),
        ('Gazpacho verde', [I('pepino', 0.5, 'unit'), I('aguacate', 0.25, 'unit'), I('espinacas-frescas', 30), I('pimiento-verde', 0.25, 'unit'), I('limon', 0.25, 'unit')], 'blender'),
        ('Salmorejo con huevo', [I('tomate', 2.5, 'unit'), I('pan-100-integral', 40), I('ajo', 0.25, 'unit'), I('huevo', 0.5, 'unit', 'cocido')], 'blender'),
        ('Salmorejo de remolacha', [I('remolacha-cocida', 1, 'unit'), I('tomate', 1.5, 'unit'), I('pan-100-integral', 35), I('ajo', 0.25, 'unit')], 'blender'),
        ('Ajoblanco con uvas', [I('almendras-naturales', 35), I('pan-100-integral', 25), I('ajo', 0.25, 'unit'), I('uvas', 40), I('vinagre-de-jerez', 0.25, 'tbsp')], 'blender'),
        ('Crema fría de pepino y yogur', [I('pepino', 0.75, 'unit'), I('yogur-natural-sin-azucar', 1, 'unit'), I('hierbabuena-fresca', 0.5, 'tbsp'), I('nueces', 8)], 'blender'),
        ('Vichyssoise ligera', [I('puerro', 1, 'unit'), I('patata', 100), I('leche-semidesnatada', 80, 'ml')], 'blender'),
        ('Sopa de miso con tofu', [I('miso', 1, 'tbsp'), I('tofu-firme', 60), I('cebolleta', 0.25, 'unit'), I('espinacas-frescas', 20)], 'stovetop'),
        ('Sopa de pescado y marisco', [I('merluza', 70), I('gambas-peladas', 40), I('mejillones', 60), I('tomate', 0.5, 'unit'), I('caldo-de-pescado-casero', 300, 'ml')], 'stovetop'),
        ('Sopa de verduras con fideos integrales', [I('zanahoria', 0.5, 'unit'), I('puerro', 0.25, 'unit'), I('apio', 0.5, 'unit'), I('pasta-integral', 20), I('caldo-de-verduras-casero', 300, 'ml')], 'stovetop'),
        ('Sopa de ajo con huevo', [I('ajo', 1.5, 'unit'), I('pan-100-integral', 30), I('pimenton-dulce', 0.5, 'tsp'), I('huevo', 1, 'unit'), I('caldo-de-verduras-casero', 300, 'ml')], 'stovetop'),
        ('Caldo de pollo con verduras', [I('contramuslo-de-pollo-deshuesado', 80), I('zanahoria', 0.5, 'unit'), I('puerro', 0.25, 'unit'), I('apio', 0.5, 'unit'), I('garbanzos-cocidos-en-bote', 40)], 'stovetop'),
        ('Sopa de tomate y albahaca', [I('tomate', 2, 'unit'), I('cebolla', 0.25, 'unit'), I('albahaca-fresca', 1, 'tbsp'), I('caldo-de-verduras-casero', 150, 'ml')], 'stovetop'),
        ('Sopa de lentejas rojas y limón', [I('lentejas-rojas-secas', 45), I('zanahoria', 0.5, 'unit'), I('comino-molido', 0.25, 'tsp'), I('limon', 0.25, 'unit'), I('caldo-de-verduras-casero', 300, 'ml')], 'stovetop'),
        ('Sopa de cebolla ligera', [I('cebolla', 1, 'unit'), I('pan-100-integral', 25), I('queso-parmesano', 8), I('caldo-de-verduras-casero', 300, 'ml')], 'stovetop'),
    ]
    out = []
    for name, ings, eq in S:
        cold = eq == 'blender'
        steps = ([('Trocea todos los ingredientes.', 5), ('Tritura con el AOVE, la sal y un poco de agua fría hasta que quede muy fino.', 3),
                  ('Enfría al menos 1 hora en la nevera y sirve con un hilo de AOVE.', 0)] if cold and 'Vichyssoise' not in name else
                 [('Rehoga las verduras troceadas con el AOVE 5 minutos.', 5), ('Añade el caldo o el agua y el resto de ingredientes y cuece 15 minutos.', 15),
                  ('Ajusta de sal y sirve caliente' + (' o tritura y sirve fría.' if 'Vichyssoise' in name else '.'), 1)])
        desc = pick(['Receta de siempre, ligera y con mucha verdura.', 'Primer plato fácil para empezar la comida.', 'Se prepara en un momento y aguanta 3 días en la nevera.'], name)
        eqs = ['blender'] if cold and 'Vichyssoise' not in name else (['stovetop', 'blender'] if 'Vichyssoise' in name else ['stovetop'])
        all_i = scale(ings + [I(AOVE, 0.75, 'tbsp'), I('sal', 1, 'pinch')], 4)
        out.append(recipe(name, desc, steps, None, 10, 0 if eqs == ['blender'] else 20, 4, 'easy', LD, eqs, all_i, 'soup'))
    return out
