-- =============================================================================
-- Catálogo de recetas, lote 6: recetas con gulas
--
-- 23 recetas con gulas (al ajillo, revueltos, ensaladas, pasta, arroz, tostas).
-- Añade las gulas como ingrediente ultraprocesado (surimi) y la guindilla seca.
-- Cada receta propone en el consejo su alternativa de comida real. Se descarga
-- de GitHub fijado al commit 01ee573 y se ejecuta aquí. Es idempotente.
-- =============================================================================

do $$
declare
  v_url text := 'https://raw.githubusercontent.com/garciadeparedesmauricio-droid/realfood-app/01ee573e8475b0656f40ec28eb84e554a871cad1/scripts/catalog/out/catalog_6_gulas.sql';
  v_res record;
begin
  perform extensions.http_set_curlopt('CURLOPT_TIMEOUT', '60');
  select status, content into v_res from extensions.http_get(v_url);
  if v_res.status <> 200 then
    raise exception 'No se pudo descargar las recetas con gulas: HTTP %', v_res.status;
  end if;
  execute v_res.content;
end;
$$;
