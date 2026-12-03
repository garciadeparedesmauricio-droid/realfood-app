-- =============================================================================
-- Catálogo de recetas, lote 7: cordero, cabrito y ternera
--
-- 53 recetas (18 de cordero, 12 de cabrito y 23 de ternera): asados,
-- calderetas, guisos de cuchara, plancha y airfryer. Añade 12 cortes de carne
-- y el caldo de carne casero; la carne roja queda marcada como limitada en la
-- dieta mediterránea. Se descarga de GitHub fijado al commit 7a03801 y se
-- ejecuta aquí. Es idempotente.
-- =============================================================================

do $$
declare
  v_url text := 'https://raw.githubusercontent.com/garciadeparedesmauricio-droid/realfood-app/7a03801c95482691a8c0dc2d041e893efebb8bb1/scripts/catalog/out/catalog_7_meat.sql';
  v_res record;
begin
  perform extensions.http_set_curlopt('CURLOPT_TIMEOUT', '60');
  select status, content into v_res from extensions.http_get(v_url);
  if v_res.status <> 200 then
    raise exception 'No se pudo descargar las recetas de carne: HTTP %', v_res.status;
  end if;
  execute v_res.content;
end;
$$;
