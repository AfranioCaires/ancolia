import { signal } from "../signal";
import de from "./words/de";
import en from "./words/en";
import es from "./words/es";
import fr from "./words/fr";
import pt from "./words/pt";
import ru from "./words/ru";

/** English is the reference: every other language must have the same texts. */
export type Words = {
  [Key in keyof typeof en]: (typeof en)[Key];
};

export const VOICES = { en, pt, es, fr, de, ru } satisfies Record<string, Words>;
export type Voice = keyof typeof VOICES;

export const DEFAULT_VOICE: Voice = "en";
export const voice = signal<Voice>(DEFAULT_VOICE);

export const words = (): Words => VOICES[voice.get()];

export const formatNumber = (value: number): string => value.toLocaleString(words().tag);

/** Text to compare: no accents and no capitals. */
export const simplify = (text: string): string =>
  text
    .normalize("NFD")
    .replace(/\p{Mn}/gu, "")
    .toLowerCase()
    .trim();
