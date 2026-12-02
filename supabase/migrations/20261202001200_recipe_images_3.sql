-- =============================================================================
-- Fotos del catálogo de recetas, lote 3
--
-- Enlaza las 1.476 fotos generadas (calidad media) con sus recetas por slug.
-- El SQL pesa unos 270 KB, así que se descarga de GitHub fijado al commit
-- a19ba12 y se ejecuta aquí. Solo rellena recetas que aún no tienen foto.
-- =============================================================================

do $$
declare
  v_url text := 'https://raw.githubusercontent.com/garciadeparedesmauricio-droid/realfood-app/a19ba122b24df3da5ae752e966d79bfdcf78e6b3/scripts/catalog/out/catalog_3_images.sql';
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
