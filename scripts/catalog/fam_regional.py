"""Lote 9: recetas de la abuela por comunidad autónoma.

Tres platos tradicionales de cada una de las 17 comunidades, en versión de
comida real: AOVE, materia prima, sin azúcares añadidos, sin vino ni harinas
refinadas, y los embutidos (amarillo en el semáforo) solo como condimento.
Cantidades por ración, escaladas con kit.scale. Cada receta lleva su región
(`region`), que build9.py guarda en recipes.region_code.
"""
from kit import AOVE, I, recipe, scale

L = '{lunch}'
LD = '{lunch,dinner}'
SAL = I('sal', 1, 'pinch')
PIM = I('pimienta-negra-molida', 1, 'pinch', None, True)
LAUREL = I('laurel', 0.25, 'unit', 'hoja')
PEREJIL = I('perejil-fresco', 0.5, 'tbsp', 'picado')
CEB = I('cebolla', 0.5, 'unit', 'picada')
AJO = I('ajo', 1, 'unit', 'picado')
CALDO_V = 'caldo-de-verduras-casero'
CALDO_P = 'caldo-de-pescado-casero'
CALDO_C = 'caldo-de-carne-casero'
BAC = 'bacalao-desalado'

EMB = ('El compango (chorizo, morcilla, lacón) es procesado: úsalo en poca cantidad, como condimento, '
       'y elige embutido de pocos ingredientes, sin azúcares ni almidones añadidos.')
DESALAR = ('Si compras el bacalao en salazón, desálalo 36-48 horas en agua fría en la nevera, '
           'cambiando el agua cada 8 horas.')


def _r(region, title, desc, steps, tip, prep, cook, eq, ings, serv=4, diff='medium', meals=LD):
    r = recipe(title, desc, steps, tip, prep, cook, serv, diff, meals, eq, scale(ings, serv), 'regional')
    r['region'] = region
    return r


def andalucia():
    g = 'andalucia'
    return [
        _r(g, 'Pipirrana jiennense', 'Ensalada fresca de Jaén con tomate, pimiento, huevo duro y bonito, aliñada con AOVE.',
           [('Cuece los huevos 10 minutos, enfríalos y pélalos.', 12),
            ('Pica en dados pequeños el tomate, el pimiento verde y la cebolleta.', 8),
            ('Machaca en el mortero el ajo con la sal y las yemas; añade el aceite y el vinagre y emulsiona.', 4),
            ('Mezcla la verdura con el aliño, las claras picadas y el bonito desmigado. Enfría 30 minutos antes de servir.', 30)],
           'Usa tomates maduros de verdad y el mejor AOVE que tengas: en Jaén es la base de todo.', 15, 12, ['stovetop'],
           [I('tomate', 1.5, 'unit', 'en dados'), I('pimiento-verde', 0.5, 'unit', 'en dados'), I('cebolleta', 0.25, 'unit', 'picada'),
            I('huevo', 1, 'unit'), I('atun-al-natural-en-lata', 40), I('ajo', 0.25, 'unit'), I(AOVE, 1.5, 'tbsp'),
            I('vinagre-de-jerez', 0.5, 'tsp'), SAL], diff='easy', meals='{lunch,dinner}'),
        _r(g, 'Huevos a la flamenca', 'Huevos al horno sobre sofrito de tomate con guisantes, espárragos y jamón, como en Sevilla.',
           [('Sofríe la cebolla y el ajo en el aceite 8 minutos. Añade el tomate triturado y el pimentón y cuece 15 minutos.', 23),
            ('Agrega los guisantes y los espárragos troceados y cocina 5 minutos más.', 5),
            ('Reparte el sofrito en cazuelitas de barro, casca dos huevos en cada una y añade el jamón y el pimiento del piquillo en tiras.', 4),
            ('Hornea a 200 °C 10 minutos, hasta que la clara cuaje y la yema siga jugosa.', 10)],
           'El sofrito se puede hacer el día antes: así el plato está listo en 15 minutos.', 10, 42, ['stovetop', 'oven'],
           [I('huevo', 2, 'unit'), I('tomate-triturado-natural', 120), CEB, AJO, I('guisantes-congelados', 40), I('esparragos-verdes', 40),
            I('jamon-serrano', 15, 'g', 'en tiras'), I('pimientos-del-piquillo', 0.5, 'unit', 'en tiras'), I('pimenton-dulce', 0.25, 'tsp'),
            I(AOVE, 1, 'tbsp'), SAL]),
        _r(g, 'Remojón granadino', 'Ensalada de invierno de Granada con naranja, bacalao, cebolleta, aceitunas y huevo duro.',
           [('Cuece los huevos 10 minutos, enfríalos y córtalos en cuartos.', 12),
            ('Desmiga el bacalao desalado en lascas.', 5),
            ('Pela las naranjas a lo vivo y córtalas en rodajas. Corta la cebolleta en juliana fina.', 8),
            ('Monta la naranja, el bacalao, la cebolleta, las aceitunas y el huevo y aliña con AOVE y una pizca de comino.', 3)],
           DESALAR, 20, 12, ['stovetop'],
           [I('naranja', 1, 'unit', 'pelada a lo vivo'), I(BAC, 50), I('cebolleta', 0.25, 'unit', 'en juliana'), I('aceitunas-negras', 4, 'unit'),
            I('huevo', 0.5, 'unit'), I(AOVE, 1, 'tbsp'), I('comino-molido', 0.25, 'tsp', None, True), SAL], diff='easy'),
    ]


