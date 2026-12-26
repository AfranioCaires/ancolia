const KEYWORDS = new Set(
  "let const function use mut if else return while for def and or not in fn func async await".split(
    " ",
  ),
);
const CONSTANTS = new Set(["true", "false", "None", "null", "nil", "on", "off"]);
const TYPES = new Set(["str", "usize", "int", "string", "bool"]);

const TOKEN =
  /(?<string>"(?:[^"\\]|\\.)*")|(?<flag>(?<![\w-])--?[a-z][\w-]*)|(?<number>\d\w*(?:\.\d+)?)|(?<word>[\p{L}_][\w-]*(?= = )|[\p{L}_]\w*)|(?<operator>[^\s\p{L}\w"()[\]{},;.]+)|\s+|./gu;

const COLORS = {
  keyword: "var(--glow)",
  operator: "var(--glow)",
  function: "var(--function)",
  string: "var(--leaf)",
  number: "var(--number)",
  flag: "var(--number)",
};

type Role = keyof typeof COLORS;
export type Syntax = "code" | "settings";

/** Colors a piece of code. In `settings`, a word followed by ` = ` is a key. */
export function paint(source: string, syntax: Syntax = "code"): DocumentFragment {
  const result = document.createDocumentFragment();
  for (const { 0: text, index, groups = {} } of source.matchAll(TOKEN)) {
    const role = findRole(groups, source.slice(index + text.length), syntax);
    result.append(role ? paintToken(text, COLORS[role]) : text);
  }
  return result;
}

export function paintToken(text: string, color: string): HTMLSpanElement {
  const token = document.createElement("span");
  token.style.setProperty("--color", color);
  token.textContent = text;
  return token;
}

function findRole(
  { string, flag, number, word, operator }: Record<string, string | undefined>,
  after: string,
  syntax: Syntax,
): Role | null {
  if (string) return /^\s*:/.test(after) ? "function" : "string";
  if (number) return "number";
  if (flag) return "flag";
  if (operator) return "operator";
  if (!word) return null;
  if (syntax === "settings") return after.startsWith(" = ") ? "function" : null;
  return findWordRole(word, after);
}

function findWordRole(word: string, after: string): Role | null {
  if (KEYWORDS.has(word)) return "keyword";
  if (CONSTANTS.has(word)) return "number";
  const isNamed = TYPES.has(word) || after.startsWith("(") || /^\p{Lu}/u.test(word);
  return isNamed ? "function" : null;
}
