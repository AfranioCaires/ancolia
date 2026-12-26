import { canHover, prefersLessMotion } from "../../shared/environment";
import { WEIGHT, toVariationSettings } from "../../shared/font/axes";
import { axes } from "../../shared/font/settings";
import { smoothStep } from "../../shared/math";
import type { Position } from "../../shared/font/outline";

const REACH = 150;
const EXTRA_SIZE = 0.5;

/** Letters near the pointer grow and get heavier. */
export function swellNearPointer(grid: HTMLElement): void {
  let swollen: HTMLElement[] = [];
  const settle = (kept: HTMLElement[] = []) => {
    for (const cell of swollen) if (!kept.includes(cell)) relax(cell);
    swollen = kept;
  };

  grid.addEventListener("pointermove", (event) => {
    if (!canHover(event) || prefersLessMotion()) return;
    const pointer = locate(event, grid);
    const near = ([...grid.children] as HTMLElement[]).filter((cell) => {
      const nearness = 1 - findDistance(cell, pointer) / REACH;
      if (nearness > 0) swell(cell, smoothStep(nearness));
      return nearness > 0;
    });
    settle(near);
  });
  grid.addEventListener("pointerleave", () => settle());
}

/** Offsets ignore the scale of the swollen cells, unlike `getBoundingClientRect`. */
function locate(event: PointerEvent, grid: HTMLElement): Position {
  const frame = grid.getBoundingClientRect();
  return {
    x: event.clientX - frame.left + grid.offsetLeft,
    y: event.clientY - frame.top + grid.offsetTop,
  };
}

const findDistance = (cell: HTMLElement, { x, y }: Position): number =>
  Math.hypot(
    cell.offsetLeft + cell.offsetWidth / 2 - x,
    cell.offsetTop + cell.offsetHeight / 2 - y,
  );

function swell(cell: HTMLElement, strength: number): void {
  const { weight } = axes.get();
  const heavier = Math.round(weight + (WEIGHT.heaviest - weight) * strength);
  cell.style.fontVariationSettings = toVariationSettings({ ...axes.get(), weight: heavier });
  cell.style.transform = `scale(${1 + strength * EXTRA_SIZE})`;
}

function relax(cell: HTMLElement): void {
  cell.style.fontVariationSettings = "";
  cell.style.transform = "";
}
