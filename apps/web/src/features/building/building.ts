import { find, findAll } from "../../shared/dom";
import { prefersLessMotion } from "../../shared/environment";

const RELIGHT_TIME = 2400;
const FIRST_LIGHT_OUT = 700;
const TIME_BETWEEN_LIGHTS = 70;
/** Shares no factor with the number of windows: lights go out in disorder, never twice the same. */
const STRIDE = 37;

export function startBuilding(): void {
  const building = find(".building");
  const windows = findAll("i:not(.resident)", building);
  const timers = new Map<Element, number>();

  const light = (pane: Element, time: number) => {
    pane.classList.add("lit");
    clearTimeout(timers.get(pane));
    timers.set(
      pane,
      window.setTimeout(() => pane.classList.remove("lit"), time),
    );
  };
  const lightUnderPointer = ({ target }: Event) => {
    const pane = windows.find((candidate) => candidate === target);
    if (pane) light(pane, RELIGHT_TIME);
  };

  building.addEventListener("pointerover", lightUnderPointer);
  building.addEventListener("pointerdown", lightUnderPointer);

  if (prefersLessMotion()) {
    windows.forEach((pane) => pane.classList.remove("lit"));
    return;
  }
  windows.forEach((pane, i) => {
    const turn = (i * STRIDE) % windows.length;
    light(pane, FIRST_LIGHT_OUT + turn * TIME_BETWEEN_LIGHTS);
  });
}
