import { find } from "../../shared/dom";
import { AXES, DEFAULT_AXES, findChangedAxes } from "../../shared/font/axes";
import { alternates, axes } from "../../shared/font/settings";
import { react } from "../../shared/signal";
import { formatNumber, voice, words } from "../../shared/i18n/language";

/** The choices in words, as in "Weight 450, slant 5, 2 letters swapped". */
export function startSummary(): void {
  const summary = find(".summary");
  const reset = find(".reset");

  reset.addEventListener("click", () => {
    axes.set({ ...DEFAULT_AXES });
    alternates.set([]);
  });
  react([axes, alternates, voice], () => {
    summary.textContent = [describeWeight(), ...describeOtherAxes(), describeLetters()].join(", ");
    reset.hidden = !alternates.get().length && !findChangedAxes(axes.get()).length;
  });
}

const [WEIGHT_AXIS, ...OTHER_AXES] = AXES.map(({ key }, index) => ({ key, index }));

const describeWeight = () =>
  `${words().axes[WEIGHT_AXIS!.index]} ${formatNumber(axes.get().weight)}`;

const describeOtherAxes = () =>
  OTHER_AXES.filter(({ key }) => axes.get()[key]).map(({ key, index }) => {
    const name = words().axes[index]!.toLowerCase();
    return `${name} ${formatNumber(Math.abs(axes.get()[key]))}`;
  });

function describeLetters(): string {
  const count = alternates.get().length;
  return count ? words().swapped(count) : words().original;
}
