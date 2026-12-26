import characters from "../../generated/data/characters.json?raw";
import glyphs from "../../generated/data/glyphs.json?raw";
import icons from "../../generated/data/icons.json?raw";
import languages from "../../generated/data/languages.json?raw";
import type { DataFiles } from "./types";

const FILES: Record<keyof DataFiles, string> = { characters, glyphs, icons, languages };

/** Data at build time. Never import this in a browser script: it would carry every file. */
export const readData = <K extends keyof DataFiles>(name: K): DataFiles[K] =>
  JSON.parse(FILES[name]);
