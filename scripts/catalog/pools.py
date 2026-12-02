"""Componentes con los que se arman las recetas. Cantidades por ración."""
from kit import I, AOVE


def C(n, ings, **kw):
    d = dict(n=n, ings=ings)
    d.update(kw)
    return d


# ---------------------------------------------------------------- Pescado
# n: nombre en el título; en: nombre dentro del texto; oven/grill: minutos.
FISH = [
    C('Merluza', [I('merluza', 160)], en='la merluza', oven=12, grill=6, en_photo='hake fillet'),
    C('Salmón', [I('salmon-fresco', 140)], en='el salmón', oven=14, grill=8, en_photo='salmon fillet'),
    C('Bacalao', [I('bacalao-fresco', 160)], en='el bacalao', oven=12, grill=7, en_photo='cod loin'),
    C('Dorada', [I('dorada', 170)], en='la dorada', oven=15, grill=7, en_photo='sea bream fillets'),
    C('Lubina', [I('lubina', 170)], en='la lubina', oven=15, grill=7, en_photo='sea bass fillets'),
    C('Caballa', [I('caballa', 150)], en='la caballa', oven=12, grill=6, en_photo='mackerel fillets'),
    C('Atún', [I('atun-fresco', 140)], en='el atún', oven=None, grill=3, en_photo='seared tuna steak'),
    C('Sepia', [I('sepia', 170)], en='la sepia', oven=None, grill=6, en_photo='grilled cuttlefish'),
    C('Calamares', [I('calamar', 170)], en='los calamares', oven=None, grill=5, en_photo='grilled squid'),
    C('Langostinos', [I('langostinos-pelados', 150)], en='los langostinos', oven=None, grill=3, en_photo='prawns'),
    C('Gambas', [I('gambas-peladas', 150)], en='las gambas', oven=None, grill=3, en_photo='shrimp'),
]
FISH_OVEN = [f for f in FISH if f['oven']]

# ---------------------------------------------------------------- Carne
MEAT = [
    C('Pollo', [I('pechuga-de-pollo', 150)], en='el pollo', title='Pollo', grill=10, oven=25, cut='en filetes', en_photo='chicken breast'),
    C('Contramuslos de pollo', [I('contramuslo-de-pollo-deshuesado', 160)], en='los contramuslos', grill=12, oven=30, cut='enteros', en_photo='boneless chicken thighs'),
    C('Pavo', [I('pechuga-de-pavo', 150)], en='el pavo', grill=8, oven=22, cut='en filetes', en_photo='turkey breast'),
    C('Solomillo de cerdo', [I('solomillo-de-cerdo', 150)], en='el solomillo', grill=10, oven=20, cut='en medallones', en_photo='pork tenderloin medallions'),
    C('Lomo de cerdo', [I('lomo-de-cerdo', 150)], en='el lomo', grill=6, oven=25, cut='en filetes', en_photo='pork loin steaks'),
    C('Conejo', [I('conejo-troceado', 200)], en='el conejo', grill=15, oven=40, cut='troceado', en_photo='rabbit pieces'),
    C('Ternera', [I('filete-de-ternera', 140)], en='la ternera', grill=4, oven=None, cut='en filetes', en_photo='beef steak'),
]

# ---------------------------------------------------------------- Proteína vegetal y huevo
VEG_PROT = [
    C('Tofu', [I('tofu-firme', 150)], en='el tofu', cut='en dados', en_photo='golden tofu cubes'),
    C('Tempeh', [I('tempeh', 120)], en='el tempeh', cut='en láminas', en_photo='tempeh slices'),
    C('Soja texturizada', [I('soja-texturizada', 50, 'g', 'hidratada')], en='la soja texturizada', cut='hidratada', en_photo='textured soy'),
    C('Edamame', [I('edamame-congelado', 120)], en='el edamame', cut='desgranado', en_photo='shelled edamame'),
]

