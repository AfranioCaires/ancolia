import { copyOnClick } from "../../shared/copy/copy";
import { fetchData } from "../../shared/data/fetch";
import type { Icon } from "../../shared/data/types";
import { createButton, find, pressOnly, setPressed } from "../../shared/dom";
import { canHover, isNarrow, whenNear } from "../../shared/environment";
import { issueAddress } from "../../shared/project";
import { type Signal, react, signal } from "../../shared/signal";
import { formatNumber, voice, words } from "../../shared/i18n/language";
import { searchIcons } from "./search";

const PAGE_SIZE = { wide: 160, narrow: 48 };

export function startIcons(): void {
  whenNear(find(".icon-browser"), async () => browse(await fetchData("icons")));
}

function browse(icons: Icon[]): void {
  const search = find<HTMLInputElement>(".icon-search");
  const pages = signal(1);
  const hits = signal(icons);
  const chosen = signal(icons[0]!);

  search.addEventListener("input", () => {
    pages.set(1);
    hits.set(searchIcons(icons, search.value));
  });
  find(".more-icons").addEventListener("click", () => pages.set(pages.get() + 1));

  startDetail(chosen);
  react([hits, pages, isNarrow], () => {
    const pageSize = isNarrow.get() ? PAGE_SIZE.narrow : PAGE_SIZE.wide;
    const visible = hits.get().slice(0, pages.get() * pageSize);
    const [first] = visible;
    if (first && !visible.includes(chosen.get())) chosen.set(first);
    showGrid(visible, chosen);
    find(".more-icons").hidden = visible.length === hits.get().length;
  });
  react([hits, voice], () => showResult(hits.get().length, search.value.trim()));
}

/** The big icon beside the grid. Its code is a button that copies the character. */
function startDetail(chosen: Signal<Icon>): void {
  const code = find(".icon button");
  const codeLabel = () => `U+${chosen.get().code}`;
  copyOnClick(code, () => chosen.get().character, codeLabel);
  react([chosen], () => {
    find(".icon b").textContent = chosen.get().character;
    find(".icon strong").textContent = chosen.get().name;
    code.textContent = codeLabel();
  });
}

function showGrid(icons: Icon[], chosen: Signal<Icon>): void {
  const cells = icons.map((icon) => {
    const cell = createButton("", icon.character);
    cell.setAttribute("aria-label", icon.name);
    setPressed(cell, icon === chosen.get());
    const choose = () => {
      chosen.set(icon);
      pressOnly(cells, cell);
    };
    cell.addEventListener("click", choose);
    cell.addEventListener("pointerenter", (event) => canHover(event) && choose());
    return cell;
  });
  find(".icons").replaceChildren(...cells);
}

function showResult(count: number, query: string): void {
  const { ask, askIcon, icon, none } = words();
  const isFound = count > 0;
  const request = find<HTMLAnchorElement>(".ask-icon");
  find(".icon-browser").hidden = !isFound;
  find(".no-icon").hidden = isFound;
  find(".icon-count").textContent = isFound ? formatNumber(count) : none;
  request.href = issueAddress("icon_request.yml", `${icon}: ${query}`);
  request.textContent = isFound ? askIcon : `${ask} "${query}"`;
}
