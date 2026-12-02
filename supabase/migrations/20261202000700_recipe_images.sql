-- =============================================================================
-- Fotos de las recetas del catálogo
--
-- Fotos de comida generadas con IA (estilo editorial, luz natural, 4:3).
-- image_path admite una URL completa; las fotos que suben los usuarios siguen
-- siendo rutas del bucket recipe-images.
-- Solo rellena las recetas que aún no tienen foto.
-- =============================================================================

update public.recipes r
set image_path = v.url
from (values
  ('albondigas-de-ternera-en-salsa-de-tomate', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061316_616aaccd-c2ae-4df3-ae4e-22b2e0d91883.jpeg'),
  ('alubias-blancas-con-verduras', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061316_2a07363b-5fbd-4237-9a0c-e3ee498241f0.jpeg'),
  ('batido-de-cacao-platano-y-bebida-de-soja', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_060836_99ca5c7c-68ca-4393-a35b-7a9292ffb904.jpeg'),
  ('batido-de-fresa-platano-y-avena', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061319_cc691e40-3595-4969-998e-8f497fac4007.jpeg'),
  ('berenjenas-rellenas-de-lentejas', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061319_209229b2-8701-44f7-8695-bfd646c0012a.jpeg'),
  ('bol-de-queso-batido-con-frutos-rojos-y-chia', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_060835_f935f004-f9bc-47a1-9eea-1c16c1567d35.jpeg'),
  ('bol-de-quinoa-alubias-aguacate-y-zanahoria', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_060837_0274d1db-3161-4ada-9c0d-36e21096393a.jpeg'),
  ('coliflor-asada-con-garbanzos-y-tahini', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061318_b2a367cf-20f4-41db-b573-4eba584e4710.jpeg'),
  ('crema-de-calabacin', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_060943_28dfb33c-721e-4e37-804c-d6d1967d11fa.jpeg'),
  ('crema-de-calabaza-con-pipas', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061316_0d9d7de0-aef1-47d6-815d-91a2259414d0.jpeg'),
  ('curry-suave-de-garbanzos-y-espinacas', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_060837_0673c1c2-b867-422a-8807-af2927a39e35.jpeg'),
  ('cuscus-integral-con-verduras-y-garbanzos', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061316_91909f93-4a23-45fc-a57f-0d7ca123f749.jpeg'),
  ('datiles-rellenos-de-crema-de-cacahuete', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061421_7b0dd156-a48d-446a-900c-12320c4e9ead.jpeg'),
  ('edamame-con-sal-y-limon', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061420_24f02617-dcf1-44cb-9bfe-efdb76e13e34.jpeg'),
  ('ensalada-caprese', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061420_ddaefd31-34b2-4a21-9405-91def107adae.jpeg'),
  ('ensalada-de-garbanzos-con-pepino-tomate-y-aguacate', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_060943_2046de72-ce37-4019-bf27-6e104db05713.jpeg'),
  ('ensalada-de-lentejas-con-salmon', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061420_bfe49002-8542-490b-b8b5-9e86d050e57c.jpeg'),
  ('ensalada-de-quinoa-edamame-y-aguacate', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061420_6012596c-8ca2-499a-86ae-a908858f2080.jpeg'),
  ('ensalada-griega-con-garbanzos', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061421_4ce713d2-0486-4731-b6d7-6b5790e6ad52.jpeg'),
  ('ensalada-templada-de-lentejas-y-huevo', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_060837_37b04a6c-a42e-4fb0-8731-f70b58abf155.jpeg'),
  ('gachas-de-avena-con-platano-y-nueces', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_060943_709210af-5188-41d4-8406-8108ff7a84a7.jpeg'),
  ('garbanzos-con-espinacas', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_060646_3862d81a-9d6b-4e6e-90a9-2fac2000e434.jpeg'),
  ('hamburguesas-de-lentejas-y-avena', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061421_30052c32-63d5-4af1-b137-a70263e1e41e.jpeg'),
  ('huevos-al-plato-con-tomate-y-pimiento', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061420_86a5a36b-341a-45ed-b0b2-dacf77f49598.jpeg'),
  ('huevos-cocidos-con-pimenton', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061551_67531fd4-8526-4701-b9a7-a4af3c34be6e.jpeg'),
  ('huevos-revueltos-con-aguacate-y-tomate', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061551_c36740c2-3740-4661-bf80-400690be02af.jpeg'),
  ('hummus-casero', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_060838_c0628c91-f9f4-454a-b17b-5e310866f972.jpeg'),
  ('hummus-casero-con-crudites', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061550_2bdcd9c2-4c08-4c55-ad26-7ab78b2eedcd.jpeg'),
  ('kiwi-y-almendras', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061551_b1bb9de3-ac59-4af6-a8c2-8e06e62c1c50.jpeg'),
  ('langostinos-al-ajillo-con-judias-verdes', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061552_56a4ebc4-7c65-4c2d-9cc9-7baef509b69a.jpeg'),
  ('lentejas-estofadas-con-verduras', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_060837_57aafe39-c0b4-4fd8-bce7-3455600506ac.jpeg'),
  ('lomo-a-la-plancha-con-pimientos-y-patata', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061551_2152cf2f-0afd-406b-a106-a7cdde6f4bd4.jpeg'),
  ('manzana-con-almendras', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_060944_3e91a9dc-b21a-4617-b659-624e877b016c.jpeg'),
  ('merluza-al-horno-con-patata-y-pimiento', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_060943_a55a8321-5618-4cd8-8023-f27d4002469e.jpeg'),
  ('merluza-en-salsa-verde-con-guisantes', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061549_feeb264d-62b9-4622-9257-d9ca4eaf905d.jpeg'),
  ('naranja-con-canela-y-pipas-de-calabaza', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061551_e55436ce-54c8-4945-80d1-5eca3e38e57b.jpeg'),
  ('pasta-integral-con-brocoli-y-parmesano', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061655_c67b8ca3-1fcb-4631-a567-27b0028f998b.jpeg'),
  ('pasta-integral-con-tomate-y-atun', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_060945_63708b8a-38af-4ffe-82af-ab71d0d27afe.jpeg'),
  ('pavo-a-la-plancha-con-boniato-asado-y-ensalada', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_060943_e675e149-c743-42bd-bafd-92a0bc58d4c6.jpeg'),
  ('pavo-al-curry-con-calabacin', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061656_8d1f00b4-dfa7-4012-bf6a-9c771ad7128b.jpeg'),
  ('pera-con-queso-feta-y-nueces', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061656_69bbf7b2-2007-4bb6-b7e8-39c7fbf98384.jpeg'),
  ('pisto-con-huevo', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061657_9750238b-17e9-474c-9481-041c8cfcd5d3.jpeg'),
  ('pollo-al-curry-con-leche-de-coco-y-arroz-integral', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061657_7f251a7a-bc31-46ab-8ed9-2f24abad395d.jpeg'),
  ('pollo-al-horno-con-boniato-y-brocoli', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061656_fc2d6ab0-39c7-493b-aef0-d3ed3fd8ccf1.jpeg'),
  ('pollo-especiado-en-airfryer-con-arroz-integral', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_060835_ba00e24b-f1c8-4816-a02e-e4ad885fd259.jpeg'),
  ('porridge-de-avena-con-bebida-de-soja-manzana-y-canela', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061046_09a05072-39a2-414a-9a08-011a00f0f787.jpeg'),
  ('porridge-de-avena-con-leche-platano-y-cacao', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061656_4a870df1-5f4c-4339-af0b-a8b7c79772d8.jpeg'),
  ('pudin-de-chia-con-bebida-de-soja-y-fresas', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061655_933f9eba-7634-4308-b35b-8b5ffbe7e37f.jpeg'),
  ('revuelto-de-huevos-con-espinacas-y-champinones', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061044_875a7e11-1e3b-404f-a70c-90b5f7b7befd.jpeg'),
  ('salmon-al-horno-con-esparragos-y-limon', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_060646_01da6b90-fc5c-466c-82ac-754f5218a057.jpeg'),
  ('salmon-al-horno-con-verduras', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_060944_d995b86a-8c34-4d3a-bbbb-8a033c8a7257.jpeg'),
  ('salteado-de-edamame-setas-y-espinacas', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061856_05c9fdc5-c89e-4e31-8c13-94d20c8c7b50.jpeg'),
  ('salteado-de-tofu-champinones-y-espinacas', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061045_13f8c76f-0d74-4f68-8f99-d044b90e0a1f.jpeg'),
  ('tofu-al-horno-con-pimiento-y-calabacin', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061045_51c31fd8-6e26-4fb6-be71-e7c60cdb4287.jpeg'),
  ('tofu-marinado-con-jengibre-y-judias-verdes', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061858_d194cce4-9a4d-4e1c-9590-30541e2316b0.jpeg'),
  ('tofu-revuelto-con-curcuma-y-espinacas', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_060645_7d231a5b-3608-4dcf-b95c-a1a977677f53.jpeg'),
  ('tofu-salteado-con-brocoli-y-arroz-integral', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061045_c96a454b-88e4-460c-a15c-7ed4c99ea104.jpeg'),
  ('tortilla-de-patata-y-calabacin', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061045_ea8848b2-438a-4527-aff6-6fe1f7ee937e.jpeg'),
  ('tortilla-francesa-con-espinacas-y-feta', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061856_c3825e93-ade0-427f-8255-5f259b701fa7.jpeg'),
  ('tortitas-de-avena-y-platano', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061044_e3153bb9-ceeb-40f6-b36c-73909a3de047.jpeg'),
  ('tostada-integral-con-sardinas-y-tomate', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061857_48b11d18-12a6-414e-bf0f-7c6bb8aa1439.jpeg'),
  ('tostadas-con-crema-de-cacahuete-y-platano', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061857_3c9fc171-9b56-4b03-9768-b5f40c4bfdff.jpeg'),
  ('tostadas-integrales-con-aguacate-y-tomate', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061044_070785ea-abaf-4c77-bb6d-cdecbb202f92.jpeg'),
  ('wok-de-tofu-y-brocoli-con-sesamo', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061857_457fdda7-ff76-4609-b5a6-c4d54071b800.jpeg'),
  ('yogur-con-kiwi-avena-y-pipas-de-calabaza', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061856_98141bd5-d83c-4cb2-9e23-98083249fe97.jpeg'),
  ('yogur-natural-con-nueces-y-canela', 'https://d8j0ntlcm91z4.cloudfront.net/user_3LsTuA68VC81hZGxrYOtdiR8bg6/hf_20261202_061317_49d4d5e7-7efe-43f6-a843-86bfc46521bf.jpeg')
) as v(slug, url)
where r.slug = v.slug
  and r.image_path is null;
