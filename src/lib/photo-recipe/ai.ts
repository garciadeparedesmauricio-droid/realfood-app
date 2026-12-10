import "server-only";

import Anthropic from "@anthropic-ai/sdk";
import { zodOutputFormat } from "@anthropic-ai/sdk/helpers/zod";

import { PhotoRecipeOutput } from "./schema";

/** Modelo de visión. Se puede cambiar con la variable ANTHROPIC_MODEL sin tocar código. */
export const PHOTO_RECIPE_MODEL = process.env.ANTHROPIC_MODEL || "claude-opus-5-5";

export type CatalogIngredient = {
  slug: string;
  name_es: string;
  unit_weight_g: number | null;
};

export type PhotoInput = { mediaType: "image/jpeg" | "image/png" | "image/webp"; base64: string };

export type GenerateParams = {
  mode: "ingredients" | "dish";
  /** Enfoque de esta propuesta cuando se piden varias recetas a la vez. */
  variant?: RecipeVariant;
  servings: number;
  notes: string | null;
  photos: PhotoInput[];
  catalog: CatalogIngredient[];
  profile: {
    allergens: string[];
    diets: string[];
    equipment: string[];
  };
};

export class PhotoRecipeError extends Error {}

const SYSTEM_RULES = `Eres el chef y nutricionista de una app española de recetas de "comida real".
A partir de las fotos del usuario propones UNA receta casera, saludable y realista, en español de España.

Reglas de comida real (obligatorias):
- Prioriza materia prima sin procesar: verduras, frutas, legumbres, huevos, pescado, carne fresca, frutos secos, cereales integrales.
- La grasa de cocinar es aceite de oliva virgen extra. Nunca aceites refinados de semillas, margarina ni azúcar añadido, siropes o edulcorantes.
- Harinas y panes, solo integrales de verdad. Lácteos naturales sin azúcar.
- Si en las fotos aparece un ultraprocesado (bollería, refrescos, embutido de baja calidad, salsas industriales…), no lo uses y propón una alternativa real.
- Puedes dar por hecho que en casa hay básicos de despensa: AOVE, sal, pimienta, especias secas, ajo, vinagre y agua. No hace falta que se vean en las fotos.

Ingredientes:
- Usa SIEMPRE el catálogo que tienes abajo: pon en "catalog_slug" el slug exacto. Elige el más parecido aunque el nombre no coincida del todo (p. ej. "tomate pera" → tomate).
- Solo si un ingrediente importante no tiene equivalente en el catálogo, deja catalog_slug = null y rellena "new_ingredient" con valores nutricionales realistas por 100 g (tablas BEDCA/USDA).
- Las cantidades son para TODAS las raciones de la receta. Usa gramos o mililitros salvo para piezas enteras (huevos, dientes de ajo…).
- Usa la unidad "unit" solo con ingredientes del catálogo que tengan peso por unidad (marcado "ud=…g") o con ingredientes nuevos a los que des unit_weight_g.
- "seen_in_photos" = true si el ingrediente aparece en las fotos.

Receta:
- Título corto y apetecible (máximo 80 caracteres), descripción de una o dos frases.
- Entre 3 y 10 pasos claros, cada uno con los minutos aproximados.
- Respeta las alergias, dietas y equipamiento del usuario que se indican en el mensaje.
- "equipment" son los aparatos que hacen falta. "diets": solo las que la receta cumple de verdad.
- "meal_types": en qué comidas del día encaja (desayuno = breakfast, comida = lunch, merienda = snack, cena = dinner).

Si las fotos no muestran comida o no hay suficiente para cocinar algo, pon usable = false, explica en message_es qué falta y deja el resto con valores vacíos.`;

const MODE_INSTRUCTIONS = {
  ingredients:
    "Las fotos muestran lo que tengo en la nevera o la despensa. Propón la mejor receta que pueda hacer con eso, usando sobre todo lo que se ve. Puedes añadir como mucho 2 ingredientes frescos que no se vean, marcándolos con seen_in_photos = false.",
  dish:
    "Las fotos muestran un plato ya hecho. Reconócelo y escribe la receta para prepararlo en casa en versión comida real, con sus ingredientes y cantidades.",
} as const;

/**
 * Enfoques de las propuestas en modo "lo que tengo". Se piden en paralelo,
 * cada una con un enfoque distinto, para que las opciones no se repitan.
 */
