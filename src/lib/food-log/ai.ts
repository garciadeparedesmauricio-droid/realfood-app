import "server-only";

import Anthropic from "@anthropic-ai/sdk";
import { zodOutputFormat } from "@anthropic-ai/sdk/helpers/zod";

import { FoodEstimateOutput } from "./schema";

/** Modelo de visión. Se puede cambiar con FOOD_LOG_MODEL (o ANTHROPIC_MODEL) sin tocar código. */
export const FOOD_LOG_MODEL =
  process.env.FOOD_LOG_MODEL || process.env.ANTHROPIC_MODEL || "claude-opus-5-5";

export class FoodEstimateError extends Error {}

export type FoodPhoto = { mediaType: "image/jpeg" | "image/png" | "image/webp"; base64: string };

const SYSTEM = `Eres el nutricionista de una app española de "comida real".
El usuario te manda la foto de lo que va a comer (o lo describe con palabras) y tú estimas las calorías y los macronutrientes de esa ración, tal como se ve.

Cómo estimar:
- Reconoce cada componente del plato y estima su peso en gramos usando referencias visuales (tamaño del plato, cubiertos, manos, envases). Un plato llano normal mide unos 26 cm.
- Usa valores nutricionales de tablas fiables (BEDCA, USDA) para el alimento cocinado como se ve.
- Cuenta la grasa de cocinar que se intuye (aceite, mantequilla, rebozados, salsas). Si no se ve, supón una cantidad razonable de aceite de oliva y dilo en notes_es.
- Las bebidas también cuentan (ml ≈ g).
- Si el usuario indica cantidades o ingredientes en su texto, mandan sobre lo que ves.
- kcal, protein_g, carbs_g, fat_g y fiber_g son el TOTAL de lo que aparece (la suma de items), no por 100 g.
- Sé coherente: kcal ≈ 4·proteína + 4·hidratos + 9·grasa (+2·fibra).
- confidence = "low" si la foto es mala, hay cosas tapadas o el tamaño no se puede juzgar.

Clasificación (processing_level) del plato en conjunto:
- real_food: materia prima poco procesada (verdura, fruta, legumbre, huevo, carne o pescado fresco, AOVE, cereal integral).
- acceptable_processed: buenos procesados (conservas de calidad, pan integral de verdad, yogur natural, queso, chocolate >85 %).
- ultra_processed: bollería, refrescos, comida rápida, embutidos de baja calidad, snacks, salsas industriales, precocinados.

Responde en español de España. Si no hay comida ni bebida reconocible, pon usable = false y explica en message_es qué ha pasado.`;

export async function estimateFood(params: {
  photo: FoodPhoto | null;
  description: string | null;
}) {
  if (!process.env.ANTHROPIC_API_KEY) {
    throw new FoodEstimateError("Falta configurar la clave de la IA (ANTHROPIC_API_KEY) en el servidor.");
  }
  if (!params.photo && !params.description) {
    throw new FoodEstimateError("Haz una foto o describe lo que has comido.");
  }

  const client = new Anthropic({ maxRetries: 1, timeout: 90_000 });

  const content: Anthropic.Beta.Messages.BetaContentBlockParam[] = [];
  if (params.photo) {
    content.push({
      type: "image",
      source: { type: "base64", media_type: params.photo.mediaType, data: params.photo.base64 },
    });
  }
  content.push({
    type: "text",
    text: params.description
      ? `${params.photo ? "Lo que dice el usuario de la foto" : "Lo que ha comido el usuario (sin foto)"}: ${params.description}`
      : "Estima las calorías y los macros de lo que se ve en la foto.",
  });

  let response;
  try {
    response = await client.beta.messages.parse({
      model: FOOD_LOG_MODEL,
      max_tokens: 4000,
      betas: ["server-side-fallback-2026-07-01"],
      fallbacks: "default",
      output_config: { effort: "low", format: zodOutputFormat(FoodEstimateOutput) },
      system: SYSTEM,
      messages: [{ role: "user", content }],
    });
  } catch (error) {
    if (error instanceof Anthropic.AuthenticationError) {
      throw new FoodEstimateError("La clave de la IA no es válida. Revisa ANTHROPIC_API_KEY.");
    }
    if (error instanceof Anthropic.RateLimitError) {
      throw new FoodEstimateError("La IA está saturada ahora mismo. Prueba en un minuto.");
    }
    if (error instanceof Anthropic.APIError) {
      throw new FoodEstimateError(`La IA no ha podido analizar la foto (error ${error.status}).`);
    }
    throw error;
  }

  if (response.stop_reason === "refusal") {
    throw new FoodEstimateError("La IA no ha podido analizar esta foto.");
  }
  if (response.stop_reason === "max_tokens" || !response.parsed_output) {
    throw new FoodEstimateError("La respuesta de la IA ha llegado incompleta. Vuelve a intentarlo.");
  }

  return {
    output: response.parsed_output,
    model: response.model,
    inputTokens: response.usage.input_tokens,
    outputTokens: response.usage.output_tokens,
  };
}