# ---------------------------------------------------------------- Legumbres (cocidas)
LEG = [
    C('garbanzos', [I('garbanzos-cocidos-en-bote', 200, 'g', 'escurridos')], en='los garbanzos', g='m', en_photo='chickpeas'),
    C('lentejas', [I('lentejas-cocidas-en-bote', 200, 'g', 'escurridas')], en='las lentejas', g='f', en_photo='lentils'),
    C('alubias blancas', [I('alubias-blancas-cocidas-en-bote', 200, 'g', 'escurridas')], en='las alubias', g='f', en_photo='white beans'),
    C('alubias rojas', [I('alubias-rojas-cocidas-en-bote', 200, 'g', 'escurridas')], en='las alubias', g='f', en_photo='red kidney beans'),
]

# ---------------------------------------------------------------- Cereales y tubérculos (crudos)
GRAIN = [
    C('arroz integral', [I('arroz-integral', 70)], cook=30, en_photo='brown rice'),
    C('quinoa', [I('quinoa', 65)], cook=12, en_photo='quinoa'),
    C('cuscús integral', [I('cuscus-integral', 70)], cook=5, en_photo='wholewheat couscous'),
    C('bulgur', [I('bulgur', 70)], cook=12, en_photo='bulgur'),
    C('mijo', [I('mijo', 65)], cook=20, en_photo='millet'),
    C('trigo sarraceno', [I('trigo-sarraceno', 65)], cook=15, en_photo='buckwheat'),
    C('arroz basmati integral', [I('arroz-basmati-integral', 70)], cook=25, en_photo='brown basmati rice'),
]

# ---------------------------------------------------------------- Verduras (por ración)
V = {
    'calabacín':        C('calabacín', [I('calabacin', 150)], cut='en medias lunas', en_photo='zucchini'),
    'berenjena':        C('berenjena', [I('berenjena', 150)], cut='en dados', en_photo='eggplant'),
    'pimiento rojo':    C('pimiento rojo', [I('pimiento-rojo', 0.5, 'unit')], cut='en tiras', en_photo='red bell pepper'),
    'pimiento verde':   C('pimiento verde', [I('pimiento-verde', 0.5, 'unit')], cut='en tiras', en_photo='green pepper'),
    'pimientos':        C('pimientos', [I('pimiento-rojo', 0.5, 'unit'), I('pimiento-verde', 0.5, 'unit')], cut='en tiras', en_photo='bell peppers'),
    'brócoli':          C('brócoli', [I('brocoli', 150)], cut='en ramilletes', en_photo='broccoli'),
    'coliflor':         C('coliflor', [I('coliflor', 150)], cut='en ramilletes', en_photo='cauliflower'),
    'espárragos':       C('espárragos', [I('esparragos-verdes', 125)], cut='sin la parte dura', en_photo='green asparagus'),
    'judías verdes':    C('judías verdes', [I('judias-verdes', 150)], cut='en trozos', en_photo='green beans'),
    'champiñones':      C('champiñones', [I('champinones', 125)], cut='laminados', en_photo='mushrooms'),
    'setas':            C('setas', [I('setas-variadas', 125)], cut='troceadas', en_photo='wild mushrooms'),
    'alcachofas':       C('alcachofas', [I('alcachofa', 1.5, 'unit')], cut='limpias y en cuartos', en_photo='artichokes'),
    'calabaza':         C('calabaza', [I('calabaza', 150)], cut='en dados', en_photo='pumpkin'),
    'zanahoria':        C('zanahoria', [I('zanahoria', 1, 'unit')], cut='en rodajas', en_photo='carrot'),
    'tomate cherry':    C('tomate cherry', [I('tomate-cherry', 100)], cut='en mitades', en_photo='cherry tomatoes'),
    'espinacas':        C('espinacas', [I('espinacas-frescas', 100)], cut='', en_photo='spinach'),
    'acelgas':          C('acelgas', [I('acelgas', 150)], cut='picadas', en_photo='chard'),
    'kale':             C('kale', [I('kale', 60)], cut='sin el tallo', en_photo='kale'),
    'puerro':           C('puerro', [I('puerro', 0.5, 'unit')], cut='en rodajas', en_photo='leek'),
    'hinojo':           C('hinojo', [I('hinojo', 0.5, 'unit')], cut='en láminas', en_photo='fennel'),
    'lombarda':         C('lombarda', [I('col-lombarda', 100)], cut='en juliana', en_photo='red cabbage'),
    'repollo':          C('repollo', [I('repollo', 120)], cut='en juliana', en_photo='cabbage'),
    'guisantes':        C('guisantes', [I('guisantes-congelados', 80)], cut='', en_photo='peas'),
    'boniato':          C('boniato', [I('boniato', 150)], cut='en dados', en_photo='sweet potato'),
    'patata':           C('patata', [I('patata', 175)], cut='en dados', en_photo='potato'),
    'cebolla':          C('cebolla', [I('cebolla', 0.5, 'unit')], cut='en juliana', en_photo='onion'),
    'cebolla morada':   C('cebolla morada', [I('cebolla-morada', 0.25, 'unit')], cut='en juliana fina', en_photo='red onion'),
    'tomate':           C('tomate', [I('tomate', 1, 'unit')], cut='en dados', en_photo='tomato'),
    'pepino':           C('pepino', [I('pepino', 0.5, 'unit')], cut='en dados', en_photo='cucumber'),
    'aguacate':         C('aguacate', [I('aguacate', 0.5, 'unit')], cut='en dados', en_photo='avocado'),
    'maíz':             C('maíz', [I('maiz-dulce-en-lata', 40, 'g', 'escurrido')], cut='', en_photo='sweet corn'),
    'remolacha':        C('remolacha', [I('remolacha-cocida', 0.5, 'unit')], cut='en dados', en_photo='beetroot'),
    'piquillos':        C('pimientos del piquillo', [I('pimientos-del-piquillo', 2, 'unit')], cut='en tiras', en_photo='piquillo peppers'),
    'rúcula':           C('rúcula', [I('rucula', 30)], cut='', en_photo='arugula'),
    'canónigos':        C('canónigos', [I('canonigos', 30)], cut='', en_photo="lamb's lettuce"),
    'lechuga':          C('lechuga', [I('lechuga-romana', 80)], cut='troceada', en_photo='romaine lettuce'),
    'brotes de soja':   C('brotes de soja', [I('brotes-de-soja', 60)], cut='', en_photo='bean sprouts'),
    'rabanitos':        C('rabanitos', [I('rabanitos', 40)], cut='en láminas', en_photo='radishes'),
    'endivias':         C('endivias', [I('endivias', 0.5, 'unit')], cut='en hojas', en_photo='endive'),
    'apio':             C('apio', [I('apio', 1, 'unit')], cut='en rodajas', en_photo='celery'),
    'aceitunas':        C('aceitunas', [I('aceitunas-verdes', 5, 'unit')], cut='', en_photo='olives'),
    'cebolleta':        C('cebolleta', [I('cebolleta', 0.5, 'unit')], cut='picada', en_photo='spring onion'),
}

