import { find } from "../../shared/dom";
import { alignInk } from "../../shared/font/ink";
import { axes } from "../../shared/font/settings";
import { react } from "../../shared/signal";
import { voice, words } from "../../shared/i18n/language";

export const MAX_LENGTH = 28;
/** Below this the letters would stop growing anyway. */
const MIN_LENGTH = 8;

/** The text to edit. Returns how to add a character to it. */
export function startSample(): (character: string) => void {
  const input = find<HTMLInputElement>(".sample");
  let isEdited = false;

  const fit = () => {
    const length = Math.max(MIN_LENGTH, [...input.value].length);
    input.style.setProperty("--length", String(length));
    alignInk(input, input.value, axes.get().weight);
  };
  const edit = (text: string) => {
    input.value = text;
    isEdited = true;
    fit();
  };

  input.addEventListener("input", () => edit(input.value));
  react([voice, axes], () => {
    if (!isEdited) input.value = words().sample;
    fit();
  });

  return (character) => {
    if (input.value.includes(character)) return;
    edit(`${input.value} ${character}`.slice(0, MAX_LENGTH));
  };
}