def aragon():
    g = 'aragon'
    return [
        _r(g, 'Borrajas con patatas', 'La verdura más aragonesa, cocida con patata y aliñada con ajos dorados en AOVE.',
           [('Limpia las borrajas quitando los hilos y las hojas duras y córtalas en trozos de 4 cm.', 15),
            ('Cuécelas con las patatas chascadas en agua con sal 20 minutos.', 20),
            ('Dora los ajos laminados en el aceite y, fuera del fuego, añade el pimentón.', 3),
            ('Escurre la verdura y riégala con el refrito.', 2)],
           'Con unas almejas o un poco de bacalao al final queda un plato único.', 15, 25, ['stovetop'],
           [I('borraja', 250), I('patata', 1, 'unit', 'chascada'), I('ajo', 1, 'unit', 'laminado'), I('pimenton-dulce', 0.25, 'tsp'),
            I(AOVE, 1, 'tbsp'), SAL], diff='easy'),
        _r(g, 'Cardo con almendras', 'El cardo de Navidad en salsa de almendra y ajo, ligada sin harina.',
           [('Limpia el cardo quitando los hilos y córtalo en trozos. Cuécelo en agua con sal y unas gotas de limón 40 minutos.', 50),
            ('Dora los ajos y las almendras en el aceite; tritúralos con un cazo del caldo de cocción.', 6),
            ('Pon la salsa en una cazuela con el cardo escurrido y un poco más de caldo y cuece 5 minutos.', 5),
            ('Sirve con perejil picado.', 1)],
           'El zumo de limón en el agua evita que el cardo se oscurezca.', 25, 50, ['stovetop', 'blender'],
           [I('cardo', 250), I('almendras-naturales', 15), I('ajo', 1, 'unit'), I('zumo-de-limon', 0.5, 'tsp'), I(AOVE, 1, 'tbsp'), PEREJIL, SAL],
           meals=LD),
        _r(g, 'Huevos al salmorejo aragonés', 'Huevos escalfados en salsa de pan, ajo y perejil con espárragos y un poco de lomo, plato de Pascua en Aragón.',
           [('Dora el lomo en dados en la mitad del aceite y reserva.', 5),
            ('Machaca en el mortero el ajo, el perejil y el pan frito en el resto del aceite; añade el vinagre y el caldo.', 6),
            ('Pon la salsa en una cazuela con los espárragos y cuece 5 minutos.', 5),
            ('Casca los huevos encima, añade el lomo, tapa y deja que cuajen 4 minutos.', 4)],
           'El pan integral de un día espesa la salsa sin necesidad de harina.', 10, 20, ['stovetop'],
           [I('huevo', 2, 'unit'), I('lomo-de-cerdo', 40, 'g', 'en dados'), I('pan-100-integral', 15), I('ajo', 1, 'unit'), PEREJIL,
            I('vinagre-de-jerez', 0.5, 'tsp'), I(CALDO_V, 100, 'ml'), I('esparragos-verdes', 50), I(AOVE, 1, 'tbsp'), SAL]),
    ]


def asturias():
    g = 'asturias'
    return [
        _r(g, 'Fabada asturiana', 'El guiso de fabes con su compango, a fuego lento y sin remover, como lo hacía la güela.',
           [('Pon las fabes en remojo la noche anterior.', 5),
            ('Cúbrelas con agua fría junto al chorizo, la morcilla, el lacón, la cebolla entera, el laurel y el azafrán. Lleva a ebullición y espuma.', 15),
            ('Cuece a fuego muy suave 2 horas y media, "asustando" con un chorrito de agua fría cuando hierva fuerte. No remuevas: mueve la cazuela.', 150),
            ('Retira el compango, córtalo en trozos, sala al final y deja reposar 15 minutos antes de servir.', 15)],
           EMB, 15, 180, ['stovetop'],
           [I('alubias-blancas-secas', 90), I('chorizo-curado', 25), I('morcilla', 25), I('lacon-cocido', 40), I('cebolla', 0.25, 'unit'),
            LAUREL, I('azafran', 1, 'pinch'), I(AOVE, 0.5, 'tbsp'), SAL], diff='medium', meals=L),
        _r(g, 'Fabes con almejas', 'Fabes melosas guisadas con almejas, ajo y perejil.',
           [('Cuece las fabes remojadas con la cebolla, el laurel y agua fría a fuego suave 2 horas, asustándolas de vez en cuando.', 125),
            ('Haz un refrito con el ajo picado y el perejil en el aceite y añádelo a las fabes.', 4),
            ('Abre las almejas en una sartén tapada con un poco de agua, cuela su jugo y añade todo a la cazuela. Cuece 5 minutos.', 8),
            ('Rectifica de sal y deja reposar 10 minutos.', 10)],
           'Deja las almejas en agua con sal 1 hora antes para que suelten la arena.', 15, 140, ['stovetop'],
           [I('alubias-blancas-secas', 80), I('almejas', 150, 'g', 'con concha'), I('cebolla', 0.25, 'unit'), LAUREL, I('ajo', 1, 'unit', 'picado'),
            PEREJIL, I('azafran', 1, 'pinch', None, True), I(AOVE, 1, 'tbsp'), SAL], meals=L),
        _r(g, 'Pote asturiano', 'Potaje de fabes con berza y patata, el pote de cada día en los caseríos asturianos.',
           [('Cuece las fabes remojadas con el chorizo, la morcilla y el lacón en agua fría 1 hora y media a fuego suave.', 95),
            ('Añade la berza en tiras, escaldada antes 5 minutos, y las patatas chascadas.', 10),
            ('Cuece 30 minutos más, hasta que la patata esté tierna. Sala y deja reposar.', 35)],
           EMB, 20, 140, ['stovetop'],
           [I('alubias-blancas-secas', 60), I('repollo', 120, 'g', 'en tiras'), I('patata', 0.75, 'unit', 'chascada'), I('chorizo-curado', 20),
            I('morcilla', 20), I('lacon-cocido', 30), I('pimenton-dulce', 0.25, 'tsp'), I(AOVE, 0.5, 'tbsp'), SAL], meals=L),
    ]


def baleares():
    g = 'baleares'
    return [
        _r(g, 'Tumbet mallorquín', 'Capas de patata, berenjena y pimiento rojo asados con salsa de tomate casera.',
           [('Corta las patatas y las berenjenas en rodajas y el pimiento en tiras. Úntalos con aceite y ásalos en el horno a 200 °C 30 minutos.', 35),
            ('Haz la salsa: pocha el ajo en el aceite, añade el tomate triturado y cuece 15 minutos con una pizca de sal.', 15),
            ('Monta en una fuente de barro capas de patata, berenjena y pimiento, cubriendo cada una con salsa.', 5),
            ('Hornea 10 minutos más y sirve templado.', 10)],
           'La versión de siempre se fríe; al horno queda igual de rica con mucho menos aceite.', 20, 55, ['oven', 'stovetop'],
           [I('patata', 1, 'unit', 'en rodajas'), I('berenjena', 0.5, 'unit', 'en rodajas'), I('pimiento-rojo', 0.5, 'unit', 'en tiras'),
            I('tomate-triturado-natural', 120), I('ajo', 1, 'unit', 'picado'), I(AOVE, 1.5, 'tbsp'), SAL]),
        _r(g, 'Sopes mallorquines', 'Sopa espesa de verduras de temporada sobre finas rebanadas de pan moreno.',
           [('Sofríe la cebolla, el ajo y el pimiento en el aceite 10 minutos. Añade el tomate y el pimentón.', 13),
            ('Agrega la col en tiras, la coliflor en ramitos, las acelgas y las setas y rehoga 5 minutos.', 5),
            ('Cubre con el caldo y cuece 20 minutos.', 20),
            ('Pon el pan en rebanadas muy finas en una cazuela de barro, vierte las verduras con su caldo y deja reposar 5 minutos.', 5)],
           'El pan tiene que ser de días y cortado muy fino: absorbe el caldo y queda meloso.', 20, 43, ['stovetop'],
           [I('pan-100-integral', 40, 'g', 'en rebanadas finas'), I('repollo', 80, 'g', 'en tiras'), I('coliflor', 60, 'g', 'en ramitos'),
            I('acelgas', 50), I('setas-variadas', 40), CEB, AJO, I('pimiento-verde', 0.25, 'unit', 'picado'), I('tomate', 0.5, 'unit', 'rallado'),
            I('pimenton-dulce', 0.25, 'tsp'), I(CALDO_V, 250, 'ml'), I(AOVE, 1, 'tbsp'), SAL], meals=LD),
        _r(g, 'Coca de trempó', 'Coca crujiente de harina integral y AOVE cubierta de pimiento, tomate y cebolla.',
           [('Mezcla la harina con el aceite, el agua tibia y la sal hasta tener una masa lisa. Reposa 20 minutos.', 25),
            ('Estírala fina sobre papel de horno.', 5),
            ('Pica en dados pequeños el pimiento verde, el tomate y la cebolla, alíñalos con aceite y sal y repártelos por encima.', 8),
            ('Hornea a 200 °C 30 minutos, hasta que los bordes estén dorados.', 30)],
           'Escurre bien el tomate antes de ponerlo encima para que la base quede crujiente.', 35, 30, ['oven'],
           [I('harina-integral-de-trigo', 60), I(AOVE, 1.5, 'tbsp'), I('pimiento-verde', 0.5, 'unit', 'en dados'), I('tomate', 1, 'unit', 'en dados'),
            I('cebolla', 0.25, 'unit', 'en dados'), SAL], meals='{lunch,dinner,snack}'),
    ]


