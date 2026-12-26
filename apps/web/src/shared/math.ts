export const clamp = (value: number, low: number, high: number): number =>
  Math.min(high, Math.max(low, value));

const CUBIC = 3;

/** Goes from 0 to 1 with a soft start and a soft end. */
export const smoothStep = (value: number): number => value ** 2 * (CUBIC - 2 * value);