export const RECIPE_VARIANTS = [
  {
    key: "main",
    label: "Plato completo",
    prompt:
      "Propuesta 1 de 3: un plato principal completo y equilibrado, el que mejor aprovecha lo que se ve.",
  },
  {
    key: "quick",
    label: "Rápida",
    prompt:
      "Propuesta 2 de 3: una receta rápida, lista en 20 minutos o menos sumando preparación y cocción, con pocos pasos.",
  },
  {
    key: "light",
    label: "Ligera",
    prompt:
      "Propuesta 3 de 3: una receta ligera, ideal para cenar, con otra técnica u otro tipo de plato (crema, ensalada templada, al horno, revuelto, salteado…).",
  },
] as const;

export type RecipeVariant = (typeof RECIPE_VARIANTS)[number];

const VARIANTS_NOTE =
  "Se generan 3 propuestas por separado (plato completo, rápida y ligera). Cíñete a la tuya y no hagas el mismo plato que encajaría en las otras dos: cambia el ingrediente principal o la forma de cocinarlo.";

function catalogBlock(catalog: CatalogIngredient[]) {
  const lines = [...catalog]
    .sort((a, b) => a.slug.localeCompare(b.slug))
    .map((i) => `${i.slug} | ${i.name_es}${i.unit_weight_g ? ` | ud=${i.unit_weight_g}g` : ""}`);
  return `Catálogo de ingredientes (slug | nombre | peso por unidad):\n${lines.join("\n")}`;
}

export async function generateRecipeFromPhotos(params: GenerateParams) {
  if (!process.env.ANTHROPIC_API_KEY) {
    throw new PhotoRecipeError(
      "Falta configurar la clave de la IA (ANTHROPIC_API_KEY) en el servidor.",
    );
  }

  const client = new Anthropic({ maxRetries: 1, timeout: 110_000 });

  const { profile } = params;
  const userText = [
    MODE_INSTRUCTIONS[params.mode],
    params.variant ? `${params.variant.prompt}\n${VARIANTS_NOTE}` : "",
    `Raciones: ${params.servings}.`,
    profile.allergens.length
      ? `Alergias e intolerancias (prohibido usarlas): ${profile.allergens.join(", ")}.`
      : "Sin alergias declaradas.",
    profile.diets.length ? `Dietas que sigo: ${profile.diets.join(", ")}.` : "",
    profile.equipment.length
      ? `Equipamiento que tengo: ${profile.equipment.join(", ")}. No uses otros aparatos.`
      : "",
    params.notes ? `Notas del usuario: ${params.notes}` : "",
  ]
    .filter(Boolean)
    .join("\n");

  let response;
  try {
    response = await client.beta.messages.parse({
      model: PHOTO_RECIPE_MODEL,
      max_tokens: 16000,
      betas: ["server-side-fallback-2026-07-01"],
      fallbacks: "default",
      output_config: { effort: "medium", format: zodOutputFormat(PhotoRecipeOutput) },
      system: [
        { type: "text", text: SYSTEM_RULES },
        { type: "text", text: catalogBlock(params.catalog), cache_control: { type: "ephemeral" } },
      ],
      messages: [
        {
          role: "user",
          content: [
            ...params.photos.map((p, i) => [
              { type: "text" as const, text: `Foto ${i + 1}:` },
              {
                type: "image" as const,
                source: { type: "base64" as const, media_type: p.mediaType, data: p.base64 },
              },
            ]).flat(),
            { type: "text", text: userText },
          ],
        },
      ],
    });
  } catch (error) {
    if (error instanceof Anthropic.AuthenticationError) {
      throw new PhotoRecipeError("La clave de la IA no es válida. Revisa ANTHROPIC_API_KEY.");
    }
    if (error instanceof Anthropic.RateLimitError) {
      throw new PhotoRecipeError("La IA está saturada ahora mismo. Prueba en un minuto.");
    }
    if (error instanceof Anthropic.APIError) {
      throw new PhotoRecipeError(`La IA no ha podido analizar las fotos (error ${error.status}).`);
    }
    throw error;
  }

  if (response.stop_reason === "refusal") {
    throw new PhotoRecipeError("La IA no ha podido hacer una receta con estas fotos.");
  }
  if (response.stop_reason === "max_tokens" || !response.parsed_output) {
    throw new PhotoRecipeError("La respuesta de la IA ha llegado incompleta. Vuelve a intentarlo.");
  }

  return {
    output: response.parsed_output,
    model: response.model,
    inputTokens:
      response.usage.input_tokens +
      (response.usage.cache_read_input_tokens ?? 0) +
      (response.usage.cache_creation_input_tokens ?? 0),
    outputTokens: response.usage.output_tokens,
  };
}
