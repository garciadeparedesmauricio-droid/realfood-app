-- =============================================================================
-- Fotos del catálogo de recetas, lote 7 (cordero, cabrito y ternera)
--
-- Enlaza las 53 fotos generadas (calidad media) con sus recetas por slug.
-- Solo rellena recetas que aún no tienen foto.
-- =============================================================================

-- Fotos del lote 7 (cordero, cabrito y ternera)
update public.recipes r set image_path=v.url from (values
  ('pierna-de-cordero-asada-con-patatas-panaderas','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043228_a985e248-e50f-447c-ba0f-54d309ae39bb.jpeg'),
  ('paletilla-de-cordero-lechal-al-horno-con-romero','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043227_55ec7935-6779-4070-b78b-39be401c25d1.jpeg'),
  ('chuletillas-de-cordero-a-la-plancha-con-pimientos-asados','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043325_5d1416dc-ca5c-4f16-9995-3d10f6248bd3.jpeg'),
  ('chuletillas-de-cordero-en-freidora-de-aire-con-patatas','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043227_99d76a22-2735-4ce5-8bac-a6d9861903fa.jpeg'),
  ('caldereta-de-cordero','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043228_f328229a-b266-47a1-9fa4-777825fd1461.jpeg'),
  ('cordero-al-chilindron','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043325_74e1b156-0b70-4f90-8fa6-373f6c27a085.jpeg'),
  ('cordero-guisado-con-garbanzos-y-comino','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043227_503a8920-44fe-4c76-9bd8-86571d3e0bb2.jpeg'),
  ('tajin-de-cordero-con-datiles-y-almendras','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043325_b9aee014-e436-4cc3-b60c-1d3da891630d.jpeg'),
  ('albondigas-de-cordero-con-hierbabuena-y-salsa-de-yogur','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043227_8f5ee274-aaeb-400e-88f2-0a57439c064d.jpeg'),
  ('kofta-de-cordero-con-ensalada-de-pepino-y-tomate','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043228_4a2fe59c-596b-464a-8b17-a55e6eb24d8c.jpeg'),
  ('hamburguesa-de-cordero-con-queso-feta-y-rucula','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043327_b8bd22f5-b0f9-4c8c-b3c1-a50cd0d4b7ca.jpeg'),
  ('musaka-ligera-de-cordero-y-berenjena','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043227_f4d2b4c9-ca11-43f8-ac83-721bad36adde.jpeg'),
  ('pastel-de-cordero-y-boniato','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043326_3b3dbaa5-438c-495f-93bd-602803286976.jpeg'),
  ('brochetas-de-cordero-con-pimiento-y-cebolla','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043326_25c05535-ee85-4fda-b242-de434a1aa7ce.jpeg'),
  ('estofado-de-cordero-con-alcachofas-y-guisantes','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043326_7fe3cbe3-11f6-4b58-a996-18f4e1e801a1.jpeg'),
  ('cordero-con-cuscus-integral-y-verduras','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043325_f9c28aef-4fbb-4910-95d4-49407190acae.jpeg'),
  ('lentejas-con-cordero-y-verduras','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043404_16776003-ac7f-43da-ae70-c2afd6b40078.jpeg'),
  ('ensalada-templada-de-cordero-garbanzos-y-espinacas','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043404_95e7fd27-4a1b-43be-b119-f0e975f0d234.jpeg'),
  ('cabrito-asado-al-horno-con-patatas','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043404_3e2e6a24-9f0f-4085-bb58-3ce4a1f4811a.jpeg'),
  ('cabrito-al-ajillo','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043404_0e99c6cb-c36d-437d-b589-5598d39bb560.jpeg'),
  ('caldereta-de-cabrito','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043403_60808c65-4b06-4633-abb7-97beee1f36d1.jpeg'),
  ('cabrito-en-salsa-de-almendras','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043405_fe7bc8ba-2653-42ec-b83d-0b240aca3d5d.jpeg'),
  ('cabrito-con-ajos-y-pimientos-del-piquillo','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043403_a39de889-74ac-49a7-a48f-adf4fa38ac7c.jpeg'),
  ('cabrito-estofado-con-setas','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043404_e353c324-c139-40c8-8dd2-b96c83eea71d.jpeg'),
  ('cabrito-guisado-con-patatas','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043441_699b3447-d846-4c87-a14b-795a00ae7039.jpeg'),
  ('cabrito-a-las-hierbas-con-verduras-asadas','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043441_efb209d5-98c3-4639-909b-ebc4aa905e89.jpeg'),
  ('arroz-meloso-con-cabrito-y-verduras','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043440_9f71bf69-4457-4d51-8332-82c47ddead16.jpeg'),
  ('cabrito-al-limon-con-alcachofas','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043440_4cc0fb8e-93a9-475c-a7eb-6025a406e641.jpeg'),
  ('curry-suave-de-cabrito-con-arroz-basmati-integral','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043440_d9d990cd-71f2-4221-ad4d-cb4c8cddcb1f.jpeg'),
  ('cabrito-con-garbanzos-y-espinacas','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043440_b5e6772d-4c81-407b-a915-f9911c82a3f1.jpeg'),
  ('carrilleras-de-ternera-guisadas-con-verduras','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043440_1aac78e0-1c94-40ec-ae58-c2a4460d65dc.jpeg'),
  ('carrilleras-de-ternera-con-pure-de-boniato','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043515_91e0895c-20d4-4987-8cc8-7a028932e894.jpeg'),
  ('morcillo-de-ternera-guisado-con-zanahorias','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043518_e161a65e-37d0-4f6e-9651-1f1a0cdd740f.jpeg'),
  ('morcillo-de-ternera-al-estilo-ossobuco','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043516_9d1e461f-4ca2-4d61-a482-90c25d7c2b9a.jpeg'),
  ('rabo-de-ternera-estofado','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043515_8cad0913-e958-42f6-be4a-404f55bed9d4.jpeg'),
  ('ternera-guisada-con-patatas','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043516_3b5ab8db-f3f2-4759-a70b-8e8685ed6e7a.jpeg'),
  ('estofado-de-ternera-con-guisantes-y-zanahoria','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043515_67a3fe35-bc1e-4479-94af-51d287e2f88a.jpeg'),
  ('fricando-de-ternera-con-setas','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043515_64055a46-d1c2-4df5-8976-0206b8a3d6be.jpeg'),
  ('goulash-de-ternera-con-pimenton','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043552_294c01ce-3715-46d4-974d-1c3c4448da3d.jpeg'),
  ('solomillo-de-ternera-con-pimientos-del-piquillo','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043552_e9d0e281-b35a-47fd-94bf-0958afc3941d.jpeg'),
  ('solomillo-de-ternera-con-salsa-de-setas','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043553_17b11b0e-a616-4765-be46-085edb131083.jpeg'),
  ('brochetas-de-solomillo-de-ternera-en-freidora-de-aire','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043552_842b577c-57e2-477f-8d7e-adeff03afaef.jpeg'),
  ('entrecot-a-la-plancha-con-ensalada-y-patatas-asadas','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043553_34446bcd-fdb7-4098-8e27-ba98ec6393c0.jpeg'),
  ('tagliata-de-ternera-con-rucula-y-parmesano','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043553_56d92681-f69b-41e7-b559-40746464a362.jpeg'),
  ('ensalada-templada-de-ternera-con-aguacate','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043553_23a41674-237c-41b1-b2a2-bd1847040757.jpeg'),
  ('fajitas-de-ternera-con-pimientos-y-cebolla','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043600_1ec3c9f0-2b11-49d1-b36d-11ad94eb1420.jpeg'),
  ('chili-de-ternera-con-alubias-rojas','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043634_00a99c96-8477-4311-9dc1-c44ac7b12c8d.jpeg'),
  ('berenjenas-rellenas-de-ternera','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043634_9dc61f3e-2ece-4cb8-ac55-d875cb3d2e7a.jpeg'),
  ('pimientos-rellenos-de-ternera-y-arroz-integral','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043634_1e0133e5-32f9-47fe-84ba-59ce45db0ef7.jpeg'),
  ('hamburguesa-de-ternera-casera-con-pan-integral','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043633_93a1d211-3c70-44c4-9511-18f7e79d342f.jpeg'),
  ('pasta-integral-a-la-bolonesa-de-ternera','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043635_62ab44e4-bc53-4756-ad63-832ed3b709e5.jpeg'),
  ('puchero-de-ternera-y-garbanzos','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043634_f6ec11c9-6f26-4875-8437-c71fa528697f.jpeg'),
  ('ternera-en-salsa-de-almendras','https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261203_043634_099457d9-d4aa-4145-bec0-4d4c2ca7c833.jpeg')
) as v(slug,url)
where r.slug=v.slug and r.image_path is null;