def canarias():
    g = 'canarias'
    return [
        _r(g, 'Papas arrugadas con mojo picón', 'Papas cocidas con su piel en agua muy salada, con mojo rojo de pimienta y comino.',
           [('Cuece las papas lavadas, con su piel, en poca agua con bastante sal gruesa 25 minutos.', 25),
            ('Tira el agua y deja las papas en la olla a fuego bajo, moviéndolas, hasta que se sequen y se arruguen.', 5),
            ('Para el mojo, tritura los ajos, la guindilla, el comino, el pimentón y la sal; añade el vinagre y el aceite poco a poco.', 8)],
           'Usa papas pequeñas y de piel fina; la sal queda en la piel, así que no hace falta pasarse en el plato.', 10, 30, ['stovetop', 'blender'],
           [I('patata-nueva', 200), I('ajo', 1, 'unit'), I('guindilla-seca', 0.25, 'unit'), I('comino-molido', 0.25, 'tsp'),
            I('pimenton-dulce', 0.5, 'tsp'), I('vinagre-de-jerez', 0.5, 'tsp'), I(AOVE, 1.5, 'tbsp'), SAL], diff='easy', meals='{lunch,dinner,snack}'),
        _r(g, 'Potaje de berros', 'Potaje canario de berros con alubias, papa, calabaza y millo, con gofio al lado.',
           [('Sofríe la cebolla y el ajo en el aceite 8 minutos. Añade el comino y el pimentón.', 9),
            ('Incorpora las papas, la calabaza, el maíz y las alubias y cubre con el caldo. Cuece 20 minutos.', 20),
            ('Añade los berros picados y cuece 10 minutos más.', 10),
            ('Sirve con una cucharada de gofio para espesar en el plato.', 1)],
           'Mezcla el gofio con un poco de caldo en el plato: así lo toman en las islas.', 15, 40, ['stovetop'],
           [I('berros', 80), I('alubias-blancas-cocidas-en-bote', 60), I('patata', 0.75, 'unit', 'chascada'), I('calabaza', 60, 'g', 'en dados'),
            I('maiz-dulce-en-lata', 30), CEB, AJO, I('comino-molido', 0.25, 'tsp'), I('pimenton-dulce', 0.25, 'tsp'), I(CALDO_V, 300, 'ml'),
            I('gofio', 15, 'g', None, True), I(AOVE, 1, 'tbsp'), SAL], meals=L),
        _r(g, 'Sancocho canario', 'Pescado salado con papas y batata, acompañado de mojo y pella de gofio.',
           [('Cuece las papas y la batata peladas en agua 20 minutos.', 20),
            ('Añade el pescado desalado en trozos y cuece 8 minutos más, sin que hierva fuerte.', 8),
            ('Prepara el mojo: machaca el ajo, el comino, el pimentón y la guindilla y emulsiona con el aceite y el vinagre.', 6),
            ('Sirve el pescado con las papas y la batata, regado con el mojo.', 2)],
           'Tradicionalmente se hace con cherne salado; el bacalao desalado es más fácil de encontrar. ' + DESALAR, 15, 30, ['stovetop'],
           [I(BAC, 150), I('patata', 1, 'unit'), I('boniato', 0.5, 'unit'), I('ajo', 1, 'unit'), I('comino-molido', 0.25, 'tsp'),
            I('pimenton-dulce', 0.5, 'tsp'), I('guindilla-seca', 0.25, 'unit', None, True), I('vinagre-de-jerez', 0.5, 'tsp'), I(AOVE, 1.5, 'tbsp'),
            I('gofio', 15, 'g', None, True)], meals=L),
    ]


def cantabria():
    g = 'cantabria'
    return [
        _r(g, 'Cocido montañés', 'Alubias blancas y berza guisadas con su compango, el cocido de la montaña cántabra.',
           [('Cuece las alubias remojadas con el chorizo, la morcilla y el lacón en agua fría a fuego suave 2 horas.', 125),
            ('En otra olla cuece la berza en tiras 20 minutos, escúrrela y rehógala con el ajo y el pimentón en el aceite.', 25),
            ('Junta la berza con las alubias y cuece 15 minutos para que se mezclen los sabores.', 15)],
           EMB, 20, 165, ['stovetop'],
           [I('alubias-blancas-secas', 70), I('repollo', 150, 'g', 'en tiras'), I('chorizo-curado', 20), I('morcilla', 20), I('lacon-cocido', 30),
            I('ajo', 1, 'unit', 'laminado'), I('pimenton-dulce', 0.25, 'tsp'), I(AOVE, 1, 'tbsp'), SAL], meals=L),
        _r(g, 'Caricos montañeses', 'Alubias rojas estofadas con verduras y un toque de chorizo.',
           [('Pon las alubias remojadas en agua fría con la cebolla, el pimiento, la zanahoria y el laurel.', 5),
            ('Cuece a fuego suave 1 hora y media, asustándolas con agua fría dos veces.', 90),
            ('Saca las verduras, tritúralas y devuélvelas a la olla con el chorizo en rodajas. Cuece 15 minutos.', 18)],
           'Las verduras trituradas espesan el caldo sin harina. ' + EMB, 10, 110, ['stovetop', 'blender'],
           [I('alubias-rojas-secas', 80), I('cebolla', 0.25, 'unit'), I('pimiento-verde', 0.25, 'unit'), I('zanahoria', 0.5, 'unit'), LAUREL,
            I('chorizo-curado', 20), I(AOVE, 0.5, 'tbsp'), SAL], meals=L),
        _r(g, 'Bonito con tomate', 'Tacos de bonito del Cantábrico guisados en salsa de tomate casera con pimiento.',
           [('Pocha la cebolla, el ajo y el pimiento verde en el aceite 15 minutos.', 15),
            ('Añade el tomate triturado y cuece 20 minutos, hasta que espese.', 20),
            ('Mete el bonito salado en tacos y cocina 4 minutos a fuego bajo. Apaga y deja reposar tapado 5 minutos.', 9)],
           'El bonito se seca enseguida: cuécelo poco y termina con el calor residual.', 15, 44, ['stovetop'],
           [I('bonito-del-norte', 160, 'g', 'en tacos'), I('tomate-triturado-natural', 150), CEB, AJO, I('pimiento-verde', 0.5, 'unit', 'picado'),
            I(AOVE, 1, 'tbsp'), SAL]),
    ]


