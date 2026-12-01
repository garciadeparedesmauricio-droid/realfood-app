-- =============================================================================
-- Migración 10: separar las políticas de escritura "for all" en insert/update/delete
-- para que no se solapen con las de SELECT (aviso de rendimiento del Advisor).
-- PENDIENTE: borra y recrea políticas, así que Supabase pide confirmación.
-- Aplicar desde el SQL Editor o con `supabase db push`.
-- =============================================================================

-- -----------------------------------------------------------------------------
drop policy "allergens_write_editors" on public.allergens;
create policy "allergens_insert_editors" on public.allergens for insert to authenticated with check ((select private.is_editor()));
create policy "allergens_update_editors" on public.allergens for update to authenticated using ((select private.is_editor())) with check ((select private.is_editor()));
create policy "allergens_delete_editors" on public.allergens for delete to authenticated using ((select private.is_editor()));

drop policy "diets_write_editors" on public.diets;
create policy "diets_insert_editors" on public.diets for insert to authenticated with check ((select private.is_editor()));
create policy "diets_update_editors" on public.diets for update to authenticated using ((select private.is_editor())) with check ((select private.is_editor()));
create policy "diets_delete_editors" on public.diets for delete to authenticated using ((select private.is_editor()));

drop policy "kitchen_equipment_write_editors" on public.kitchen_equipment;
create policy "kitchen_equipment_insert_editors" on public.kitchen_equipment for insert to authenticated with check ((select private.is_editor()));
create policy "kitchen_equipment_update_editors" on public.kitchen_equipment for update to authenticated using ((select private.is_editor())) with check ((select private.is_editor()));
create policy "kitchen_equipment_delete_editors" on public.kitchen_equipment for delete to authenticated using ((select private.is_editor()));

drop policy "ingredient_allergens_write" on public.ingredient_allergens;
create policy "ingredient_allergens_insert" on public.ingredient_allergens for insert to authenticated
  with check ((select private.is_editor()) or exists (select 1 from public.ingredients i where i.id = ingredient_id and i.created_by = (select auth.uid())));
create policy "ingredient_allergens_delete" on public.ingredient_allergens for delete to authenticated
  using ((select private.is_editor()) or exists (select 1 from public.ingredients i where i.id = ingredient_id and i.created_by = (select auth.uid())));

drop policy "recipe_equipment_write" on public.recipe_equipment;
create policy "recipe_equipment_insert" on public.recipe_equipment for insert to authenticated with check (private.can_edit_recipe(recipe_id));
create policy "recipe_equipment_delete" on public.recipe_equipment for delete to authenticated using (private.can_edit_recipe(recipe_id));

drop policy "recipe_diets_write" on public.recipe_diets;
create policy "recipe_diets_insert" on public.recipe_diets for insert to authenticated with check (private.can_edit_recipe(recipe_id));
create policy "recipe_diets_delete" on public.recipe_diets for delete to authenticated using (private.can_edit_recipe(recipe_id));

drop policy "packaged_products_write_editors" on public.packaged_products;
create policy "packaged_products_insert_editors" on public.packaged_products for insert to authenticated with check ((select private.is_editor()));
create policy "packaged_products_update_editors" on public.packaged_products for update to authenticated using ((select private.is_editor())) with check ((select private.is_editor()));
create policy "packaged_products_delete_editors" on public.packaged_products for delete to authenticated using ((select private.is_editor()));

drop policy "packaged_product_allergens_write_editors" on public.packaged_product_allergens;
create policy "packaged_product_allergens_insert_editors" on public.packaged_product_allergens for insert to authenticated with check ((select private.is_editor()));
create policy "packaged_product_allergens_delete_editors" on public.packaged_product_allergens for delete to authenticated using ((select private.is_editor()));

