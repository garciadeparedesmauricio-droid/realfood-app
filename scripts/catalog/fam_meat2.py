"""Lote 8: las carnes que faltaban en el catálogo.

Pollo con hueso, conejo, cortes de cerdo ibérico, pato, codorniz y pintada,
caza, vísceras, ternera picada y embutidos (chorizo, morcilla y lacón, que
salen en amarillo en el semáforo). Cantidades por ración, escaladas con
kit.scale. Reutiliza los ayudantes de fam_meat.
"""
from fam_meat import AJO, CALDO, CEB, LAUREL, PEREJIL, PIM, ROMERO, SAL, _r, guiso
from kit import AOVE, I

L = '{lunch}'
LD = '{lunch,dinner}'
TOM = I('tomillo-seco', 0.25, 'tsp')
EMB = ('Los embutidos son procesados (amarillo en el semáforo): úsalos como condimento, '
       'en poca cantidad, y elige los de pocos ingredientes, sin azúcares ni almidones añadidos.')
VISC = 'Las vísceras son muy nutritivas (hierro, B12, vitamina A), pero tómalas como mucho una vez por semana.'


def pollo():
    o, F = [], 'pollo'
    P, M, A = 'pollo-entero-troceado', 'muslos-de-pollo', 'alitas-de-pollo'
    o.append(_r('Pollo asado entero con limón y romero', 'El pollo asado de toda la vida, dorado y jugoso, con patatas.',
                [('Precalienta el horno a 190 °C. Seca bien el pollo, úntalo con aceite, ajo machacado, romero, sal y pimienta y mete medio limón dentro.', 10),
                 ('Ponlo en una fuente sobre las patatas y la cebolla en rodajas, con medio vaso de agua.', 5),
                 ('Asa 1 hora y cuarto, regándolo con su jugo cada 20 minutos, hasta que el muslo suelte un jugo transparente.', 75),
                 ('Reposa 10 minutos antes de trinchar.', 10)],
                'Sécalo con papel de cocina y déjalo destapado en la nevera unas horas: la piel queda mucho más crujiente.', 15, 85, ['oven'],
                [I(P, 250), I('patata', 1, 'unit', 'en rodajas'), I('cebolla', 0.5, 'unit', 'en rodajas'), I('limon', 0.25, 'unit'),
                 I('ajo', 1, 'unit', 'machacado'), ROMERO, I(AOVE, 1, 'tbsp'), SAL, PIM], family=F))
    o.append(guiso(I(P, 220), ' y el pimiento verde',
                   ('Añade el tomate triturado y el pimentón y sofríe 5 minutos.', 5),
                   [I('pimiento-verde', 0.5, 'unit', 'picado'), I('tomate-triturado-natural', 60), I('pimenton-dulce', 0.25, 'tsp')], 35,
                   'Pollo guisado con verduras', 'Guiso casero de pollo con hueso, tierno y con mucha salsa.',
                   'El hueso da sabor y gelatina al guiso: no hace falta pastilla de caldo.', family=F))
    o.append(_r('Pollo al ajillo', 'Pollo troceado frito despacio con muchos ajos y un toque de vinagre.',
                [('Salpimienta el pollo en trozos pequeños y dóralo en el aceite a fuego medio 15 minutos.', 15),
                 ('Añade los ajos con piel ligeramente aplastados, el laurel y la guindilla y cocina tapado 15 minutos.', 15),
                 ('Destapa, añade el vinagre de Jerez y medio vaso de agua y reduce 5 minutos. Termina con perejil.', 6)],
                'Pide que te trocen el pollo pequeño, a lo "ajillo": se hace por igual y queda más jugoso.', 10, 36, ['stovetop'],
                [I(P, 220), I('ajo', 3, 'unit', 'con piel'), LAUREL, I('guindilla-seca', 0.25, 'unit', None, True), I('vinagre-de-jerez', 0.5, 'tbsp'),
                 I(AOVE, 1.5, 'tbsp'), PEREJIL, SAL, PIM], family=F))
    o.append(_r('Pollo en pepitoria', 'Pollo guisado en salsa de almendra, azafrán y yema de huevo cocido.',
                [('Dora las almendras y los ajos en el aceite y reserva. En el mismo aceite, sella el pollo salpimentado.', 12),
                 ('Añade la cebolla picada y pocha 10 minutos. Agrega el caldo y el laurel y cuece tapado 30 minutos.', 40),
                 ('Machaca las almendras, los ajos, el azafrán y las yemas cocidas con un poco de caldo y añádelo. Cuece 5 minutos.', 6),
                 ('Sirve con las claras cocidas picadas por encima.', 1)],
                'La salsa se liga con la almendra y la yema: sin harina ni pan frito.', 15, 60, ['stovetop'],
                [I(P, 220), I('almendras-naturales', 12), I('ajo', 1, 'unit'), CEB, I('azafran', 1, 'pinch'), I(CALDO, 180, 'ml'), LAUREL,
                 I('huevo', 0.5, 'unit', 'cocido'), I(AOVE, 1, 'tbsp'), SAL, PIM], family=F))
    o.append(_r('Muslos de pollo al horno con patatas y pimientos', 'Bandeja de horno con muslos dorados, patata y pimiento.',
                [('Precalienta el horno a 200 °C. Corta las patatas en gajos y los pimientos y la cebolla en tiras.', 10),
                 ('Alíñalo todo con aceite, ajo, pimentón, tomillo y sal y coloca los muslos encima con la piel hacia arriba.', 5),
                 ('Hornea 45 minutos, hasta que la piel esté crujiente.', 45)],
                'Haz dos cortes en cada muslo: se hace por dentro a la vez que se dora por fuera.', 15, 45, ['oven'],
                [I(M, 180), I('patata', 1, 'unit', 'en gajos'), I('pimiento-rojo', 0.5, 'unit', 'en tiras'), I('cebolla', 0.5, 'unit', 'en tiras'),
                 I('ajo', 1, 'unit', 'picado'), I('pimenton-dulce', 0.5, 'tsp'), TOM, I(AOVE, 1, 'tbsp'), SAL], diff='easy', family=F))
    o.append(_r('Muslos de pollo en freidora de aire con especias', 'Muslos crujientes en la airfryer con pimentón y ajo.',
                [('Mezcla el aceite con el pimentón, el ajo en polvo, el orégano, el comino y la sal y unta los muslos.', 5),
                 ('Cocina en la airfryer a 190 °C 22 minutos, dándoles la vuelta a mitad.', 22),
                 ('Sirve con una ensalada verde aliñada.', 3)],
                'Pon los muslos con la piel hacia abajo primero y termina con la piel hacia arriba.', 5, 22, ['airfryer'],
                [I(M, 180), I('pimenton-dulce', 0.5, 'tsp'), I('ajo-en-polvo', 0.25, 'tsp'), I('oregano-seco', 0.25, 'tsp'),
                 I('comino-molido', 0.25, 'tsp'), I(AOVE, 0.5, 'tbsp'), I('hojas-de-lechuga-variada', 50), SAL], serv=2, diff='easy', family=F))
    o.append(_r('Muslos de pollo al limón y tomillo', 'Muslos asados con limón, ajo y tomillo, con su salsa.',
                [('Marina los muslos con zumo y ralladura de limón, ajo, tomillo, aceite y sal 30 minutos.', 30),
                 ('Ponlos en una fuente con rodajas de limón y la marinada y hornea a 200 °C 40 minutos.', 40),
                 ('Sirve con judías verdes al vapor y la salsa del fondo.', 8)],
                'Si te sobra salsa, mézclala con arroz integral: está buenísima.', 10, 45, ['oven'],
                [I(M, 180), I('limon', 0.5, 'unit'), I('ajo', 1, 'unit', 'machacado'), TOM, I('judias-verdes', 100), I(AOVE, 1, 'tbsp'), SAL, PIM],
                diff='easy', family=F))
    o.append(_r('Alitas de pollo al horno con pimentón', 'Alitas crujientes al horno, sin freír, con pimentón de la Vera.',
                [('Seca bien las alitas y alíñalas con aceite, pimentón de la Vera, ajo en polvo y sal.', 5),
                 ('Ponlas sobre una rejilla y hornea a 220 °C 40 minutos, dándoles la vuelta a mitad.', 40),
                 ('Sirve con palitos de zanahoria y apio y yogur con limón para mojar.', 5)],
                'La rejilla deja que el aire circule: quedan crujientes por todos lados.', 10, 40, ['oven'],
                [I(A, 200), I('pimenton-de-la-vera-picante', 0.25, 'tsp'), I('pimenton-dulce', 0.25, 'tsp'), I('ajo-en-polvo', 0.25, 'tsp'),
                 I('zanahoria', 0.5, 'unit', 'en palitos'), I('apio', 0.5, 'unit', 'en palitos'), I('yogur-natural-sin-azucar', 40),
                 I('zumo-de-limon', 0.5, 'tsp'), I(AOVE, 0.5, 'tbsp'), SAL], diff='easy', meals='{lunch,dinner,snack}', family=F))
    o.append(_r('Alitas de pollo en freidora de aire con limón y ajo', 'Alitas doradas en la airfryer con ajo, limón y perejil.',
                [('Alíña las alitas con aceite, sal y pimienta.', 3),
                 ('Cocina en la airfryer a 200 °C 20 minutos, agitando a mitad.', 20),
                 ('Mezcla el ajo picado, el perejil, el zumo de limón y una cucharadita de aceite y saltea las alitas en esa salsa.', 2)],
                'No amontones las alitas: hazlas en dos tandas si hace falta.', 5, 22, ['airfryer'],
                [I(A, 200), I('ajo', 1, 'unit', 'picado'), PEREJIL, I('zumo-de-limon', 0.5, 'tbsp'), I(AOVE, 0.5, 'tbsp'), SAL, PIM],
                serv=2, diff='easy', meals='{lunch,dinner,snack}', family=F))
    o.append(_r('Arroz con pollo y verduras', 'Arroz de cazuela con pollo troceado, judías verdes y pimiento.',
                [('Dora el pollo salpimentado en el aceite 10 minutos.', 10),
                 ('Añade la cebolla, el pimiento y las judías y sofríe 8 minutos. Agrega el tomate, el pimentón y el azafrán.', 10),
                 ('Incorpora el arroz, rehoga 1 minuto y añade el caldo caliente (3 veces su volumen). Cuece 18 minutos sin remover.', 19),
                 ('Reposa 5 minutos tapado con un paño.', 5)],
                'Con contramuslo también queda muy jugoso.', 15, 44, ['stovetop'],
                [I(P, 150), I('arroz-redondo', 75), I('cebolla', 0.25, 'unit', 'picada'), I('pimiento-rojo', 0.25, 'unit', 'picado'),
                 I('judias-verdes', 50, 'g', 'en trozos'), I('tomate-triturado-natural', 40), I('pimenton-dulce', 0.5, 'tsp'), I('azafran', 1, 'pinch'),
                 I(CALDO, 240, 'ml'), I(AOVE, 1, 'tbsp'), SAL], meals=L, family=F))
    o.append(_r('Pollo al chilindrón', 'Pollo guisado con pimientos rojos y tomate, receta aragonesa.',
                [('Dora el pollo salpimentado en el aceite y reserva.', 10),
                 ('Pocha la cebolla, el ajo y los pimientos en tiras 15 minutos. Añade el pimentón y el tomate.', 17),
                 ('Vuelve a poner el pollo y cuece tapado 30 minutos.', 30)],
                'Está aún más rico de un día para otro.', 15, 57, ['stovetop'],
                [I(P, 220), I('pimiento-rojo', 1, 'unit', 'en tiras'), CEB, AJO, I('pimenton-dulce', 0.5, 'tsp'), I('tomate-triturado-natural', 80),
                 I(AOVE, 1, 'tbsp'), SAL, PIM], family=F))
    o.append(_r('Sopa de pollo con fideos integrales', 'Caldo casero de pollo con verduras y fideos integrales.',
                [('Pon el pollo con la cebolla, la zanahoria, el puerro, el apio y el laurel en agua fría. Lleva a ebullición y espuma.', 15),
                 ('Cuece a fuego suave 1 hora. Cuela, desmiga el pollo y corta las verduras.', 65),
                 ('Cuece los fideos en el caldo 6 minutos y añade el pollo y las verduras.', 7)],
                'Haz el doble de caldo y congélalo en botes: base para guisos y arroces.', 15, 87, ['stovetop'],
                [I(P, 150), I('cebolla', 0.25, 'unit'), I('zanahoria', 0.5, 'unit'), I('puerro', 0.25, 'unit'), I('apio', 0.25, 'unit'), LAUREL,
                 I('pasta-integral', 25), SAL], diff='easy', family=F))
    return o


