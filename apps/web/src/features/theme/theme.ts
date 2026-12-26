import { findAll, setPressed } from "../../shared/dom";
import { react, signal } from "../../shared/signal";

/** In the order of the color names in every language. The colors live in `themes.css`. */
export const THEMES = ["lilac", "sky", "indigo", "night"] as const;
export type Theme = (typeof THEMES)[number];

export const DEFAULT_THEME: Theme = "indigo";
const theme = signal<Theme>(DEFAULT_THEME);

export function startThemePicker(): void {
  const buttons = findAll<HTMLButtonElement>(".hues button");
  for (const button of buttons) {
    button.addEventListener("click", () => theme.set(button.value as Theme));
  }
  react([theme], () => {
    document.documentElement.dataset.theme = theme.get();
    for (const button of buttons) setPressed(button, button.value === theme.get());
  });
}
