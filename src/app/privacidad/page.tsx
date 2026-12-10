import type { Metadata } from "next";
import Link from "next/link";

import { LEGAL } from "@/lib/legal";

export const metadata: Metadata = {
  title: "Política de privacidad",
  description: `Qué datos trata ${LEGAL.appName}, para qué y cómo ejercer tus derechos.`,
};

export default function PrivacyPage() {
  const mail = (
    <a className="underline" href={`mailto:${LEGAL.contactEmail}`}>
      {LEGAL.contactEmail}
    </a>
  );

  return (
    <article className="mx-auto max-w-2xl space-y-5 text-sm leading-relaxed [&_h2]:mt-6 [&_h2]:text-lg [&_h2]:font-semibold [&_ul]:list-disc [&_ul]:space-y-1 [&_ul]:pl-5">
      <h1 className="text-2xl font-bold tracking-tight">Política de privacidad</h1>
      <p className="text-muted-foreground">Última actualización: {LEGAL.lastUpdated}</p>

      <p>
        Esta política explica cómo {LEGAL.appName} (la web y la app para Android) trata tus datos
        personales, conforme al Reglamento General de Protección de Datos (RGPD) y a la Ley
        Orgánica 3/2018 (LOPDGDD).
      </p>

      <h2>Responsable</h2>
      <p>
        {LEGAL.controllerName}. Contacto: {mail}.
      </p>

      <h2>Qué datos tratamos</h2>
      <ul>
        <li>
          <strong>Cuenta:</strong> correo electrónico y contraseña (cifrada; nunca la vemos).
        </li>
        <li>
          <strong>Perfil nutricional:</strong> sexo, fecha de nacimiento o edad, peso, altura,
          nivel de actividad, objetivo, alergias, intolerancias, dietas y equipamiento de cocina.
          Son datos de salud y solo los tratamos con tu consentimiento, que das al rellenarlos.
        </li>
        <li>
          <strong>Uso de la app:</strong> menús semanales, recetas guardadas, listas de la compra,
          despensa, registro de comidas, agua, peso y medidas.
        </li>
        <li>
          <strong>Fotos:</strong> las que subes para crear una receta con fotos y, en su caso,
          tu foto de perfil.
        </li>
        <li>
          <strong>Escáner:</strong> los códigos de barras de los productos que escaneas. La cámara
          solo se usa mientras escaneas o haces una foto; no grabamos vídeo.
        </li>
      </ul>
      <p>
        No usamos publicidad, no vendemos datos y no hacemos perfiles comerciales. No recogemos
        tu ubicación ni tus contactos.
      </p>

      <h2>Para qué los usamos</h2>
      <ul>
        <li>Darte acceso a tu cuenta y guardar tu información (ejecución del servicio).</li>
        <li>
          Calcular tu gasto energético y tus macros, y generar menús y listas de la compra
          (consentimiento explícito para los datos de salud).
        </li>
        <li>Mantener la seguridad del servicio y corregir errores (interés legítimo).</li>
      </ul>

      <h2>Con quién se comparten</h2>
      <p>Solo con los proveedores que necesitamos para que la app funcione, que actúan como encargados del tratamiento:</p>
      <ul>
        <li>
          <strong>Supabase</strong> (base de datos, cuentas y archivos), con servidores en la Unión
          Europea (Irlanda).
        </li>
        <li>
          <strong>Vercel</strong> (alojamiento de la web), que procesa las peticiones en la Unión
          Europea.
        </li>
        <li>
          <strong>Anthropic</strong> (inteligencia artificial): solo cuando usas «Receta con fotos»,
          le enviamos esas fotos y tus alergias y dietas para proponer la receta. Anthropic no las
          usa para entrenar sus modelos. Puede implicar una transferencia a EE. UU. amparada en
          cláusulas contractuales tipo de la Comisión Europea.
        </li>
        <li>
          <strong>Open Food Facts</strong>: al escanear consultamos el código de barras en su base
          de datos abierta. No enviamos ningún dato tuyo.
        </li>
      </ul>

      <h2>Cuánto tiempo los guardamos</h2>
      <p>
        Mientras tengas la cuenta. Si la eliminas, borramos tus datos de forma inmediata y
        definitiva; las copias de seguridad técnicas se sobrescriben en un máximo de 30 días.
      </p>

      <h2>Tus derechos</h2>
      <p>
        Puedes acceder a tus datos, corregirlos, borrarlos, limitar u oponerte a su uso, pedir su
        portabilidad y retirar tu consentimiento cuando quieras escribiendo a {mail}. Puedes
        eliminar la cuenta tú mismo desde{" "}
        <Link className="underline" href="/eliminar-cuenta">
          Eliminar cuenta
        </Link>
        . Si crees que no hemos atendido bien tu solicitud, puedes reclamar ante la Agencia
        Española de Protección de Datos (aepd.es).
      </p>

      <h2>Menores</h2>
      <p>La app está dirigida a mayores de 16 años.</p>

      <h2>Seguridad</h2>
      <p>
        Las conexiones van cifradas (HTTPS) y cada usuario solo puede ver sus propios datos
        gracias a reglas de seguridad en la base de datos.
      </p>

      <h2>Aviso</h2>
      <p>
        La información nutricional es orientativa y no sustituye el consejo de un profesional
        sanitario.
      </p>

      <h2>Cambios</h2>
      <p>Si cambiamos esta política, actualizaremos la fecha de arriba y te avisaremos en la app.</p>
    </article>
  );
}
