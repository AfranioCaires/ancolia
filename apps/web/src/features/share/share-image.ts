import { readData } from "../../shared/data/build";
import { DEFAULT_AXES } from "../../shared/font/axes";
import { type Contour, findBounds, toContours, toPath } from "../../shared/font/outline";
import { TAGLINE } from "../../shared/project";
import { BUILDING, RESIDENT } from "../building/dimensions";

export const SHARE_SIZE = { width: 1200, height: 630 };

const WORD = "ancolia";
const EM = 1000;
const X_HEIGHT = 0.55;
const ADVANCE = 0.6;
const MARGIN = 64;
const GROUND = SHARE_SIZE.height - MARGIN;
const BASELINE = GROUND - MARGIN;
const LINE_SPACING = 84;
const COLORS = { sky: "#25285a", wall: "#31356e", text: "#f0e9f5", window: "#f0c79a" };

interface Line {
  text: string;
  size: number;
  weight: number;
  /** Distance between letters, in em. */
  advance: number;
  baseline: number;
}

const NAME: Line = {
  text: "Ancolia",
  size: 140,
  weight: 300,
  advance: 0.58,
  baseline: BASELINE - LINE_SPACING,
};
/** Sized so the phrase ends on the same margin as the name. */
const PHRASE: Line = {
  text: TAGLINE,
  size: 38.6,
  weight: 400,
  advance: ADVANCE,
  baseline: BASELINE,
};
const WINDOW_WEIGHT = 600;

const UNIT = 12;
const PADDING = BUILDING.padding * UNIT;
const GAP = BUILDING.gap * UNIT;
const WIDTH = BUILDING.width * UNIT;
const COLUMNS = WORD.length;
const PANE = (WIDTH - 2 * PADDING - (COLUMNS - 1) * GAP) / COLUMNS;
const HEIGHT = 2 * PADDING + BUILDING.floors * PANE + (BUILDING.floors - 1) * GAP;
const LEFT = SHARE_SIZE.width - MARGIN - WIDTH;

/** The picture people see when someone shares the page. */
export function drawShareImage(): string {
  const { width, height } = SHARE_SIZE;
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="${height}">
    ${drawBox(0, 0, width, height, COLORS.sky)}
    ${drawBox(0, GROUND, width, MARGIN, COLORS.wall)}
    ${drawBox(LEFT, GROUND - HEIGHT, WIDTH, HEIGHT, COLORS.wall)}
    ${drawWindows()}
    ${drawLine(NAME)}
    ${drawLine(PHRASE)}
  </svg>`;
}

function drawWindows(): string {
  return Array.from({ length: COLUMNS * BUILDING.floors }, (_, i) => {
    const x = LEFT + PADDING + (i % COLUMNS) * (PANE + GAP);
    const y = GROUND - HEIGHT + PADDING + Math.floor(i / COLUMNS) * (PANE + GAP);
    return i === RESIDENT ? drawLitWindow(x, y) : drawBox(x, y, PANE, PANE, COLORS.sky);
  }).join("");
}

function drawLitWindow(x: number, y: number): string {
  const size = BUILDING.letter * UNIT;
  const letter = findOutline(WORD[RESIDENT % COLUMNS]!, WINDOW_WEIGHT);
  const left = x + (PANE - ADVANCE * size) / 2;
  const baseline = y + (PANE + X_HEIGHT * size) / 2;
  return (
    drawBox(x, y, PANE, PANE, COLORS.window) + drawLetter(letter, left, baseline, size, COLORS.sky)
  );
}

/** A line of text with the ink of the first letter on the margin. */
function drawLine({ text, size, weight, advance, baseline }: Line): string {
  const outlines = [...text].map((character) => findOutline(character, weight));
  const start = MARGIN - (findBounds(outlines[0]!.flat()).left * size) / EM;
  return outlines
    .map((outline, i) =>
      drawLetter(outline, start + i * advance * size, baseline, size, COLORS.text),
    )
    .join("");
}

const { characters } = readData("characters");
const glyphs = readData("glyphs");

function findOutline(character: string, weight: number): Contour[] {
  const found = characters.find(({ text }) => text === character);
  const glyph = found && glyphs[found.glyph];
  // The space has no drawing.
  return glyph ? toContours(glyph, { ...DEFAULT_AXES, weight }) : [];
}

const drawLetter = (outline: Contour[], x: number, y: number, size: number, color: string) =>
  `<path fill="${color}" transform="translate(${x} ${y}) scale(${size / EM})" d="${outline.map(toPath).join("")}"/>`;

const drawBox = (x: number, y: number, width: number, height: number, color: string) =>
  `<path fill="${color}" d="M${x} ${y}h${width}v${height}h${-width}z"/>`;
