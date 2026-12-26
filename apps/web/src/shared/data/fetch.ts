import characters from "../../generated/data/characters.json?url";
import glyphs from "../../generated/data/glyphs.json?url";
import icons from "../../generated/data/icons.json?url";
import languages from "../../generated/data/languages.json?url";
import type { DataFiles } from "./types";

const ADDRESSES: Record<keyof DataFiles, string> = { characters, glyphs, icons, languages };

/** Data in the browser, downloaded only when a section needs it. */
export async function fetchData<K extends keyof DataFiles>(name: K): Promise<DataFiles[K]> {
  const response = await fetch(ADDRESSES[name]);
  if (!response.ok) throw new Error(`${ADDRESSES[name]}: ${response.status}`);
  return response.json();
}
