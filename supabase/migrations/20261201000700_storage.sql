-- =============================================================================
-- Fase 1 · Migración 7: Storage para fotos de recetas y avatares
--
-- Estructura de rutas:
--   recipe-images/official/<recipe_id>/<archivo>   -> solo editores
--   recipe-images/<user_id>/<recipe_id>/<archivo>  -> el propio usuario
--   avatars/<user_id>/<archivo>                    -> el propio usuario
-- =============================================================================

insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values
  ('recipe-images', 'recipe-images', true, 5242880,  array['image/jpeg', 'image/png', 'image/webp']),
  ('avatars',       'avatars',       true, 2097152,  array['image/jpeg', 'image/png', 'image/webp'])
on conflict (id) do update
set public = excluded.public,
    file_size_limit = excluded.file_size_limit,
    allowed_mime_types = excluded.allowed_mime_types;

-- Lectura pública (los buckets son públicos; esta política cubre la API list/download).
create policy "recipe_images_public_read" on storage.objects
  for select to anon, authenticated
  using (bucket_id in ('recipe-images', 'avatars'));

-- Subida, cambio y borrado: en la carpeta propia, o en "official" si eres editor.
create policy "recipe_images_insert" on storage.objects
  for insert to authenticated
  with check (
    bucket_id = 'recipe-images'
    and (
      (storage.foldername(name))[1] = (select auth.uid())::text
      or ((storage.foldername(name))[1] = 'official' and (select public.is_editor()))
    )
  );

create policy "recipe_images_update" on storage.objects
  for update to authenticated
  using (
    bucket_id = 'recipe-images'
    and (
      (storage.foldername(name))[1] = (select auth.uid())::text
      or ((storage.foldername(name))[1] = 'official' and (select public.is_editor()))
    )
  );

create policy "recipe_images_delete" on storage.objects
  for delete to authenticated
  using (
    bucket_id = 'recipe-images'
    and (
      (storage.foldername(name))[1] = (select auth.uid())::text
      or ((storage.foldername(name))[1] = 'official' and (select public.is_editor()))
    )
  );

create policy "avatars_insert_own" on storage.objects
  for insert to authenticated
  with check (bucket_id = 'avatars' and (storage.foldername(name))[1] = (select auth.uid())::text);

create policy "avatars_update_own" on storage.objects
  for update to authenticated
  using (bucket_id = 'avatars' and (storage.foldername(name))[1] = (select auth.uid())::text);

create policy "avatars_delete_own" on storage.objects
  for delete to authenticated
  using (bucket_id = 'avatars' and (storage.foldername(name))[1] = (select auth.uid())::text);