def conejo():
    o, F, C = [], 'conejo', 'conejo-troceado'
    o.append(_r('Conejo al ajillo', 'El clásico de tapa: conejo frito con ajos, tomillo y un toque de vinagre.',
                [('Salpimienta el conejo y dóralo en el aceite a fuego medio 15 minutos.', 15),
                 ('Añade los ajos con piel, el tomillo y el laurel, tapa y cocina 15 minutos.', 15),
                 ('Riega con el vinagre de Jerez y medio vaso de agua y deja reducir 5 minutos. Termina con perejil.', 6)],
                'El conejo es muy magro: no lo cocines de más o quedará seco.', 10, 36, ['stovetop'],
                [I(C, 200), I('ajo', 3, 'unit', 'con piel'), TOM, LAUREL, I('vinagre-de-jerez', 0.5, 'tbsp'), I(AOVE, 1.5, 'tbsp'), PEREJIL, SAL, PIM],
                family=F))
    o.append(_r('Conejo al salmorejo canario', 'Conejo marinado en mojo de ajo, pimentón y comino, con papas.',
                [('Machaca el ajo con el pimentón, el comino, el tomillo, el orégano, el vinagre y la sal. Marina el conejo con esta mezcla toda la noche.', 15),
                 ('Escurre el conejo, dóralo en el aceite y añade la marinada con medio vaso de agua. Cuece tapado 30 minutos.', 40),
                 ('Sirve con patatas nuevas cocidas con piel.', 5)],
                'Cuanto más tiempo marine, más sabor coge: mínimo 4 horas.', 20, 45, ['stovetop'],
                [I(C, 200), I('ajo', 1.5, 'unit'), I('pimenton-dulce', 0.5, 'tsp'), I('comino-molido', 0.25, 'tsp'), TOM, I('oregano-seco', 0.25, 'tsp'),
                 I('vinagre-de-jerez', 1, 'tbsp'), I('patata-nueva', 150), I(AOVE, 1, 'tbsp'), SAL], family=F))
    o.append(guiso(I(C, 200), ' y el pimiento rojo',
                   ('Añade las setas troceadas y saltéalas 5 minutos.', 5),
                   [I('pimiento-rojo', 0.25, 'unit', 'picado'), I('setas-variadas', 100, 'g', 'troceadas'), TOM], 35,
                   'Conejo guisado con setas', 'Guiso de monte con conejo y setas de temporada.',
                   'Con níscalos en otoño queda espectacular.', family=F))
    o.append(_r('Conejo al horno con hierbas y patatas', 'Conejo asado con romero, tomillo y patatas panaderas.',
                [('Precalienta el horno a 190 °C. Pon las patatas y la cebolla en rodajas en una fuente con aceite y sal.', 10),
                 ('Coloca el conejo untado con ajo, romero, tomillo, aceite y sal encima y añade medio vaso de agua.', 5),
                 ('Hornea 45 minutos dándole la vuelta a mitad y regando con su jugo.', 45)],
                'Riega el conejo cada 15 minutos con el jugo para que no se seque.', 15, 45, ['oven'],
                [I(C, 200), I('patata', 1, 'unit', 'en rodajas'), I('cebolla', 0.5, 'unit', 'en rodajas'), I('ajo', 1, 'unit', 'machacado'), ROMERO, TOM,
                 I(AOVE, 1, 'tbsp'), SAL, PIM], family=F))
    o.append(_r('Arroz con conejo y verduras', 'Arroz seco de paella con conejo, judía verde y garrofón.',
                [('Dora el conejo troceado pequeño con sal en el aceite 12 minutos.', 12),
                 ('Añade las judías verdes y sofríe 5 minutos. Agrega el tomate y el pimentón.', 6),
                 ('Incorpora el caldo con el azafrán y cuece 15 minutos. Añade el arroz y las alubias y cuece 18 minutos sin remover.', 33),
                 ('Reposa 5 minutos antes de servir.', 5)],
                'Si te gusta el socarrat, sube el fuego el último minuto hasta que huela a tostado.', 15, 55, ['stovetop'],
                [I(C, 130), I('arroz-redondo', 75), I('judias-verdes', 60, 'g', 'en trozos'), I('alubias-blancas-cocidas-en-bote', 40, 'g', 'escurridas'),
                 I('tomate-triturado-natural', 40), I('pimenton-dulce', 0.5, 'tsp'), I('azafran', 1, 'pinch'), ROMERO, I(CALDO, 300, 'ml'),
                 I(AOVE, 1, 'tbsp'), SAL], meals=L, family=F))
    o.append(guiso(I(C, 200), ' y la zanahoria',
                   ('Añade el pimentón y el tomate y sofríe 5 minutos.', 5),
                   [I('zanahoria', 1, 'unit', 'en rodajas'), I('pimenton-dulce', 0.5, 'tsp'), I('tomate-triturado-natural', 60), I('patata', 0.75, 'unit', 'cascada')], 35,
                   'Conejo guisado con patatas', 'Guiso de cuchara de conejo con patatas y zanahoria.',
                   'Añade las patatas a mitad de cocción para que no se deshagan.', liquid=280, family=F))
    o.append(_r('Conejo en salsa de almendras', 'Conejo guisado en salsa de almendra, ajo y azafrán.',
                [('Dora las almendras y el ajo y reserva. Sella el conejo en el mismo aceite.', 12),
                 ('Añade la cebolla y pocha 10 minutos. Agrega el caldo y cuece tapado 25 minutos.', 35),
                 ('Machaca las almendras, el ajo y el azafrán con un poco de caldo, añádelo y cuece 5 minutos más.', 6)],
                'Sirve con arroz integral blanco para aprovechar la salsa.', 15, 53, ['stovetop'],
                [I(C, 200), I('almendras-naturales', 12), I('ajo', 1, 'unit'), CEB, I('azafran', 1, 'pinch'), I(CALDO, 180, 'ml'), I(AOVE, 1, 'tbsp'), SAL, PIM],
                family=F))
    o.append(_r('Conejo a la mostaza', 'Conejo en cazuela con salsa de mostaza y yogur.',
                [('Dora el conejo salpimentado en el aceite y reserva.', 12),
                 ('Pocha la chalota picada 5 minutos, añade el caldo y la mostaza y vuelve a poner el conejo. Cuece tapado 30 minutos.', 35),
                 ('Fuera del fuego, añade el yogur griego y el tomillo y remueve.', 2)],
                'Usa mostaza de Dijon sin azúcar añadido; la salsa se liga con el yogur, sin nata.', 10, 47, ['stovetop'],
                [I(C, 200), I('chalota', 0.5, 'unit', 'picada'), I('mostaza', 1, 'tbsp'), I(CALDO, 120, 'ml'), I('yogur-griego-natural', 40), TOM,
                 I(AOVE, 1, 'tbsp'), SAL, PIM], family=F))
    return o


