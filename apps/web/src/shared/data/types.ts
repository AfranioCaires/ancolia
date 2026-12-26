/** What `ancolia web-data` writes to `src/generated/data/`. */

export type CharacterGroup =
  "latin" | "cyrillic" | "greek" | "numbers" | "punctuation" | "symbols" | "terminal";

export interface Character {
  text: string;
  code: string;
  group: CharacterGroup;
  glyph: string;
}

export interface Ligature {
  text: string;
  glyph: string;
}

export interface Alternate {
  text: string;
  tag: string;
  glyph: string;
}

export interface CharacterSet {
  characters: Character[];
  ligatures: Ligature[];
  alternates: Alternate[];
}

export interface Glyph {
  /** One string per contour, one digit per point: 1 on the curve, 0 for a control point. */
  contours: string[];
  /** The contours that make each part of the drawing. */
  parts: number[][];
  base: number[];
  deltas: number[][];
}

export interface Icon {
  character: string;
  code: string;
  name: string;
}

export type Support = "yes" | "no" | "latin" | "unsure";

export interface LanguageEntry {
  code: string;
  english: string;
  native: string;
  phrase: string;
  support: Support;
  alias: string;
}

export interface DataFiles {
  characters: CharacterSet;
  glyphs: Record<string, Glyph>;
  icons: Icon[];
  languages: LanguageEntry[];
}