def castilla_la_mancha():
    g = 'castilla-la-mancha'
    return [
        _r(g, 'Asadillo manchego', 'Pimientos rojos asados con tomate, ajo y comino, para comer templado con pan.',
           [('Asa los pimientos enteros en el horno a 200 °C 40 minutos. Tápalos 10 minutos, pélalos y córtalos en tiras.', 50),
            ('Dora los ajos laminados en el aceite y añade el tomate rallado. Cuece 10 minutos.', 12),
            ('Agrega los pimientos con su jugo y el comino y cocina 10 minutos más.', 10)],
           'Está más rico de un día para otro, a temperatura ambiente.', 10, 70, ['oven', 'stovetop'],
           [I('pimiento-rojo', 1, 'unit'), I('tomate', 1, 'unit', 'rallado'), I('ajo', 1, 'unit', 'laminado'), I('comino-molido', 0.25, 'tsp'),
            I(AOVE, 1, 'tbsp'), SAL], diff='easy'),
        _r(g, 'Tiznao manchego', 'Bacalao con pimientos secos, cebolla y patata asados a la brasa y guisados después.',
           [('Asa la cebolla, los ajos con piel y las ñoras en el horno a 220 °C 20 minutos, hasta que se tiznen.', 20),
            ('Pela la cebolla y los ajos y córtalos; hidrata las ñoras y sácales la carne.', 8),
            ('En una cazuela de barro, rehoga todo en el aceite con el pimentón, añade la patata en rodajas, el bacalao y agua hasta cubrir.', 5),
            ('Cuece a fuego suave 25 minutos.', 25)],
           'Tradicionalmente se tiznaban las verduras en las brasas; el horno muy fuerte da un resultado parecido. ' + DESALAR, 15, 58, ['oven', 'stovetop'],
           [I(BAC, 130), I('patata', 1, 'unit', 'en rodajas'), I('cebolla', 0.5, 'unit'), I('ajo', 1, 'unit', 'con piel'), I('nora-seca', 1, 'unit'),
            I('pimenton-dulce', 0.5, 'tsp'), I(AOVE, 1, 'tbsp'), SAL], meals=L),
        _r(g, 'Gachas manchegas', 'Gachas de harina de almortas con ajo y pimentón, para mojar con pan, como en las noches de invierno.',
           [('Dora los ajos enteros y el chorizo en dados en el aceite. Retíralos.', 5),
            ('Tuesta la harina de almortas en el mismo aceite 2 minutos, añade el pimentón y el comino y, enseguida, el agua caliente poco a poco sin dejar de remover.', 5),
            ('Cuece 15 minutos removiendo, hasta que espesen y hagan chiribitas. Sala y sirve con los ajos y el chorizo por encima.', 15)],
           'La harina de almortas, mejor solo de vez en cuando. ' + EMB, 5, 25, ['stovetop'],
           [I('harina-de-almortas', 40), I('ajo', 1, 'unit'), I('chorizo-curado', 15, 'g', 'en dados', True), I('pimenton-dulce', 0.5, 'tsp'),
            I('comino-molido', 0.25, 'tsp', None, True), I(AOVE, 1.5, 'tbsp'), SAL], meals='{lunch,dinner}'),
    ]


def castilla_y_leon():
    g = 'castilla-y-leon'
    return [
        _r(g, 'Judiones de La Granja', 'Judiones de Segovia guisados despacio con su compango y verduras.',
           [('Pon los judiones remojados en agua fría con la cebolla, el pimiento, el ajo y el laurel. Lleva a ebullición y espuma.', 15),
            ('Añade el chorizo, la morcilla y el lacón y cuece a fuego muy suave 2 horas, asustándolos con agua fría.', 120),
            ('Saca las verduras, tritúralas con un poco de caldo y devuélvelas a la olla con el pimentón. Cuece 10 minutos.', 12)],
           EMB, 15, 147, ['stovetop', 'blender'],
           [I('judiones-secos', 80), I('cebolla', 0.25, 'unit'), I('pimiento-verde', 0.25, 'unit'), I('ajo', 1, 'unit'), LAUREL,
            I('chorizo-curado', 20), I('morcilla', 20), I('lacon-cocido', 30), I('pimenton-dulce', 0.25, 'tsp'), I(AOVE, 0.5, 'tbsp'), SAL], meals=L),
        _r(g, 'Patatas revolconas', 'Puré rústico de patata con ajo, pimentón de la Vera y AOVE, de Ávila y Salamanca.',
           [('Cuece las patatas peladas y troceadas con el laurel 25 minutos.', 25),
            ('Dora los ajos laminados en el aceite, aparta del fuego y añade los dos pimentones.', 3),
            ('Escurre las patatas guardando un poco de agua y aplástalas con un tenedor mezclando con el refrito y el agua necesaria.', 5),
            ('Sirve con el jamón crujiente por encima.', 3)],
           'Se acompañan de torreznos; con jamón dorado en sartén sin aceite quedan igual de sabrosas.', 10, 33, ['stovetop'],
           [I('patata', 1.5, 'unit', 'troceada'), I('ajo', 1, 'unit', 'laminado'), I('pimenton-dulce', 0.5, 'tsp'),
            I('pimenton-de-la-vera-picante', 0.25, 'tsp'), LAUREL, I('jamon-serrano', 10, 'g', 'en tiras', True), I(AOVE, 1.5, 'tbsp'), SAL], diff='easy'),
        _r(g, 'Pimientos asados del Bierzo', 'Pimientos asados al horno, pelados y aliñados con ajo y AOVE.',
           [('Asa los pimientos enteros con un poco de aceite en el horno a 200 °C 45 minutos, dándoles la vuelta a mitad.', 45),
            ('Tápalos 10 minutos, pélalos y córtalos en tiras, guardando su jugo.', 15),
            ('Aliña con el ajo laminado, el jugo colado, el aceite y la sal. Deja reposar 1 hora.', 60)],
           'Su jugo es oro: cuélalo y úsalo en el aliño.', 10, 45, ['oven'],
           [I('pimiento-rojo', 1.5, 'unit'), I('ajo', 0.5, 'unit', 'laminado'), I(AOVE, 1, 'tbsp'), SAL],
           diff='easy', meals='{lunch,dinner,snack}'),
    ]


