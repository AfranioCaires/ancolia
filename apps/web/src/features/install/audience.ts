import { bindChoice } from "../../shared/choice/choice";
import { findAll } from "../../shared/dom";
import { react, signal } from "../../shared/signal";

export type Audience = "human" | "agent";
export const DEFAULT_AUDIENCE: Audience = "human";

/** Shows what is for people or what is for agents, in the opening and in the install section. */
export function startAudience(): void {
  const audience = signal<Audience>(DEFAULT_AUDIENCE);
  const targets = findAll("[data-for]");
  bindChoice("audience", audience);
  react([audience], () => {
    for (const target of targets) target.hidden = target.dataset.for !== audience.get();
  });
}
