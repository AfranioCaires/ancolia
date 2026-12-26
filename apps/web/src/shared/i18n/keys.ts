import type { Words } from "./language";

type KeysOf<Value> = {
  [Key in keyof Words]: Words[Key] extends Value ? Key : never;
}[keyof Words];

/** A text, or one item of a list of texts, as in `axes.0`. */
export type TextKey = KeysOf<string> | `${KeysOf<string[]>}.${number}`;

export function findText(words: Words, key: TextKey): string {
  const [name, index] = key.split(".") as [keyof Words, string?];
  const value = words[name];
  if (typeof value === "string") return value;
  if (Array.isArray(value)) return value[Number(index)] ?? "";
  throw new Error(`"${key}" is not a text`);
}
