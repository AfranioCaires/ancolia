import { createButton, createElement, find, pressOnly, setPressed } from "../../shared/dom";
import { canHover } from "../../shared/environment";
import { simplify } from "../../shared/i18n/language";
import type { Language } from "./catalog";

export function showGrid(
  languages: Language[],
  current: Language | undefined,
  choose: (language: Language) => void,
): void {
  const cells = languages.map((language) => {
    const cell = createCell(language);
    const pick = () => {
      pressOnly(cells, cell);
      choose(language);
    };
    setPressed(cell, language === current);
    cell.addEventListener("click", pick);
    cell.addEventListener("pointerenter", (event) => canHover(event) && pick());
    return cell;
  });
  find(".languages").replaceChildren(...cells);
}

function createCell({ label, name, support }: Language): HTMLButtonElement {
  const cell = createButton("tile", createElement("span", label));
  cell.title = name;
  cell.classList.toggle("missing", support !== "yes");
  if (simplify(name) !== simplify(label)) cell.append(createElement("small", name));
  return cell;
}
