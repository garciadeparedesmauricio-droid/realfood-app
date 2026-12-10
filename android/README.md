# App Android (Trusted Web Activity)

Proyecto generado con [Bubblewrap](https://github.com/GoogleChromeLabs/bubblewrap) a partir de `twa-manifest.json`. Envuelve la PWA de https://realfood-app.vercel.app.

## Compilar una versión nueva

Solo hace falta cuando cambia algo nativo (nombre, icono, colores, SDK objetivo). Los cambios de la web llegan solos.

1. Sube `appVersionCode` (y `appVersionName`) en `twa-manifest.json`.
2. Regenera el proyecto: `bubblewrap update --skipVersionUpgrade` (o edita `app/build.gradle`).
3. Compila con JDK 17 y el SDK de Android 36:

   ```bash
   export JAVA_HOME=/ruta/a/jdk-17 ANDROID_HOME=/ruta/a/android-sdk
   ./gradlew bundleRelease
   ```

4. Firma el AAB con la clave de subida:

   ```bash
   jarsigner -sigalg SHA256withRSA -digestalg SHA-256 \
     -keystore realfood-upload.keystore \
     app/build/outputs/bundle/release/app-release.aab realfood-upload
   ```

## Clave de firma

`realfood-upload.keystore` **no se sube nunca al repositorio** (está en `.gitignore`). Mauri la tiene en su Mac, en `Escritorio/Nutricion/realfood-android-firma/`, junto con la contraseña. Con la firma de apps de Google Play activada, si se pierde se puede pedir a Google que la restablezca.
