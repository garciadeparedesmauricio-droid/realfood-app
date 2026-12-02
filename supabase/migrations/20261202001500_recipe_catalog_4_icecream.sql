-- =============================================================================
-- Catálogo de recetas, lote 4: helados, polos y sorbetes
--
-- 53 recetas de helados de comida real sin azúcar añadido (nice cream de
-- plátano, helado de yogur griego, polos de fruta y de yogur, sorbetes,
-- granizados y semifríos). Se descarga de GitHub fijado al commit 05fe93a y se
-- ejecuta aquí. Es idempotente y no borra nada.
-- =============================================================================

do $$
declare
  v_url text := 'https://raw.githubusercontent.com/garciadeparedesmauricio-droid/realfood-app/05fe93a67358d1eb2378ee5b20b41072052cff36/scripts/catalog/out/catalog_4_icecream.sql';
  v_res record;
begin
  perform extensions.http_set_curlopt('CURLOPT_TIMEOUT', '60');
  select status, content into v_res from extensions.http_get(v_url);
  if v_res.status <> 200 then
    raise exception 'No se pudo descargar el catálogo de helados: HTTP %', v_res.status;
  end if;
  execute v_res.content;
end;
$$;
