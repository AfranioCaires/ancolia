import { findChangedAxes } from "../../shared/font/axes";
import { alternates, axes } from "../../shared/font/settings";
import { REPOSITORY } from "../../shared/project";
import { words } from "../../shared/i18n/language";

/** What to paste in an agent, with the choices made on the page. */
export function writeAgentRequest(): string {
  const { askInstall, wish } = words();
  const request = askInstall.replace("REPO", REPOSITORY);
  const changed = findChangedAxes(axes.get()).map(({ tag, value }) => `${tag} ${value}`);
  const choices = [...changed, ...alternates.get()];
  return choices.length ? `${request} ${wish} ${choices.join(", ")}.` : request;
}
