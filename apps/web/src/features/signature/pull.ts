import type { Position } from "../../shared/font/outline";
import { smoothStep } from "../../shared/math";

/** How far a letter feels the pointer, as a share of the width of the name. */
const REACH = 0.24;
/** The middle of a letter counts as touched before the pointer gets to its center. */
const BODY = 0.6;
const WAVE_WIDTH = 0.8;
export const WAVE_TIME = 1.3;

export interface Wave {
  x: number;
  age: number;
}

export interface Place {
  x: number;
  halfWidth: number;
}

/** From 0, untouched, to 1, right under the pointer. */
export function pullFromPointer(place: Place, pointer: Position | null, box: DOMRect): number {
  if (!pointer) return 0;
  const beside = Math.max(0, Math.abs(pointer.x - place.x) - place.halfWidth * BODY);
  const distance = Math.hypot(beside, pointer.y - box.height / 2);
  return smoothStep(Math.max(0, 1 - distance / (REACH * box.width)));
}

/** A ring that runs from the touch to both ends of the name and fades out. */
export function pullFromWave(place: Place, wave: Wave | null, box: DOMRect): number {
  if (!wave) return 0;
  const fromCrest = Math.abs(wave.x - place.x) - wave.age * box.width;
  const spread = REACH * box.width * WAVE_WIDTH;
  return Math.exp(-((fromCrest / spread) ** 2)) * (1 - wave.age / WAVE_TIME);
}
