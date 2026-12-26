import { find, findAll } from "../../shared/dom";
import { AXES } from "../../shared/font/axes";
import { axes, setAxis } from "../../shared/font/settings";
import { react } from "../../shared/signal";
import { formatNumber, voice } from "../../shared/i18n/language";

const PERCENT = 100;

interface Slider {
  low: number;
  high: number;
  sign: 1 | -1;
}

/** Slant goes from -10 to 0 in the font, but dragging right must always mean more. */
export function toSlider({ min, max }: { min: number; max: number }): Slider {
  if (max > 0) return { low: min, high: max, sign: 1 };
  return { low: -max, high: -min, sign: -1 };
}

export function startSliders(): void {
  for (const input of findAll<HTMLInputElement>("[data-axis]")) {
    const axis = AXES.find(({ key }) => key === input.dataset.axis);
    if (!axis) continue;
    const { low, high, sign } = toSlider(axis);
    const output = find("output", input.parentElement!);

    // `|| 0` turns -0 into 0, which would count as a change.
    input.addEventListener("input", () => setAxis(axis.key, sign * Number(input.value) || 0));
    react([axes, voice], () => {
      const value = Math.abs(axes.get()[axis.key]);
      input.value = String(value);
      input.style.setProperty("--at", `${((value - low) / (high - low)) * PERCENT}%`);
      output.textContent = formatNumber(value);
    });
  }
}
