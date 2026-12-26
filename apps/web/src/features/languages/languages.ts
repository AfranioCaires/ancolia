import { fetchData } from "../../shared/data/fetch";
import type { LanguageEntry } from "../../shared/data/types";
import { find } from "../../shared/dom";
import { isNarrow } from "../../shared/environment";
import { react } from "../../shared/signal";
import { formatNumber, simplify, voice, words } from "../../shared/i18n/language";
import { type Language, nameLanguages, searchLanguages } from "./catalog";
import { showAnswer } from "./answer";
import { showGrid } from "./grid";

const FIRST_PAGE = { wide: 42, narrow: 8 };
const NEXT_PAGE_ON_PHONE = 24;

export async function startLanguages(): Promise<void> {
  new LanguageBrowser(await fetchData("languages")).start();
}

class LanguageBrowser {
  readonly #search = find<HTMLInputElement>(".language-search");
  readonly #more = find(".more-languages");
  #all: Language[] = [];
  #supported: Language[] = [];
  #hits: Language[] = [];
  #chosen: string | null = null;
  #shown = 0;

  constructor(private readonly entries: LanguageEntry[]) {}

  start(): void {
    this.#search.addEventListener("input", () => this.#filter());
    this.#more.addEventListener("click", () => this.#expand());
    react([voice, isNarrow], () => {
      this.#all = nameLanguages(this.entries);
      this.#supported = this.#all.filter(({ support }) => support === "yes");
      this.#filter();
    });
  }

  get #query(): string {
    return this.#search.value.trim();
  }

  get #firstPage(): number {
    return isNarrow.get() ? FIRST_PAGE.narrow : FIRST_PAGE.wide;
  }

  /** What was chosen, or the best hit, or the language of the page. */
  get #current(): Language | undefined {
    const chosen = this.#hits.find(({ code }) => code === this.#chosen);
    if (chosen) return chosen;
    if (this.#query) return this.#hits[0];
    return this.#hits.find(({ code }) => code === voice.get());
  }

  #filter(): void {
    const query = simplify(this.#query);
    this.#hits = query ? searchLanguages(this.#all, query) : this.#supported;
    if (!this.#hits.some(({ code }) => code === this.#chosen)) this.#chosen = null;
    this.#shown = this.#firstPage;
    this.#show();
  }

  #expand(): void {
    this.#shown = this.#nextPage();
    this.#show();
  }

  #nextPage(): number {
    if (this.#shown >= this.#hits.length) return this.#firstPage;
    return isNarrow.get() ? this.#shown + NEXT_PAGE_ON_PHONE : this.#hits.length;
  }

  #show(): void {
    const total = this.#hits.length;
    showGrid(this.#hits.slice(0, this.#shown), this.#current, ({ code }) => {
      this.#chosen = code;
      this.#answer();
    });
    find(".language-count").textContent = total ? formatNumber(total) : words().none;
    this.#more.hidden = total <= this.#firstPage;
    this.#more.textContent = this.#describeMore(total);
    this.#answer();
  }

  #describeMore(total: number): string {
    const { less, more, allLanguages } = words();
    if (this.#shown >= total) return less;
    return isNarrow.get() ? more : `${allLanguages} (${formatNumber(total)})`;
  }

  #answer(): void {
    showAnswer({
      language: this.#current,
      query: this.#query,
      isAsked: Boolean(this.#query || this.#chosen),
      supportedCount: this.#supported.length,
    });
  }
}
