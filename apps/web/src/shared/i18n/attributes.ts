import { type TextKey, findText } from "./keys";
import en from "./words/en";

/** Attributes in English that `translate` rewrites when the visitor picks a language. */
export const label = (key: TextKey) => ({ "data-label": key, "aria-label": findText(en, key) });
export const hint = (key: TextKey) => ({ "data-hint": key, placeholder: findText(en, key) });
