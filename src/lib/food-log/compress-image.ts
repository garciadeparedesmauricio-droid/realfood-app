/** Lado largo máximo: lo que el modelo de visión aprovecha sin recortar. */
const MAX_EDGE = 1568;

/** Reduce la foto a JPEG ≤ 1568 px (≈ 200–400 KB) para subirla rápido. Solo en el navegador. */
export async function compressImage(file: File): Promise<Blob> {
  let source: ImageBitmap | HTMLImageElement;
  try {
    source = await createImageBitmap(file, { imageOrientation: "from-image" });
  } catch {
    // Safari antiguo / HEIC: se decodifica con <img>.
    source = await new Promise<HTMLImageElement>((resolve, reject) => {
      const img = new Image();
      img.onload = () => resolve(img);
      img.onerror = () => reject(new Error("No se puede leer la imagen"));
      img.src = URL.createObjectURL(file);
    });
  }
  const scale = Math.min(1, MAX_EDGE / Math.max(source.width, source.height));
  const canvas = document.createElement("canvas");
  canvas.width = Math.round(source.width * scale);
  canvas.height = Math.round(source.height * scale);
  canvas.getContext("2d")!.drawImage(source, 0, 0, canvas.width, canvas.height);
  if ("close" in source) source.close();
  return new Promise((resolve, reject) =>
    canvas.toBlob((b) => (b ? resolve(b) : reject(new Error("No se puede comprimir"))), "image/jpeg", 0.82),
  );
}
