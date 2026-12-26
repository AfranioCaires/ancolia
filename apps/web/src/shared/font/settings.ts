import { signal } from "../signal";
import { type Axes, DEFAULT_AXES } from "./axes";

export type Switch = "on" | "off";

/** What the visitor chose for the font. Every section that sets text follows it. */
export const axes = signal<Axes>({ ...DEFAULT_AXES });
export const alternates = signal<readonly string[]>([]);
export const ligatures = signal<Switch>("on");

export const setAxis = (key: keyof Axes, value: number): void =>
  axes.set({ ...axes.get(), [key]: value });