def cataluna():
    g = 'cataluna'
    return [
        _r(g, 'Escalivada', 'Berenjena, pimiento rojo y cebolla asados a fuego lento y aliñados con AOVE.',
           [('Unta con aceite las berenjenas, los pimientos y las cebollas enteras y ásalos a 200 °C 1 hora, girándolos a mitad.', 60),
            ('Tápalos 10 minutos, pélalos y córtalos en tiras.', 15),
            ('Colócalos en una fuente, aliña con aceite, ajo picado y sal y sirve templado.', 3)],
           'Está buenísima sobre una tostada de pan integral con unas anchoas o bonito.', 10, 60, ['oven'],
           [I('berenjena', 0.5, 'unit'), I('pimiento-rojo', 0.5, 'unit'), I('cebolla', 0.5, 'unit'), I('ajo', 0.25, 'unit', 'picado'),
            I(AOVE, 1.5, 'tbsp'), SAL], diff='easy'),
        _r(g, 'Trinxat de la Cerdanya', 'Torta de col y patata machacadas y doradas en la sartén con un poco de jamón.',
           [('Cuece la col en tiras y las patatas en agua con sal 25 minutos. Escurre muy bien.', 25),
            ('Dora el ajo laminado y el jamón en el aceite.', 3),
            ('Añade la col y la patata y aplasta con un tenedor. Dale forma de torta y dórala por los dos lados.', 10)],
           'Escurre la col apretándola: cuanta menos agua tenga, más crujiente queda la torta.', 10, 38, ['stovetop'],
           [I('repollo', 200, 'g', 'en tiras'), I('patata', 1, 'unit'), I('ajo', 1, 'unit', 'laminado'), I('jamon-serrano', 15, 'g', 'en tiras'),
            I(AOVE, 1, 'tbsp'), SAL], diff='easy'),
        _r(g, 'Escudella i carn d\'olla', 'El cocido catalán: caldo con pasta, garbanzos, verduras y carnes de la olla.',
           [('Pon en agua fría el morcillo, el pollo y los garbanzos remojados. Lleva a ebullición y espuma.', 15),
            ('Cuece a fuego suave 1 hora y media. Añade la col, la zanahoria, el apio, el nabo y las patatas y cuece 30 minutos más.', 120),
            ('Cuela el caldo y cuece en él la pasta 10 minutos: esa es la escudella.', 10),
            ('Sirve la sopa primero y después la carn d\'olla con las verduras y los garbanzos.', 5)],
           'Haz la pilota con carne picada, ajo, perejil y huevo si quieres la versión de fiesta.', 20, 150, ['stovetop'],
           [I('garbanzos-secos', 50), I('morcillo-de-ternera', 70), I('pollo-entero-troceado', 80), I('repollo', 80), I('zanahoria', 0.5, 'unit'),
            I('apio', 0.25, 'unit'), I('nabo', 0.25, 'unit'), I('patata', 0.5, 'unit'), I('pasta-integral', 25), SAL], diff='medium', meals=L),
    ]


def valencia():
    g = 'comunidad-valenciana'
    return [
        _r(g, 'Arroz al horno', 'Arroz en cazuela de barro con garbanzos, costilla, morcilla, patata y tomate.',
           [('Dora en el aceite la costilla, la patata en rodajas y el tomate partido por la mitad. Reserva el tomate y la patata.', 12),
            ('Sofríe el ajo y el pimentón, añade el arroz y los garbanzos y rehoga 1 minuto.', 3),
            ('Pásalo a una cazuela de barro, coloca encima la patata, el tomate, la morcilla y la cabeza de ajos y vierte el caldo hirviendo.', 3),
            ('Hornea a 220 °C 20 minutos y deja reposar 5 minutos.', 25)],
           'El caldo debe ser el doble que el arroz y estar hirviendo al meterlo en el horno.', 15, 43, ['stovetop', 'oven'],
           [I('arroz-redondo', 75), I('garbanzos-cocidos-en-bote', 50), I('costillas-de-cerdo', 50), I('morcilla', 20), I('patata', 0.5, 'unit', 'en rodajas'),
            I('tomate', 0.5, 'unit'), I('ajo', 1, 'unit'), I('pimenton-dulce', 0.25, 'tsp'), I('azafran', 1, 'pinch'), I(CALDO_C, 170, 'ml'),
            I(AOVE, 1, 'tbsp'), SAL], meals=L),
        _r(g, 'Esgarraet', 'Ensalada valenciana de pimiento rojo asado y bacalao desmigado con ajo y AOVE.',
           [('Asa los pimientos a 200 °C 45 minutos, tápalos, pélalos y desgárralos en tiras.', 55),
            ('Desmiga el bacalao desalado en hebras finas.', 5),
            ('Mezcla el pimiento con el bacalao, el ajo picado, las aceitunas y el aceite. Deja reposar 1 hora.', 60)],
           DESALAR, 10, 45, ['oven'],
           [I('pimiento-rojo', 1, 'unit'), I(BAC, 60), I('ajo', 0.5, 'unit', 'picado'), I('aceitunas-negras', 4, 'unit', None, True),
            I(AOVE, 1.5, 'tbsp'), SAL], diff='easy', meals='{lunch,dinner,snack}'),
        _r(g, 'All i pebre de anguila', 'Guiso de la Albufera con anguila y patata en salsa de ajo, pimentón y almendra.',
           [('Machaca en el mortero los ajos con las almendras tostadas.', 5),
            ('Calienta el aceite, aparta del fuego, añade el pimentón y la guindilla y enseguida el agua.', 3),
            ('Añade las patatas chascadas y el majado y cuece 15 minutos.', 15),
            ('Incorpora la anguila en trozos y cuece 10 minutos más, moviendo la cazuela para ligar la salsa.', 10)],
           'Si no encuentras anguila, queda muy bien con rape.', 15, 30, ['stovetop'],
           [I('anguila', 150), I('patata', 1, 'unit', 'chascada'), I('ajo', 2, 'unit'), I('almendras-naturales', 8), I('pimenton-dulce', 0.5, 'tsp'),
            I('guindilla-seca', 0.25, 'unit', None, True), I(AOVE, 1, 'tbsp'), SAL], meals=L),
    ]


