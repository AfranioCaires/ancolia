import type { Glyph } from "../../shared/data/types";
import { find } from "../../shared/dom";
import { isNarrow, prefersLessMotion } from "../../shared/environment";
import { type Contour, findBounds, toContours, toPath } from "../../shared/font/outline";
import { axes } from "../../shared/font/settings";
import { react } from "../../shared/signal";
import { voice, words } from "../../shared/i18n/language";
import { drawConstruction } from "./construction";
import type { Item } from "./groups";
import { type Layout, MANY_PARTS, STAGE, layOut } from "./stage-layout";
import { createShape } from "./svg";

const PERCENT = 100;
const EASING = 0.13;
const SETTLED = 0.001;
const GHOST_OPACITY = 0.14;
/** The construction only appears in the last part of the opening. */
const DETAIL_START = 0.375;
const TOO_MANY_FOR_DETAIL = 9;
const MIN_SCALE_FOR_POINTS = 0.5;

interface Part {
  group: SVGElement;
  ghost: SVGElement;
  detail: SVGElement;
}

/** The big letter, which comes apart into the pieces it was drawn with. */
export class Stage {
  readonly #svg: SVGElement;
  readonly #range: HTMLInputElement;
  readonly #title: HTMLElement;
  readonly #facts: HTMLElement;
  #shown: { item: Item; glyph: Glyph } | null = null;
  #layout: Layout | null = null;
  #parts: Part[] = [];
  /** How far apart the pieces are, from 0 to 1. */
  #opening = 0;
  #frame = 0;

  constructor(host: HTMLElement) {
    this.#svg = find<SVGElement>("svg", host);
    this.#range = find<HTMLInputElement>("input", host);
    this.#title = find("strong", host);
    this.#facts = find("p span", host);
    this.#range.addEventListener("input", () => this.#animate());
    react([axes, voice, isNarrow], () => this.#draw());
  }

  show(item: Item, glyph: Glyph): void {
    if (glyph !== this.#shown?.glyph) this.#opening = 0;
    this.#shown = { item, glyph };
    this.#draw();
    this.#animate();
  }

  #draw(): void {
    if (!this.#shown) return;
    const { item, glyph } = this.#shown;
    const size = isNarrow.get() ? STAGE.narrow : STAGE.wide;
    const { x, y, width, height } = size.view;
    const contours = center(toContours(glyph, axes.get()));
    this.#layout = layOut(findBounds(contours.flat()), glyph.parts.length, size);

    const point = Math.round(size.point / Math.max(this.#layout.scale, MIN_SCALE_FOR_POINTS));
    const whole = contours.map(toPath).join("");
    this.#parts = glyph.parts.map((indexes) =>
      createPart(
        indexes.map((i) => contours[i]!),
        whole,
        point,
      ),
    );
    this.#svg.setAttribute("viewBox", `${x} ${y} ${width} ${height}`);
    this.#svg.replaceChildren(...this.#parts.map(({ group }) => group));
    this.#describe(item, glyph.parts.length);
    this.#place();
  }

  #describe({ text, alternate }: Item, parts: number): void {
    const title = alternate ? `${words().alternates[alternate.index]},` : text;
    const facts = words().parts(parts);
    this.#title.textContent = title;
    this.#facts.textContent = facts;
    this.#svg.setAttribute("aria-label", `${title} ${facts}`);
  }

  #animate(): void {
    cancelAnimationFrame(this.#frame);
    const target = Number(this.#range.value) / PERCENT;
    this.#range.style.setProperty("--at", `${this.#range.value}%`);
    const step = () => {
      this.#opening += (target - this.#opening) * EASING;
      const isSettled = Math.abs(target - this.#opening) < SETTLED;
      if (isSettled || prefersLessMotion()) this.#opening = target;
      this.#place();
      if (this.#opening !== target) this.#frame = requestAnimationFrame(step);
    };
    step();
  }

  #place(): void {
    if (!this.#layout) return;
    const { scale, step, lift, isStacked } = this.#layout;
    const count = this.#parts.length;
    const hasGhost = count > 1 && count < MANY_PARTS;
    const hasDetail = count < TOO_MANY_FOR_DETAIL;
    const detail = Math.max(0, (this.#opening - DETAIL_START) / (1 - DETAIL_START));
    this.#parts.forEach(({ group, ghost, detail: construction }, i) => {
      const offset = (i - (count - 1) / 2) * step * this.#opening;
      const position = isStacked ? `0 ${lift + offset}` : `${offset} ${lift}`;
      group.setAttribute("transform", `scale(${scale}) translate(${position})`);
      ghost.style.opacity = String(hasGhost ? this.#opening * GHOST_OPACITY : 0);
      construction.style.opacity = String(hasDetail ? detail : 0);
    });
  }
}

function center(contours: Contour[]): Contour[] {
  const { left, right } = findBounds(contours.flat());
  const middle = (left + right) / 2;
  return contours.map((contour) => contour.map((point) => ({ ...point, x: point.x - middle })));
}

function createPart(contours: Contour[], whole: string, pointRadius: number): Part {
  const { arms, handles, points } = drawConstruction(contours, pointRadius);
  const ghost = createShape("path", { d: whole });
  const body = createShape("path", { d: contours.map(toPath).join("") });
  const detail = createShape("g");
  detail.append(
    createShape("path", { class: "arms", d: arms }),
    createShape("path", { class: "handles", d: handles }),
    createShape("path", { class: "points", d: points }),
  );
  const group = createShape("g", { class: "part" });
  group.append(ghost, body, detail);
  return { group, ghost, detail };
}
