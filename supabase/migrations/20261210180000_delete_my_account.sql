-- =============================================================================
-- Borrado de cuenta por el propio usuario (requisito de Google Play).
--   · public.delete_my_account(): borra la fila de auth.users del usuario con
--     sesión. Todo lo suyo cae en cascada (profiles -> planes, listas,
--     seguimiento, escaneos...). Sus recetas públicas quedan sin autor
--     (recipes.author_id on delete set null).
--   · Los archivos de Storage los borra antes la app con la sesión del usuario
--     (las políticas *_delete_own lo permiten).
-- =============================================================================

create or replace function public.delete_my_account()
returns void
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_uid uuid := auth.uid();
begin
  if v_uid is null then
    raise exception 'Sesión no iniciada' using errcode = '42501';
  end if;

  delete from auth.users where id = v_uid;
end;
$$;

comment on function public.delete_my_account() is
  'Borra la cuenta del usuario con sesión y, en cascada, todos sus datos.';

revoke all on function public.delete_my_account() from public, anon;
grant execute on function public.delete_my_account() to authenticated;