# ---------------------------------------------------------------- Sabores (para 1 ración)
# suf: lo que se añade al título; step: cómo se usa; ings: ingredientes.
FLAVOR = {
    'ajillo':    C('al ajillo', [I('ajo', 1.5, 'unit', 'laminado'), I('perejil-fresco', 0.5, 'tbsp', 'picado'), I('cayena-molida', 1, 'pinch', None, True)],
                   step='Dora el ajo laminado en el AOVE a fuego suave y añade una pizca de cayena si te gusta el picante.', fin='perejil picado', en_photo='garlic and parsley'),
    'limon':     C('al limón', [I('limon', 0.5, 'unit', 'zumo y ralladura'), I('tomillo-seco', 0.25, 'tsp'), I('ajo', 0.5, 'unit', 'picado')],
                   step='Mezcla el zumo y la ralladura de limón con el ajo, el tomillo y el AOVE, y deja marinar 10 minutos.', fin='un poco más de ralladura de limón', en_photo='lemon and thyme'),
    'pimenton': C('al pimentón', [I('pimenton-dulce', 0.5, 'tsp'), I('ajo-en-polvo', 0.25, 'tsp'), I('comino-molido', 0.25, 'tsp', None, True)],
                   step='Frota con el pimentón, el ajo en polvo, el comino y un hilo de AOVE.', fin='un toque de pimentón', en_photo='smoked paprika rub'),
    'hierbas':   C('a las hierbas', [I('romero-fresco', 0.5, 'tbsp', 'picado'), I('tomillo-seco', 0.25, 'tsp'), I('oregano-seco', 0.25, 'tsp'), I('ajo', 0.5, 'unit', 'picado')],
                   step='Mezcla el romero, el tomillo, el orégano y el ajo con el AOVE y úntalo bien.', fin='hierbas frescas', en_photo='fresh herbs'),
    'mostaza':   C('a la mostaza', [I('mostaza', 1, 'tsp'), I('limon', 0.25, 'unit', 'zumo'), I('tomillo-seco', 0.25, 'tsp')],
                   step='Mezcla la mostaza con el zumo de limón, el tomillo y el AOVE, y úntalo bien.', fin='una cucharadita de mostaza en grano si tienes', en_photo='mustard glaze'),
    'curry':     C('al curry', [I('curry-en-polvo', 0.5, 'tsp'), I('curcuma-molida', 0.25, 'tsp'), I('yogur-natural-sin-azucar', 0.25, 'unit', None, True)],
                   step='Mezcla el curry y la cúrcuma con el AOVE (y el yogur, si lo usas) y úntalo bien.', fin='cilantro o perejil', en_photo='curry spices'),
    'soja':      C('al jengibre', [I('salsa-de-soja', 0.5, 'tbsp'), I('jengibre-fresco', 5, 'g', 'rallado'), I('ajo', 0.5, 'unit', 'rallado'), I('semillas-de-sesamo', 0.5, 'tsp', None, True)],
                   step='Mezcla la salsa de soja con el jengibre y el ajo rallados.', fin='sésamo tostado', en_photo='soy ginger glaze, sesame seeds'),
    'moruno':    C('a la moruna', [I('comino-molido', 0.5, 'tsp'), I('pimenton-dulce', 0.5, 'tsp'), I('curcuma-molida', 0.25, 'tsp'), I('oregano-seco', 0.25, 'tsp')],
                   step='Frota con el comino, el pimentón, la cúrcuma, el orégano y un hilo de AOVE.', fin='perejil picado', en_photo='moorish spices'),
    'chimichurri': C('al chimichurri', [I('perejil-fresco', 1, 'tbsp', 'picado'), I('ajo', 0.5, 'unit', 'picado'), I('oregano-seco', 0.25, 'tsp'), I('vinagre-de-jerez', 0.5, 'tbsp'), I('cayena-molida', 1, 'pinch', None, True)],
                   step='Mezcla el perejil, el ajo, el orégano, el vinagre y el AOVE para hacer el chimichurri.', fin='el chimichurri por encima', en_photo='green chimichurri sauce'),
    'yogur':     C('en salsa de yogur', [I('yogur-natural-sin-azucar', 0.5, 'unit'), I('eneldo-fresco', 0.5, 'tbsp', 'picado'), I('limon', 0.25, 'unit', 'zumo'), I('ajo', 0.25, 'unit', 'rallado')],
                   step='Mezcla el yogur con el eneldo, el zumo de limón, el ajo y una pizca de sal para la salsa.', fin='la salsa de yogur', en_photo='yogurt dill sauce'),
    'tahini':    C('con tahini', [I('tahini', 0.5, 'tbsp'), I('limon', 0.25, 'unit', 'zumo'), I('ajo', 0.25, 'unit', 'rallado')],
                   step='Mezcla el tahini con el zumo de limón, el ajo y agua hasta que quede una salsa fluida.', fin='la salsa de tahini', en_photo='tahini drizzle'),
    'pesto':     C('al pesto', [I('albahaca-fresca', 2, 'tbsp'), I('pinones', 8), I('queso-parmesano', 8, 'g', 'rallado'), I('ajo', 0.25, 'unit')],
                   step='Tritura la albahaca con los piñones, el parmesano, el ajo y el AOVE para hacer el pesto.', fin='unas hojas de albahaca', en_photo='basil pesto'),
    'miso':      C('con miso', [I('miso', 0.5, 'tbsp'), I('jengibre-fresco', 5, 'g', 'rallado'), I('vinagre-de-manzana', 0.25, 'tbsp')],
                   step='Disuelve el miso con el jengibre, el vinagre y un chorrito de agua caliente.', fin='cebolleta picada', en_photo='miso glaze'),
}
