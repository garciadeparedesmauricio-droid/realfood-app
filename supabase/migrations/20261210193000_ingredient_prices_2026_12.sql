-- =============================================================================
-- Precios de ingredientes actualizados a diciembre de 2026
--
-- Los precios por kilo del catálogo venían de referencias antiguas: unos se
-- habían quedado cortos (fruta, verdura, cordero, pescado) y otros largos
-- (el AOVE seguía al precio récord de 2024). Aquí se actualizan 98
-- ingredientes con precios de supermercados españoles y el IPC del INE.
-- Al cambiar price_per_kg, el trigger ingredients_after_nutrition_change
-- recalcula solo el coste por ración de todas las recetas afectadas.
--
-- Fuentes (columna price_source):
--   F = Findit, precios online de supermercados (9-10 dic 2026)
--       https://finditapp.es/precios/
--   O = Oleista/El Demócrata: AOVE marca blanca 1 l, 4,35 €/l (31 oct 2026)
--       https://www.democrata.es/agricultura-alimentacion/precio-aceite-oliva-mercadona-carrefour-supermercados-octubre-2026/
--   C = Junta de Castilla-La Mancha, precios medios jun 2026, ajustado con IPC INE oct 2026
--       https://consumo.castillalamancha.es/sites/default/files/2026-07/2026-06%20Informe%20mensual.pdf
--   E = Estimación: precio anterior ajustado con el IPC INE oct 2026 de su subclase
--       https://www.mapa.gob.es/ca/dam/jcr:a7bd2934-02fe-4a9d-93fd-097b8d5b5db3/ayp_serie_ipc_informe_n%C2%BA18_octubre_2026.66c6cc50185f07b040f380522e6036a8.pdf
--   M = Estimación con precios habituales de marca blanca (dic 2026)
--
-- Idempotente. Sin DROP ni DELETE. Solo toca ingredientes del catálogo oficial
-- (created_by is null); los privados de cada usuario no se tocan.
-- =============================================================================

alter table public.ingredients
  add column if not exists price_updated_on date,
  add column if not exists price_source     text;

comment on column public.ingredients.price_updated_on is 'Fecha de la última revisión de price_per_kg.';
comment on column public.ingredients.price_source     is 'De dónde sale price_per_kg (supermercado, informe o estimación por IPC).';

