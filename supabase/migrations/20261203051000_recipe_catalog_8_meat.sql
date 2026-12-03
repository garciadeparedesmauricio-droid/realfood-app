-- =============================================================================
-- Catálogo de recetas, lote 8: las carnes que faltaban
--
-- 72 recetas: pollo con hueso, conejo, cortes de cerdo ibérico, pato,
-- codorniz y pintada, caza (ciervo, jabalí, perdiz, faisán), vísceras,
-- ternera picada y embutidos. Añade 24 ingredientes; chorizo, morcilla y
-- lacón quedan como procesado aceptable (amarillo). Carnes rojas, caza,
-- vísceras rojas y embutidos se limitan en la dieta mediterránea.
-- Se descarga de GitHub fijado al commit 4abc059 y se ejecuta aquí. Es idempotente.
-- =============================================================================

do $$
declare
  v_url text := 'https://raw.githubusercontent.com/garciadeparedesmauricio-droid/realfood-app/4abc059c92230c68bd4de951065b495dfd272400/scripts/catalog/out/catalog_8_meat.sql';
  v_res record;
begin
  perform extensions.http_set_curlopt('CURLOPT_TIMEOUT', '60');
  select status, content into v_res from extensions.http_get(v_url);
  if v_res.status <> 200 then
    raise exception 'No se pudo descargar las recetas de carne (lote 8): HTTP %', v_res.status;
  end if;
  execute v_res.content;
end;
$$;