def extremadura():
    g = 'extremadura'
    return [
        _r(g, 'Migas extremeñas', 'Migas de pan del día anterior con ajos, pimiento y un toque de chorizo, como las de los pastores.',
           [('La noche anterior, corta el pan en dados pequeños, humedécelo con agua con sal y tápalo con un paño.', 10),
            ('Dora los ajos con piel, el pimiento en tiras y el chorizo en el aceite y retíralos.', 8),
            ('Añade el pan y el pimentón y remueve sin parar con la rasera 15 minutos, hasta que las migas estén sueltas y doradas.', 15),
            ('Vuelve a añadir los ajos, el pimiento y el chorizo y sirve con uvas.', 2)],
           'Con pan integral de calidad salen igual de sueltas. ' + EMB, 15, 25, ['stovetop'],
           [I('pan-100-integral', 80, 'g', 'en dados'), I('ajo', 2, 'unit', 'con piel'), I('pimiento-verde', 0.5, 'unit', 'en tiras'),
            I('chorizo-curado', 15), I('pimenton-dulce', 0.25, 'tsp'), I('uvas', 50, 'g', None, True), I(AOVE, 1.5, 'tbsp'), SAL],
           meals='{breakfast,lunch,dinner}'),
        _r(g, 'Zorongollo extremeño', 'Ensalada de pimientos asados con tomate, ajo y un poco de vinagre.',
           [('Asa los pimientos y los tomates a 200 °C 40 minutos. Tápalos, pélalos y córtalos en tiras.', 50),
            ('Machaca el ajo con la sal y mézclalo con el aceite y el vinagre.', 3),
            ('Aliña el pimiento y el tomate y deja reposar al menos 30 minutos.', 30)],
           'Acompaña muy bien una carne o un pescado a la plancha.', 10, 40, ['oven'],
           [I('pimiento-rojo', 1, 'unit'), I('tomate', 1, 'unit'), I('ajo', 0.5, 'unit'), I('vinagre-de-jerez', 0.5, 'tsp'), I(AOVE, 1, 'tbsp'), SAL],
           diff='easy'),
        _r(g, 'Frite extremeño', 'Cordero frito despacio con ajo, pimentón de la Vera y laurel, el guiso de los pastores.',
           [('Sala el cordero y dóralo en el aceite por tandas a fuego fuerte.', 10),
            ('Añade los ajos picados, el laurel y la cebolla y pocha 8 minutos.', 8),
            ('Aparta del fuego, añade el pimentón de la Vera, remueve y cubre con agua. Cuece tapado 50 minutos.', 50),
            ('Destapa y deja reducir 10 minutos. Sirve con ensalada.', 10)],
           'La carne roja, mejor una o dos veces por semana. Acompáñalo con una ensalada grande.', 10, 78, ['stovetop'],
           [I('cordero-para-guisar', 180), I('ajo', 2, 'unit', 'picado'), I('cebolla', 0.25, 'unit', 'picada'), LAUREL,
            I('pimenton-de-la-vera-picante', 0.25, 'tsp'), I('pimenton-dulce', 0.5, 'tsp'), I(AOVE, 1, 'tbsp'), SAL], meals=L),
    ]


def galicia():
    g = 'galicia'
    return [
        _r(g, 'Pulpo á feira con cachelos', 'Pulpo cortado con tijera sobre cachelos, con pimentón, sal gruesa y AOVE.',
           [('Cuece las patatas con piel en agua con sal 25 minutos. Pélalas y córtalas en rodajas gruesas.', 25),
            ('Calienta el pulpo cocido 2 minutos en el agua de las patatas.', 2),
            ('Córtalo con tijeras en rodajas sobre los cachelos, en un plato de madera.', 3),
            ('Espolvorea los pimentones y la sal y riega con un buen chorro de aceite.', 1)],
           'Si cueces tú el pulpo, "asústalo" tres veces en agua hirviendo antes de cocerlo 40 minutos.', 10, 28, ['stovetop'],
           [I('pulpo-cocido', 150), I('patata', 1, 'unit'), I('pimenton-dulce', 0.5, 'tsp'), I('pimenton-de-la-vera-picante', 0.25, 'tsp', None, True),
            I(AOVE, 1.5, 'tbsp'), SAL], diff='easy'),
        _r(g, 'Caldo gallego', 'Caldo de grelos, alubias y patata con lacón, el de cada invierno en Galicia.',
           [('Cuece las alubias remojadas con el lacón en agua fría 1 hora y media a fuego suave.', 95),
            ('Añade las patatas chascadas y cuece 15 minutos.', 15),
            ('Incorpora los grelos picados y cuece 15 minutos más. Sala al final y deja reposar.', 15)],
           'Si no hay grelos, se hace igual de rico con berza o nabizas. ' + EMB, 15, 125, ['stovetop'],
           [I('alubias-blancas-secas', 40), I('grelos', 150), I('patata', 1, 'unit', 'chascada'), I('lacon-cocido', 40), I(AOVE, 0.5, 'tbsp'), SAL],
           meals=L),
        _r(g, 'Merluza a la gallega', 'Merluza cocida con patata y cebolla y regada con ajada de ajo y pimentón.',
           [('Cuece las patatas en rodajas gruesas, la cebolla y el laurel en agua con sal 15 minutos.', 15),
            ('Añade la merluza en rodajas y cuece 5 minutos a fuego suave.', 5),
            ('Para la ajada, dora los ajos laminados en el aceite, aparta y añade el pimentón.', 3),
            ('Sirve la merluza con las patatas y riega con la ajada caliente.', 2)],
           'Añade un poco del agua de cocción a la ajada para que no se queme el pimentón.', 10, 25, ['stovetop'],
           [I('merluza', 170), I('patata', 1, 'unit', 'en rodajas'), I('cebolla', 0.25, 'unit'), LAUREL, I('ajo', 1, 'unit', 'laminado'),
            I('pimenton-dulce', 0.5, 'tsp'), I(AOVE, 1.5, 'tbsp'), SAL], diff='easy'),
    ]


