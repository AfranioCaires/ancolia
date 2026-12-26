import { findAll, setPressed } from "../dom";
import { type Signal, react } from "../signal";

/** Ties every `Choice` with this name to a signal. */
export function bindChoice<T extends string>(name: string, choice: Signal<T>): void {
  const buttons = findAll<HTMLButtonElement>(`[data-choice="${name}"] button`);
  for (const button of buttons) {
    button.addEventListener("click", () => choice.set(button.value as T));
  }
  react([choice], () => {
    for (const button of buttons) setPressed(button, button.value === choice.get());
  });
}
