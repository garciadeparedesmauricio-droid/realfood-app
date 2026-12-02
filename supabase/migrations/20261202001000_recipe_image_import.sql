-- Importación temporal de fotos de recetas.
-- Las fotos generadas están en un CDN externo y se enlazan por lotes desde un
-- proceso externo. Para no abrir escritura a anon, la función exige un token
-- de un solo uso guardado en una tabla sin políticas (nadie puede leerla vía
-- API) y que caduca a las pocas horas. Solo rellena recetas sin foto y solo
-- acepta URLs del CDN de las fotos generadas.

create table if not exists public.import_tokens (
  token uuid primary key default gen_random_uuid(),
  purpose text not null,
  expires_at timestamptz not null default now() + interval '12 hours',
  created_at timestamptz not null default now()
);

alter table public.import_tokens enable row level security;
revoke all on public.import_tokens from anon, authenticated;

create or replace function public.import_recipe_images(p_token uuid, p_items jsonb)
returns integer
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_count integer;
begin
  if not exists (
    select 1 from public.import_tokens t
    where t.token = p_token and t.purpose = 'recipe_images' and t.expires_at > now()
  ) then
    raise exception 'unauthorized' using errcode = '42501';
  end if;

  if jsonb_typeof(p_items) <> 'array' or jsonb_array_length(p_items) > 500 then
    raise exception 'invalid payload' using errcode = '22023';
  end if;

  update public.recipes r
     set image_path = i.url
    from (
      select e->>'slug' as slug, e->>'url' as url
        from jsonb_array_elements(p_items) e
    ) i
   where r.slug = i.slug
     and r.image_path is null
     and i.url ~ '^https://d8j0ntlcm91z4\.cloudfront\.net/[A-Za-z0-9_/-]+\.jpeg$';

  get diagnostics v_count = row_count;
  return v_count;
end;
$$;

revoke execute on function public.import_recipe_images(uuid, jsonb) from public;
grant execute on function public.import_recipe_images(uuid, jsonb) to anon;