def madrid():
    g = 'madrid'
    return [
        _r(g, 'Cocido madrileño', 'Garbanzos con verduras, carnes y una sopa de fideos: el cocido completo en tres vuelcos.',
           [('Pon en agua fría los garbanzos remojados, el morcillo, el pollo y el lacón. Lleva a ebullición y espuma.', 15),
            ('Cuece a fuego suave 2 horas. Añade la zanahoria, el puerro y las patatas los últimos 30 minutos.', 120),
            ('Cuece aparte el repollo con el chorizo 20 minutos y rehógalo con ajo en el aceite.', 25),
            ('Cuela el caldo, cuece en él los fideos 6 minutos y sirve la sopa, luego los garbanzos con verduras y por último las carnes.', 10)],
           'Pon los garbanzos en la olla cuando el agua ya esté caliente: así quedan enteros. ' + EMB, 20, 170, ['stovetop'],
           [I('garbanzos-secos', 70), I('morcillo-de-ternera', 60), I('pollo-entero-troceado', 60), I('lacon-cocido', 20), I('chorizo-curado', 15),
            I('zanahoria', 0.5, 'unit'), I('puerro', 0.25, 'unit'), I('patata', 0.5, 'unit'), I('repollo', 100), I('ajo', 0.5, 'unit', 'laminado'),
            I('pasta-integral', 15), I(AOVE, 0.5, 'tbsp'), SAL], diff='medium', meals=L),
        _r(g, 'Besugo a la madrileña', 'Besugo al horno con patatas panaderas, limón y un refrito de ajo y perejil.',
           [('Hornea las patatas y la cebolla en rodajas finas con aceite y sal a 180 °C 25 minutos.', 25),
            ('Haz dos cortes en el lomo del besugo, mete rodajas de limón y colócalo sobre las patatas. Hornea 20 minutos.', 20),
            ('Dora el ajo laminado en el aceite, añade el perejil y el vinagre y riega el pescado al servir.', 3)],
           'En Madrid era el plato de Nochebuena; pide al pescadero que te lo limpie y escame.', 15, 48, ['oven'],
           [I('besugo', 200), I('patata', 1, 'unit', 'en rodajas'), I('cebolla', 0.25, 'unit', 'en rodajas'), I('limon', 0.25, 'unit', 'en rodajas'),
            I('ajo', 1, 'unit', 'laminado'), PEREJIL, I('vinagre-de-jerez', 0.5, 'tsp'), I(AOVE, 1.5, 'tbsp'), SAL]),
        _r(g, 'Huevos estrellados con patatas al horno', 'Patatas doradas al horno con huevos rotos por encima y un poco de jamón.',
           [('Corta las patatas en bastones, alíñalas con aceite y sal y hornea a 210 °C 30 minutos, dándoles la vuelta a mitad.', 30),
            ('Fríe los huevos en una sartén con poco aceite, dejando la yema líquida.', 4),
            ('Pon los huevos sobre las patatas con el jamón y rómpelos con un tenedor al servir.', 1)],
           'Las patatas también salen muy bien en la freidora de aire, 20 minutos a 200 °C.', 10, 35, ['oven', 'stovetop'],
           [I('patata', 1.5, 'unit', 'en bastones'), I('huevo', 1.5, 'unit'), I('jamon-serrano', 15, 'g', 'en tiras'), I(AOVE, 1.5, 'tbsp'), SAL],
           diff='easy'),
    ]


def murcia():
    g = 'murcia'
    return [
        _r(g, 'Zarangollo murciano', 'Calabacín y cebolla pochados despacio en AOVE y cuajados con huevo.',
           [('Corta la cebolla en juliana y el calabacín en láminas finas.', 8),
            ('Pocha la cebolla en el aceite a fuego suave 10 minutos, añade el calabacín y cocina 15 minutos más.', 25),
            ('Bate los huevos con sal, añádelos y remueve hasta que cuajen jugosos.', 3)],
           'Hay quien le pone patata; la versión de huerta de toda la vida es solo calabacín, cebolla y huevo.', 10, 28, ['stovetop'],
           [I('calabacin', 1, 'unit', 'en láminas'), I('cebolla', 0.5, 'unit', 'en juliana'), I('huevo', 1.5, 'unit'), I(AOVE, 1, 'tbsp'),
            I('oregano-seco', 0.25, 'tsp', None, True), SAL], diff='easy'),
        _r(g, 'Michirones', 'Habas secas guisadas con pimentón, guindilla, laurel y un poco de chorizo, la tapa murciana por excelencia.',
           [('Pon las habas en remojo 24 horas.', 5),
            ('Cúbrelas con agua fría junto al chorizo, el jamón, el ajo, el laurel y la guindilla.', 3),
            ('Añade el pimentón disuelto en el aceite y cuece a fuego suave 2 horas y media, hasta que estén tiernas.', 150)],
           'En olla exprés están en 45 minutos. ' + EMB, 10, 155, ['stovetop'],
           [I('habas-secas', 70), I('chorizo-curado', 20), I('jamon-serrano', 10), I('ajo', 1, 'unit'), LAUREL, I('guindilla-seca', 0.25, 'unit'),
            I('pimenton-dulce', 0.5, 'tsp'), I(AOVE, 0.5, 'tbsp'), SAL], meals='{lunch,dinner,snack}'),
        _r(g, 'Ensalada murciana', 'Tomate, bonito, cebolleta, huevo duro y aceitunas negras con mucho AOVE.',
           [('Cuece los huevos 10 minutos, enfríalos y pélalos.', 12),
            ('Pela los tomates, trocéalos y ponlos en una fuente con su jugo.', 5),
            ('Añade la cebolleta picada, el bonito desmigado, el huevo en cuartos y las aceitunas.', 3),
            ('Aliña con aceite y sal y deja reposar 15 minutos en la nevera.', 15)],
           'En invierno se hace con tomate pelado en conserva al natural; en verano, con tomate maduro.', 10, 12, ['stovetop'],
           [I('tomate', 1.5, 'unit'), I('atun-al-natural-en-lata', 40), I('cebolleta', 0.25, 'unit', 'picada'), I('huevo', 0.5, 'unit'),
            I('aceitunas-negras', 4, 'unit'), I(AOVE, 1, 'tbsp'), SAL], diff='easy'),
    ]


def navarra():
    g = 'navarra'
    return [
        _r(g, 'Menestra de verduras navarra', 'Alcachofas, espárragos, guisantes, judías verdes y acelgas cocidas por separado y rehogadas con jamón.',
           [('Cuece cada verdura por separado en agua con sal al punto: judías y alcachofas 12 minutos, guisantes y espárragos 4.', 25),
            ('Dora el ajo y la cebolla picados en el aceite con el jamón en tiras.', 8),
            ('Añade las verduras escurridas y un cazo de su agua y rehoga 5 minutos.', 5),
            ('Sirve con huevo duro picado.', 2)],
           'Hazla en primavera, cuando las verduras de la Ribera están en su mejor momento.', 25, 40, ['stovetop'],
           [I('alcachofa', 1, 'unit', 'limpia'), I('esparragos-verdes', 50), I('guisantes-congelados', 40), I('judias-verdes', 50), I('acelgas', 40),
            I('jamon-serrano', 10, 'g', 'en tiras'), I('cebolla', 0.25, 'unit', 'picada'), I('ajo', 1, 'unit', 'picado'), I('huevo', 0.5, 'unit', 'cocido'),
            I(AOVE, 1, 'tbsp'), SAL]),
        _r(g, 'Bacalao al ajoarriero', 'Bacalao desmigado con pimientos, tomate, cebolla y ajo, al estilo de los arrieros.',
           [('Pocha la cebolla, el ajo y el pimiento verde en el aceite 12 minutos.', 12),
            ('Añade la carne de pimiento choricero hidratado y el tomate triturado y cuece 10 minutos.', 10),
            ('Incorpora el bacalao desmigado y cocina 5 minutos a fuego suave.', 5),
            ('Termina con tiras de pimiento del piquillo.', 2)],
           DESALAR, 15, 29, ['stovetop'],
           [I(BAC, 130), CEB, AJO, I('pimiento-verde', 0.5, 'unit', 'picado'), I('pimiento-choricero-seco', 0.5, 'unit'), I('tomate-triturado-natural', 80),
            I('pimientos-del-piquillo', 1, 'unit', 'en tiras'), I(AOVE, 1, 'tbsp'), SAL]),
        _r(g, 'Cogollos de Tudela con ajos', 'Cogollos de la Ribera aliñados con un refrito de ajos dorados en AOVE.',
           [('Corta los cogollos en cuartos a lo largo, lávalos y escúrrelos bien.', 5),
            ('Dora los ajos laminados en el aceite a fuego suave y añade el vinagre fuera del fuego.', 4),
            ('Riega los cogollos con el refrito templado y sala.', 1)],
           'Añade unas anchoas o bonito si lo tomas como cena.', 5, 5, ['stovetop'],
           [I('cogollos-de-lechuga', 1, 'unit'), I('ajo', 1, 'unit', 'laminado'), I('vinagre-de-jerez', 0.5, 'tsp'), I(AOVE, 1, 'tbsp'), SAL],
           diff='easy', meals='{lunch,dinner}'),
    ]


