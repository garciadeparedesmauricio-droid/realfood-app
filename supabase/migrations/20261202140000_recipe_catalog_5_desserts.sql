-- =============================================================================
-- Catálogo de recetas, lote 5: postres
--
-- 79 postres de comida real sin azúcar añadido (bizcochos, natillas, flanes,
-- arroz con leche, mousses, tartas de queso, galletas, trufas, crumbles, fruta
-- al horno, brownies, panna cotta...) y 3 ingredientes nuevos (harina de
-- almendra, café espresso y agar agar). Se descarga de GitHub fijado al commit
-- afd7a59 y se ejecuta aquí. Es idempotente y no borra nada.
-- =============================================================================

do $$
declare
  v_url text := 'https://raw.githubusercontent.com/garciadeparedesmauricio-droid/realfood-app/afd7a597e68fe5ffdb44a58abffd71f03e6620cd/scripts/catalog/out/catalog_5_desserts.sql';
  v_res record;
begin
  perform extensions.http_set_curlopt('CURLOPT_TIMEOUT', '60');
  select status, content into v_res from extensions.http_get(v_url);
  if v_res.status <> 200 then
    raise exception 'No se pudo descargar el catálogo de postres: HTTP %', v_res.status;
  end if;
  execute v_res.content;
end;
$$;