def cerdo():
    o, F = [], 'cerdo'
    o.append(_r('Costillas de cerdo al horno con romero', 'Costillas asadas lentamente con ajo, romero y pimentón, sin salsas industriales.',
                [('Unta las costillas con ajo machacado, romero, pimentón, aceite, sal y pimienta.', 5),
                 ('Envuélvelas en papel de horno y hornea a 160 °C 1 hora y media.', 90),
                 ('Abre el papel y sube a 220 °C 15 minutos para dorarlas. Sirve con ensalada de col.', 20)],
                'El papel mantiene el jugo durante la cocción lenta: luego solo hay que dorarlas.', 10, 105, ['oven'],
                [I('costillas-de-cerdo', 200), I('ajo', 1, 'unit', 'machacado'), ROMERO, I('pimenton-dulce', 0.5, 'tsp'), I('repollo', 80, 'g', 'en juliana'),
                 I('zanahoria', 0.25, 'unit', 'rallada'), I('vinagre-de-manzana', 0.5, 'tbsp'), I(AOVE, 1, 'tbsp'), SAL, PIM], family=F))
    o.append(_r('Costillas de cerdo en freidora de aire', 'Costillas tiernas y doradas en la airfryer con especias.',
                [('Unta las costillas con aceite, pimentón de la Vera, ajo en polvo, comino y sal.', 5),
                 ('Cocina en la airfryer a 180 °C 25 minutos, dando la vuelta a mitad.', 25),
                 ('Sube a 200 °C 5 minutos más para que se doren.', 5)],
                'Para que queden más tiernas, cuécelas antes 20 minutos en agua con laurel.', 5, 30, ['airfryer'],
                [I('costillas-de-cerdo', 200), I('pimenton-de-la-vera-picante', 0.25, 'tsp'), I('pimenton-dulce', 0.25, 'tsp'), I('ajo-en-polvo', 0.25, 'tsp'),
                 I('comino-molido', 0.25, 'tsp'), I(AOVE, 0.5, 'tbsp'), SAL], serv=2, diff='easy', family=F))
    o.append(_r('Presa ibérica a la plancha con pimientos de padrón', 'Presa jugosa a la plancha con pimientos verdes salteados.',
                [('Saltea los pimientos verdes en tiras en la mitad del aceite a fuego fuerte 6 minutos y sálalos.', 6),
                 ('Haz la presa entera en la plancha muy caliente 4 minutos por cada lado. Reposa 3 minutos.', 11),
                 ('Córtala en tiras y sirve con los pimientos y escamas de sal.', 2)],
                'La presa ibérica se puede comer al punto, rosada por dentro.', 5, 17, ['stovetop'],
                [I('presa-iberica', 150), I('pimiento-verde', 1, 'unit', 'en tiras'), I(AOVE, 1, 'tbsp'), SAL], serv=2, diff='easy', family=F))
    o.append(_r('Secreto ibérico con patatas al horno y ensalada', 'Secreto a la plancha con patatas asadas y ensalada de tomate.',
                [('Asa las patatas en gajos con aceite, romero y sal a 200 °C 30 minutos.', 32),
                 ('Haz el secreto en la plancha muy caliente 3 minutos por cada lado, sin aceite.', 6),
                 ('Sirve en tiras con las patatas y una ensalada de tomate y cebolla.', 4)],
                'El secreto tiene grasa infiltrada: no necesita aceite en la plancha.', 10, 35, ['oven', 'stovetop'],
                [I('secreto-iberico', 130), I('patata', 1, 'unit', 'en gajos'), I('tomate', 1, 'unit', 'en gajos'), I('cebolla-morada', 0.1, 'unit', 'en pluma'),
                 ROMERO, I(AOVE, 1, 'tbsp'), SAL], serv=2, diff='easy', family=F))
    o.append(_r('Secreto ibérico con mojo verde y papas', 'Secreto a la plancha con mojo verde de cilantro y patatas nuevas.',
                [('Cuece las patatas nuevas con piel en agua con mucha sal 20 minutos.', 22),
                 ('Tritura el cilantro, el ajo, el comino, el vinagre, el aceite y la sal para hacer el mojo.', 4),
                 ('Haz el secreto en la plancha 3 minutos por cada lado y sirve con las papas y el mojo.', 6)],
                'El mojo aguanta 3 días en la nevera tapado con un poco de aceite.', 10, 28, ['stovetop', 'blender'],
                [I('secreto-iberico', 130), I('patata-nueva', 150), I('cilantro-fresco', 1, 'tbsp'), I('ajo', 0.5, 'unit'), I('comino-molido', 0.25, 'tsp'),
                 I('vinagre-de-jerez', 0.5, 'tbsp'), I(AOVE, 1, 'tbsp'), SAL], serv=2, diff='easy', family=F))
    o.append(guiso(I('carrillada-de-cerdo', 180), ', la zanahoria y el puerro',
                   ('Añade el tomate y el tomillo y sofríe 5 minutos.', 5),
                   [I('zanahoria', 1, 'unit', 'en rodajas'), I('puerro', 0.25, 'unit', 'en rodajas'), I('tomate-triturado-natural', 50), TOM], 120,
                   'Carrilladas de cerdo ibérico estofadas', 'Carrilladas melosas que se deshacen en la boca.',
                   'Tritura parte de las verduras con el caldo al final: la salsa queda fina sin harina.', liquid=300, family=F))
    o.append(_r('Carrilladas de cerdo con puré de patata', 'Carrilladas guisadas sobre un puré de patata con aceite de oliva.',
                [('Sella las carrilladas y pocha la cebolla, la zanahoria y el ajo. Cubre con el caldo, el laurel y el tomillo y cuece tapado 2 horas.', 135),
                 ('Saca la carne y tritura la salsa.', 5),
                 ('Cuece las patatas 20 minutos, cháfalas con aceite de oliva, nuez moscada y sal y sirve con las carrilladas y la salsa.', 22)],
                'En olla exprés están listas en 35 minutos.', 20, 160, ['stovetop', 'blender'],
                [I('carrillada-de-cerdo', 180), I('patata', 1, 'unit'), CEB, I('zanahoria', 0.5, 'unit'), AJO, I(CALDO, 300, 'ml'), LAUREL, TOM,
                 I('nuez-moscada-molida', 1, 'pinch'), I(AOVE, 1.5, 'tbsp'), SAL, PIM], family=F))
    o.append(_r('Codillo de cerdo asado con chucrut casero', 'Codillo cocido y asado, con col fermentada rápida y mostaza.',
                [('Cuece el codillo en agua con laurel, cebolla y sal 2 horas a fuego suave.', 120),
                 ('Escúrrelo y ásalo a 220 °C 25 minutos hasta que la piel esté crujiente.', 25),
                 ('Mientras, saltea el repollo en juliana con el vinagre de manzana, el comino y la sal 10 minutos.', 10),
                 ('Sirve el codillo con el repollo y mostaza.', 2)],
                'Es un plato contundente: mejor para compartir entre varios con mucha verdura.', 15, 150, ['stovetop', 'oven'],
                [I('codillo-de-cerdo', 200), I('cebolla', 0.25, 'unit'), LAUREL, I('repollo', 150, 'g', 'en juliana'), I('vinagre-de-manzana', 1, 'tbsp'),
                 I('comino-molido', 0.25, 'tsp'), I('mostaza', 1, 'tsp'), SAL], family=F))
    o.append(_r('Presa ibérica con puré de calabaza', 'Presa a la plancha sobre un puré suave de calabaza asada.',
                [('Asa la calabaza en dados con un poco de aceite y sal a 200 °C 25 minutos y tritúrala con nuez moscada.', 30),
                 ('Haz la presa en la plancha 4 minutos por cada lado y déjala reposar.', 10),
                 ('Sirve en tiras sobre el puré con unas pipas de calabaza.', 2)],
                'El dulzor natural de la calabaza combina muy bien con el ibérico.', 10, 35, ['oven', 'stovetop', 'blender'],
                [I('presa-iberica', 150), I('calabaza', 200, 'g', 'en dados'), I('nuez-moscada-molida', 1, 'pinch'), I('pipas-de-calabaza', 5),
                 I(AOVE, 1, 'tbsp'), SAL], serv=2, diff='easy', family=F))
    o.append(guiso(I('costillas-de-cerdo', 160), ' y el pimiento verde',
                   ('Añade el pimentón y las patatas cascadas y rehoga 3 minutos.', 4),
                   [I('pimiento-verde', 0.5, 'unit', 'picado'), I('pimenton-dulce', 0.5, 'tsp'), I('patata', 1, 'unit', 'cascada')], 50,
                   'Costillas de cerdo guisadas con patatas', 'Guiso de cuchara de costilla con patatas y pimentón.',
                   'Desgrasa el caldo con una cuchara antes de añadir las patatas.', liquid=350, family=F))
    return o


