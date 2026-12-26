import { startAlternates } from "./alternates";
import { applyFontSettings } from "./font-settings";
import { startSample } from "./sample";
import { startSliders } from "./sliders";
import { startSummary } from "./summary";

export function startPlayground(): void {
  applyFontSettings();
  startSliders();
  startAlternates(startSample());
  startSummary();
}
