# Fase 1: modelo de datos y acceso

Esquema de Supabase para la app de recetas de comida real. El objetivo funcional es que la app cubra las mismas funciones que MyRealFood, pero con marca, textos y diseño propios.

## Qué incluye

| Migración | Contenido |
|---|---|
| `20261201000100_extensions_and_types.sql` | Extensiones (`pg_trgm`, `unaccent`), enumerados (clasificación verde/amarillo/rojo, objetivo, actividad, pasillos, unidades) y utilidades (`set_updated_at`, `slugify`). |
| `20261201000200_profiles_and_auth.sql` | `profiles` 1:1 con `auth.users`, creados automáticamente al registrarse. Roles `user` / `editor` / `admin`, y nadie puede ascenderse a sí mismo. |
| `20261201000300_food_catalog.sql` | Alérgenos (los 14 de la UE), dietas, equipamiento de cocina, preferencias del usuario e `ingredients` con valores por 100 g, peso por unidad, densidad y precio por kg. |
| `20261201000400_recipes.sql` | `recipes`, `recipe_ingredients`, `recipe_equipment`, `recipe_diets`, `favorite_recipes`, la vista `recipe_allergens` e índices para buscador y filtros (texto en español, tiempo, kcal, proteína). |
| `20261201000500_recipe_nutrition.sql` | Cálculo automático de gramos, macros, coste y clasificación por ración. También `get_scaled_recipe_ingredients()` para escalar las cantidades a N comensales. |
| `20261201000600_rls_policies.sql` | RLS en todas las tablas. Los usuarios no pueden escribir a mano las columnas calculadas. |
| `20261201000700_storage.sql` | Buckets `recipe-images` y `avatars` con permisos por carpeta. |
| `20261201000800_packaged_products.sql` | Productos envasados por código de barras, para el escáner tipo MyRealFood, e historial de escaneos. |
| `seed.sql` | Tablas de referencia, 23 ingredientes y 4 recetas de ejemplo. |

## Reglas clave

- **Clasificación de recetas:** cada receta toma el peor nivel de sus ingredientes. Una receta con un ingrediente amarillo es amarilla y una con uno rojo es roja.
- **Macros y coste:** se recalculan solos al cambiar los ingredientes, las raciones o los valores de un ingrediente. Los ingredientes opcionales no cuentan. Si algún ingrediente no tiene precio, el coste por ración queda vacío.
- **Vegana y vegetariana:** se deducen de los ingredientes. El resto de dietas (sin gluten, alta en proteína...) las marca el editor.
- **Alérgenos de una receta:** salen de sus ingredientes, a través de la vista `recipe_allergens`.
- **Unidades:** se puede usar g, kg, ml, l, unidad, cucharada, cucharadita o pizca. Todo se convierte a gramos con el peso por unidad y la densidad del ingrediente.

## Permisos (RLS)

| Quién | Qué puede hacer |
|---|---|
| Visitante sin sesión | Leer recetas publicadas, ingredientes oficiales, productos y tablas de referencia. |
| Usuario | Lo anterior, más su perfil, sus preferencias, sus recetas e ingredientes privados, sus favoritos, su historial de escaneos y sus fotos (en su carpeta). |
| Editor / admin | Gestionar el catálogo oficial (ingredientes, recetas, productos y fotos en `official/`). Solo un admin o el `service_role` puede cambiar roles. |

## Validación

El esquema completo se ha aplicado en un Postgres 16 local, con las partes de Supabase (`auth`, `storage`, roles) simuladas por `tests/local_supabase_stubs.sql`. El script `tests/rls_smoke_test.sql` comprueba, entre otras cosas, lo siguiente:

- Un visitante solo ve las 4 recetas publicadas.
- Un usuario no ve el borrador ni los ingredientes privados de otro, ni puede editar sus recetas ni borrar recetas oficiales.
- Nadie puede escribir macros a mano, hacerse admin ni crear ingredientes oficiales sin ser editor.
- Las fotos solo se pueden subir a la carpeta propia.
- Los macros y el coste se recalculan al cambiar las raciones o el precio, y el escalado a 8 raciones duplica las cantidades del hummus.

Resultado de las recetas de ejemplo:

| Receta | Raciones | kcal | Prot. | Grasa | HC | Coste/ración | Nivel |
|---|---|---|---|---|---|---|---|
| Gachas de avena con plátano y nueces | 2 | 274 | 7,5 g | 9,3 g | 38,4 g | 0,35 € | Verde |
| Hummus casero | 4 | 238 | 8,8 g | 13,3 g | 20,6 g | 0,51 € | Amarillo (garbanzos de bote) |
| Pollo especiado en airfryer con arroz integral | 2 | 535 | 42 g | 11,7 g | 64,9 g | 1,82 € | Verde |
| Salmón al horno con verduras | 2 | 452 | 33,2 g | 27,1 g | 16,3 g | 2,87 € | Verde |

## Cómo aplicarlo en Supabase

1. Crea un proyecto nuevo en Supabase (región `eu-west-1` o `eu-central-1`).
2. Con la CLI: copia la carpeta `supabase/` al repositorio y ejecuta `supabase link` y luego `supabase db push`. El seed se aplica con `supabase db reset` en local, o pegando `seed.sql` en el SQL Editor.
3. Para hacerte admin, ejecuta en el SQL Editor: `update profiles set role = 'admin' where id = '<tu user id>';`.

## Pendiente para fases siguientes

- **Fase 2:** función `search_recipes()` con todos los filtros, CRUD de recetas en Next.js y ficha de receta con escalado.
- **Fase 3:** tablas `nutrition_targets`, `meal_plans` y `meal_plan_entries`, cálculo de TMB/GET y el intercambio de platos.
- **Fase 4:** `shopping_lists` y `shopping_list_items` (sumadas por pasillo), `meal_logs`, `water_logs` y `body_measurements`.
- **Escáner (paridad con MyRealFood):** Edge Function que consulta Open Food Facts y clasifica el producto por su lista de ingredientes.
