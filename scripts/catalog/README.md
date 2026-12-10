# Generador del catálogo de recetas

Scripts en Python que generan el SQL del catálogo oficial de recetas.

- `ingredients.py`, `recipes.py`, `build.py`: lote 2 (41 recetas escritas a mano).
- `ingredients3.py`: ingredientes nuevos del lote 3.
- `kit.py`, `pools.py`: utilidades y componentes (pescados, carnes, verduras, sabores...).
- `fam_main.py`, `fam_more.py`, `fam_breakfast.py`: familias de platos. Cada familia combina componentes
  con pasos, tiempos y cantidades por ración.
- `fam_icecream.py`, `build4.py`: lote 4, helados, polos y sorbetes sin azúcar añadido (`out/catalog_4_*.sql`).
- `fam_desserts.py`, `build5.py`: lote 5, postres sin azúcar añadido y 3 ingredientes nuevos (`out/catalog_5_*.sql`).
- `fam_gulas.py`, `build6.py`: lote 6, recetas con gulas (marcadas como ultraprocesado, con alternativa real en el consejo) y 2 ingredientes nuevos (`out/catalog_6_*.sql`).
- `fam_meat.py`, `build7.py`: lote 7, 53 recetas de cordero, cabrito y ternera y 13 ingredientes nuevos (cortes de carne y caldo de carne casero, `out/catalog_7_*.sql`). La carne roja queda limitada en la dieta mediterránea.
- `fam_meat2.py`, `build8.py`: lote 8, 72 recetas de las carnes que faltaban (pollo con hueso, conejo, cerdo ibérico, pato, codorniz, pintada, caza, vísceras, ternera picada y embutidos) y 24 ingredientes nuevos (`out/catalog_8_*.sql`). Chorizo, morcilla y lacón son procesado aceptable (amarillo). Las 3 últimas fotos se añadieron tras recargar créditos (`20261203052500_recipe_images_8b_restore.sql`), que además vuelve a publicar la receta de alubias con lacón.
- `fam_regional.py`, `build9.py`: lote 9, recetas de la abuela: 3 platos tradicionales por comunidad autónoma (51) y 20 ingredientes nuevos (legumbres secas, verduras de temporada, bacalao desalado, bonito, pimientos secos, gofio, almortas...). Cada receta guarda su región en `recipes.region_code` (tabla `regions`, migración `20261210190000_recipe_regions.sql`); también se etiquetan 13 recetas tradicionales que ya estaban (`out/catalog_9_*.sql`).
- `build3.py`: elige un número fijo de recetas por familia (semilla fija, así que siempre sale lo mismo)
  y escribe `out/catalog_3_ingredients.sql`, `out/catalog_3_NN.sql` (250 recetas por fichero) y
  `out/manifest.json` (para generar las fotos).

Los valores nutricionales de cada receta los calcula la base de datos a partir de los ingredientes.

## Cargar en Supabase

Los ficheros `out/*.sql` son grandes, así que la migración `20261202000900_recipe_catalog_3.sql` los
descarga de GitHub (fijados a un commit) con la extensión `http` y los ejecuta. Son idempotentes.
