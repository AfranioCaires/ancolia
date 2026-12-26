import type { Icon } from "../../shared/data/types";
import { simplify } from "../../shared/i18n/language";

/** Icons with the text in their name, those that start with it first. */
export function searchIcons(icons: Icon[], text: string): Icon[] {
  const query = simplify(text);
  if (!query) return icons;
  const startsWith = ({ name }: Icon) => Number(name.startsWith(query));
  return icons
    .filter(({ name }) => name.includes(query))
    .sort((a, b) => startsWith(b) - startsWith(a));
}
