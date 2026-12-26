import type { CharacterGroup, CharacterSet } from "../../shared/data/types";

/** In the order of the group names in every language. */
export const GROUPS = [
  "latin",
  "cyrillic",
  "greek",
  "numbers",
  "punctuation",
  "symbols",
  "terminal",
  "ligatures",
  "alternates",
] as const satisfies (CharacterGroup | "ligatures" | "alternates")[];

export type Group = (typeof GROUPS)[number];

export interface Item {
  text: string;
  glyph: string;
  /** What tells it apart, for screen readers. */
  detail: string;
  /** For alternates: the feature that turns it on and its place in the list of names. */
  alternate?: { tag: string; index: number };
}

export function toGroup({ characters, ligatures, alternates }: CharacterSet, group: Group): Item[] {
  if (group === "ligatures") return ligatures.map((ligature) => ({ ...ligature, detail: "" }));
  if (group === "alternates") {
    return alternates.map(({ text, tag, glyph }, index) => ({
      text,
      glyph,
      detail: tag,
      alternate: { tag, index },
    }));
  }
  return characters
    .filter((character) => character.group === group)
    .map(({ text, code, glyph }) => ({ text, glyph, detail: `U+${code}` }));
}
