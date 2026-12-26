import { findAll } from "../dom";
import { react } from "../signal";
import { type TextKey, findText } from "./keys";
import { voice, words } from "./language";

const APPLY = {
  say: (element: HTMLElement, text: string) => (element.textContent = text),
  label: (element: HTMLElement, text: string) => element.setAttribute("aria-label", text),
  hint: (element: HTMLElement, text: string) => element.setAttribute("placeholder", text),
};

/** Keeps every `data-say`, `data-label` and `data-hint` in the language of the page. */
export function translatePage(): void {
  react([voice], () => {
    document.documentElement.lang = words().tag;
    for (const [kind, apply] of Object.entries(APPLY)) {
      for (const element of findAll(`[data-${kind}]`)) {
        apply(element, findText(words(), element.dataset[kind] as TextKey));
      }
    }
  });
}