def aves():
    o = []
    o.append(_r('Magret de pato con salsa de naranja', 'Magret a la plancha, rosado por dentro, con salsa natural de naranja.',
                [('Haz cortes en rombo en la grasa del magret sin llegar a la carne y salpimiéntalo.', 3),
                 ('Ponlo con la grasa hacia abajo en sartén fría y cocina a fuego medio 8 minutos, retirando la grasa. Dale la vuelta y haz 4 minutos más.', 12),
                 ('Reposa 5 minutos. En la sartén, reduce el zumo y la ralladura de naranja con el vinagre 4 minutos.', 5),
                 ('Corta el magret en lonchas y sírvelo con la salsa y canónigos.', 2)],
                'Guarda la grasa de pato en un bote: es estupenda para asar patatas.', 5, 20, ['stovetop'],
                [I('magret-de-pato', 150), I('naranja', 1, 'unit', 'zumo y ralladura'), I('vinagre-de-jerez', 0.5, 'tbsp'), I('canonigos', 30), SAL, PIM],
                serv=2, diff='medium', family='pato'))
    o.append(_r('Magret de pato con manzana asada', 'Magret en lonchas con manzana asada a la canela.',
                [('Asa la manzana en gajos con canela a 200 °C 20 minutos.', 20),
                 ('Haz el magret con la grasa hacia abajo 8 minutos a fuego medio, dale la vuelta y haz 4 minutos más.', 12),
                 ('Reposa 5 minutos, córtalo y sirve con la manzana.', 6)],
                'La manzana aporta el punto dulce sin azúcar añadido.', 5, 25, ['oven', 'stovetop'],
                [I('magret-de-pato', 150), I('manzana', 1, 'unit', 'en gajos'), I('canela-molida', 1, 'pinch'), SAL, PIM], serv=2, family='pato'))
    o.append(_r('Muslos de pato al horno con peras', 'Muslos de pato asados despacio con peras y tomillo.',
                [('Pincha la piel de los muslos y salpimiéntalos. Ásalos a 160 °C 1 hora y cuarto.', 80),
                 ('Retira la grasa, añade las peras en cuartos y el tomillo y sube a 200 °C 20 minutos.', 20),
                 ('Sirve con una ensalada de hojas verdes.', 3)],
                'La cocción lenta funde la grasa y deja la carne muy tierna.', 10, 100, ['oven'],
                [I('muslo-de-pato', 200), I('pera', 1, 'unit', 'en cuartos'), TOM, I('hojas-de-lechuga-variada', 40), SAL, PIM], family='pato'))
    o.append(_r('Arroz con pato y setas', 'Arroz meloso con muslo de pato desmigado y setas.',
                [('Dora los muslos de pato salpimentados en su grasa 10 minutos. Añade agua para cubrir y cuece 1 hora. Desmiga la carne y reserva el caldo.', 75),
                 ('Sofríe la cebolla y las setas 8 minutos, añade el arroz y rehoga 1 minuto.', 9),
                 ('Añade el caldo caliente poco a poco y cuece 18 minutos removiendo. Incorpora el pato desmigado.', 18)],
                'Desgrasa el caldo antes de usarlo: guarda la grasa para otras recetas.', 15, 100, ['stovetop'],
                [I('muslo-de-pato', 120), I('arroz-redondo', 75), I('setas-variadas', 80), I('cebolla', 0.25, 'unit', 'picada'), TOM, SAL], meals=L, family='pato'))
    o.append(_r('Ensalada de magret de pato con naranja y nueces', 'Lonchas de magret sobre canónigos con naranja y nueces.',
                [('Haz el magret con la grasa hacia abajo 8 minutos, dale la vuelta y haz 4 minutos más. Reposa y córtalo fino.', 17),
                 ('Monta los canónigos con los gajos de naranja y las nueces.', 4),
                 ('Pon el pato encima y aliña con aceite, vinagre de Jerez y sal.', 1)],
                'Prepara el aliño con el zumo que suelta la naranja al pelarla.', 10, 12, ['stovetop'],
                [I('magret-de-pato', 100), I('canonigos', 40), I('naranja', 0.5, 'unit', 'en gajos'), I('nueces', 10), I('vinagre-de-jerez', 0.5, 'tbsp'),
                 I(AOVE, 0.5, 'tbsp'), SAL], serv=2, diff='easy', family='pato'))
    o.append(_r('Codornices estofadas con verduras', 'Codornices guisadas con cebolla, zanahoria y laurel.',
                [('Salpimienta las codornices, átalas y dóralas en el aceite por todos lados.', 8),
                 ('Añade la cebolla, la zanahoria y el ajo y pocha 10 minutos.', 10),
                 ('Agrega el caldo, el laurel y el tomillo y cuece tapado 30 minutos.', 30)],
                'Calcula dos codornices por persona como plato principal.', 15, 48, ['stovetop'],
                [I('codorniz', 2, 'unit'), CEB, I('zanahoria', 1, 'unit', 'en rodajas'), AJO, I(CALDO, 150, 'ml'), LAUREL, TOM, I(AOVE, 1, 'tbsp'), SAL, PIM],
                family='codorniz'))
    o.append(_r('Codornices a la plancha con ajo y perejil', 'Codornices abiertas a la plancha con ajada de perejil.',
                [('Abre las codornices por la espalda y aplánalas. Salpimiéntalas.', 5),
                 ('Hazlas en la plancha caliente 5 minutos por cada lado, con la piel hacia abajo primero.', 10),
                 ('Riégalas con el ajo y el perejil picados mezclados con aceite y limón.', 2)],
                'Pide en la pollería que te las abran: ahorras tiempo.', 10, 10, ['stovetop'],
                [I('codorniz', 2, 'unit'), I('ajo', 1, 'unit', 'picado'), I('perejil-fresco', 1, 'tbsp', 'picado'), I('zumo-de-limon', 0.5, 'tbsp'),
                 I(AOVE, 1, 'tbsp'), SAL, PIM], serv=2, diff='easy', family='codorniz'))
    o.append(_r('Codornices en escabeche', 'Codornices en escabeche suave de vinagre, laurel y verduras.',
                [('Dora las codornices salpimentadas en el aceite y reserva.', 8),
                 ('En el mismo aceite, pocha la cebolla, la zanahoria y los ajos 8 minutos con el laurel, la pimienta y el tomillo.', 8),
                 ('Añade el vinagre y el agua, vuelve a poner las codornices y cuece tapado 25 minutos.', 25),
                 ('Deja enfriar en el escabeche: están mejor al día siguiente.', 5)],
                'Se conservan una semana en la nevera cubiertas por su escabeche.', 15, 41, ['stovetop'],
                [I('codorniz', 2, 'unit'), I('cebolla', 0.5, 'unit', 'en juliana'), I('zanahoria', 0.5, 'unit', 'en rodajas'), I('ajo', 2, 'unit'),
                 LAUREL, TOM, I('vinagre-de-jerez', 2, 'tbsp'), I(AOVE, 2, 'tbsp'), SAL, PIM], family='codorniz'))
    o.append(_r('Pintada asada con uvas', 'Pintada al horno con uvas y tomillo, jugosa y aromática.',
                [('Precalienta el horno a 190 °C. Unta la pintada con aceite, tomillo, sal y pimienta.', 5),
                 ('Ásala en una fuente con la chalota y medio vaso de caldo 40 minutos.', 40),
                 ('Añade las uvas y asa 15 minutos más, regando con el jugo.', 15)],
                'La pintada es más sabrosa que el pollo y casi igual de magra.', 10, 55, ['oven'],
                [I('pintada-troceada', 220), I('uvas', 80), I('chalota', 1, 'unit', 'en cuartos'), TOM, I(CALDO, 60, 'ml'), I(AOVE, 1, 'tbsp'), SAL, PIM],
                family='pintada'))
    o.append(guiso(I('pintada-troceada', 220), '',
                   ('Añade las setas y las castañas peladas y rehoga 5 minutos.', 5),
                   [I('setas-variadas', 80), I('castanas', 40, 'g', 'peladas'), TOM], 40,
                   'Pintada guisada con castañas y setas', 'Guiso otoñal de pintada con castañas y setas.',
                   'Las castañas espesan la salsa de forma natural.', family='pintada'))
    return o


