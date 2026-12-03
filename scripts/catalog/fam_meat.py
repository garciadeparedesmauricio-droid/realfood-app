"""Recetas de cordero, cabrito y ternera.

Cocina española y mediterránea de comida real: asados, calderetas, guisos de
cuchara y platos a la plancha. Sin vino ni harinas refinadas: las salsas se
ligan con la propia verdura, almendra o patata. Cantidades por ración,
escaladas con kit.scale.
"""
from kit import AOVE, I, recipe, scale

LD = '{lunch,dinner}'
L = '{lunch}'
SAL = I('sal', 1, 'pinch')
PIM = I('pimienta-negra-molida', 1, 'pinch', None, True)
AJO = I('ajo', 1, 'unit', 'picado')
CEB = I('cebolla', 0.5, 'unit', 'picada')
LAUREL = I('laurel', 0.25, 'unit', 'hoja')
ROMERO = I('romero-fresco', 0.5, 'tbsp', 'ramitas')
PEREJIL = I('perejil-fresco', 0.5, 'tbsp', 'picado')
CALDO = 'caldo-de-carne-casero'

TIP_ROJA = ('La carne roja, mejor una o dos veces por semana en la dieta mediterránea. '
            'Acompáñala siempre con abundante verdura.')


def _r(title, desc, steps, tip, prep, cook, eq, ings, serv=4, diff='medium', meals=LD, family='carnes'):
    return recipe(title, desc, steps, tip, prep, cook, serv, diff, meals, eq, scale(ings, serv), family)


def guiso(meat, sofrito_extra, mid_step, mid_ings, minutes, title, desc, tip, liquid=200, prep=20, eq=None, family='carnes'):
    """Guiso tradicional: sellar, sofrito, cocción lenta."""
    steps = [('Salpimienta la carne y séllala en el aceite a fuego fuerte, por tandas, hasta que se dore. Reserva.', 8),
             ('En la misma cazuela, pocha la cebolla, el ajo' + sofrito_extra + ' a fuego medio 10 minutos.', 10),
             mid_step,
             (f'Vuelve a poner la carne, cubre con el caldo caliente, añade el laurel y cuece tapado a fuego suave {minutes} minutos, hasta que esté tierna.', minutes),
             ('Rectifica de sal, deja reposar 5 minutos y sirve con perejil picado.', 5)]
    ings = [meat, I(AOVE, 1, 'tbsp'), CEB, AJO, I(CALDO, liquid, 'ml'), LAUREL, PEREJIL, SAL, PIM] + mid_ings
    return _r(title, desc, steps, tip, prep, minutes + 25, eq or ['stovetop'], ings, family=family)


