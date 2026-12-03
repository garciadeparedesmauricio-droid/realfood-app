-- Retira del catálogo la receta "Alubias blancas con lacón y verduras", que se
-- quedó sin foto (créditos de imágenes agotados). Mauri pidió quitarla si no
-- había foto. Se archiva en lugar de borrarla, sin DELETE. Aplicada el 2026-12-03.
update public.recipes
set status = 'archived', is_public = false
where slug = 'alubias-blancas-con-lacon-y-verduras' and image_path is null;
