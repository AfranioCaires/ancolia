import { words } from "../i18n/language";
import { findAll } from "../dom";

const FEEDBACK_TIME = 1800;

/** Copies the text and says so on the button for a moment. */
export function copyOnClick(
  button: HTMLElement,
  text: () => string,
  label: () => string = () => words().copy,
): void {
  let timer: number | undefined;
  button.addEventListener("click", async () => {
    await navigator.clipboard.writeText(text());
    button.textContent = words().copied;
    clearTimeout(timer);
    timer = window.setTimeout(() => (button.textContent = label()), FEEDBACK_TIME);
  });
}

/** Ties every `CopyButton` with this name to the text it copies. */
export function bindCopy(name: string, text: () => string): void {
  for (const button of findAll(`[data-copy="${name}"]`)) copyOnClick(button, text);
}
