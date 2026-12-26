import type { LanguageEntry, Support } from "../../shared/data/types";
import { simplify, words } from "../../shared/i18n/language";
import { PHRASES } from "./phrases";

export interface Language {
  code: string;
  /** In the language of the page. */
  name: string;
  /** In the language itself, when the font can write it. */
  label: string;
  phrase: string;
  support: Support;
  searchKeys: string[];
}

const capitalize = (text: string, locale: string): string =>
  text.charAt(0).toLocaleUpperCase(locale) + text.slice(1);

/** Names every language in the language of the page, as far as the browser knows them. */
export function nameLanguages(entries: LanguageEntry[]): Language[] {
  const { tag } = words();
  const names = new Intl.DisplayNames([tag], { type: "language", fallback: "none" });
  return entries.map((entry) => {
    const { code, english, native, support, alias } = entry;
    const name = capitalize(names.of(code) ?? "", tag) || english;
    const isWritable = support === "yes" && native;
    return {
      code,
      name,
      label: isWritable ? capitalize(native, code) : name,
      phrase: findPhrase(entry) || native || name,
      support,
      searchKeys: [name, english, native, alias].filter(Boolean).map(simplify),
    };
  });
}

const findPhrase = ({ code, phrase, support }: LanguageEntry): string =>
  support === "yes" ? (PHRASES[code] ?? phrase) : "";

const RANKS = [
  (key: string, query: string) => key === query,
  (key: string, query: string) => key.startsWith(query),
  (key: string, query: string) => key.includes(query),
];

/** Exact names first, then those that start with the text, then the rest. */
export function searchLanguages(languages: Language[], text: string): Language[] {
  const query = simplify(text);
  const rank = ({ searchKeys }: Language) =>
    RANKS.findIndex((matches) => searchKeys.some((key) => matches(key, query)));
  return languages
    .map((language) => ({ language, rank: rank(language) }))
    .filter((hit) => hit.rank >= 0)
    .sort((a, b) => a.rank - b.rank)
    .map((hit) => hit.language);
}
