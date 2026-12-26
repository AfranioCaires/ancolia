import { toVariationSettings } from "../../shared/font/axes";
import { alternates, axes, ligatures } from "../../shared/font/settings";
import { react } from "../../shared/signal";

/** Publishes the chosen settings to the styles, as `--axes` and `--features`. */
export function applyFontSettings(): void {
  const { style } = document.documentElement;
  react([axes], () => style.setProperty("--axes", toVariationSettings(axes.get())));
  react([alternates, ligatures], () => {
    const features = alternates.get().map((tag) => `"${tag}"`);
    style.setProperty("--features", [...features, `"calt" ${ligatures.get()}`].join(", "));
  });
}
