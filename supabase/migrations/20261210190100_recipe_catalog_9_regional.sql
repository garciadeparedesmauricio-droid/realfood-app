-- =============================================================================
-- Catálogo de recetas, lote 9: recetas de la abuela por comunidad autónoma
--
-- 51 recetas tradicionales (3 por comunidad) en versión de comida real y 20
-- ingredientes nuevos. Guarda la región de cada receta en recipes.region_code
-- y etiqueta 13 recetas tradicionales que ya estaban en el catálogo.
-- Requiere 20261210190000_recipe_regions.sql.
-- Se descarga de GitHub fijado al commit 544efbe y se ejecuta aquí. Es idempotente.
-- =============================================================================

do $$
declare
  v_url text := 'https://raw.githubusercontent.com/garciadeparedesmauricio-droid/realfood-app/544efbebabc57f103a93d0b45a128ec7cdd9488b/scripts/catalog/out/catalog_9_regional.sql';
  v_res record;
begin
  perform extensions.http_set_curlopt('CURLOPT_TIMEOUT', '60');
  select status, content into v_res from extensions.http_get(v_url);
  if v_res.status <> 200 then
    raise exception 'No se pudo descargar las recetas de la abuela (lote 9): HTTP %', v_res.status;
  end if;
  execute v_res.content;
end;
$$;