def cordero():
    o = []
    F = 'cordero'
    o.append(_r('Pierna de cordero asada con patatas panaderas', 'El asado de domingo: cordero jugoso sobre una cama de patata y cebolla.',
                [('Precalienta el horno a 180 °C. Corta las patatas y la cebolla en rodajas finas, alíñalas con aceite y sal y repártelas en la bandeja.', 10),
                 ('Unta la pierna con ajo machacado, romero, aceite, sal y pimienta y colócala sobre las patatas.', 5),
                 ('Añade un vaso de agua al fondo y asa 1 hora y media, dándole la vuelta a mitad y regando con su jugo.', 90),
                 ('Sube a 220 °C los últimos 10 minutos para dorar la piel. Reposa 10 minutos antes de trinchar.', 20)],
                'Pide en la carnicería que te deshuesen la pierna y la aten: se asa antes y se corta mucho mejor.', 20, 120, ['oven'],
                [I('pierna-de-cordero', 200), I('patata', 1.25, 'unit', 'en rodajas finas'), I('cebolla', 0.5, 'unit', 'en rodajas'), I(AOVE, 1.5, 'tbsp'),
                 I('ajo', 1.5, 'unit', 'machacado'), ROMERO, SAL, PIM], family=F))
    o.append(_r('Paletilla de cordero lechal al horno con romero', 'Paletilla lechal asada lentamente, crujiente por fuera y melosa por dentro.',
                [('Precalienta el horno a 170 °C. Unta las paletillas con aceite, ajo, romero, sal y pimienta.', 5),
                 ('Ponlas en una fuente de barro con piel hacia abajo, con medio vaso de agua y un chorrito de vinagre de Jerez.', 3),
                 ('Asa 1 hora, dales la vuelta, riega con el jugo y asa 45 minutos más a 200 °C hasta que la piel esté dorada.', 105),
                 ('Sirve con una ensalada de lechuga y cebolla.', 5)],
                'El lechal es muy tierno: no lo cortes antes de asar para que no pierda jugo.', 10, 110, ['oven'],
                [I('paletilla-de-cordero-lechal', 250), I(AOVE, 1, 'tbsp'), I('ajo', 1, 'unit', 'machacado'), ROMERO, I('vinagre-de-jerez', 0.5, 'tbsp'),
                 I('lechuga-romana', 60), I('cebolla', 0.25, 'unit', 'en pluma'), SAL, PIM], family=F))
    o.append(_r('Chuletillas de cordero a la plancha con pimientos asados', 'Chuletillas doradas con pimientos rojos asados y ajo.',
                [('Asa los pimientos enteros en el horno a 200 °C 40 minutos. Tápalos 10 minutos, pélalos y córtalos en tiras.', 50),
                 ('Aliña los pimientos con aceite, ajo picado y sal.', 3),
                 ('Calienta bien la plancha, haz las chuletillas 2 minutos por cada lado y sálalas al final.', 6)],
                'No pinches las chuletillas al darles la vuelta: usa pinzas para que no pierdan jugo.', 10, 50, ['oven', 'stovetop'],
                [I('chuletillas-de-cordero', 180), I('pimiento-rojo', 1, 'unit'), I(AOVE, 1, 'tbsp'), I('ajo', 0.5, 'unit', 'picado'), SAL],
                serv=2, diff='easy', family=F))
    o.append(_r('Chuletillas de cordero en freidora de aire con patatas', 'Chuletillas y patatas en la airfryer, sin apenas aceite.',
                [('Corta las patatas en gajos, alíñalas con media cucharada de aceite, pimentón y sal y cocínalas a 200 °C 18 minutos, agitando a mitad.', 20),
                 ('Unta las chuletillas con el resto del aceite, ajo en polvo, tomillo y sal.', 3),
                 ('Ponlas en la cesta y cocina 8 minutos a 200 °C, dándoles la vuelta a mitad.', 8)],
                'Si caben, haz las chuletillas en una sola capa para que se doren por igual.', 8, 28, ['airfryer'],
                [I('chuletillas-de-cordero', 180), I('patata', 1, 'unit', 'en gajos'), I(AOVE, 1, 'tbsp'), I('pimenton-dulce', 0.5, 'tsp'),
                 I('ajo-en-polvo', 0.25, 'tsp'), I('tomillo-seco', 0.25, 'tsp'), SAL], serv=2, diff='easy', family=F))
    o.append(guiso(I('cordero-para-guisar', 180), ', el pimiento rojo y el verde',
                   ('Añade el pimentón, remueve 30 segundos y agrega el tomate triturado. Cocina 5 minutos.', 6),
                   [I('pimiento-rojo', 0.5, 'unit', 'picado'), I('pimiento-verde', 0.5, 'unit', 'picado'), I('pimenton-dulce', 0.5, 'tsp'),
                    I('tomate-triturado-natural', 60)], 75,
                   'Caldereta de cordero', 'Guiso pastoril de cordero con pimientos y pimentón, como en Extremadura.',
                   'Tradicionalmente se liga con el hígado del cordero machacado con ajo; si lo consigues, añádelo al final.', family=F))
    o.append(guiso(I('cordero-para-guisar', 180), ' y los pimientos rojos en tiras',
                   ('Añade el pimentón y el tomate triturado y sofríe 5 minutos.', 6),
                   [I('pimiento-rojo', 1, 'unit', 'en tiras'), I('pimenton-dulce', 0.5, 'tsp'), I('tomate-triturado-natural', 80)], 70,
                   'Cordero al chilindrón', 'Cordero guisado con pimiento rojo y tomate, receta aragonesa de toda la vida.',
                   'Si tienes pimientos choriceros, hidrata uno y añade su carne: le da el sabor auténtico.', family=F))
    o.append(guiso(I('cordero-para-guisar', 150), ' y la zanahoria',
                   ('Añade el comino, el pimentón y la canela, remueve 30 segundos y agrega el tomate. Cocina 5 minutos.', 6),
                   [I('zanahoria', 0.5, 'unit', 'en rodajas'), I('comino-molido', 0.5, 'tsp'), I('pimenton-dulce', 0.5, 'tsp'),
                    I('canela-molida', 0.25, 'tsp'), I('tomate-triturado-natural', 50), I('garbanzos-cocidos-en-bote', 80, 'g', 'escurridos')], 60,
                   'Cordero guisado con garbanzos y comino', 'Guiso especiado al estilo moruno con garbanzos.',
                   'Añade los garbanzos en los últimos 15 minutos para que no se deshagan.', family=F))
    o.append(_r('Tajín de cordero con dátiles y almendras', 'Cordero a fuego lento con especias, dátiles y almendras tostadas.',
                [('Sella la carne con sal en el aceite y reserva. Pocha la cebolla y el ajo 10 minutos.', 18),
                 ('Añade el jengibre, el comino, la canela y la cúrcuma, remueve 30 segundos y vuelve a poner la carne.', 2),
                 ('Cubre con el caldo y cuece tapado a fuego muy suave 1 hora.', 60),
                 ('Añade los dátiles sin hueso y cuece 15 minutos más. Sirve con almendras tostadas y cilantro.', 15)],
                'Los dátiles endulzan la salsa sin azúcar añadido: no hace falta nada más.', 15, 95, ['stovetop'],
                [I('cordero-para-guisar', 160), I(AOVE, 1, 'tbsp'), I('cebolla', 0.75, 'unit', 'en juliana'), AJO, I('jengibre-molido', 0.25, 'tsp'),
                 I('comino-molido', 0.5, 'tsp'), I('canela-molida', 0.25, 'tsp'), I('curcuma-molida', 0.25, 'tsp'), I(CALDO, 180, 'ml'),
                 I('datiles', 2, 'unit', 'sin hueso'), I('almendras-naturales', 10, 'g', 'tostadas'), I('cilantro-fresco', 0.5, 'tbsp', 'picado'), SAL], family=F))
    o.append(_r('Albóndigas de cordero con hierbabuena y salsa de yogur', 'Albóndigas al horno con hierbabuena y una salsa fresca de yogur y pepino.',
                [('Mezcla la carne picada con la cebolla rallada, el ajo, la hierbabuena, el comino, el huevo y la sal.', 8),
                 ('Forma bolitas, ponlas en una bandeja con papel, pincélalas con aceite y hornea a 200 °C 18 minutos.', 20),
                 ('Mezcla el yogur con el pepino rallado y escurrido, limón y sal. Sirve las albóndigas con la salsa.', 5)],
                'Moja las manos en agua fría al formar las albóndigas para que no se peguen.', 15, 18, ['oven'],
                [I('cordero-picado', 130), I('cebolla', 0.25, 'unit', 'rallada'), I('ajo', 0.5, 'unit', 'picado'), I('hierbabuena-fresca', 0.5, 'tbsp', 'picada'),
                 I('comino-molido', 0.25, 'tsp'), I('huevo', 0.25, 'unit'), I(AOVE, 0.5, 'tbsp'), I('yogur-griego-natural', 60),
                 I('pepino', 0.25, 'unit', 'rallado'), I('zumo-de-limon', 0.5, 'tsp'), SAL], family=F))
    o.append(_r('Kofta de cordero con ensalada de pepino y tomate', 'Brochetas de carne especiada a la plancha con ensalada fresca.',
                [('Mezcla la carne con la cebolla rallada, el perejil, el comino, el pimentón y la sal. Forma cilindros alrededor de las brochetas.', 10),
                 ('Haz las koftas a la plancha a fuego medio-alto 8 minutos, girándolas.', 8),
                 ('Mezcla el pepino, el tomate y la cebolla morada con aceite y limón y sirve con las koftas.', 5)],
                'Si usas brochetas de madera, ponlas en remojo 20 minutos antes para que no se quemen.', 15, 8, ['stovetop'],
                [I('cordero-picado', 130), I('cebolla', 0.25, 'unit', 'rallada'), PEREJIL, I('comino-molido', 0.25, 'tsp'), I('pimenton-dulce', 0.25, 'tsp'),
                 I('pepino', 0.5, 'unit', 'en dados'), I('tomate', 1, 'unit', 'en dados'), I('cebolla-morada', 0.15, 'unit', 'picada'),
                 I(AOVE, 1, 'tbsp'), I('zumo-de-limon', 0.5, 'tbsp'), SAL], serv=2, diff='easy', family=F))
    o.append(_r('Hamburguesa de cordero con queso feta y rúcula', 'Hamburguesa casera de cordero en pan integral con feta y rúcula.',
                [('Mezcla la carne con el ajo, el orégano y la sal y forma hamburguesas de 2 cm de grosor.', 5),
                 ('Hazlas a la plancha 4 minutos por cada lado.', 8),
                 ('Tuesta el pan y monta con rúcula, tomate en rodajas, la hamburguesa y el feta desmigado.', 4)],
                'Haz un hoyito en el centro de cada hamburguesa: así no se abomban al cocinarse.', 10, 10, ['stovetop'],
                [I('cordero-picado', 130), I('ajo', 0.5, 'unit', 'picado'), I('oregano-seco', 0.25, 'tsp'), I('pan-100-integral', 2, 'unit', 'rebanadas'),
                 I('rucula', 20), I('tomate', 0.5, 'unit', 'en rodajas'), I('queso-feta', 25), I(AOVE, 0.5, 'tbsp'), SAL], serv=2, diff='easy', family=F))
    o.append(_r('Musaka ligera de cordero y berenjena', 'Capas de berenjena asada, cordero en salsa de tomate y yogur gratinado.',
                [('Corta las berenjenas en láminas, pincélalas con aceite y ásalas a 200 °C 20 minutos.', 22),
                 ('Sofríe la cebolla y el ajo, añade la carne picada hasta que se dore, el tomate, la canela y el orégano y cocina 15 minutos.', 25),
                 ('Mezcla el yogur con el huevo y la mitad del queso.', 2),
                 ('Monta capas de berenjena y carne, cubre con la mezcla de yogur y el resto del queso y gratina 20 minutos a 190 °C.', 20)],
                'Deja reposar la musaka 10 minutos antes de cortarla: las capas se asientan.', 20, 65, ['oven', 'stovetop'],
                [I('cordero-picado', 110), I('berenjena', 0.75, 'unit', 'en láminas'), I('cebolla', 0.25, 'unit', 'picada'), AJO,
                 I('tomate-triturado-natural', 100), I('canela-molida', 0.25, 'tsp'), I('oregano-seco', 0.25, 'tsp'), I('yogur-griego-natural', 60),
                 I('huevo', 0.25, 'unit'), I('queso-parmesano', 10, 'g', 'rallado'), I(AOVE, 1, 'tbsp'), SAL], family=F))
    o.append(_r('Pastel de cordero y boniato', 'Picadillo de cordero con verduras cubierto de puré de boniato gratinado.',
                [('Cuece el boniato en dados 15 minutos, escúrrelo y cháfalo con un poco de aceite y nuez moscada.', 18),
                 ('Sofríe la cebolla, la zanahoria y el apio picados 8 minutos, añade la carne y dórala. Agrega el tomate, el tomillo y los guisantes y cocina 10 minutos.', 20),
                 ('Pon la carne en una fuente, cubre con el puré y hornea a 200 °C 20 minutos, hasta que se dore.', 20)],
                'Raya la superficie del puré con un tenedor: se dora más y queda crujiente.', 20, 55, ['stovetop', 'oven'],
                [I('cordero-picado', 110), I('boniato', 200, 'g', 'en dados'), I('cebolla', 0.25, 'unit', 'picada'), I('zanahoria', 0.5, 'unit', 'picada'),
                 I('apio', 0.25, 'unit', 'picado'), I('tomate-triturado-natural', 60), I('guisantes-congelados', 40), I('tomillo-seco', 0.25, 'tsp'),
                 I('nuez-moscada-molida', 1, 'pinch'), I(AOVE, 1, 'tbsp'), SAL], family=F))
    o.append(_r('Brochetas de cordero con pimiento y cebolla', 'Pinchos de pierna de cordero marinada con verduras, al horno.',
                [('Corta la carne en dados y marínala con aceite, ajo, comino, pimentón, limón y sal al menos 30 minutos.', 35),
                 ('Ensarta la carne alternando con trozos de pimiento y cebolla.', 8),
                 ('Hornea a 220 °C 15 minutos con grill, dándoles la vuelta a mitad.', 15)],
                'También salen muy bien en la freidora de aire: 10 minutos a 200 °C.', 15, 15, ['oven'],
                [I('pierna-de-cordero', 150, 'g', 'en dados'), I('pimiento-rojo', 0.5, 'unit', 'en trozos'), I('pimiento-verde', 0.5, 'unit', 'en trozos'),
                 I('cebolla', 0.5, 'unit', 'en trozos'), I(AOVE, 1, 'tbsp'), I('ajo', 0.5, 'unit', 'picado'), I('comino-molido', 0.25, 'tsp'),
                 I('pimenton-dulce', 0.25, 'tsp'), I('zumo-de-limon', 0.5, 'tbsp'), SAL], diff='easy', family=F))
    o.append(guiso(I('cordero-para-guisar', 150), '',
                   ('Añade las alcachofas limpias en cuartos y rehoga 3 minutos.', 3),
                   [I('alcachofa', 1.5, 'unit', 'en cuartos'), I('guisantes-congelados', 60), I('limon', 0.25, 'unit')], 60,
                   'Estofado de cordero con alcachofas y guisantes', 'Guiso de primavera con alcachofas y guisantes.',
                   'Frota las alcachofas con limón al limpiarlas para que no se oscurezcan. Añade los guisantes los últimos 10 minutos.', family=F))
    o.append(_r('Cordero con cuscús integral y verduras', 'Cordero especiado con verduras asadas sobre cuscús integral.',
                [('Corta el calabacín, la zanahoria y el pimiento en dados y ásalos a 200 °C 25 minutos con aceite y sal.', 28),
                 ('Saltea la pierna en dados con el comino y el ras de especias (comino, cúrcuma y canela) 6 minutos.', 6),
                 ('Hidrata el cuscús con el mismo volumen de caldo caliente 5 minutos y suéltalo con un tenedor.', 6),
                 ('Sirve el cuscús con las verduras, el cordero y hierbabuena picada.', 2)],
                'Un puñado de pasas en el cuscús aporta un dulzor natural muy rico.', 15, 30, ['oven', 'stovetop'],
                [I('pierna-de-cordero', 130, 'g', 'en dados'), I('cuscus-integral', 60), I(CALDO, 60, 'ml'), I('calabacin', 0.5, 'unit'),
                 I('zanahoria', 0.5, 'unit'), I('pimiento-rojo', 0.5, 'unit'), I('comino-molido', 0.5, 'tsp'), I('curcuma-molida', 0.25, 'tsp'),
                 I('canela-molida', 1, 'pinch'), I('hierbabuena-fresca', 0.5, 'tbsp'), I(AOVE, 1, 'tbsp'), SAL], diff='easy', family=F))
    o.append(_r('Lentejas con cordero y verduras', 'Lentejas de cuchara con cordero tierno, zanahoria y pimiento.',
                [('Sella el cordero en dados en el aceite y reserva.', 6),
                 ('Sofríe la cebolla, el pimiento, la zanahoria y el ajo 10 minutos. Añade el pimentón y el tomate.', 12),
                 ('Vuelve a poner la carne, cubre con el caldo y el laurel y cuece tapado 45 minutos.', 45),
                 ('Añade las lentejas cocidas escurridas y cuece 10 minutos más.', 10)],
                'Machaca un par de cucharadas de lentejas con el caldo y devuélvelas a la olla: el guiso espesa solo.', 15, 75, ['stovetop'],
                [I('cordero-para-guisar', 110), I('lentejas-cocidas-en-bote', 150, 'g', 'escurridas'), CEB, I('pimiento-verde', 0.25, 'unit', 'picado'),
                 I('zanahoria', 0.5, 'unit', 'en rodajas'), AJO, I('pimenton-dulce', 0.5, 'tsp'), I('tomate-triturado-natural', 40), I(CALDO, 250, 'ml'),
                 LAUREL, I(AOVE, 1, 'tbsp'), SAL], meals=L, family=F))
    o.append(_r('Ensalada templada de cordero, garbanzos y espinacas', 'Cordero salteado con comino sobre espinacas, garbanzos y yogur.',
                [('Saltea los garbanzos escurridos en la mitad del aceite con el comino 4 minutos, hasta que estén crujientes.', 5),
                 ('Saltea la pierna en tiras a fuego fuerte 3 minutos con sal y pimentón.', 3),
                 ('Monta las espinacas con los tomates cherry, los garbanzos y el cordero, y aliña con yogur, limón y el resto del aceite.', 4)],
                'Usa sobras de pierna asada: solo hay que calentarla 1 minuto.', 10, 8, ['stovetop'],
                [I('pierna-de-cordero', 110, 'g', 'en tiras'), I('garbanzos-cocidos-en-bote', 80, 'g', 'escurridos'), I('espinacas-frescas', 50),
                 I('tomate-cherry', 60, 'g', 'en mitades'), I('comino-molido', 0.25, 'tsp'), I('pimenton-dulce', 0.25, 'tsp'),
                 I('yogur-natural-sin-azucar', 40), I('zumo-de-limon', 0.5, 'tbsp'), I(AOVE, 1, 'tbsp'), SAL], serv=2, diff='easy', family=F))
    return o