def caza():
    o, F = [], 'caza'
    o.append(guiso(I('carne-de-ciervo', 170), ', la zanahoria y el apio',
                   ('Añade el tomate, el tomillo y el romero y sofríe 5 minutos.', 5),
                   [I('zanahoria', 1, 'unit', 'en rodajas'), I('apio', 0.25, 'unit', 'picado'), I('tomate-triturado-natural', 50), TOM, ROMERO], 90,
                   'Estofado de ciervo con verduras', 'Guiso de caza con verduras de raíz y hierbas del monte.',
                   'El ciervo es muy magro y rico en hierro: una carne de caza muy saludable.', liquid=300, family=F))
    o.append(_r('Solomillo de ciervo con puré de castañas', 'Medallones de ciervo a la plancha sobre puré de castañas.',
                [('Cuece las castañas peladas en el caldo 20 minutos y tritúralas con un poco de aceite y sal.', 22),
                 ('Haz los medallones de ciervo en la plancha muy caliente 2 minutos por cada lado.', 5),
                 ('Sirve sobre el puré con unas hojas de tomillo.', 2)],
                'El ciervo se seca si se pasa: mejor poco hecho.', 10, 27, ['stovetop', 'blender'],
                [I('carne-de-ciervo', 140), I('castanas', 100, 'g', 'peladas'), I(CALDO, 100, 'ml'), TOM, I(AOVE, 1, 'tbsp'), SAL, PIM], serv=2, family=F))
    o.append(_r('Albóndigas de ciervo en salsa de setas', 'Albóndigas de caza en salsa de setas y tomillo.',
                [('Mezcla la carne de ciervo picada con la cebolla rallada, el ajo, el perejil, el huevo y la sal. Forma albóndigas.', 12),
                 ('Dóralas en el aceite y reserva. Saltea las setas en la misma cazuela 5 minutos.', 12),
                 ('Añade el caldo y el tomillo, vuelve a poner las albóndigas y cuece 20 minutos.', 20)],
                'Pide en la carnicería que te piquen el ciervo con un poco de panceta ibérica si te gustan más jugosas.', 20, 32, ['stovetop'],
                [I('carne-de-ciervo', 130, 'g', 'picada'), I('cebolla', 0.25, 'unit', 'rallada'), I('ajo', 0.5, 'unit', 'picado'), PEREJIL, I('huevo', 0.25, 'unit'),
                 I('setas-variadas', 100), I(CALDO, 150, 'ml'), TOM, I(AOVE, 1, 'tbsp'), SAL], family=F))
    o.append(guiso(I('carne-de-jabali', 170), ', la zanahoria y el pimiento rojo',
                   ('Añade el tomate, el laurel y el romero y sofríe 5 minutos.', 5),
                   [I('zanahoria', 1, 'unit', 'en rodajas'), I('pimiento-rojo', 0.5, 'unit', 'picado'), I('tomate-triturado-natural', 60), ROMERO], 120,
                   'Jabalí estofado', 'Guiso tradicional de jabalí, cocinado despacio con verduras y hierbas.',
                   'Marina la carne la víspera con vinagre, laurel y verduras: se suaviza su sabor fuerte.', liquid=350, family=F))
    o.append(guiso(I('carne-de-jabali', 150), '',
                   ('Añade las setas y las castañas peladas y rehoga 5 minutos.', 5),
                   [I('setas-variadas', 100), I('castanas', 50, 'g', 'peladas'), TOM], 110,
                   'Jabalí con castañas y setas', 'Jabalí guisado con castañas y setas, sabor de otoño.',
                   'Las castañas se pueden comprar ya peladas y cocidas: añádelas los últimos 20 minutos.', family=F))
    o.append(_r('Perdiz estofada a la toledana', 'Perdices guisadas con cebolla, ajo, laurel y un toque de vinagre.',
                [('Salpimienta las perdices, átalas y dóralas en el aceite.', 10),
                 ('Añade las cebollitas, los ajos enteros, el laurel, el tomillo y la pimienta y rehoga 5 minutos.', 5),
                 ('Agrega el vinagre y el caldo y cuece tapado a fuego suave 50 minutos, hasta que estén tiernas.', 50)],
                'Media perdiz por persona como primer plato o una entera como principal.', 15, 65, ['stovetop'],
                [I('perdiz', 1, 'unit'), I('cebolla', 0.5, 'unit', 'en cuartos'), I('ajo', 2, 'unit'), LAUREL, TOM, I('vinagre-de-jerez', 1, 'tbsp'),
                 I(CALDO, 150, 'ml'), I(AOVE, 1, 'tbsp'), SAL, PIM], family=F))
    o.append(_r('Perdiz en escabeche', 'Perdiz en escabeche casero de vinagre y especias, se sirve templada o fría.',
                [('Dora las perdices salpimentadas en el aceite.', 10),
                 ('Añade la zanahoria, la cebolla, los ajos, el laurel y el tomillo y pocha 8 minutos.', 8),
                 ('Agrega el vinagre y el agua y cuece tapado 50 minutos. Deja enfriar en su escabeche.', 55)],
                'Desmigada sobre una ensalada de hojas verdes es un primero estupendo.', 15, 70, ['stovetop'],
                [I('perdiz', 1, 'unit'), I('zanahoria', 0.5, 'unit', 'en rodajas'), I('cebolla', 0.5, 'unit', 'en juliana'), I('ajo', 2, 'unit'), LAUREL, TOM,
                 I('vinagre-de-jerez', 2, 'tbsp'), I(AOVE, 2, 'tbsp'), SAL, PIM], family=F))
    o.append(_r('Arroz con perdiz', 'Arroz meloso de caza con perdiz desmigada y setas.',
                [('Dora la perdiz troceada en el aceite. Añade la cebolla y el ajo y pocha 8 minutos.', 15),
                 ('Cubre con el caldo y cuece 40 minutos. Saca la perdiz, desmígala y vuelve a ponerla.', 45),
                 ('Añade las setas y el arroz y cuece 18 minutos removiendo de vez en cuando.', 18)],
                'Las perdices congeladas sirven igual de bien para este arroz.', 15, 78, ['stovetop'],
                [I('perdiz', 0.5, 'unit'), I('arroz-redondo', 75), I('setas-variadas', 60), I('cebolla', 0.25, 'unit', 'picada'), AJO, I(CALDO, 400, 'ml'),
                 TOM, I(AOVE, 1, 'tbsp'), SAL], meals=L, family=F))
    o.append(_r('Faisán asado con manzana', 'Faisán al horno con manzana, cebolla y tomillo.',
                [('Precalienta el horno a 190 °C. Salpimienta el faisán y úntalo con aceite y tomillo.', 5),
                 ('Ponlo en una fuente con la manzana y la cebolla en cuartos y medio vaso de caldo.', 5),
                 ('Asa 50 minutos, regando con el jugo cada 15 minutos. Reposa 10 minutos.', 60)],
                'Cubre la pechuga con papel de horno los primeros 30 minutos para que no se seque.', 10, 60, ['oven'],
                [I('faisan', 220), I('manzana', 0.5, 'unit', 'en cuartos'), I('cebolla', 0.5, 'unit', 'en cuartos'), TOM, I(CALDO, 60, 'ml'),
                 I(AOVE, 1, 'tbsp'), SAL, PIM], family=F))
    o.append(guiso(I('faisan', 200), ' y la zanahoria',
                   ('Añade las setas y rehoga 5 minutos.', 5),
                   [I('zanahoria', 1, 'unit', 'en rodajas'), I('setas-variadas', 80)], 45,
                   'Faisán guisado con setas', 'Guiso de faisán con setas y verduras.',
                   'Queda muy bien acompañado de puré de castañas o de patata.', family=F))
    return o


