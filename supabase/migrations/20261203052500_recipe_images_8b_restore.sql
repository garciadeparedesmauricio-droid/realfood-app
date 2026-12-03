-- =============================================================================
-- Fotos que faltaban del lote 8 (tras recargar créditos de Higgsfield)
--
-- Enlaza las 3 fotos pendientes y vuelve a publicar la receta de alubias con
-- lacón, que se había archivado por no tener foto (migración 20261203052000).
-- Solo toca recetas que aún no tienen foto.
-- =============================================================================

update public.recipes r set image_path=v.url from (values
  ('morcilla-de-cebolla-con-pimientos-asados','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_052340_b6586d8a-c546-48f1-a87e-6d5b07018cd6.jpeg'),
  ('revuelto-de-morcilla-con-pinones-y-manzana','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_052344_591a36d1-98d5-48cc-876f-d77d0bf83b36.jpeg'),
  ('alubias-blancas-con-lacon-y-verduras','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_052340_07ca0fc5-a613-409c-87d3-8e1c4914657d.jpeg')
) as v(slug,url)
where r.slug=v.slug and r.image_path is null;

-- Vuelve a publicar la receta de alubias ahora que tiene foto.
update public.recipes
set status = 'published', is_public = true
where slug = 'alubias-blancas-con-lacon-y-verduras'
  and status = 'archived'
  and image_path is not null;
