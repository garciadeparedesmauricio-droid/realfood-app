-- =============================================================================
-- Catálogo de recetas, lote 3: unas 1.500 recetas en total
--
-- 130 ingredientes nuevos y 1.476 recetas generadas por familias de platos
-- (scripts/catalog). El SQL de cada lote pesa unos 350 KB, así que se descarga
-- de GitHub fijado al commit dbcca9f y se ejecuta aquí. Los ficheros son
-- idempotentes y no borran nada.
-- =============================================================================

do $$
declare
  v_base  text := 'https://raw.githubusercontent.com/garciadeparedesmauricio-droid/realfood-app/dbcca9f9c68e9d0dd987354d41aa1f91c9b34376/scripts/catalog/out/';
  v_file  text;
  v_res   record;
begin
  perform extensions.http_set_curlopt('CURLOPT_TIMEOUT', '60');
  foreach v_file in array array[
    'catalog_3_ingredients.sql',
    'catalog_3_01.sql', 'catalog_3_02.sql', 'catalog_3_03.sql',
    'catalog_3_04.sql', 'catalog_3_05.sql', 'catalog_3_06.sql'
  ] loop
    select status, content into v_res from extensions.http_get(v_base || v_file);
    if v_res.status <> 200 then
      raise exception 'No se pudo descargar %: HTTP %', v_file, v_res.status;
    end if;
    execute v_res.content;
  end loop;
end;
$$;
