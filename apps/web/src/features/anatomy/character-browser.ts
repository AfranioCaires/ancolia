import type { CharacterSet } from "../../shared/data/types";
import { createButton, find, findAll, pressOnly, setPressed } from "../../shared/dom";
import { isNarrow } from "../../shared/environment";
import { type Signal, react, signal } from "../../shared/signal";
import { voice, words } from "../../shared/i18n/language";
import { type Group, type Item, toGroup } from "./groups";
import { swellNearPointer } from "./swell";

const FIRST_CELLS = 138;
const FIRST_LETTER = "a";
/** Ligatures with more signs than this take three cells instead of two. */
const SHORT_LIGATURE = 3;

export function startCharacterBrowser(set: CharacterSet, show: (item: Item) => void): void {
  const grid = find(".characters");
  const group = signal<Group>("latin");
  const isExpanded = signal(false);
  let chosen: Item | undefined;

  const choose = (item: Item) => {
    chosen = item;
    show(item);
  };

  startTabs(group, grid);
  find(".all-characters").addEventListener("click", () => isExpanded.set(!isExpanded.get()));
  react([group, isExpanded, isNarrow, voice], () => {
    const items = toGroup(set, group.get());
    const first = items.find(({ glyph }) => glyph === chosen?.glyph) ?? findFirst(items);
    // On phones the grid scrolls sideways, so it always holds everything.
    const isLong = !isNarrow.get() && items.length > FIRST_CELLS;
    const visible = isLong && !isExpanded.get() ? items.slice(0, FIRST_CELLS) : items;
    showCells(grid, visible, { group: group.get(), first, choose });
    showExpansion(isLong, isExpanded.get(), items.length);
    choose(first);
  });
  swellNearPointer(grid);
}

const findFirst = (items: Item[]): Item =>
  items.find(({ text, alternate }) => text === FIRST_LETTER && !alternate) ?? items[0]!;

function startTabs(group: Signal<Group>, grid: HTMLElement): void {
  const tabs = findAll<HTMLButtonElement>(".groups button");
  for (const tab of tabs) {
    tab.addEventListener("click", () => {
      grid.scrollLeft = 0;
      pressOnly(tabs, tab);
      group.set(tab.value as Group);
    });
  }
}

interface CellOptions {
  group: Group;
  first: Item;
  choose: (item: Item) => void;
}

function showCells(grid: HTMLElement, items: Item[], { group, first, choose }: CellOptions): void {
  const cells = items.map((item) => {
    const cell = createButton(group === "ligatures" ? ligatureWidth(item) : "", item.text);
    cell.setAttribute("aria-label", `${item.text} ${item.detail}`);
    setPressed(cell, item === first);
    if (item.alternate) cell.style.fontFeatureSettings = `"${item.alternate.tag}"`;
    cell.addEventListener("click", () => {
      pressOnly(cells, cell);
      choose(item);
    });
    return cell;
  });
  grid.replaceChildren(...cells);
}

const ligatureWidth = ({ text }: Item): string => (text.length > SHORT_LIGATURE ? "wider" : "wide");

function showExpansion(isLong: boolean, isExpanded: boolean, total: number): void {
  const more = find(".all-characters");
  more.hidden = !isLong;
  more.textContent = isExpanded ? words().less : `${words().all} (${total})`;
}
