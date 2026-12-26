import { findAll, setPressed } from "../dom";
import { react } from "../signal";
import { type Voice, voice } from "./language";

export function startVoicePicker(): void {
  const buttons = findAll<HTMLButtonElement>(".voices button");
  for (const button of buttons) {
    button.addEventListener("click", () => voice.set(button.value as Voice));
  }
  react([voice], () => {
    for (const button of buttons) setPressed(button, button.value === voice.get());
  });
}
