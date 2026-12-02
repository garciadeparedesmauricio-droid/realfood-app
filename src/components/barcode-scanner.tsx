"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import { useRouter } from "next/navigation";
import { Camera, CameraOff, Keyboard, Loader2, ScanBarcode } from "lucide-react";

import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";

const BARCODE_RE = /^[0-9]{8,14}$/;
const FORMATS = ["ean_13", "ean_8", "upc_a", "upc_e"];

type Status = "idle" | "starting" | "scanning" | "found" | "denied" | "unsupported" | "error";

type NativeDetector = { detect: (source: CanvasImageSource) => Promise<{ rawValue: string }[]> };
type NativeDetectorCtor = new (options: { formats: string[] }) => NativeDetector;

/** Comprueba el dígito de control EAN/UPC para descartar lecturas falsas. */
function isValidGtin(code: string): boolean {
  if (!BARCODE_RE.test(code)) return false;
  const digits = code.split("").map(Number);
  const check = digits.pop()!;
  const sum = digits
    .reverse()
    .reduce((acc, d, i) => acc + d * (i % 2 === 0 ? 3 : 1), 0);
  return (10 - (sum % 10)) % 10 === check;
}

export function BarcodeScanner() {
  const router = useRouter();
  const videoRef = useRef<HTMLVideoElement>(null);
  const stopRef = useRef<() => void>(() => {});
  const [status, setStatus] = useState<Status>("idle");
  const [manual, setManual] = useState("");
  const [manualError, setManualError] = useState<string | null>(null);

  const open = useCallback(
    (code: string) => {
      setStatus("found");
      stopRef.current();
      if (navigator.vibrate) navigator.vibrate(60);
      router.push(`/productos/${code}`);
    },
    [router],
  );

  const stop = useCallback(() => {
    stopRef.current();
    stopRef.current = () => {};
    setStatus((s) => (s === "found" ? s : "idle"));
  }, []);

  const start = useCallback(async () => {
    if (!navigator.mediaDevices?.getUserMedia) {
      setStatus("unsupported");
      return;
    }
    setStatus("starting");
    const video = videoRef.current!;
    let cancelled = false;

    try {
      const Native = (window as unknown as { BarcodeDetector?: NativeDetectorCtor }).BarcodeDetector;
      let nativeOk = false;
      if (Native) {
        const supported = await (Native as unknown as { getSupportedFormats?: () => Promise<string[]> })
          .getSupportedFormats?.()
          .catch(() => []);
        nativeOk = !!supported?.some((f) => FORMATS.includes(f));
      }

      if (Native && nativeOk) {
        // Chrome en Android: detector nativo, rápido y sin librerías.
        const stream = await navigator.mediaDevices.getUserMedia({
          video: { facingMode: { ideal: "environment" }, width: { ideal: 1280 }, height: { ideal: 720 } },
          audio: false,
        });
        video.srcObject = stream;
        await video.play();
        const detector = new Native({ formats: FORMATS });
        let timer = 0;
        const tick = async () => {
          if (cancelled) return;
          try {
            const codes = await detector.detect(video);
            const hit = codes.map((c) => c.rawValue).find(isValidGtin);
            if (hit) return open(hit);
          } catch {
            /* fotograma no válido: seguimos */
          }
          timer = window.setTimeout(tick, 200);
        };
        stopRef.current = () => {
          cancelled = true;
          window.clearTimeout(timer);
          stream.getTracks().forEach((t) => t.stop());
          video.srcObject = null;
        };
        setStatus("scanning");
        tick();
      } else {
        // Safari (iPhone) y resto: ZXing en JavaScript.
        const [{ BrowserMultiFormatReader }, { BarcodeFormat, DecodeHintType }] = await Promise.all([
          import("@zxing/browser"),
          import("@zxing/library"),
        ]);
        const hints = new Map();
        hints.set(DecodeHintType.POSSIBLE_FORMATS, [
          BarcodeFormat.EAN_13,
          BarcodeFormat.EAN_8,
          BarcodeFormat.UPC_A,
          BarcodeFormat.UPC_E,
        ]);
        const reader = new BrowserMultiFormatReader(hints, { delayBetweenScanAttempts: 150 });
        const controls = await reader.decodeFromConstraints(
          { video: { facingMode: { ideal: "environment" } }, audio: false },
          video,
          (result) => {
            const text = result?.getText();
            if (!cancelled && text && isValidGtin(text)) open(text);
          },
        );
        stopRef.current = () => {
          cancelled = true;
          controls.stop();
        };
        setStatus("scanning");
      }
    } catch (error) {
      const name = (error as { name?: string })?.name;
      setStatus(name === "NotAllowedError" || name === "SecurityError" ? "denied" : "error");
    }
  }, [open]);

  useEffect(() => () => stopRef.current(), []);

  function submitManual(event: React.FormEvent) {
    event.preventDefault();
    const code = manual.replace(/\D/g, "");
    if (!BARCODE_RE.test(code)) {
      setManualError("El código debe tener entre 8 y 14 números.");
      return;
    }
    setManualError(null);
    open(code);
  }

  const active = status === "starting" || status === "scanning";

  return (
    <div className="space-y-4">
      <div className="relative aspect-[3/4] w-full overflow-hidden rounded-2xl bg-neutral-900 sm:aspect-video">
        <video
          ref={videoRef}
          className="size-full object-cover"
          playsInline
          muted
          autoPlay
          aria-label="Vista de la cámara"
        />

        {active && (
          <div aria-hidden className="pointer-events-none absolute inset-0 flex items-center justify-center">
            <div className="relative h-32 w-4/5 max-w-sm rounded-xl border-2 border-white/90 shadow-[0_0_0_9999px_rgba(0,0,0,0.45)]">
              <div className="absolute inset-x-3 top-1/2 h-0.5 animate-pulse bg-red-500" />
            </div>
          </div>
        )}

        {!active && (
          <div className="absolute inset-0 flex flex-col items-center justify-center gap-3 p-6 text-center text-white">
            {status === "found" ? (
              <>
                <Loader2 className="size-8 animate-spin" aria-hidden />
                <p>Buscando el producto…</p>
              </>
            ) : (
              <>
                <ScanBarcode className="size-12 opacity-80" aria-hidden />
                <p className="max-w-xs text-sm text-white/80">
                  {status === "denied"
                    ? "No tenemos permiso para usar la cámara. Actívalo en los ajustes del navegador o escribe el código abajo."
                    : status === "unsupported"
                      ? "Este navegador no permite usar la cámara. Escribe el código de barras abajo."
                      : status === "error"
                        ? "No hemos podido abrir la cámara. Inténtalo de nuevo o escribe el código."
                        : "Apunta al código de barras del envase y verás al momento si es comida real."}
                </p>
                {status !== "unsupported" && (
                  <Button size="lg" onClick={start}>
                    <Camera aria-hidden />
                    {status === "idle" ? "Abrir cámara" : "Reintentar"}
                  </Button>
                )}
              </>
            )}
          </div>
        )}

        {status === "starting" && (
          <div className="absolute inset-x-0 bottom-4 flex justify-center text-sm text-white">
            <Loader2 className="mr-2 size-4 animate-spin" aria-hidden /> Abriendo la cámara…
          </div>
        )}
        {status === "scanning" && (
          <div className="absolute inset-x-0 bottom-4 flex justify-center">
            <Button variant="secondary" size="sm" onClick={stop}>
              <CameraOff aria-hidden />
              Cerrar cámara
            </Button>
          </div>
        )}
      </div>

      <form onSubmit={submitManual} className="flex gap-2" noValidate>
        <label htmlFor="manual-barcode" className="sr-only">
          Código de barras
        </label>
        <Input
          id="manual-barcode"
          inputMode="numeric"
          autoComplete="off"
          placeholder="O escribe el código, p. ej. 8480000160164"
          value={manual}
          onChange={(e) => setManual(e.target.value)}
          aria-invalid={manualError ? true : undefined}
          aria-describedby={manualError ? "manual-barcode-error" : undefined}
        />
        <Button type="submit" variant="outline">
          <Keyboard aria-hidden />
          Buscar
        </Button>
      </form>
      {manualError && (
        <p id="manual-barcode-error" className="text-sm text-destructive">
          {manualError}
        </p>
      )}
    </div>
  );
}
