import { bindChoice } from "../../shared/choice/choice";
import { paint } from "../../shared/code/paint";
import { find, findAll, pressOnly } from "../../shared/dom";
import { canHover, isNarrow } from "../../shared/environment";
import { ligatures } from "../../shared/font/settings";
import { react, signal } from "../../shared/signal";
import { voice, words } from "../../shared/i18n/language";
import { DEFAULT_SAMPLE, SAMPLES, type SampleName } from "./code-samples";

export const FIRST_CELLS = { wide: 27, narrow: 12 };

export function startLigatures(): void {
  startExample();
  const cells = findAll<HTMLButtonElement>(".ligatures button");
  startCells(cells);
  startExpansion(cells);
}

function startExample(): void {
  const sample = signal<SampleName>(DEFAULT_SAMPLE);
  const example = find(".example");
  bindChoice("ligatures", ligatures);
  bindChoice("sample", sample);
  react([sample], () => example.replaceChildren(paint(SAMPLES[sample.get()])));
}

/** A pressed ligature splits back into the signs you type. */
function startCells(cells: HTMLButtonElement[]): void {
  const grid = find(".ligatures");
  for (const cell of cells) {
    cell.addEventListener("click", () => pressOnly(cells, cell));
    cell.addEventListener("pointerenter", (event) => canHover(event) && pressOnly(cells, cell));
    cell.addEventListener("pointerleave", (event) => canHover(event) && pressOnly(cells));
  }
  react([voice], () => {
    for (const cell of cells) {
      cell.setAttribute("aria-label", `${words().signs} ${[...cell.value].join(" ")}`);
    }
  });
  react([ligatures], () => grid.classList.toggle("separate", ligatures.get() === "off"));
}

function startExpansion(cells: HTMLButtonElement[]): void {
  const more = find(".all-ligatures");
  const isExpanded = signal(false);
  more.addEventListener("click", () => isExpanded.set(!isExpanded.get()));
  react([isExpanded, isNarrow, voice], () => {
    const first = isNarrow.get() ? FIRST_CELLS.narrow : FIRST_CELLS.wide;
    cells.forEach((cell, i) => (cell.hidden = !isExpanded.get() && i >= first));
    more.textContent = isExpanded.get() ? words().less : `${words().all} (${cells.length})`;
  });
}
