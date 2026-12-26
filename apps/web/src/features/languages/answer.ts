import { find } from "../../shared/dom";
import { alignInk } from "../../shared/font/ink";
import { axes } from "../../shared/font/settings";
import { issueAddress } from "../../shared/project";
import { formatNumber, words } from "../../shared/i18n/language";
import type { Language } from "./catalog";

export interface Answer {
  language: Language | undefined;
  query: string;
  /** Did the visitor search or pick a language? */
  isAsked: boolean;
  supportedCount: number;
}

/** Answers "does it support my language?" with a phrase, a verdict and a way to ask for it. */
export function showAnswer(answer: Answer): void {
  showPhrase(answer.language);
  showVerdict(answer);
  showRequest(answer);
}

function showPhrase(language: Language | undefined): void {
  const phrase = find(".phrase");
  const text = language?.phrase ?? "";
  phrase.textContent = text;
  phrase.lang = language?.support === "yes" ? language.code : words().tag;
  phrase.style.setProperty("--length", String(Math.max(1, [...text].length)));
  alignInk(phrase, text, axes.get().weight);
}

function showVerdict(answer: Answer): void {
  const { language, isAsked } = answer;
  find(".verdict strong").textContent = language && isAsked ? `${language.name}:` : "";
  find(".verdict span").textContent = describeVerdict(answer);
}

function describeVerdict({ language, isAsked, supportedCount }: Answer): string {
  if (!language) return words().unknown;
  if (isAsked) return `${words()[language.support].toLowerCase()}.`;
  return words().count(formatNumber(supportedCount));
}

function showRequest({ language, query }: Answer): void {
  const { ask, askLanguage, languages } = words();
  const isMissing = query && language?.support !== "yes";
  const wish = isMissing ? (language?.name ?? query) : "";
  const request = find<HTMLAnchorElement>(".ask-language");
  request.href = issueAddress("language_request.yml", `${languages}: ${wish}`);
  request.textContent = wish ? `${ask} "${wish}"` : askLanguage;
}
