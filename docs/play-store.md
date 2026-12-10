# Publicación en Google Play

La app Android es una **Trusted Web Activity (TWA)**: abre https://realfood-app.vercel.app a pantalla completa, sin barra del navegador. Cada cambio que se despliega en Vercel llega a la app sin publicar una versión nueva en Play.

| Dato | Valor |
| --- | --- |
| Nombre del paquete | `app.vercel.realfood_app.twa` (no se puede cambiar una vez publicado) |
| Versión | 1.0.0 (código 1) |
| SDK objetivo / mínimo | 36 (Android 16) / 24 (Android 7) |
| Clave de subida | alias `realfood-upload`, SHA-256 `4C:C6:CE:EC:80:88:55:F7:D3:69:ED:C4:4F:4E:1A:1D:E7:92:8E:E9:13:35:63:AA:C3:87:4F:A7:D1:4C:70:72` |
| Política de privacidad | https://realfood-app.vercel.app/privacidad |
| Eliminación de cuenta | https://realfood-app.vercel.app/eliminar-cuenta |

La clave de firma **no está en el repositorio**. Ver `android/README.md`.

## Digital Asset Links

`public/.well-known/assetlinks.json` enlaza el dominio con la app. Tiene la huella de la clave de subida. Cuando la app esté en Play Console, **añade también la huella SHA-256 de la clave de firma de apps de Google** (Play Console → Probar y publicar → Configuración → Integridad de la app → Firma de apps). Si falta, la app se abre con una barra de dirección arriba.

## Ficha de Play Store (español de España)

**Nombre de la app** (máx. 30): `Realfood: recetas comida real`

**Descripción breve** (máx. 80): `Recetas saludables, menú semanal con tus macros y lista de la compra automática.`

**Descripción completa:**

```
Realfood te ayuda a comer comida real sin complicarte: recetas con materia prima, aceite de oliva virgen extra y cero azúcares añadidos, un menú semanal ajustado a ti y la lista de la compra hecha sola.

RECETAS DE COMIDA REAL
• Más de 1.500 recetas de dieta mediterránea con foto.
• Filtra por tiempo, calorías, proteínas, tipo de comida, dieta, alergias e intolerancias, y por lo que tienes en la cocina (horno, airfryer, microondas o sin cocción).
• Ajusta las raciones de 1 a 6 personas y las cantidades se recalculan al momento.
• Macros y coste aproximado por ración en cada receta.

MENÚ SEMANAL A TU MEDIDA
• Calculamos tu gasto energético según tu edad, peso, altura, actividad y objetivo: perder grasa, mantenerte o ganar músculo.
• Genera un menú de desayuno, comida, merienda y cena que encaja con tus calorías y macros.
• ¿No te apetece un plato? Cámbialo por otro equivalente con un toque.

LISTA DE LA COMPRA AUTOMÁTICA
• Convierte tu menú en una lista de la compra que suma cantidades y agrupa por secciones del súper.
• Marca lo que ya tienes en la despensa.

ESCÁNER DE PRODUCTOS
• Escanea el código de barras de cualquier producto y descubre si es comida real, un procesado aceptable o un ultraprocesado, qué aditivos lleva y qué alternativa es mejor.

¿NO SABES QUÉ COCINAR?
• Haz fotos de tu nevera y te proponemos una receta con lo que tienes.

SEGUIMIENTO
• Apunta tu peso, tus medidas, el agua que bebes y las comidas que cumples.

Sin anuncios. Tus datos solo se usan para que la app funcione y puedes borrar tu cuenta cuando quieras.

La información nutricional es orientativa y no sustituye el consejo de un profesional sanitario.
```

**Categoría:** Comida y bebida (alternativa: Salud y bienestar).  
**Etiquetas:** recetas, alimentación saludable, planificador de comidas.  
**Correo de contacto:** el de la política de privacidad.

## Gráficos

En la carpeta del proyecto `realfood/play-store/`:

- `play-icon-512.png`: icono 512 × 512.
- `feature-graphic-1024x500.png`: gráfico destacado.
- `capturas/*.png`: capturas de teléfono 1080 × 1920 (mínimo 2, máximo 8).

## Cuestionarios de Play Console (respuestas)

- **Acceso a la app:** hay funciones con inicio de sesión. Da una cuenta de prueba (correo y contraseña) para el revisor.
- **Anuncios:** No contiene anuncios.
- **Clasificación de contenido:** categoría «Referencia, noticias o educación» / utilidad; sin violencia, sexo, drogas, apuestas ni interacción entre usuarios. Resultado esperado: PEGI 3.
- **Público objetivo:** 16 años o más (no dirigida a niños).
- **Apps de salud:** marcar «Nutrición y control de peso». No es dispositivo médico.
- **Seguridad de los datos:**
  - Se recogen: correo (cuenta), datos de salud y forma física (peso, medidas, objetivo, alergias), fotos (receta con fotos), interacciones en la app.
  - No se comparten con terceros para publicidad. Proveedores de servicio (Supabase, Vercel, Anthropic) cuentan como «encargados», no como «compartir».
  - Cifrado en tránsito: sí. El usuario puede pedir que se eliminen: sí (URL de eliminación de cuenta de arriba).
- **Servicios financieros, gobierno, noticias, COVID:** no.
