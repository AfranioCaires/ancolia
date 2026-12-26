const EM = 1000;
const FAMILY = '"Ancolia Mono"';

/** Puts the ink of the first letter on the margin, which its side bearing would push away. */
export async function alignInk(element: HTMLElement, text: string, weight: number): Promise<void> {
  await document.fonts.load(`1em ${FAMILY}`);
  const pen = document.createElement("canvas").getContext("2d");
  if (!pen) return;
  pen.font = `${weight} ${EM}px ${FAMILY}`;
  const [first = ""] = text;
  const overhang = pen.measureText(first).actualBoundingBoxLeft;
  element.style.setProperty("--overhang", `${overhang / EM}em`);
}
