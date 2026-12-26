import { find, findAll, pressOnly } from "../../shared/dom";
import { canHover } from "../../shared/environment";
import { axes, setAxis } from "../../shared/font/settings";
import { react } from "../../shared/signal";
import { voice, words } from "../../shared/i18n/language";

export function startWeights(): void {
  const strips = findAll<HTMLButtonElement>(".weights button");
  startStrips(strips);
  startLetters(strips);
}

function startStrips(strips: HTMLButtonElement[]): void {
  const open = (chosen: HTMLButtonElement) =>
    strips.forEach((strip) => strip.classList.toggle("open", strip === chosen));

  for (const strip of strips) {
    strip.addEventListener("click", () => setAxis("weight", Number(strip.value)));
    strip.addEventListener("pointerenter", (event) => canHover(event) && open(strip));
  }
  react([voice], () => {
    for (const strip of strips) {
      strip.setAttribute("aria-label", `${words().weight} ${strip.value}`);
    }
  });
  react([axes], () => {
    const nearest = findNearest(strips, axes.get().weight);
    pressOnly(strips, nearest);
    open(nearest);
  });
}

/** On a tie the heavier one wins. */
function findNearest(strips: HTMLButtonElement[], weight: number): HTMLButtonElement {
  const distance = (strip: HTMLButtonElement) => Math.abs(Number(strip.value) - weight);
  return strips.reduce((best, strip) => (distance(strip) <= distance(best) ? strip : best));
}

function startLetters(strips: HTMLButtonElement[]): void {
  const letters = findAll(".letters button");
  for (const letter of letters) {
    letter.addEventListener("click", () => {
      pressOnly(letters, letter);
      for (const strip of strips) find("span", strip).textContent = letter.textContent;
    });
  }
}
