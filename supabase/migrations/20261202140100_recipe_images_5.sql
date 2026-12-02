-- =============================================================================
-- Fotos del catálogo de recetas, lote 5 (postres)
--
-- Enlaza las 79 fotos generadas (calidad media) con sus recetas por slug. El
-- SQL se descarga de GitHub fijado al commit 5f4067d y se ejecuta aquí. Solo
-- rellena recetas que aún no tienen foto.
-- =============================================================================

do $$
declare
  v_url text := 'https://raw.githubusercontent.com/garciadeparedesmauricio-droid/realfood-app/5f4067da60fc3fd5d8a615aa3a72cb676774215c/scripts/catalog/out/catalog_5_images.sql';
  v_res record;
begin
  perform extensions.http_set_curlopt('CURLOPT_TIMEOUT', '60');
  select status, content into v_res from extensions.http_get(v_url);
  if v_res.status <> 200 then
    raise exception 'No se pudo descargar las fotos de los postres: HTTP %', v_res.status;
  end if;
  execute v_res.content;
end;
$$;