def visceras():
    o, F = [], 'visceras'
    o.append(_r('Hígado de ternera encebollado', 'Filetes de hígado a la plancha con cebolla pochada.',
                [('Pocha la cebolla en juliana en la mitad del aceite a fuego suave 20 minutos, hasta que esté dorada.', 20),
                 ('Haz el hígado en la plancha muy caliente 1 minuto y medio por cada lado.', 3),
                 ('Sálalo al final y sírvelo con la cebolla por encima y perejil.', 1)],
                'Sala el hígado al final: si lo salas antes, se endurece. ' + VISC, 5, 24, ['stovetop'],
                [I('higado-de-ternera', 130), I('cebolla', 1, 'unit', 'en juliana'), I(AOVE, 1, 'tbsp'), PEREJIL, SAL, PIM], serv=2, diff='easy', family=F))
    o.append(_r('Hígado de ternera con pimientos y tomate', 'Hígado salteado con pimientos rojos y verdes y tomate.',
                [('Sofríe la cebolla, el ajo y los pimientos en tiras 12 minutos. Añade el tomate y cocina 5 minutos.', 17),
                 ('Corta el hígado en tiras y saltéalo a fuego fuerte 2 minutos en otra sartén.', 3),
                 ('Mézclalo con el sofrito y sala al final.', 1)],
                VISC, 10, 21, ['stovetop'],
                [I('higado-de-ternera', 120, 'g', 'en tiras'), I('pimiento-rojo', 0.5, 'unit', 'en tiras'), I('pimiento-verde', 0.5, 'unit', 'en tiras'),
                 I('cebolla', 0.25, 'unit', 'en juliana'), AJO, I('tomate-triturado-natural', 60), I(AOVE, 1, 'tbsp'), SAL], serv=2, diff='easy', family=F))
    o.append(_r('Higaditos de pollo al ajillo', 'Hígados de pollo salteados con ajo, guindilla y perejil.',
                [('Limpia los higaditos y sécalos.', 5),
                 ('Dora el ajo laminado y la guindilla en el aceite y añade los higaditos. Saltea a fuego fuerte 4 minutos.', 6),
                 ('Añade un chorrito de vinagre de Jerez, sala y termina con perejil.', 1)],
                VISC, 8, 7, ['stovetop'],
                [I('higados-de-pollo', 130), I('ajo', 1.5, 'unit', 'laminado'), I('guindilla-seca', 0.25, 'unit', None, True), I('vinagre-de-jerez', 0.5, 'tbsp'),
                 I(AOVE, 1, 'tbsp'), PEREJIL, SAL], serv=2, diff='easy', family=F))
    o.append(_r('Paté casero de higaditos de pollo', 'Paté sencillo de hígado de pollo con cebolla y tomillo, sin conservantes.',
                [('Pocha la cebolla y el ajo en el aceite 10 minutos.', 10),
                 ('Añade los higaditos limpios y el tomillo y cocina 5 minutos, hasta que estén hechos pero rosados por dentro.', 5),
                 ('Tritura con la sal y la pimienta hasta que quede fino. Enfría 2 horas en la nevera.', 5)],
                'Sírvelo con pan de centeno integral y pepinillos. Aguanta 4 días en la nevera. ' + VISC, 10, 15, ['stovetop', 'blender'],
                [I('higados-de-pollo', 70), I('cebolla', 0.25, 'unit', 'picada'), I('ajo', 0.25, 'unit'), TOM, I(AOVE, 1, 'tbsp'),
                 I('pan-de-centeno-integral', 1, 'unit', 'rebanada'), SAL, PIM], diff='easy', meals='{snack,dinner}', family=F))
    o.append(_r('Riñones de cordero al vinagre de Jerez', 'Riñones salteados con cebolla, ajo y vinagre de Jerez.',
                [('Limpia los riñones, córtalos en trozos y déjalos 30 minutos en agua con vinagre. Escúrrelos y sécalos.', 35),
                 ('Saltéalos a fuego muy fuerte 2 minutos y escurre el líquido que suelten.', 3),
                 ('Pocha la cebolla y el ajo 8 minutos, añade los riñones, el vinagre de Jerez y el caldo y cocina 3 minutos. Termina con perejil.', 12)],
                'El remojo con vinagre y el primer salteado les quitan el sabor fuerte. ' + VISC, 15, 15, ['stovetop'],
                [I('rinones-de-cordero', 130), I('cebolla', 0.5, 'unit', 'picada'), AJO, I('vinagre-de-jerez', 1, 'tbsp'), I(CALDO, 50, 'ml'),
                 I(AOVE, 1, 'tbsp'), PEREJIL, SAL, PIM], serv=2, family=F))
    o.append(_r('Callos de ternera a la madrileña', 'Callos guisados con pimentón, garbanzos y un poco de chorizo.',
                [('Lava bien los callos y cuécelos con laurel, cebolla y ajo 2 horas a fuego suave (40 minutos en olla exprés).', 120),
                 ('Sofríe la cebolla picada y el chorizo en dados 5 minutos. Añade el pimentón y el tomate.', 7),
                 ('Incorpora los callos escurridos con un poco de su caldo y los garbanzos. Cuece 30 minutos a fuego suave.', 30)],
                'Compra los callos ya limpios y precocidos y ahorrarás mucho tiempo. ' + VISC, 20, 157, ['stovetop'],
                [I('callos-de-ternera', 170), I('chorizo-curado', 15, 'g', 'en dados'), I('garbanzos-cocidos-en-bote', 60, 'g', 'escurridos'), CEB, AJO, LAUREL,
                 I('pimenton-dulce', 0.5, 'tsp'), I('pimenton-de-la-vera-picante', 0.25, 'tsp'), I('tomate-triturado-natural', 40), I(AOVE, 0.5, 'tbsp'), SAL],
                meals=L, family=F))
    o.append(_r('Mollejas de cordero a la plancha con ajo', 'Mollejas doradas y crujientes con ajo y perejil.',
                [('Blanquea las mollejas 3 minutos en agua hirviendo, enfríalas, quítales la telilla y sécalas.', 15),
                 ('Dóralas en la plancha con el aceite a fuego fuerte 6 minutos, hasta que estén crujientes.', 6),
                 ('Añade el ajo picado y el perejil, saltea 30 segundos y sirve con limón.', 1)],
                'Son un bocado de fiesta: sírvelas como tapa en pequeñas raciones. ' + VISC, 15, 7, ['stovetop'],
                [I('mollejas-de-cordero', 120), I('ajo', 1, 'unit', 'picado'), PEREJIL, I('limon', 0.25, 'unit'), I(AOVE, 1, 'tbsp'), SAL],
                serv=2, meals='{lunch,dinner,snack}', family=F))
    o.append(_r('Encebollado de higaditos de pollo con patatas', 'Higaditos con cebolla pochada y patatas al horno.',
                [('Asa las patatas en gajos con aceite y sal a 200 °C 30 minutos.', 32),
                 ('Pocha la cebolla en juliana 15 minutos.', 15),
                 ('Añade los higaditos y saltea a fuego fuerte 4 minutos. Sala y sirve con las patatas.', 5)],
                VISC, 10, 35, ['oven', 'stovetop'],
                [I('higados-de-pollo', 120), I('cebolla', 0.75, 'unit', 'en juliana'), I('patata', 1, 'unit', 'en gajos'), I(AOVE, 1.5, 'tbsp'), SAL, PIM],
                serv=2, diff='easy', family=F))
    return o