def cabrito():
    o = []
    F = 'cabrito'
    C = 'cabrito-troceado'
    o.append(_r('Cabrito asado al horno con patatas', 'Cabrito asado a baja temperatura con patatas, ajo y tomillo.',
                [('Precalienta el horno a 170 °C. Pon las patatas en rodajas en una fuente con aceite y sal.', 10),
                 ('Coloca encima el cabrito untado con ajo machacado, tomillo, aceite, sal y pimienta y añade medio vaso de agua.', 5),
                 ('Asa 1 hora, dale la vuelta, riega con el jugo y sube a 200 °C 30 minutos más, hasta que se dore.', 90),
                 ('Reposa 5 minutos y sirve con su jugo.', 5)],
                'El cabrito es más magro que el cordero: riégalo con su jugo cada 20 minutos para que no se seque.', 15, 100, ['oven'],
                [I(C, 200), I('patata', 1, 'unit', 'en rodajas'), I(AOVE, 1.5, 'tbsp'), I('ajo', 1.5, 'unit', 'machacado'), I('tomillo-seco', 0.5, 'tsp'), SAL, PIM],
                family=F))
    o.append(_r('Cabrito al ajillo', 'Cabrito frito despacio con muchos ajos y un toque de vinagre.',
                [('Salpimienta el cabrito y dóralo en el aceite en una cazuela amplia 10 minutos.', 10),
                 ('Añade los ajos enteros con piel y la guindilla y cocina tapado a fuego suave 35 minutos, removiendo de vez en cuando.', 35),
                 ('Destapa, añade el vinagre de Jerez y medio vaso de agua y deja reducir 5 minutos. Termina con perejil.', 6)],
                'Los ajos con piel se confitan y quedan cremosos: aplástalos sobre la carne al comer.', 10, 51, ['stovetop'],
                [I(C, 200), I(AOVE, 1.5, 'tbsp'), I('ajo', 3, 'unit', 'con piel'), I('guindilla-seca', 0.25, 'unit', None, True),
                 I('vinagre-de-jerez', 0.5, 'tbsp'), PEREJIL, SAL, PIM], family=F))
    o.append(guiso(I(C, 200), ' y el pimiento rojo',
                   ('Añade el pimentón de la Vera y el tomate y sofríe 5 minutos.', 6),
                   [I('pimiento-rojo', 0.5, 'unit', 'picado'), I('pimenton-de-la-vera-picante', 0.25, 'tsp'), I('pimenton-dulce', 0.25, 'tsp'),
                    I('tomate-triturado-natural', 60)], 55,
                   'Caldereta de cabrito', 'Guiso de pastores con pimentón de la Vera y pimiento.',
                   'Acompáñala con pan integral para mojar la salsa, que es lo mejor.', family=F))
    o.append(_r('Cabrito en salsa de almendras', 'Cabrito guisado en una salsa ligada con almendra, ajo y azafrán.',
                [('Dora las almendras y los ajos en el aceite, sácalos y reserva.', 4),
                 ('En el mismo aceite, sella el cabrito salpimentado y añade la cebolla picada. Pocha 10 minutos.', 15),
                 ('Tritura las almendras y los ajos con el azafrán y un poco de caldo. Añádelo a la cazuela con el resto del caldo.', 4),
                 ('Cuece tapado a fuego suave 45 minutos, hasta que la carne esté tierna y la salsa espese.', 45)],
                'Un huevo cocido picado por encima al servir le da el toque de pepitoria.', 15, 70, ['stovetop', 'blender'],
                [I(C, 200), I('almendras-naturales', 15), I('ajo', 1, 'unit'), CEB, I('azafran', 1, 'pinch'), I(CALDO, 200, 'ml'),
                 I(AOVE, 1, 'tbsp'), SAL, PIM], family=F))
    o.append(_r('Cabrito con ajos y pimientos del piquillo', 'Cabrito salteado con ajos tiernos y piquillos, receta de sartén.',
                [('Salpimienta el cabrito en trozos pequeños y fríelo en el aceite a fuego medio 20 minutos, hasta que esté dorado y hecho.', 20),
                 ('Añade los ajos laminados y los piquillos en tiras y saltea 5 minutos.', 5),
                 ('Riega con el vinagre, deja evaporar 1 minuto y sirve con perejil.', 2)],
                'Pide que te trocen el cabrito pequeño, del tamaño de un bocado: se hace antes y queda más jugoso.', 10, 27, ['stovetop'],
                [I(C, 200), I('pimientos-del-piquillo', 2, 'unit', 'en tiras'), I('ajo', 2, 'unit', 'laminados'), I('vinagre-de-jerez', 0.5, 'tbsp'),
                 I(AOVE, 1.5, 'tbsp'), PEREJIL, SAL, PIM], family=F))
    o.append(guiso(I(C, 180), '',
                   ('Añade las setas troceadas y el tomillo y saltea 6 minutos a fuego vivo.', 6),
                   [I('setas-variadas', 120, 'g', 'troceadas'), I('tomillo-seco', 0.25, 'tsp')], 50,
                   'Cabrito estofado con setas', 'Estofado otoñal de cabrito con setas de temporada.',
                   'Con níscalos o boletus de temporada queda espectacular.', family=F))
    o.append(guiso(I(C, 160), ' y el pimiento verde',
                   ('Añade el pimentón y las patatas cascadas y rehoga 3 minutos.', 4),
                   [I('pimiento-verde', 0.5, 'unit', 'picado'), I('pimenton-dulce', 0.5, 'tsp'), I('patata', 1, 'unit', 'cascada')], 50,
                   'Cabrito guisado con patatas', 'Guiso de cuchara de cabrito con patatas cascadas y pimentón.',
                   'Casca las patatas (romperlas con el cuchillo en lugar de cortarlas): sueltan almidón y espesan el caldo.',
                   liquid=300, family=F))
    o.append(_r('Cabrito a las hierbas con verduras asadas', 'Cabrito al horno con romero y tomillo sobre calabacín, pimiento y cebolla.',
                [('Marina el cabrito con aceite, ajo, romero, tomillo, sal y pimienta 30 minutos.', 30),
                 ('Corta las verduras en trozos grandes y ponlas en la bandeja con el cabrito encima.', 8),
                 ('Asa a 180 °C 1 hora y 15 minutos, dando la vuelta a la carne a mitad.', 75)],
                'Las verduras se cocinan en el jugo del cabrito: no necesitan más aceite.', 15, 75, ['oven'],
                [I(C, 200), I('calabacin', 0.5, 'unit'), I('pimiento-rojo', 0.5, 'unit'), I('cebolla', 0.5, 'unit'), I(AOVE, 1, 'tbsp'),
                 I('ajo', 1, 'unit', 'machacado'), ROMERO, I('tomillo-seco', 0.25, 'tsp'), SAL, PIM], family=F))
    o.append(_r('Arroz meloso con cabrito y verduras', 'Arroz de cazuela con cabrito, alcachofa y judías verdes.',
                [('Dora el cabrito en trozos pequeños en el aceite con sal 10 minutos.', 10),
                 ('Añade la cebolla, el pimiento, las judías y la alcachofa y sofríe 8 minutos. Agrega el tomate y el pimentón.', 10),
                 ('Incorpora el caldo caliente con el azafrán y cuece 20 minutos para que el cabrito se ablande.', 20),
                 ('Añade el arroz y cuece 18 minutos removiendo de vez en cuando. Reposa 3 minutos.', 21)],
                'Para que quede meloso, el caldo debe ser unas 4 veces el volumen del arroz.', 15, 60, ['stovetop'],
                [I(C, 120), I('arroz-redondo', 75), I('cebolla', 0.25, 'unit', 'picada'), I('pimiento-rojo', 0.25, 'unit', 'picado'),
                 I('judias-verdes', 50, 'g', 'en trozos'), I('alcachofa', 0.5, 'unit', 'en cuartos'), I('tomate-triturado-natural', 40),
                 I('pimenton-dulce', 0.5, 'tsp'), I('azafran', 1, 'pinch'), I(CALDO, 350, 'ml'), I(AOVE, 1, 'tbsp'), SAL], meals=L, family=F))
    o.append(_r('Cabrito al limón con alcachofas', 'Cabrito en cazuela con limón, ajo y corazones de alcachofa.',
                [('Dora el cabrito salpimentado en el aceite 10 minutos.', 10),
                 ('Añade el ajo laminado, la ralladura y el zumo de limón y medio vaso de caldo. Cuece tapado 30 minutos.', 30),
                 ('Incorpora las alcachofas limpias en cuartos y cuece 15 minutos más. Termina con perejil.', 15)],
                'Añade la ralladura al principio y un chorrito de zumo fresco al final: el limón brilla más.', 15, 55, ['stovetop'],
                [I(C, 200), I('alcachofa', 1.5, 'unit', 'en cuartos'), I('limon', 0.5, 'unit'), I('ajo', 1, 'unit', 'laminado'), I(CALDO, 100, 'ml'),
                 I(AOVE, 1, 'tbsp'), PEREJIL, SAL, PIM], family=F))
    o.append(_r('Curry suave de cabrito con arroz basmati integral', 'Cabrito guisado en salsa de tomate y especias con arroz integral.',
                [('Sella el cabrito con sal y reserva. Sofríe la cebolla, el ajo y el jengibre 8 minutos.', 15),
                 ('Añade el curry y la cúrcuma, remueve 30 segundos y agrega el tomate y el caldo con la carne.', 3),
                 ('Cuece tapado a fuego suave 50 minutos. Fuera del fuego, añade el yogur y el cilantro.', 52),
                 ('Mientras, cuece el arroz según el paquete.', 25)],
                'El curry de cabra es un clásico de la India y el Caribe: el yogur al final lo suaviza sin nata.', 15, 70, ['stovetop'],
                [I(C, 170), I('arroz-basmati-integral', 60), CEB, AJO, I('jengibre-fresco', 0.25, 'tbsp', 'rallado'), I('curry-en-polvo', 1, 'tsp'),
                 I('curcuma-molida', 0.25, 'tsp'), I('tomate-triturado-natural', 80), I(CALDO, 120, 'ml'), I('yogur-natural-sin-azucar', 40),
                 I('cilantro-fresco', 0.5, 'tbsp'), I(AOVE, 1, 'tbsp'), SAL], family=F))
    o.append(guiso(I(C, 140), '',
                   ('Añade el comino y el pimentón y, después, los garbanzos escurridos.', 2),
                   [I('comino-molido', 0.25, 'tsp'), I('pimenton-dulce', 0.5, 'tsp'), I('garbanzos-cocidos-en-bote', 100, 'g', 'escurridos'),
                    I('espinacas-frescas', 50)], 50,
                   'Cabrito con garbanzos y espinacas', 'Guiso de cabrito con garbanzos; las espinacas se añaden al final.',
                   'Añade las espinacas en los últimos 2 minutos, solo para que se ablanden.', family=F))
    return o


