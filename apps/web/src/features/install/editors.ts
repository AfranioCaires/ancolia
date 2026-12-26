import type { Syntax } from "../../shared/code/paint";
import { AXES, findChangedAxes } from "../../shared/font/axes";
import { alternates, axes, ligatures } from "../../shared/font/settings";

interface Editor {
  syntax: Syntax;
  /** The lines to paste in the settings, with the choices made on the page. */
  writeSettings(): string[];
}

const vsCode: Editor = {
  syntax: "code",
  writeSettings() {
    const features = [`'calt' ${ligatures.get()}`, ...alternates.get().map((tag) => `'${tag}'`)];
    const variations = AXES.map(({ key, tag }) => `'${tag}' ${axes.get()[key]}`);
    return [
      `"editor.fontFamily": "Ancolia Mono",`,
      `"editor.fontLigatures": "${features.join(", ")}",`,
      `"editor.fontVariations": "${variations.join(", ")}"`,
    ];
  },
};

const zed: Editor = {
  syntax: "code",
  writeSettings() {
    const features = [
      `"calt": ${ligatures.get() === "on"}`,
      ...alternates.get().map((tag) => `"${tag}": true`),
    ];
    return [
      `"buffer_font_family": "Ancolia Mono",`,
      `"buffer_font_weight": ${axes.get().weight},`,
      `"buffer_font_features": { ${features.join(", ")} }`,
    ];
  },
};

const ghostty: Editor = {
  syntax: "settings",
  writeSettings: () => [
    "font-family = Ancolia Mono",
    ...(ligatures.get() === "off" ? ["font-feature = -calt"] : []),
    ...alternates.get().map((tag) => `font-feature = ${tag}`),
    ...findChangedAxes(axes.get()).map(({ tag, value }) => `font-variation = ${tag}=${value}`),
  ],
};

export const EDITORS = { "VS Code": vsCode, Zed: zed, Ghostty: ghostty };
export type EditorName = keyof typeof EDITORS;
export const DEFAULT_EDITOR: EditorName = "VS Code";