def picada():
    o, F, T = [], 'ternera picada', 'ternera-picada-magra'
    o.append(_r('Lasaña de ternera y berenjena sin pasta', 'Capas de berenjena asada con boloñesa de ternera y queso gratinado.',
                [('Corta las berenjenas en láminas, pincélalas con aceite y ásalas a 200 °C 20 minutos.', 22),
                 ('Sofríe la cebolla, la zanahoria y el ajo, añade la carne y dórala. Agrega el tomate y el orégano y cuece 20 minutos.', 30),
                 ('Monta capas de berenjena y carne, cubre con la mozzarella y gratina 15 minutos.', 15)],
                'Reposa 10 minutos antes de cortar para que las capas se asienten.', 20, 65, ['oven', 'stovetop'],
                [I(T, 110), I('berenjena', 0.75, 'unit', 'en láminas'), I('cebolla', 0.25, 'unit', 'picada'), I('zanahoria', 0.5, 'unit', 'picada'), AJO,
                 I('tomate-triturado-natural', 120), I('oregano-seco', 0.25, 'tsp'), I('mozzarella-fresca', 30), I(AOVE, 1, 'tbsp'), SAL], family=F))
    o.append(_r('Calabacines rellenos de ternera', 'Barquitas de calabacín rellenas de ternera y tomate, gratinadas.',
                [('Parte los calabacines a lo largo, vacíalos y ásalos 15 minutos a 200 °C.', 17),
                 ('Sofríe la cebolla y el ajo, añade la carne y la pulpa del calabacín picada y después el tomate. Cocina 10 minutos.', 18),
                 ('Rellena, cubre con queso rallado y gratina 10 minutos.', 10)],
                'También puedes hacerlas en la freidora de aire: 12 minutos a 180 °C.', 15, 45, ['oven', 'stovetop'],
                [I(T, 90), I('calabacin', 1, 'unit'), I('cebolla', 0.25, 'unit', 'picada'), AJO, I('tomate-triturado-natural', 60),
                 I('queso-parmesano', 10, 'g', 'rallado'), I(AOVE, 1, 'tbsp'), SAL], family=F))
    o.append(_r('Pastel de carne y coliflor', 'Picadillo de ternera con verduras cubierto de puré de coliflor gratinado.',
                [('Cuece la coliflor 12 minutos y tritúrala con un poco de aceite, nuez moscada y sal.', 15),
                 ('Sofríe la cebolla, la zanahoria y el apio, añade la carne, el tomate y el tomillo y cocina 15 minutos.', 25),
                 ('Pon la carne en una fuente, cubre con el puré y el queso y hornea a 200 °C 20 minutos.', 20)],
                'Una versión ligera del pastel de carne, con menos hidratos que el de patata.', 20, 60, ['stovetop', 'oven', 'blender'],
                [I(T, 110), I('coliflor', 200, 'g', 'en ramilletes'), I('cebolla', 0.25, 'unit', 'picada'), I('zanahoria', 0.5, 'unit', 'picada'),
                 I('apio', 0.25, 'unit', 'picado'), I('tomate-triturado-natural', 60), TOM, I('nuez-moscada-molida', 1, 'pinch'),
                 I('queso-parmesano', 10, 'g', 'rallado'), I(AOVE, 1, 'tbsp'), SAL], family=F))
    o.append(_r('Kafta de ternera con hummus', 'Brochetas de ternera especiada a la plancha con hummus casero.',
                [('Tritura los garbanzos con el tahini, el limón, el ajo, el comino y un poco de agua hasta tener un hummus fino.', 5),
                 ('Mezcla la carne con la cebolla rallada, el perejil, el comino, la canela y la sal y forma cilindros en brochetas.', 10),
                 ('Haz las kaftas a la plancha 8 minutos girándolas y sirve con el hummus y tomate.', 8)],
                'El hummus casero aguanta 4 días en la nevera.', 15, 8, ['stovetop', 'blender'],
                [I(T, 120), I('cebolla', 0.25, 'unit', 'rallada'), PEREJIL, I('comino-molido', 0.5, 'tsp'), I('canela-molida', 1, 'pinch'),
                 I('garbanzos-cocidos-en-bote', 80, 'g', 'escurridos'), I('tahini', 0.5, 'tbsp'), I('zumo-de-limon', 0.5, 'tbsp'), I('ajo', 0.25, 'unit'),
                 I('tomate', 0.5, 'unit', 'en gajos'), I(AOVE, 1, 'tbsp'), SAL], diff='easy', family=F))
    o.append(_r('Tacos de ternera picada con pico de gallo', 'Tortillas de maíz con ternera especiada, pico de gallo y aguacate.',
                [('Saltea la carne con el comino, el pimentón, el orégano, el ajo en polvo y la sal 8 minutos.', 8),
                 ('Pica el tomate, la cebolla morada y el cilantro y alíñalo con lima y sal.', 6),
                 ('Calienta las tortillas y rellénalas con la carne, el pico de gallo y el aguacate.', 3)],
                'Elige tortillas 100 % maíz, sin harinas refinadas.', 15, 10, ['stovetop'],
                [I(T, 100), I('tortillas-de-maiz', 2, 'unit'), I('comino-molido', 0.25, 'tsp'), I('pimenton-dulce', 0.25, 'tsp'), I('oregano-seco', 0.25, 'tsp'),
                 I('ajo-en-polvo', 0.25, 'tsp'), I('tomate', 0.5, 'unit', 'picado'), I('cebolla-morada', 0.1, 'unit', 'picada'), I('cilantro-fresco', 0.5, 'tbsp'),
                 I('lima', 0.25, 'unit'), I('aguacate', 0.25, 'unit'), I(AOVE, 0.5, 'tbsp'), SAL], diff='easy', family=F))
    o.append(_r('Albóndigas de ternera en salsa de almendras', 'Albóndigas caseras en salsa de almendra y azafrán.',
                [('Mezcla la carne con el ajo, el perejil, el huevo y la sal. Forma albóndigas y dóralas en el aceite.', 15),
                 ('En el mismo aceite, pocha la cebolla 8 minutos. Añade las almendras machacadas con el azafrán y el caldo.', 10),
                 ('Vuelve a poner las albóndigas y cuece 20 minutos a fuego suave.', 20)],
                'Las almendras machacadas espesan la salsa sin harina.', 20, 38, ['stovetop'],
                [I(T, 120), I('ajo', 0.5, 'unit', 'picado'), PEREJIL, I('huevo', 0.25, 'unit'), I('cebolla', 0.25, 'unit', 'picada'),
                 I('almendras-naturales', 10), I('azafran', 1, 'pinch'), I(CALDO, 150, 'ml'), I(AOVE, 1, 'tbsp'), SAL], family=F))
    return o


