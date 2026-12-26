import { version } from "../../../../../packages/webfont/package.json";
import { readData } from "../../shared/data/build";
import { AXES } from "../../shared/font/axes";
import {
  DESCRIPTION,
  LATEST_RELEASE,
  LICENSE,
  NAME,
  RELEASES,
  REPOSITORY,
} from "../../shared/project";
import en from "../../shared/i18n/words/en";
import { EDITORS } from "../install/editors";
import { DEFAULT_MANAGER, installCommand } from "../install/packages";

const writeList = (items: string[]) => items.map((item) => `- ${item}`).join("\n");
const writeCode = (text: string, language = "") => `\`\`\`${language}\n${text}\n\`\`\``;
const writeSection = (title: string, ...content: string[]) =>
  [`## ${title}`, ...content].join("\n\n");

/** The font in Markdown for agents, with the same data the page shows. */
export function writeAgentSummary(): string {
  return `${[
    `# ${NAME}`,
    `> ${DESCRIPTION}`,
    writeFacts(),
    writeInstall(),
    writeEditors(),
    writeAxes(),
    writeAlternates(),
    writeLinks(),
  ].join("\n\n")}\n`;
}

function writeFacts(): string {
  const supported = readData("languages").filter(({ support }) => support === "yes");
  return writeList([
    `Version ${version}, MIT license`,
    `${readData("characters").ligatures.length} ligatures, on by default through \`calt\``,
    `${supported.length} languages, in Latin, Cyrillic and Greek`,
    `${readData("icons").length} icons in the separate Nerd Font version`,
  ]);
}

function writeInstall(): string {
  const { Web, ...systems } = en.steps;
  const steps = Object.entries(systems).map(([name, list]) => `${name}: ${list.join(" ")}`);
  return writeSection(
    "Install",
    `Download the files from ${LATEST_RELEASE}, then:`,
    writeList(steps),
    "For the web:",
    writeCode(installCommand(DEFAULT_MANAGER), "sh"),
    writeList(Web),
  );
}

function writeEditors(): string {
  const editors = Object.entries(EDITORS).map(
    ([name, { writeSettings }]) => `### ${name}\n\n${writeCode(writeSettings().join("\n"))}`,
  );
  return writeSection("Editor settings", "Back up the settings before changing them.", ...editors);
}

function writeAxes(): string {
  const axes = AXES.map(({ tag, min, max }, i) => `\`${tag}\`: ${en.axes[i]}, ${min} to ${max}`);
  return writeSection(
    "Axes",
    "Any value in the range works, such as a weight of 450.",
    writeList(axes),
  );
}

function writeAlternates(): string {
  const { alternates } = readData("characters");
  return writeSection(
    "Alternates",
    'Turn one on as an OpenType feature, such as `font-feature-settings: "cv01"`.',
    writeList(alternates.map(({ tag }, i) => `\`${tag}\`: ${en.alternates[i]}`)),
  );
}

const writeLinks = (): string =>
  writeSection(
    "Links",
    writeList([
      `[Source code](${REPOSITORY}): how the font is made and every OpenType feature`,
      `[Releases](${RELEASES}): font files`,
      `[License](${LICENSE}): MIT`,
    ]),
  );
