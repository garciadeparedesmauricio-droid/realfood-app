-- =============================================================================
-- Fotos del catálogo de recetas, lote 4 (helados)
--
-- Enlaza las 53 fotos generadas (calidad media) con sus recetas por slug. El
-- SQL se descarga de GitHub fijado al commit 57f9a22 y se ejecuta aquí. Solo
-- rellena recetas que aún no tienen foto.
-- =============================================================================

do $$
declare
  v_url text := 'https://raw.githubusercontent.com/garciadeparedesmauricio-droid/realfood-app/57f9a220a1d120fd73b274044a1d560e19369c5c/scripts/catalog/out/catalog_4_images.sql';
  v_res record;
begin
  perform extensions.http_set_curlopt('CURLOPT_TIMEOUT', '60');
  select status, content into v_res from extensions.http_get(v_url);
  if v_res.status <> 200 then
    raise exception 'No se pudo descargar las fotos de los helados: HTTP %', v_res.status;
  end if;
  execute v_res.content;
end;
$$;