def embutidos():
    o, F = [], 'embutidos'
    CH, MO, LA = 'chorizo-curado', 'morcilla', 'lacon-cocido'
    o.append(_r('Lentejas estofadas con chorizo y verduras', 'Lentejas de la abuela con un poco de chorizo y mucha verdura.',
                [('Sofríe la cebolla, el pimiento, la zanahoria y el ajo 10 minutos. Añade el chorizo en rodajas 2 minutos.', 12),
                 ('Agrega el pimentón, el tomate, las lentejas escurridas, el laurel y el caldo.', 2),
                 ('Cuece 20 minutos a fuego suave.', 20)],
                EMB, 10, 34, ['stovetop'],
                [I('lentejas-cocidas-en-bote', 180, 'g', 'escurridas'), I(CH, 15, 'g', 'en rodajas'), CEB, I('pimiento-verde', 0.25, 'unit', 'picado'),
                 I('zanahoria', 0.5, 'unit', 'en rodajas'), AJO, I('pimenton-dulce', 0.5, 'tsp'), I('tomate-triturado-natural', 40), LAUREL,
                 I('caldo-de-verduras-casero', 200, 'ml'), I(AOVE, 0.5, 'tbsp'), SAL], meals=L, family=F))
    o.append(_r('Patatas a la riojana', 'Guiso de patatas cascadas con chorizo y pimentón.',
                [('Sofríe la cebolla y el pimiento verde 8 minutos. Añade el chorizo en rodajas y rehoga 2 minutos.', 10),
                 ('Agrega las patatas cascadas y el pimentón y remueve 1 minuto.', 2),
                 ('Cubre con agua o caldo y cuece 25 minutos a fuego suave, hasta que la patata esté tierna y el caldo espeso.', 25)],
                EMB, 10, 37, ['stovetop'],
                [I('patata', 1.5, 'unit', 'cascada'), I(CH, 20, 'g', 'en rodajas'), I('cebolla', 0.25, 'unit', 'picada'), I('pimiento-verde', 0.5, 'unit', 'picado'),
                 I('pimenton-dulce', 0.5, 'tsp'), LAUREL, I('caldo-de-verduras-casero', 250, 'ml'), I(AOVE, 0.5, 'tbsp'), SAL], diff='easy', meals=L, family=F))
    o.append(_r('Garbanzos con espinacas y chorizo', 'Garbanzos salteados con espinacas, comino y un poco de chorizo.',
                [('Saltea el chorizo en dados en una sartén sin aceite 2 minutos.', 2),
                 ('Añade el ajo, el comino y el pimentón y después los garbanzos escurridos. Saltea 4 minutos.', 5),
                 ('Incorpora las espinacas y remueve hasta que se ablanden.', 2)],
                EMB, 5, 9, ['stovetop'],
                [I('garbanzos-cocidos-en-bote', 150, 'g', 'escurridos'), I(CH, 15, 'g', 'en dados'), I('espinacas-frescas', 80), I('ajo', 0.5, 'unit', 'picado'),
                 I('comino-molido', 0.25, 'tsp'), I('pimenton-dulce', 0.25, 'tsp'), I(AOVE, 0.5, 'tbsp'), SAL], serv=2, diff='easy', family=F))
    o.append(_r('Huevos rotos con chorizo y pimientos', 'Patatas al horno, pimientos, huevo y un poco de chorizo.',
                [('Asa las patatas en rodajas finas con el pimiento verde en tiras, aceite y sal a 200 °C 25 minutos.', 28),
                 ('Dora el chorizo en dados en una sartén 2 minutos.', 2),
                 ('Haz los huevos a la plancha, ponlos sobre las patatas con el chorizo y rompe las yemas.', 4)],
                EMB, 8, 30, ['oven', 'stovetop'],
                [I('patata', 1, 'unit', 'en rodajas'), I('pimiento-verde', 0.5, 'unit', 'en tiras'), I('huevo', 1.5, 'unit'), I(CH, 15, 'g', 'en dados'),
                 I(AOVE, 1, 'tbsp'), SAL], serv=2, diff='easy', family=F))
    o.append(_r('Morcilla de cebolla con pimientos asados', 'Rodajas de morcilla a la plancha con pimientos rojos asados.',
                [('Asa los pimientos a 200 °C 40 minutos, pélalos y córtalos en tiras. Alíñalos con aceite y sal.', 50),
                 ('Haz las rodajas de morcilla en la plancha 2 minutos por cada lado.', 4),
                 ('Sirve la morcilla sobre los pimientos.', 1)],
                EMB, 5, 45, ['oven', 'stovetop'],
                [I(MO, 50, 'g', 'en rodajas'), I('pimiento-rojo', 1, 'unit'), I(AOVE, 0.5, 'tbsp'), SAL], serv=2, diff='easy', meals='{lunch,dinner,snack}', family=F))
    o.append(_r('Revuelto de morcilla con piñones y manzana', 'Revuelto de huevo con morcilla, manzana salteada y piñones.',
                [('Saltea la manzana en dados en el aceite 4 minutos y añade la morcilla desmigada 2 minutos.', 6),
                 ('Añade los piñones y los huevos batidos y remueve a fuego suave hasta que cuajen.', 3),
                 ('Sirve enseguida.', 1)],
                EMB, 5, 9, ['stovetop'],
                [I(MO, 40, 'g', 'desmigada'), I('huevo', 2, 'unit'), I('manzana', 0.25, 'unit', 'en dados'), I('pinones', 5), I(AOVE, 0.5, 'tbsp'), SAL],
                serv=2, diff='easy', family=F))
    o.append(_r('Lacón con grelos y patatas', 'Clásico gallego: lacón cocido con grelos (o col), patata y pimentón.',
                [('Cuece las patatas cascadas en agua con sal 15 minutos.', 15),
                 ('Añade las acelgas o la col en trozos y cuece 8 minutos más.', 8),
                 ('Calienta el lacón en lonchas en el agua de cocción 2 minutos. Sirve con un chorrito de aceite y pimentón.', 3)],
                'Si encuentras grelos, úsalos en lugar de las acelgas. ' + EMB, 10, 26, ['stovetop'],
                [I(LA, 70), I('patata', 1, 'unit', 'cascada'), I('acelgas', 150), I('pimenton-dulce', 0.25, 'tsp'), I(AOVE, 1, 'tbsp'), SAL], meals=L, family=F))
    o.append(_r('Alubias blancas con lacón y verduras', 'Alubias guisadas con lacón, zanahoria y puerro.',
                [('Sofríe la cebolla, el puerro, la zanahoria y el ajo 10 minutos.', 10),
                 ('Añade el lacón en dados, el pimentón, las alubias escurridas, el laurel y el caldo.', 2),
                 ('Cuece 20 minutos a fuego suave. Machaca unas alubias para espesar.', 20)],
                EMB, 10, 32, ['stovetop'],
                [I('alubias-blancas-cocidas-en-bote', 180, 'g', 'escurridas'), I(LA, 40, 'g', 'en dados'), CEB, I('puerro', 0.25, 'unit', 'en rodajas'),
                 I('zanahoria', 0.5, 'unit', 'en rodajas'), AJO, I('pimenton-dulce', 0.25, 'tsp'), LAUREL, I('caldo-de-verduras-casero', 200, 'ml'),
                 I(AOVE, 0.5, 'tbsp'), SAL], meals=L, family=F))
    return o


def all_meat2():
    return pollo() + conejo() + cerdo() + aves() + caza() + visceras() + picada() + embutidos()
