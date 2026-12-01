\set ON_ERROR_STOP 0
insert into auth.users (id, email, raw_user_meta_data) values
 ('aaaaaaaa-0000-0000-0000-000000000001','ana@example.com','{"full_name":"Ana"}'),
 ('bbbbbbbb-0000-0000-0000-000000000002','beto@example.com','{}');
select id, display_name, role from profiles order by display_name;

\echo '--- anon: recetas visibles (esperado 4)'
set role anon; select count(*) from recipes; select count(*) from recipe_ingredients; reset role;

\echo '--- Ana crea receta privada en borrador'
set role authenticated; set request.jwt.claim.sub = 'aaaaaaaa-0000-0000-0000-000000000001';
insert into recipes (author_id, title, servings) values ('aaaaaaaa-0000-0000-0000-000000000001','Tortilla de espinacas', 1);
insert into recipe_ingredients (recipe_id, ingredient_id, quantity, unit)
 select r.id, i.id, 2, 'unit' from recipes r, ingredients i where r.slug='tortilla-de-espinacas' and i.slug='huevo';
insert into recipe_ingredients (recipe_id, ingredient_id, quantity, unit)
 select r.id, i.id, 100, 'g' from recipes r, ingredients i where r.slug='tortilla-de-espinacas' and i.slug='espinacas-frescas';
select title, status, kcal_per_serving, protein_per_serving, cost_per_serving from recipes where slug='tortilla-de-espinacas';
\echo '--- Ana intenta escribir macros a mano (esperado: permission denied)'
update recipes set kcal_per_serving = 1 where slug='tortilla-de-espinacas';
\echo '--- Ana intenta hacerse admin (esperado: error)'
update profiles set role='admin' where id = auth.uid();
\echo '--- Ana intenta crear ingrediente oficial (esperado: RLS error)'
insert into ingredients (name_es) values ('Azúcar');
\echo '--- Ana crea ingrediente privado (ok)'
insert into ingredients (created_by, name_es, kcal_100g) values (auth.uid(), 'Mi pan de masa madre', 250);
\echo '--- Ana usa "unit" en un ingrediente sin peso por unidad (esperado: error)'
insert into recipe_ingredients (recipe_id, ingredient_id, quantity, unit)
 select r.id, i.id, 1, 'unit' from recipes r, ingredients i where r.slug='tortilla-de-espinacas' and i.slug='nueces';
\echo '--- Ana sube foto a su carpeta (ok) y a la de Beto (esperado: RLS error)'
insert into storage.objects (bucket_id, name) values ('recipe-images','aaaaaaaa-0000-0000-0000-000000000001/x/foto.webp');
insert into storage.objects (bucket_id, name) values ('recipe-images','bbbbbbbb-0000-0000-0000-000000000002/x/foto.webp');
insert into storage.objects (bucket_id, name) values ('recipe-images','official/x/foto.webp');

\echo '--- Beto: no ve el borrador de Ana ni su ingrediente privado (esperado 4 / 23)'
set request.jwt.claim.sub = 'bbbbbbbb-0000-0000-0000-000000000002';
select count(*) recetas from recipes; select count(*) ingredientes from ingredients;
\echo '--- Beto intenta añadir ingrediente a la receta de Ana (esperado: 0 filas o error)'
insert into recipe_ingredients (recipe_id, ingredient_id, quantity, unit)
 select r.id, i.id, 1, 'g' from recipes r, ingredients i where r.slug='tortilla-de-espinacas' and i.slug='sal';
\echo '--- Beto intenta borrar receta oficial (esperado DELETE 0)'
delete from recipes where slug='hummus-casero';
\echo '--- Beto marca favorito (ok)'
insert into favorite_recipes (profile_id, recipe_id) select auth.uid(), id from recipes where slug='hummus-casero';
\echo '--- Escalado de hummus a 8 raciones'
select name_es, quantity, unit, grams from get_scaled_recipe_ingredients((select id from recipes where slug='hummus-casero'), 8::smallint) limit 3;
\echo '--- Alérgenos de recetas'
select r.title, string_agg(a.allergen_code, ', ') from recipe_allergens a join recipes r on r.id=a.recipe_id group by 1;
reset role;

\echo '--- Admin promociona a Ana a editora (service role, sin auth.uid)'
reset request.jwt.claim.sub;
update profiles set role='editor' where id='aaaaaaaa-0000-0000-0000-000000000001';
\echo '--- Recalculo al cambiar raciones y precio de un ingrediente'
update recipes set servings = 4 where slug='salmon-al-horno-con-verduras';
update ingredients set price_per_kg = 20 where slug='salmon-fresco';
select title, servings, kcal_per_serving, cost_per_serving from recipes where slug='salmon-al-horno-con-verduras';
