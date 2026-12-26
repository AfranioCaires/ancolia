import { bindChoice } from "../../shared/choice/choice";
import { createElement, find } from "../../shared/dom";
import { react, signal } from "../../shared/signal";
import { type Words, voice, words } from "../../shared/i18n/language";

type System = keyof Words["steps"];
export const DEFAULT_SYSTEM: System = "Windows";

export function startSteps(): void {
  const system = signal<System>(DEFAULT_SYSTEM);
  bindChoice("system", system);
  react([system, voice], () => {
    const isWeb = system.get() === "Web";
    find(".web").hidden = !isWeb;
    find(".desktop").hidden = isWeb;
    const steps = words().steps[system.get()].map((step) => createElement("li", step));
    find(".steps").replaceChildren(...steps);
  });
}
