"""Recetas con gulas.

Las gulas son surimi de pescado (ultraprocesado), así que cada receta propone
en el consejo su alternativa de comida real: calamar en tiras, gambas o, si el
bolsillo lo permite, angulas. Cantidades por ración, escaladas con kit.scale.
"""
from kit import AOVE, I, recipe, scale

LD = '{lunch,dinner}'
G = 'gulas'
AJO = I('ajo', 1.5, 'unit', 'en láminas')
GUINDILLA = I('guindilla-seca', 0.5, 'unit', None, True)
PEREJIL = I('perejil-fresco', 0.5, 'tbsp', 'picado')
SAL = I('sal', 1, 'pinch')

ALT = {
    'calamar': 'Las gulas son surimi (ultraprocesado). Para una versión de comida real, cámbialas por calamar cortado en tiras finas: se hace en 2 minutos y queda igual de rico.',
    'gambas': 'Las gulas son surimi (ultraprocesado). Para una versión de comida real, usa gambas peladas o langostinos troceados.',
    'angulas': 'Las gulas son surimi (ultraprocesado). En ocasiones especiales, la versión real son las angulas; para diario, el calamar en tiras finas funciona muy bien.',
}


def _r(title, desc, steps, alt, prep, cook, eq, ings, serv=2, meals=LD):
    return recipe(title, desc, steps, ALT[alt], prep, cook, serv, 'easy', meals, eq, scale(ings, serv), 'gulas')


def ajillo_steps(extra=None):
    s = [('Calienta el aceite en una cazuela de barro o sartén con el ajo en láminas y la guindilla, a fuego suave, hasta que el ajo empiece a dorarse.', 4)]
    if extra:
        s.append(extra)
    s += [('Sube el fuego, añade las gulas y saltea 1 minuto removiendo, solo hasta que se calienten.', 1),
          ('Espolvorea perejil picado y sirve enseguida, en la misma cazuela.', 1)]
    return s