with src(code, label) as (
  values
    ('F', 'Findit, precios online de supermercados (9-10 dic 2026)'),
    ('O', 'Oleista/El Demócrata: AOVE marca blanca 1 l, 4,35 €/l (31 oct 2026)'),
    ('C', 'Junta de Castilla-La Mancha, precios medios jun 2026, ajustado con IPC INE oct 2026'),
    ('E', 'Estimación: precio anterior ajustado con el IPC INE oct 2026 de su subclase'),
    ('M', 'Estimación con precios habituales de marca blanca (dic 2026)')
),
new_prices(slug, price_per_kg, code) as (
  values
    ('aceite-de-oliva-virgen-extra', 4.75, 'O'),                -- Aceite de oliva virgen extra: 9.00 → 4.75
    ('acelgas', 3.00, 'C'),                                     -- Acelgas: 2.00 → 3.00
    ('ajo', 7.40, 'C'),                                         -- Ajo: 6.00 → 7.40
    ('alcachofa', 4.00, 'E'),                                   -- Alcachofa: 3.50 → 4.00
    ('almejas', 16.00, 'E'),                                    -- Almejas: 15.00 → 16.00
    ('almendras-naturales', 13.00, 'E'),                        -- Almendras naturales: 12.00 → 13.00
    ('anacardos-naturales', 15.00, 'C'),                        -- Anacardos naturales: 18.00 → 15.00
    ('arandanos', 15.00, 'E'),                                  -- Arándanos: 12.00 → 15.00
    ('arroz-redondo', 1.30, 'C'),                               -- Arroz redondo: 1.80 → 1.30
    ('atun-fresco', 20.00, 'E'),                                -- Atún fresco: 18.00 → 20.00
    ('bacalao-desalado', 17.00, 'E'),                           -- Bacalao desalado: 16.00 → 17.00
    ('bacalao-fresco', 13.00, 'E'),                             -- Bacalao fresco: 12.00 → 13.00
    ('bebida-de-almendras-sin-azucar', 1.70, 'M'),              -- Bebida de almendras sin azúcar: 2.00 → 1.70
    ('bebida-de-avena-sin-azucar', 1.40, 'M'),                  -- Bebida de avena sin azúcar: 2.00 → 1.40
    ('bebida-de-soja-sin-azucar', 1.30, 'M'),                   -- Bebida de soja sin azúcar: 1.80 → 1.30
    ('berenjena', 2.60, 'E'),                                   -- Berenjena: 2.00 → 2.60
    ('boniato', 2.20, 'E'),                                     -- Boniato: 2.00 → 2.20
    ('brocoli', 2.80, 'C'),                                     -- Brócoli: 2.50 → 2.80
    ('calabacin', 2.40, 'C'),                                   -- Calabacín: 1.80 → 2.40
    ('calabaza', 2.00, 'E'),                                    -- Calabaza: 1.80 → 2.00
    ('calamar', 10.00, 'E'),                                    -- Calamar: 9.00 → 10.00
    ('canonigos', 13.00, 'E'),                                  -- Canónigos: 10.00 → 13.00
    ('carrillera-de-ternera', 15.00, 'E'),                      -- Carrillera de ternera: 14.00 → 15.00
    ('cebolla', 1.80, 'C'),                                     -- Cebolla: 1.50 → 1.80
    ('cebolla-morada', 2.20, 'E'),                              -- Cebolla morada: 1.80 → 2.20
    ('cebolleta', 3.00, 'E'),                                   -- Cebolleta: 2.50 → 3.00
    ('cerezas', 9.00, 'E'),                                     -- Cerezas: 6.00 → 9.00
    ('chocolate-negro-85', 18.00, 'C'),                         -- Chocolate negro 85 %: 14.00 → 18.00
    ('chuletillas-de-cordero', 28.40, 'C'),                     -- Chuletillas de cordero: 17.00 → 28.40
    ('coliflor', 2.50, 'E'),                                    -- Coliflor: 2.00 → 2.50
    ('conejo-troceado', 8.50, 'E'),                             -- Conejo troceado: 8.00 → 8.50
    ('contramuslo-de-pollo-deshuesado', 7.00, 'E'),             -- Contramuslo de pollo deshuesado: 6.50 → 7.00
    ('copos-de-avena-integral', 3.50, 'F'),                     -- Copos de avena integral: 2.00 → 3.50
    ('cordero-para-guisar', 14.00, 'E'),                        -- Cordero para guisar: 12.00 → 14.00
    ('cordero-picado', 13.00, 'E'),                             -- Cordero picado: 12.00 → 13.00
    ('costillas-de-cerdo', 6.80, 'C'),                          -- Costillas de cerdo: 8.00 → 6.80
    ('dorada', 11.50, 'C'),                                     -- Dorada: 9.00 → 11.50
    ('entrecot-de-ternera', 25.40, 'C'),                        -- Entrecot de ternera: 25.00 → 25.40
    ('esparragos-verdes', 7.00, 'E'),                           -- Espárragos verdes: 6.00 → 7.00
    ('espinacas-frescas', 5.00, 'E'),                           -- Espinacas frescas: 4.00 → 5.00
    ('filete-de-ternera', 17.00, 'E'),                          -- Filete de ternera: 15.00 → 17.00
    ('frambuesas', 18.00, 'E'),                                 -- Frambuesas: 14.00 → 18.00
    ('fresas', 5.50, 'E'),                                      -- Fresas: 4.00 → 5.50
    ('garbanzos-secos', 2.50, 'C'),                             -- Garbanzos secos: 3.00 → 2.50
    ('guisantes-congelados', 2.80, 'E'),                        -- Guisantes congelados: 2.50 → 2.80
    ('hojas-de-lechuga-variada', 8.00, 'E'),                    -- Hojas de lechuga variada: 6.00 → 8.00
    ('huevo', 4.20, 'F'),                                       -- Huevo: 3.50 → 4.20
    ('jamon-serrano', 23.00, 'C'),                              -- Jamón serrano: 25.00 → 23.00
    ('judias-verdes', 4.80, 'C'),                               -- Judías verdes: 3.50 → 4.80
    ('kale', 8.00, 'E'),                                        -- Kale: 6.00 → 8.00
    ('kiwi', 3.80, 'E'),                                        -- Kiwi: 3.50 → 3.80
    ('leche-entera', 0.95, 'F'),                                -- Leche entera: 1.00 → 0.95
    ('lima', 5.00, 'E'),                                        -- Lima: 4.00 → 5.00
    ('limon', 2.90, 'C'),                                       -- Limón: 2.00 → 2.90
    ('lomo-de-cerdo', 7.20, 'C'),                               -- Lomo de cerdo: 8.00 → 7.20
    ('lubina', 12.60, 'C'),                                     -- Lubina: 10.00 → 12.60
    ('mango', 4.00, 'E'),                                       -- Mango: 3.50 → 4.00
    ('manzana', 2.35, 'C'),                                     -- Manzana: 2.00 → 2.35
    ('melocoton', 3.50, 'C'),                                   -- Melocotón: 2.80 → 3.50
    ('melva-o-caballa-en-lata-en-aove', 18.00, 'C'),            -- Melva o caballa en lata en AOVE: 14.00 → 18.00
    ('morcillo-de-ternera', 12.50, 'E'),                        -- Morcillo de ternera: 11.00 → 12.50
    ('naranja', 1.90, 'C'),                                     -- Naranja: 1.50 → 1.90
    ('paletilla-de-cordero-lechal', 24.00, 'E'),                -- Paletilla de cordero lechal: 19.00 → 24.00
    ('pasta-integral', 2.20, 'E'),                              -- Pasta integral: 2.00 → 2.20
    ('patata', 1.40, 'F'),                                      -- Patata: 1.20 → 1.40
    ('patata-nueva', 2.20, 'E'),                                -- Patata nueva: 1.80 → 2.20
    ('pechuga-de-pavo', 9.30, 'C'),                             -- Pechuga de pavo: 9.00 → 9.30
    ('pechuga-de-pollo', 7.70, 'C'),                            -- Pechuga de pollo: 8.00 → 7.70
    ('pepino', 1.90, 'C'),                                      -- Pepino: 1.50 → 1.90
    ('pera', 2.50, 'C'),                                        -- Pera: 2.20 → 2.50
    ('pierna-de-cordero', 17.00, 'E'),                          -- Pierna de cordero: 14.00 → 17.00
    ('pimiento-rojo', 3.30, 'C'),                               -- Pimiento rojo: 2.50 → 3.30
    ('pimiento-verde', 2.90, 'C'),                              -- Pimiento verde: 2.00 → 2.90
    ('platano', 2.95, 'F'),                                     -- Plátano: 1.80 → 2.95
    ('pollo-entero-troceado', 3.80, 'C'),                       -- Pollo entero troceado: 3.50 → 3.80
    ('presa-iberica', 24.00, 'E'),                              -- Presa ibérica: 22.00 → 24.00
    ('puerro', 2.80, 'E'),                                      -- Puerro: 2.50 → 2.80
    ('pulpo-cocido', 26.00, 'E'),                               -- Pulpo cocido: 22.00 → 26.00
    ('queso-feta', 13.00, 'E'),                                 -- Queso feta: 12.00 → 13.00
    ('queso-manchego-curado', 22.00, 'C'),                      -- Queso manchego curado: 18.00 → 22.00
    ('queso-parmesano', 24.00, 'E'),                            -- Queso parmesano: 22.00 → 24.00
    ('quinoa', 7.00, 'E'),                                      -- Quinoa: 8.00 → 7.00
    ('rabo-de-ternera', 14.00, 'E'),                            -- Rabo de ternera: 13.00 → 14.00
    ('rucula', 13.00, 'E'),                                     -- Rúcula: 10.00 → 13.00
    ('sardinas-en-lata-en-aove', 16.00, 'C'),                   -- Sardinas en lata en AOVE: 12.00 → 16.00
    ('secreto-iberico', 22.00, 'E'),                            -- Secreto ibérico: 20.00 → 22.00
    ('sepia', 11.00, 'E'),                                      -- Sepia: 10.00 → 11.00
    ('setas-variadas', 9.00, 'E'),                              -- Setas variadas: 7.00 → 9.00
    ('solomillo-de-ternera', 38.00, 'E'),                       -- Solomillo de ternera: 35.00 → 38.00
    ('ternera-para-guisar', 13.00, 'E'),                        -- Ternera para guisar: 12.00 → 13.00
    ('ternera-picada-magra', 12.00, 'E'),                       -- Ternera picada magra: 11.00 → 12.00
    ('tomate', 2.80, 'C'),                                      -- Tomate: 2.20 → 2.80
    ('tomate-cherry', 4.50, 'E'),                               -- Tomate cherry: 3.50 → 4.50
    ('tomate-triturado-natural', 2.30, 'F'),                    -- Tomate triturado natural: 1.50 → 2.30
    ('uvas', 3.80, 'C'),                                        -- Uvas: 3.00 → 3.80
    ('yogur-griego-natural', 3.50, 'M'),                        -- Yogur griego natural: 5.00 → 3.50
    ('yogur-natural-sin-azucar', 2.10, 'F'),                    -- Yogur natural sin azúcar: 2.50 → 2.10
    ('zanahoria', 1.30, 'E')                                    -- Zanahoria: 1.20 → 1.30
)
update public.ingredients i
set price_per_kg     = np.price_per_kg,
    price_updated_on = date '2026-12-10',
    price_source     = s.label
from new_prices np
join src s on s.code = np.code
where i.created_by is null
  and i.slug = np.slug
  and (i.price_per_kg is distinct from np.price_per_kg
       or i.price_updated_on is distinct from date '2026-12-10');

-- El resto de ingredientes oficiales se revisó y su precio sigue siendo válido.
update public.ingredients i
set price_updated_on = date '2026-12-10',
    price_source     = 'Revisado dic 2026: precio vigente'
where i.created_by is null
  and i.price_updated_on is null;
