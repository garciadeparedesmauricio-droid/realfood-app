-- =============================================================================
-- Fotos del catálogo de recetas, lote 6 (gulas)
--
-- Enlaza las 23 fotos generadas (calidad media) con las recetas de gulas por
-- slug. El SQL se descarga de GitHub fijado al commit 38228e1 y se ejecuta
-- aquí. Solo rellena recetas que aún no tienen foto.
-- =============================================================================

do $$
declare
  v_url text := 'https://raw.githubusercontent.com/garciadeparedesmauricio-droid/realfood-app/38228e1afb5faa933710767dcb4b1f598996d76e/scripts/catalog/out/catalog_6_images.sql';
  v_res record;
begin
  perform extensions.http_set_curlopt('CURLOPT_TIMEOUT', '60');
  select status, content into v_res from extensions.http_get(v_url);
  if v_res.status <> 200 then
    raise exception 'No se pudo descargar las fotos: HTTP %', v_res.status;
  end if;
  execute v_res.content;
end;
$$;
