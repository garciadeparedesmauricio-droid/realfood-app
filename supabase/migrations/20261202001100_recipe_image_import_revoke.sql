-- La importación de fotos se hace finalmente con migraciones normales.
-- Se retira el permiso de ejecución para que la función no sea accesible por API.
revoke execute on function public.import_recipe_images(uuid, jsonb) from anon, authenticated, public;
