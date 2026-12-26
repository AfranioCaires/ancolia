import { bindChoice } from "../../shared/choice/choice";
import { paint, paintToken } from "../../shared/code/paint";
import { bindCopy } from "../../shared/copy/copy";
import { createElement, find } from "../../shared/dom";
import { alternates, axes, ligatures } from "../../shared/font/settings";
import { react, signal } from "../../shared/signal";
import { voice } from "../../shared/i18n/language";
import { writeAgentRequest } from "./agent-request";
import { startAudience } from "./audience";
import { DEFAULT_EDITOR, EDITORS, type EditorName } from "./editors";
import { DEFAULT_MANAGER, MANAGERS, type Manager, PACKAGE, installCommand } from "./packages";
import { startSteps } from "./steps";

export function startInstall(): void {
  startAudience();
  startSteps();
  startCommand();
  startSettings();
  startAgentRequest();
}

function startCommand(): void {
  const manager = signal<Manager>(DEFAULT_MANAGER);
  bindChoice("manager", manager);
  bindCopy("command", () => installCommand(manager.get()));
  react([manager], () => {
    const name = paintToken(PACKAGE, "var(--leaf)");
    find(".command").replaceChildren(`${MANAGERS[manager.get()]} `, name);
  });
}

function startSettings(): void {
  const editor = signal<EditorName>(DEFAULT_EDITOR);
  bindChoice("editor", editor);
  bindCopy("settings", () => EDITORS[editor.get()].writeSettings().join("\n"));
  react([editor, axes, alternates, ligatures], () => {
    const { syntax, writeSettings } = EDITORS[editor.get()];
    const lines = writeSettings().map((line) => createElement("div", paint(line, syntax)));
    find(".settings").replaceChildren(...lines);
  });
}

function startAgentRequest(): void {
  bindCopy("request", writeAgentRequest);
  react([voice, axes, alternates], () => {
    find(".request").textContent = writeAgentRequest();
  });
}
