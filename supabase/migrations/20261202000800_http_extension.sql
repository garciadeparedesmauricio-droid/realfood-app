-- =============================================================================
-- Extensión http para cargar el catálogo de recetas
--
-- Los lotes grandes del catálogo (cientos de recetas) se guardan en el
-- repositorio (scripts/catalog/out/*.sql) y se cargan desde Postgres con
-- extensions.http_get() apuntando a un commit concreto, en vez de pegarlos
-- enteros en el editor SQL.
-- Solo el rol postgres puede usar las funciones http: ni anon ni authenticated.
-- =============================================================================

create extension if not exists http with schema extensions;

do $$
declare
  f regprocedure;
begin
  for f in
    select p.oid::regprocedure
    from pg_proc p
    join pg_namespace n on n.oid = p.pronamespace
    where n.nspname = 'extensions'
      and (p.proname like 'http%' or p.proname in ('urlencode', 'bytea_to_text', 'text_to_bytea'))
  loop
    execute format('revoke execute on function %s from public, anon, authenticated', f);
  end loop;
end;
$$;