def pais_vasco():
    g = 'pais-vasco'
    return [
        _r(g, 'Marmitako de bonito', 'Guiso marinero de patata y bonito con pimiento choricero, de los barcos del Cantábrico.',
           [('Pocha la cebolla, el ajo y el pimiento verde en el aceite 10 minutos. Añade la carne del pimiento choricero.', 12),
            ('Incorpora las patatas chascadas, rehoga 2 minutos y cubre con el caldo de pescado. Cuece 25 minutos.', 27),
            ('Apaga el fuego, añade el bonito en tacos salados y deja que se haga con el calor 5 minutos, tapado.', 5)],
           'Chascar las patatas (romperlas en vez de cortarlas) hace que suelten almidón y espesen el caldo.', 15, 44, ['stovetop'],
           [I('bonito-del-norte', 130, 'g', 'en tacos'), I('patata', 1.25, 'unit', 'chascada'), CEB, AJO, I('pimiento-verde', 0.5, 'unit', 'picado'),
            I('pimiento-choricero-seco', 0.5, 'unit'), I(CALDO_P, 250, 'ml'), I(AOVE, 1, 'tbsp'), SAL], meals=L),
        _r(g, 'Porrusalda', 'Sopa de puerros, patata y zanahoria, sencilla y reconfortante.',
           [('Rehoga el puerro en rodajas y el ajo en el aceite 8 minutos.', 8),
            ('Añade las patatas chascadas y la zanahoria en rodajas y cubre con el caldo.', 3),
            ('Cuece 25 minutos a fuego suave. Sala al final.', 25)],
           'Con unas lascas de bacalao desalado al final se convierte en plato único.', 10, 36, ['stovetop'],
           [I('puerro', 1, 'unit', 'en rodajas'), I('patata', 1, 'unit', 'chascada'), I('zanahoria', 0.5, 'unit', 'en rodajas'), I('ajo', 0.5, 'unit'),
            I(CALDO_V, 300, 'ml'), I(AOVE, 1, 'tbsp'), SAL], diff='easy'),
        _r(g, 'Bacalao al pil-pil', 'Lomos de bacalao confitados en AOVE con ajo y guindilla, ligados con su propia gelatina.',
           [('Confita los ajos laminados y la guindilla en el aceite a fuego suave hasta que doren. Retíralos.', 6),
            ('Deja templar el aceite y pon el bacalao con la piel hacia arriba. Cocina a fuego muy bajo 8 minutos, sin que fría.', 8),
            ('Saca el bacalao y mueve la cazuela en círculos (o usa un colador) hasta que el aceite y la gelatina liguen en salsa.', 8),
            ('Vuelve a poner el bacalao, nápalo con el pil-pil y decora con los ajos.', 2)],
           'La piel del bacalao es la que suelta la gelatina: no la quites. ' + DESALAR, 10, 24, ['stovetop'],
           [I(BAC, 170, 'g', 'en lomos con piel'), I('ajo', 2, 'unit', 'laminado'), I('guindilla-seca', 0.25, 'unit'), I(AOVE, 2, 'tbsp')],
           diff='hard'),
    ]


def la_rioja():
    g = 'la-rioja'
    return [
        _r(g, 'Caparrones', 'Alubias rojas de Anguiano guisadas con verduras y chorizo.',
           [('Pon los caparrones remojados en agua fría con la cebolla, el pimiento y el ajo. Lleva a ebullición.', 15),
            ('Cuece a fuego suave 1 hora y media, asustando con agua fría dos veces.', 90),
            ('Añade el chorizo en rodajas y el pimentón y cuece 20 minutos más. Deja reposar.', 25)],
           'Se acompañan con guindillas verdes en vinagre. ' + EMB, 10, 130, ['stovetop'],
           [I('alubias-rojas-secas', 80), I('cebolla', 0.25, 'unit', 'picada'), I('pimiento-verde', 0.25, 'unit', 'picado'), I('ajo', 1, 'unit'),
            I('chorizo-curado', 25), I('pimenton-dulce', 0.25, 'tsp'), I(AOVE, 0.5, 'tbsp'), SAL], meals=L),
        _r(g, 'Bacalao a la riojana', 'Bacalao en salsa de tomate y pimiento choricero con pimientos del piquillo.',
           [('Pocha la cebolla y el ajo en el aceite 12 minutos.', 12),
            ('Añade la carne del pimiento choricero hidratado y el tomate y cuece 15 minutos. Tritura si quieres una salsa fina.', 15),
            ('Pon el bacalao en la salsa con la piel hacia arriba y los pimientos del piquillo y cuece 8 minutos a fuego suave.', 8)],
           DESALAR, 15, 35, ['stovetop'],
           [I(BAC, 160), CEB, AJO, I('pimiento-choricero-seco', 1, 'unit'), I('tomate-triturado-natural', 120), I('pimientos-del-piquillo', 1, 'unit'),
            I(AOVE, 1, 'tbsp'), SAL]),
        _r(g, 'Pochas a la riojana', 'Alubias blancas frescas guisadas con verduras de la huerta y un poco de chorizo.',
           [('Pon las pochas en agua fría con la cebolla, el pimiento, el tomate, el ajo y el aceite.', 5),
            ('Cuece a fuego suave 40 minutos, añadiendo agua fría si hace falta.', 40),
            ('Saca las verduras, tritúralas y devuélvelas a la olla con el chorizo. Cuece 10 minutos.', 12)],
           'Las pochas frescas no necesitan remojo; en invierno puedes usarlas congeladas. ' + EMB, 10, 52, ['stovetop', 'blender'],
           [I('pochas-frescas', 150), I('cebolla', 0.25, 'unit'), I('pimiento-verde', 0.5, 'unit'), I('tomate', 0.5, 'unit'), I('ajo', 1, 'unit'),
            I('chorizo-curado', 15, 'g', None, True), I(AOVE, 1, 'tbsp'), SAL], meals=L),
    ]


def all_regional():
    return (andalucia() + aragon() + asturias() + baleares() + canarias() + cantabria() + castilla_la_mancha()
            + castilla_y_leon() + cataluna() + valencia() + extremadura() + galicia() + madrid() + murcia()
            + navarra() + pais_vasco() + la_rioja())
