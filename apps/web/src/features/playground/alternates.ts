import { findAll, setPressed } from "../../shared/dom";
import { alternates } from "../../shared/font/settings";
import { react } from "../../shared/signal";

export function startAlternates(addToSample: (character: string) => void): void {
  const tiles = findAll<HTMLButtonElement>(".alternates button");

  /** Two shapes of the same letter cannot be on together. */
  const findRivals = ({ dataset }: HTMLButtonElement) =>
    tiles.filter((tile) => tile.dataset.character === dataset.character).map(({ value }) => value);

  const toggle = (tile: HTMLButtonElement) => {
    const rivals = findRivals(tile);
    const others = alternates.get().filter((tag) => !rivals.includes(tag));
    if (alternates.get().includes(tile.value)) {
      alternates.set(others);
      return;
    }
    alternates.set([...others, tile.value]);
    addToSample(tile.dataset.character ?? "");
  };

  for (const tile of tiles) tile.addEventListener("click", () => toggle(tile));
  react([alternates], () => {
    for (const tile of tiles) setPressed(tile, alternates.get().includes(tile.value));
  });
}
