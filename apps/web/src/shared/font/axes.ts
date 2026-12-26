export interface Axes {
  weight: number;
  squareness: number;
  roundness: number;
  slant: number;
}

interface Axis {
  key: keyof Axes;
  tag: string;
  min: number;
  max: number;
  step: number;
}

/** In the order of the page and of the axis names in every language. */
export const AXES: readonly Axis[] = [
  { key: "weight", tag: "wght", min: 200, max: 800, step: 1 },
  { key: "squareness", tag: "SQAR", min: 0, max: 100, step: 1 },
  { key: "roundness", tag: "ROND", min: 0, max: 100, step: 1 },
  { key: "slant", tag: "slnt", min: -10, max: 0, step: 0.5 },
];

export const DEFAULT_AXES: Readonly<Axes> = { weight: 400, squareness: 0, roundness: 0, slant: 0 };

export const WEIGHT = { lightest: 200, regular: DEFAULT_AXES.weight, heaviest: 800 };

export const toVariationSettings = (axes: Axes): string =>
  AXES.map(({ key, tag }) => `"${tag}" ${axes[key]}`).join(", ");

export const findChangedAxes = (axes: Axes): { tag: string; value: number }[] =>
  AXES.filter(({ key }) => axes[key] !== DEFAULT_AXES[key]).map(({ key, tag }) => ({
    tag,
    value: axes[key],
  }));