def ternera():
    o = []
    F = 'ternera'
    o.append(guiso(I('carrillera-de-ternera', 180), ', la zanahoria y el puerro',
                   ('Añade el tomate triturado y cocina 5 minutos.', 5),
                   [I('zanahoria', 1, 'unit', 'en rodajas'), I('puerro', 0.25, 'unit', 'en rodajas'), I('tomate-triturado-natural', 50)], 150,
                   'Carrilleras de ternera guisadas con verduras', 'Carrilleras melosas que se deshacen con el tenedor.',
                   'Tritura parte de las verduras con el caldo al final: la salsa queda fina sin harina. ' + TIP_ROJA, liquid=300, family=F))
    o.append(_r('Carrilleras de ternera con puré de boniato', 'Carrilleras estofadas sobre un puré suave de boniato.',
                [('Sella las carrilleras salpimentadas en el aceite y reserva.', 8),
                 ('Pocha la cebolla, la zanahoria y el ajo 12 minutos, vuelve a poner la carne y cubre con el caldo, el laurel y el tomillo.', 14),
                 ('Cuece tapado a fuego suave 2 horas y media. Saca la carne y tritura la salsa.', 155),
                 ('Cuece el boniato 15 minutos, cháfalo con un poco de aceite y sal y sirve las carrilleras encima con la salsa.', 18)],
                'En olla exprés se hacen en 40 minutos desde que sube la válvula.', 20, 175, ['stovetop', 'blender'],
                [I('carrillera-de-ternera', 180), I('boniato', 200, 'g', 'en dados'), CEB, I('zanahoria', 0.5, 'unit'), AJO, I(CALDO, 300, 'ml'),
                 LAUREL, I('tomillo-seco', 0.25, 'tsp'), I(AOVE, 1.5, 'tbsp'), SAL, PIM], family=F))
    o.append(guiso(I('morcillo-de-ternera', 180), ' y la zanahoria',
                   ('Añade el tomate y el pimentón y sofríe 5 minutos.', 5),
                   [I('zanahoria', 1.5, 'unit', 'en rodajas'), I('tomate-triturado-natural', 50), I('pimenton-dulce', 0.25, 'tsp')], 120,
                   'Morcillo de ternera guisado con zanahorias', 'El corte más gelatinoso, guisado despacio con zanahorias.',
                   'El morcillo pide paciencia: si al pincharlo ofrece resistencia, dale 20 minutos más. ' + TIP_ROJA, liquid=300, family=F))
    o.append(_r('Morcillo de ternera al estilo ossobuco', 'Rodajas de morcillo con hueso guisadas en tomate, con gremolata de limón.',
                [('Sella las rodajas de morcillo salpimentadas en el aceite y reserva.', 8),
                 ('Pocha la cebolla, la zanahoria y el apio picados 10 minutos. Añade el tomate y el caldo.', 15),
                 ('Vuelve a poner la carne, tapa y cuece a fuego suave 2 horas, dando la vuelta a mitad.', 120),
                 ('Mezcla el perejil, el ajo picado y la ralladura de limón y espolvorea al servir.', 3)],
                'La médula del hueso es un manjar: sírvela con una cucharilla.', 20, 145, ['stovetop'],
                [I('morcillo-de-ternera', 200), CEB, I('zanahoria', 0.5, 'unit', 'picada'), I('apio', 0.5, 'unit', 'picado'), I('tomate-triturado-natural', 100),
                 I(CALDO, 150, 'ml'), I('perejil-fresco', 1, 'tbsp', 'picado'), I('ajo', 0.5, 'unit', 'picado'), I('limon', 0.25, 'unit', 'ralladura'),
                 I(AOVE, 1, 'tbsp'), SAL, PIM], family=F))
    o.append(guiso(I('rabo-de-ternera', 250), ', la zanahoria y el pimiento rojo',
                   ('Añade el tomate y cocina 5 minutos.', 5),
                   [I('zanahoria', 1, 'unit', 'picada'), I('pimiento-rojo', 0.5, 'unit', 'picado'), I('tomate-triturado-natural', 60)], 180,
                   'Rabo de ternera estofado', 'Guiso cordobés de rabo con verduras, cocinado durante horas.',
                   'Hazlo la víspera: en frío la grasa sube y se retira con una cuchara, y el guiso gana sabor. ' + TIP_ROJA,
                   liquid=400, prep=20, family=F))
    o.append(guiso(I('ternera-para-guisar', 160), ' y el pimiento verde',
                   ('Añade el pimentón y las patatas cascadas y rehoga 3 minutos.', 4),
                   [I('pimiento-verde', 0.5, 'unit', 'picado'), I('pimenton-dulce', 0.5, 'tsp'), I('patata', 1, 'unit', 'cascada')], 75,
                   'Ternera guisada con patatas', 'El guiso de la abuela: ternera y patatas en su salsa.',
                   'Añade las patatas cuando la carne ya lleve 45 minutos para que no se deshagan. ' + TIP_ROJA, liquid=350, family=F))
    o.append(guiso(I('ternera-para-guisar', 160), ' y la zanahoria',
                   ('Añade el tomate y rehoga 5 minutos.', 5),
                   [I('zanahoria', 1, 'unit', 'en rodajas'), I('tomate-triturado-natural', 50), I('guisantes-congelados', 60)], 80,
                   'Estofado de ternera con guisantes y zanahoria', 'Estofado clásico con guisantes y zanahoria.',
                   'Echa los guisantes en los últimos 10 minutos para que conserven su color.', family=F))
    o.append(guiso(I('ternera-para-guisar', 160), '',
                   ('Añade las setas troceadas y saltéalas 6 minutos a fuego vivo. Agrega el tomate.', 6),
                   [I('setas-variadas', 120, 'g', 'troceadas'), I('tomate-triturado-natural', 40), I('almendras-naturales', 8, 'g', 'tostadas y picadas')], 70,
                   'Fricandó de ternera con setas', 'Guiso catalán de ternera y setas con picada de almendra.',
                   'Los últimos 5 minutos añade la picada de almendra machacada con un poco de caldo: liga la salsa sin harina.', family=F))
    o.append(_r('Goulash de ternera con pimentón', 'Guiso húngaro de ternera con mucho pimentón, pimiento y comino.',
                [('Sella la carne en dados en el aceite y reserva.', 8),
                 ('Pocha la cebolla en abundancia y el pimiento 15 minutos. Añade el ajo, el pimentón y el comino.', 16),
                 ('Agrega el tomate, la carne y el caldo y cuece tapado a fuego suave 1 hora y media.', 90),
                 ('Sirve con un poco de yogur natural por encima.', 2)],
                'Retira la cazuela del fuego antes de añadir el pimentón: si se quema, amarga.', 20, 115, ['stovetop'],
                [I('ternera-para-guisar', 160), I('cebolla', 1, 'unit', 'en juliana'), I('pimiento-rojo', 0.5, 'unit', 'en tiras'), AJO,
                 I('pimenton-dulce', 1, 'tsp'), I('comino-molido', 0.25, 'tsp'), I('tomate-triturado-natural', 80), I(CALDO, 250, 'ml'),
                 I('yogur-natural-sin-azucar', 30), I(AOVE, 1, 'tbsp'), SAL], family=F))
    o.append(_r('Solomillo de ternera con pimientos del piquillo', 'Medallones de solomillo a la plancha con piquillos confitados.',
                [('Confita los piquillos en tiras con el ajo laminado y la mitad del aceite a fuego muy suave 15 minutos.', 15),
                 ('Saca el solomillo de la nevera 20 minutos antes. Sécalo y salpimiéntalo.', 2),
                 ('Haz los medallones en la plancha muy caliente con el resto del aceite, 2-3 minutos por cada lado.', 6),
                 ('Reposa 2 minutos y sirve con los piquillos y escamas de sal.', 2)],
                'Deja reposar la carne antes de cortarla para que los jugos se repartan.', 10, 23, ['stovetop'],
                [I('solomillo-de-ternera', 150), I('pimientos-del-piquillo', 3, 'unit', 'en tiras'), I('ajo', 1, 'unit', 'laminado'),
                 I(AOVE, 1, 'tbsp'), SAL, PIM], serv=2, diff='easy', family=F))
    o.append(_r('Solomillo de ternera con salsa de setas', 'Solomillo a la plancha con setas salteadas en una salsa ligera.',
                [('Saltea las setas con la chalota picada en la mitad del aceite 6 minutos.', 6),
                 ('Añade el caldo y deja reducir 5 minutos. Fuera del fuego, mezcla con el yogur griego y el tomillo.', 6),
                 ('Haz el solomillo en la plancha muy caliente 3 minutos por cada lado y sírvelo con la salsa.', 7)],
                'El yogur, siempre fuera del fuego, para que no se corte.', 10, 19, ['stovetop'],
                [I('solomillo-de-ternera', 150), I('setas-variadas', 100), I('chalota', 0.5, 'unit', 'picada'), I(CALDO, 60, 'ml'),
                 I('yogur-griego-natural', 30), I('tomillo-seco', 0.25, 'tsp'), I(AOVE, 1, 'tbsp'), SAL, PIM], serv=2, diff='easy', family=F))
    o.append(_r('Brochetas de solomillo de ternera en freidora de aire', 'Pinchos de solomillo con champiñón, pimiento y cebolla en la airfryer.',
                [('Corta el solomillo en dados y marínalo con aceite, ajo en polvo, romero, sal y pimienta 15 minutos.', 15),
                 ('Ensarta la carne alternando con champiñones, pimiento y cebolla.', 8),
                 ('Cocina en la airfryer a 200 °C 8 minutos, girando a mitad.', 8)],
                'Para un punto rosado por dentro, no pases de 8 minutos.', 15, 8, ['airfryer'],
                [I('solomillo-de-ternera', 130, 'g', 'en dados'), I('champinones', 60), I('pimiento-rojo', 0.25, 'unit', 'en trozos'),
                 I('cebolla', 0.25, 'unit', 'en trozos'), I('ajo-en-polvo', 0.25, 'tsp'), ROMERO, I(AOVE, 0.5, 'tbsp'), SAL, PIM],
                serv=2, diff='easy', family=F))
    o.append(_r('Entrecot a la plancha con ensalada y patatas asadas', 'Entrecot jugoso con patatas al horno y ensalada de tomate.',
                [('Asa las patatas en gajos con aceite, romero y sal a 200 °C 30 minutos.', 32),
                 ('Haz el entrecot en la plancha muy caliente 3-4 minutos por cada lado y déjalo reposar.', 10),
                 ('Sirve con las patatas y una ensalada de tomate y cebolla aliñada con aceite.', 5)],
                'Córtalo en tiras al través de la fibra y ponlo en el centro de la mesa: se comparte fácilmente. ' + TIP_ROJA, 10, 35, ['oven', 'stovetop'],
                [I('entrecot-de-ternera', 150), I('patata', 1, 'unit', 'en gajos'), I('tomate', 1, 'unit', 'en gajos'), I('cebolla-morada', 0.15, 'unit', 'en pluma'),
                 ROMERO, I(AOVE, 1.5, 'tbsp'), SAL, PIM], serv=2, diff='easy', family=F))
    o.append(_r('Tagliata de ternera con rúcula y parmesano', 'Entrecot en lonchas finas sobre rúcula, tomate cherry y lascas de parmesano.',
                [('Haz el entrecot en la plancha muy caliente 3 minutos por cada lado. Reposa 5 minutos.', 11),
                 ('Córtalo en lonchas finas y colócalo sobre la rúcula con los tomates cherry.', 4),
                 ('Aliña con aceite, vinagre de Jerez, sal y lascas de parmesano.', 2)],
                'Pide un entrecot grueso, de 3 cm: queda dorado por fuera y rosado por dentro.', 8, 6, ['stovetop'],
                [I('entrecot-de-ternera', 130), I('rucula', 40), I('tomate-cherry', 70, 'g', 'en mitades'), I('queso-parmesano', 12, 'g', 'en lascas'),
                 I('vinagre-de-jerez', 0.5, 'tbsp'), I(AOVE, 1, 'tbsp'), SAL, PIM], serv=2, diff='easy', family=F))
    o.append(_r('Ensalada templada de ternera con aguacate', 'Tiras de solomillo salteadas sobre lechuga, aguacate y tomate.',
                [('Saltea el solomillo en tiras a fuego muy fuerte 2 minutos con sal y pimentón.', 3),
                 ('Monta la lechuga con el aguacate, el tomate y la cebolla morada.', 5),
                 ('Pon la carne caliente por encima y aliña con aceite, limón y sal.', 1)],
                'Saltea la carne en poca cantidad cada vez: si llenas la sartén, se cuece en lugar de dorarse.', 10, 3, ['stovetop'],
                [I('solomillo-de-ternera', 110, 'g', 'en tiras'), I('lechuga-romana', 70), I('aguacate', 0.5, 'unit', 'en dados'),
                 I('tomate', 0.5, 'unit', 'en gajos'), I('cebolla-morada', 0.1, 'unit', 'en pluma'), I('pimenton-dulce', 0.25, 'tsp'),
                 I('zumo-de-limon', 0.5, 'tbsp'), I(AOVE, 1, 'tbsp'), SAL], serv=2, diff='easy', family=F))
    o.append(_r('Fajitas de ternera con pimientos y cebolla', 'Tiras de ternera con pimientos en tortillas de maíz y guacamole rápido.',
                [('Marina la carne en tiras con comino, pimentón, ajo en polvo, lima y sal 10 minutos.', 10),
                 ('Saltea los pimientos y la cebolla en tiras a fuego fuerte 5 minutos. Añade la carne y saltea 3 minutos más.', 8),
                 ('Chafa el aguacate con lima y sal. Calienta las tortillas y rellénalas.', 5)],
                'Elige tortillas 100 % maíz, sin harinas refinadas ni aceites añadidos.', 15, 10, ['stovetop'],
                [I('filete-de-ternera', 120, 'g', 'en tiras'), I('tortillas-de-maiz', 2, 'unit'), I('pimiento-rojo', 0.5, 'unit', 'en tiras'),
                 I('pimiento-verde', 0.25, 'unit', 'en tiras'), I('cebolla', 0.25, 'unit', 'en juliana'), I('aguacate', 0.25, 'unit'),
                 I('lima', 0.25, 'unit'), I('comino-molido', 0.25, 'tsp'), I('pimenton-dulce', 0.25, 'tsp'), I('ajo-en-polvo', 0.25, 'tsp'),
                 I(AOVE, 1, 'tbsp'), SAL], diff='easy', family=F))
    o.append(_r('Chili de ternera con alubias rojas', 'Chili casero de carne picada con alubias, tomate y especias.',
                [('Sofríe la cebolla, el pimiento y el ajo 8 minutos. Añade la carne y dórala desmenuzándola.', 14),
                 ('Agrega el comino, el pimentón, el orégano y la cayena, y después el tomate triturado.', 2),
                 ('Cuece a fuego suave 20 minutos, añade las alubias escurridas y cuece 10 minutos más.', 30),
                 ('Sirve con yogur natural y cilantro picado.', 2)],
                'Un trocito de chocolate 85 % al final le da profundidad, como en México.', 15, 45, ['stovetop'],
                [I('ternera-picada-magra', 110), I('alubias-rojas-cocidas-en-bote', 120, 'g', 'escurridas'), CEB, I('pimiento-rojo', 0.5, 'unit', 'picado'),
                 AJO, I('comino-molido', 0.5, 'tsp'), I('pimenton-dulce', 0.5, 'tsp'), I('oregano-seco', 0.25, 'tsp'), I('cayena-molida', 1, 'pinch', None, True),
                 I('tomate-triturado-natural', 120), I('yogur-natural-sin-azucar', 30), I('cilantro-fresco', 0.5, 'tbsp'), I(AOVE, 1, 'tbsp'), SAL],
                diff='easy', family=F))
    o.append(_r('Berenjenas rellenas de ternera', 'Berenjenas asadas rellenas de su pulpa con ternera y tomate, gratinadas.',
                [('Parte las berenjenas por la mitad, haz cortes en la pulpa, pincélalas con aceite y ásalas a 200 °C 30 minutos.', 32),
                 ('Vacía la pulpa. Sofríe la cebolla y el ajo, añade la carne y dórala, y después la pulpa picada y el tomate. Cocina 10 minutos.', 20),
                 ('Rellena las berenjenas, cubre con queso rallado y gratina 10 minutos.', 10)],
                'Asa las berenjenas con antelación: el relleno se monta en 20 minutos.', 15, 60, ['oven', 'stovetop'],
                [I('berenjena', 0.5, 'unit'), I('ternera-picada-magra', 90), I('cebolla', 0.25, 'unit', 'picada'), AJO, I('tomate-triturado-natural', 70),
                 I('oregano-seco', 0.25, 'tsp'), I('queso-manchego-curado', 15, 'g', 'rallado'), I(AOVE, 1, 'tbsp'), SAL], family=F))
    o.append(_r('Pimientos rellenos de ternera y arroz integral', 'Pimientos rojos asados rellenos de ternera, arroz integral y verduras.',
                [('Cuece el arroz integral según el paquete.', 30),
                 ('Sofríe la cebolla, el calabacín y el ajo picados, añade la carne y dórala, y después el tomate. Mezcla con el arroz.', 15),
                 ('Corta la tapa de los pimientos, vacíalos, rellénalos, tápalos y hornéalos a 190 °C 40 minutos.', 42)],
                'Pon un poco de agua en el fondo de la fuente para que los pimientos no se peguen.', 20, 85, ['stovetop', 'oven'],
                [I('pimiento-rojo', 1, 'unit'), I('ternera-picada-magra', 80), I('arroz-integral', 30), I('cebolla', 0.25, 'unit', 'picada'),
                 I('calabacin', 0.25, 'unit', 'picado'), AJO, I('tomate-triturado-natural', 60), I(AOVE, 1, 'tbsp'), SAL], family=F))
    o.append(_r('Hamburguesa de ternera casera con pan integral', 'Hamburguesa 100 % carne con tomate, lechuga y cebolla, sin salsas industriales.',
                [('Mezcla la carne con sal y pimienta sin amasar demasiado y forma hamburguesas.', 5),
                 ('Hazlas a la plancha muy caliente 3-4 minutos por cada lado.', 8),
                 ('Tuesta el pan y monta con lechuga, tomate, cebolla morada y una cucharadita de mostaza.', 4)],
                'Elige mostaza sin azúcar añadido y acompaña con boniato asado en vez de patatas fritas.', 8, 10, ['stovetop'],
                [I('ternera-picada-magra', 140), I('pan-100-integral', 2, 'unit', 'rebanadas'), I('lechuga-romana', 20), I('tomate', 0.5, 'unit', 'en rodajas'),
                 I('cebolla-morada', 0.1, 'unit', 'en aros'), I('mostaza', 1, 'tsp'), I(AOVE, 0.5, 'tbsp'), SAL, PIM], serv=2, diff='easy', family=F))
    o.append(_r('Pasta integral a la boloñesa de ternera', 'Boloñesa casera cocinada despacio con zanahoria y apio.',
                [('Sofríe la cebolla, la zanahoria y el apio muy picados 10 minutos. Añade el ajo y la carne y dórala.', 16),
                 ('Agrega el tomate triturado, el orégano y el laurel y cuece a fuego suave 30 minutos.', 30),
                 ('Cuece la pasta según el paquete y mézclala con la salsa. Sirve con parmesano.', 12)],
                'Cuanto más tiempo se cocine la salsa a fuego suave, más rica queda: puedes congelarla en raciones.', 15, 50, ['stovetop'],
                [I('pasta-integral', 80), I('ternera-picada-magra', 90), I('cebolla', 0.25, 'unit', 'picada'), I('zanahoria', 0.5, 'unit', 'picada'),
                 I('apio', 0.25, 'unit', 'picado'), AJO, I('tomate-triturado-natural', 120), I('oregano-seco', 0.25, 'tsp'), LAUREL,
                 I('queso-parmesano', 8, 'g', 'rallado'), I(AOVE, 1, 'tbsp'), SAL], diff='easy', family=F))
    o.append(_r('Puchero de ternera y garbanzos', 'Cocido sencillo de morcillo, garbanzos y verduras, con su caldo de primero.',
                [('Pon los garbanzos en remojo la noche anterior.', 5),
                 ('Lleva a ebullición el agua con el morcillo, espuma y añade los garbanzos escurridos, la cebolla y el laurel. Cuece a fuego suave 2 horas.', 125),
                 ('Añade la zanahoria, el puerro, el apio y la patata y cuece 30 minutos más.', 30),
                 ('Sirve el caldo de primero y los garbanzos con la carne y la verdura de segundo.', 5)],
                'Mete los garbanzos cuando el agua ya hierva: así no se les suelta la piel.', 20, 155, ['stovetop'],
                [I('morcillo-de-ternera', 120), I('garbanzos-secos', 70), I('cebolla', 0.25, 'unit'), I('zanahoria', 0.5, 'unit'), I('puerro', 0.25, 'unit'),
                 I('apio', 0.25, 'unit'), I('patata', 0.5, 'unit'), LAUREL, SAL], meals=L, family=F))
    o.append(_r('Ternera en salsa de almendras', 'Ternera guisada con una salsa de almendra, ajo y azafrán.',
                [('Dora las almendras y los ajos en el aceite y reserva.', 4),
                 ('Sella la carne en el mismo aceite, añade la cebolla y pocha 10 minutos.', 15),
                 ('Tritura las almendras y los ajos con el azafrán y un poco de caldo, añádelo con el resto del caldo y cuece tapado 1 hora y cuarto.', 75)],
                'Sirve con arroz integral o patata cocida para aprovechar la salsa.', 15, 95, ['stovetop', 'blender'],
                [I('ternera-para-guisar', 160), I('almendras-naturales', 15), I('ajo', 1, 'unit'), CEB, I('azafran', 1, 'pinch'), I(CALDO, 250, 'ml'),
                 I(AOVE, 1, 'tbsp'), SAL, PIM], family=F))
    return o


def all_meat():
    return cordero() + cabrito() + ternera()
