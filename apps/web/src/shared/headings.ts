import { voice } from "./i18n/language";
import { findAll } from "./dom";
import { alignInk } from "./font/ink";
import { react } from "./signal";

const HEADING_WEIGHT = 300;

/** Lines headings up with the margin. Runs after `translatePage`, so it reads the new text. */
export function alignHeadings(): void {
  react([voice], () => {
    for (const heading of findAll("h2")) {
      alignInk(heading, heading.textContent ?? "", HEADING_WEIGHT);
    }
  });
}