def all_gulas():
    o = []
    o.append(_r('Gulas al ajillo', 'El clásico de bar en casa, listo en 5 minutos.', ajillo_steps(), 'angulas', 3, 5, ['stovetop'],
                [I(G, 100), I(AOVE, 1.5, 'tbsp'), AJO, GUINDILLA, PEREJIL, SAL]))
    o.append(_r('Gulas al ajillo con gambas', 'Gulas y gambas en cazuela con ajo y guindilla.',
                ajillo_steps(('Añade las gambas y saltéalas 1 minuto hasta que cambien de color.', 1)), 'gambas', 4, 6, ['stovetop'],
                [I(G, 70), I('gambas-peladas', 80), I(AOVE, 1.5, 'tbsp'), AJO, GUINDILLA, PEREJIL, SAL]))
    o.append(_r('Gulas al ajillo con setas', 'Setas salteadas y gulas al ajillo: sabor a monte y mar.',
                ajillo_steps(('Añade las setas troceadas y saltéalas 4 minutos a fuego vivo.', 4)), 'calamar', 5, 9, ['stovetop'],
                [I(G, 70), I('setas-variadas', 120), I(AOVE, 1.5, 'tbsp'), AJO, GUINDILLA, PEREJIL, SAL]))

    revs = [('Revuelto de gulas y espárragos verdes', [I('esparragos-verdes', 80, 'g', 'en trozos')], 'Saltea los espárragos 4 minutos.', 'calamar'),
            ('Revuelto de gulas y setas', [I('setas-variadas', 100, 'g', 'troceadas')], 'Saltea las setas 4 minutos a fuego vivo.', 'calamar'),
            ('Revuelto de gulas y gambas', [I('gambas-peladas', 60)], 'Saltea las gambas 1 minuto.', 'gambas'),
            ('Revuelto de gulas y calabacín', [I('calabacin', 0.5, 'unit', 'en dados')], 'Saltea el calabacín 5 minutos.', 'calamar')]
    for title, extra, step, alt in revs:
        o.append(_r(title, 'Revuelto jugoso, perfecto para una cena rápida.',
                    [('Dora el ajo en láminas en el aceite a fuego suave.', 3), (step, 4),
                     ('Añade las gulas y saltea 1 minuto.', 1),
                     ('Baja el fuego, incorpora los huevos batidos con la sal y remueve hasta que cuajen pero sigan jugosos.', 2)],
                    alt, 5, 10, ['stovetop'], [I('huevo', 2, 'unit'), I(G, 50), I(AOVE, 1, 'tbsp'), I('ajo', 1, 'unit', 'en láminas'), SAL] + extra))

    o.append(_r('Huevos rotos con gulas', 'Patatas al horno, huevo frito y gulas al ajillo por encima.',
                [('Corta las patatas en rodajas finas, alíñalas con un poco de aceite y sal y hornéalas 25 minutos a 200 °C.', 28),
                 ('Mientras, haz las gulas al ajillo en una sartén.', 4),
                 ('Fríe o haz a la plancha los huevos, ponlos sobre las patatas, añade las gulas y rompe las yemas.', 4)],
                'angulas', 8, 30, ['oven', 'stovetop'],
                [I('patata', 1, 'unit'), I('huevo', 1.5, 'unit'), I(G, 50), I(AOVE, 1.5, 'tbsp'), AJO, GUINDILLA, SAL]))
    o.append(_r('Tortilla de gulas', 'Tortilla esponjosa con gulas al ajillo dentro.',
                [('Saltea el ajo y la guindilla en el aceite y añade las gulas 1 minuto.', 4),
                 ('Mézclalas con los huevos batidos y la sal.', 1),
                 ('Cuaja la tortilla a fuego medio 2 minutos por cada lado.', 4)],
                'calamar', 4, 8, ['stovetop'],
                [I('huevo', 2, 'unit'), I(G, 50), I(AOVE, 1, 'tbsp'), I('ajo', 1, 'unit', 'picado'), GUINDILLA, PEREJIL, SAL]))
    o.append(_r('Patatas a lo pobre con gulas', 'Patatas pochadas con pimiento y cebolla y gulas salteadas.',
                [('Pocha a fuego suave la patata en láminas con la cebolla y el pimiento en un poco de aceite, tapado, 20 minutos.', 22),
                 ('En otra sartén, saltea el ajo y las gulas 1 minuto.', 3),
                 ('Sirve las patatas con las gulas por encima.', 1)],
                'calamar', 10, 25, ['stovetop'],
                [I('patata', 1, 'unit', 'en láminas'), I('cebolla', 0.25, 'unit', 'en juliana'), I('pimiento-verde', 0.5, 'unit', 'en tiras'),
                 I(G, 60), I(AOVE, 1.5, 'tbsp'), I('ajo', 1, 'unit', 'en láminas'), SAL]))

    salads = [('Ensalada templada de gulas y gambas', [I('hojas-de-lechuga-variada', 60), I('tomate-cherry', 60, 'g', 'en mitades'), I('gambas-peladas', 50)], 'gambas'),
              ('Ensalada de gulas, aguacate y tomate', [I('lechuga-romana', 60), I('aguacate', 0.5, 'unit', 'en dados'), I('tomate', 1, 'unit', 'en gajos')], 'calamar'),
              ('Ensalada de rúcula con gulas y langostinos', [I('rucula', 40), I('langostinos-pelados', 60), I('tomate-cherry', 50, 'g', 'en mitades')], 'gambas'),
              ('Ensalada de canónigos con gulas y pimientos asados', [I('canonigos', 40), I('pimientos-del-piquillo', 2, 'unit', 'en tiras'), I('cebolla-morada', 0.15, 'unit', 'en pluma')], 'calamar')]
    for title, base, alt in salads:
        o.append(_r(title, 'Ensalada templada: base fresca y gulas al ajillo recién hechas por encima.',
                    [('Monta la base de la ensalada en los platos.', 4),
                     ('Saltea el ajo en el aceite, añade el marisco (si lleva) 1 minuto y después las gulas 1 minuto más.', 4),
                     ('Reparte por encima con su aceite y un chorrito de limón.', 1)],
                    alt, 8, 5, ['stovetop'],
                    base + [I(G, 50), I(AOVE, 1, 'tbsp'), I('ajo', 1, 'unit', 'en láminas'), I('zumo-de-limon', 0.5, 'tbsp'), SAL]))

    o.append(_r('Espaguetis integrales con gulas al ajillo', 'Pasta integral salteada con gulas, ajo y guindilla.',
                [('Cuece la pasta en agua con sal según el paquete y reserva un poco del agua.', 10),
                 ('Dora el ajo y la guindilla en el aceite, añade las gulas 1 minuto.', 4),
                 ('Saltea la pasta en la sartén con un chorrito del agua de cocción y el perejil.', 2)],
                'calamar', 5, 12, ['stovetop'],
                [I('pasta-integral', 80), I(G, 60), I(AOVE, 1.5, 'tbsp'), AJO, GUINDILLA, PEREJIL, SAL]))
    o.append(_r('Pasta integral con gulas, gambas y tomate cherry', 'Pasta marinera rápida con tomate cherry salteado.',
                [('Cuece la pasta según el paquete.', 10),
                 ('Saltea el ajo, los tomates cherry 3 minutos, las gambas 1 minuto y las gulas 1 minuto más.', 6),
                 ('Mezcla con la pasta escurrida y el perejil.', 2)],
                'gambas', 6, 12, ['stovetop'],
                [I('pasta-integral', 80), I(G, 40), I('gambas-peladas', 50), I('tomate-cherry', 80, 'g', 'en mitades'), I(AOVE, 1.5, 'tbsp'), AJO, PEREJIL, SAL]))
    o.append(_r('Arroz meloso con gulas y calamar', 'Arroz caldoso de sartén con calamar y gulas al final.',
                [('Sofríe la cebolla, el pimiento y el ajo en el aceite 8 minutos. Añade el calamar en tiras 2 minutos.', 10),
                 ('Incorpora el arroz y el pimentón, rehoga 1 minuto y añade el tomate y el agua caliente (3 veces el volumen del arroz).', 3),
                 ('Cuece 16-18 minutos removiendo de vez en cuando. Añade las gulas el último minuto.', 18)],
                'calamar', 10, 30, ['stovetop'],
                [I('arroz-redondo', 75), I('calamar', 80, 'g', 'en tiras'), I(G, 40), I('cebolla', 0.25, 'unit', 'picada'), I('pimiento-rojo', 0.25, 'unit', 'picado'),
                 I('ajo', 1, 'unit', 'picado'), I('tomate-triturado-natural', 50), I('pimenton-dulce', 0.5, 'tsp'), I(AOVE, 1, 'tbsp'), SAL]))
    o.append(_r('Fideos de arroz salteados con gulas y edamame', 'Salteado rápido estilo wok con soja.',
                [('Hidrata los fideos según el paquete y escúrrelos.', 5),
                 ('Saltea a fuego fuerte el edamame y el pimiento 3 minutos y añade las gulas 1 minuto.', 4),
                 ('Incorpora los fideos y la salsa de soja y saltea 1 minuto más.', 2)],
                'gambas', 6, 8, ['stovetop'],
                [I('fideos-de-arroz-integral', 60), I(G, 50), I('edamame-congelado', 50), I('pimiento-rojo', 0.25, 'unit', 'en tiras'),
                 I('salsa-de-soja', 1, 'tbsp'), I(AOVE, 1, 'tbsp'), I('ajo', 1, 'unit', 'picado')]))

    o.append(_r('Tostas de gulas al ajillo', 'Pan integral tostado con tomate y gulas al ajillo.',
                [('Tuesta el pan y úntalo con tomate rallado.', 3),
                 ('Haz las gulas al ajillo con la guindilla y repártelas sobre las tostas.', 4)],
                'angulas', 4, 4, ['stovetop'],
                [I('pan-100-integral', 2, 'unit', 'rebanadas'), I('tomate', 0.5, 'unit', 'rallado'), I(G, 50), I(AOVE, 1, 'tbsp'), AJO, GUINDILLA, PEREJIL],
                meals='{lunch,dinner,snack}'))
    o.append(_r('Tosta de gulas, aguacate y huevo', 'Tosta completa con aguacate, huevo a la plancha y gulas.',
                [('Tuesta el pan y cúbrelo con el aguacate machacado con sal y limón.', 3),
                 ('Haz el huevo a la plancha y saltea las gulas con el ajo 1 minuto.', 4),
                 ('Monta la tosta con el huevo y las gulas por encima.', 1)],
                'calamar', 5, 5, ['stovetop'],
                [I('pan-100-integral', 1, 'unit', 'rebanada'), I('aguacate', 0.5, 'unit'), I('zumo-de-limon', 0.25, 'tbsp'), I('huevo', 1, 'unit'),
                 I(G, 40), I(AOVE, 0.5, 'tbsp'), I('ajo', 0.5, 'unit', 'en láminas'), SAL], meals='{breakfast,lunch,dinner}'))

    o.append(_r('Calabacín salteado con gulas', 'Cena ligera: calabacín en dados con gulas al ajillo.',
                [('Saltea el calabacín en dados con el ajo a fuego vivo 6 minutos.', 6),
                 ('Añade las gulas y la guindilla 1 minuto y termina con perejil.', 2)],
                'calamar', 5, 8, ['stovetop'],
                [I('calabacin', 1, 'unit', 'en dados'), I(G, 50), I(AOVE, 1, 'tbsp'), AJO, GUINDILLA, PEREJIL, SAL]))
    o.append(_r('Alcachofas salteadas con gulas', 'Corazones de alcachofa dorados con gulas al ajillo.',
                [('Limpia las alcachofas, córtalas en cuartos y cuécelas 10 minutos en agua con limón.', 15),
                 ('Escúrrelas y dóralas en el aceite con el ajo 5 minutos.', 5),
                 ('Añade las gulas 1 minuto y sirve con perejil.', 2)],
                'calamar', 10, 17, ['stovetop'],
                [I('alcachofa', 2, 'unit'), I('limon', 0.25, 'unit'), I(G, 50), I(AOVE, 1, 'tbsp'), AJO, PEREJIL, SAL]))
    o.append(_r('Champiñones al ajillo con gulas', 'Champiñones laminados salteados con ajo, gulas y perejil.',
                [('Saltea los champiñones laminados a fuego vivo 5 minutos hasta que se doren.', 5),
                 ('Añade el ajo y la guindilla 1 minuto y después las gulas 1 minuto más.', 2),
                 ('Termina con perejil.', 1)],
                'gambas', 5, 8, ['stovetop'],
                [I('champinones', 150), I(G, 50), I(AOVE, 1, 'tbsp'), AJO, GUINDILLA, PEREJIL, SAL]))
    return o
