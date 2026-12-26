import type { Glyph } from "../data/types";
import { type Axes, WEIGHT } from "./axes";

export interface Position {
  x: number;
  y: number;
}

export interface Point extends Position {
  onCurve: boolean;
}

export type Contour = Point[];

export interface Bounds {
  left: number;
  right: number;
  top: number;
  bottom: number;
}

const X_HEIGHT_MIDDLE = 280;
const HALF_TURN = 180;
const FULL_AXIS = 100;

/** Masters come as in `MASTERS`, in `packages/font/src/ancolia/web_data/outlines.py`: 3 weights × 2 × 2. */
const MASTERS_PER_WEIGHT = 4;
const LIGHTEST_MASTER = MASTERS_PER_WEIGHT;
const HEAVIEST_MASTER = 2 * MASTERS_PER_WEIGHT;

interface Share {
  master: number;
  amount: number;
}

function shareByWeight(weight: number): Share[] {
  const isLight = weight <= WEIGHT.regular;
  const extreme = isLight ? WEIGHT.lightest : WEIGHT.heaviest;
  const amount = (weight - WEIGHT.regular) / (extreme - WEIGHT.regular);
  return [
    { master: 0, amount: 1 - amount },
    { master: isLight ? LIGHTEST_MASTER : HEAVIEST_MASTER, amount },
  ];
}

const shareByAxis = (value: number, offset: number): Share[] => [
  { master: 0, amount: 1 - value / FULL_AXIS },
  { master: offset, amount: value / FULL_AXIS },
];

const combine = (first: Share[], second: Share[]): Share[] =>
  first.flatMap((a) =>
    second.map((b) => ({ master: a.master + b.master, amount: a.amount * b.amount })),
  );

function interpolate({ base, deltas }: Glyph, axes: Axes): number[] {
  const result = [...base];
  const shares = [shareByAxis(axes.roundness, 2), shareByAxis(axes.squareness, 1)].reduce(
    combine,
    shareByWeight(axes.weight),
  );
  for (const { master, amount } of shares) {
    if (!master || !amount) continue;
    deltas[master - 1]?.forEach((delta, i) => (result[i]! += amount * delta));
  }
  return result;
}

/** The contours of a glyph anywhere in the design space, with y pointing down as in SVG. */
export function toContours(glyph: Glyph, axes: Axes): Contour[] {
  const values = interpolate(glyph, axes).values();
  const next = () => values.next().value ?? 0;
  const lean = Math.tan((-axes.slant * Math.PI) / HALF_TURN);
  return glyph.contours.map((flags) =>
    [...flags].map((flag) => {
      const [x, y] = [next(), next()];
      return { onCurve: flag === "1", x: x + (y - X_HEIGHT_MIDDLE) * lean, y: -y };
    }),
  );
}

const PRECISION = 10;
export const round = (value: number): number => Math.round(value * PRECISION) / PRECISION;
export const toCoordinates = ({ x, y }: Position): string => `${round(x)} ${round(y)}`;

const findMiddle = (a: Position, b: Position): Position => ({
  x: (a.x + b.x) / 2,
  y: (a.y + b.y) / 2,
});

/** Rotates a contour so it starts on the curve, adding that point when there is none. */
function startOnCurve(contour: Contour): { start: Position; rest: Contour } {
  const first = contour.findIndex((point) => point.onCurve);
  if (first >= 0) {
    return {
      start: contour[first]!,
      rest: [...contour.slice(first + 1), ...contour.slice(0, first)],
    };
  }
  return { start: findMiddle(contour.at(-1)!, contour[0]!), rest: contour };
}

/** Quadratic curves: two control points in a row have a point on the curve halfway. */
export function toPath(contour: Contour): string {
  const { start, rest } = startOnCurve(contour);
  let path = `M${toCoordinates(start)}`;
  let control: Position | null = null;
  const curveTo = (end: Position) =>
    control ? `Q${toCoordinates(control)} ${toCoordinates(end)}` : `L${toCoordinates(end)}`;

  for (const point of [...rest, { ...start, onCurve: true }]) {
    if (point.onCurve) {
      path += curveTo(point);
      control = null;
      continue;
    }
    if (control) path += curveTo(findMiddle(control, point));
    control = point;
  }
  return `${path}Z`;
}

export function findBounds(points: Position[]): Bounds {
  const x = points.map((point) => point.x);
  const y = points.map((point) => point.y);
  return {
    left: Math.min(...x),
    right: Math.max(...x),
    top: Math.min(...y),
    bottom: Math.max(...y),
  };
}
