import { find, findAll } from "../../shared/dom";
import { prefersLessMotion } from "../../shared/environment";
import type { Position } from "../../shared/font/outline";
import { clamp } from "../../shared/math";
import { Letter } from "./letter";
import { WAVE_TIME, type Wave, pullFromPointer, pullFromWave } from "./pull";

const MILLISECONDS = 1000;
const FRAME_TIME = { min: 0.001, max: 0.05 };
const FRAMES_PER_SECOND = 60;
/** Pointer speed, in pixels per second, that leans the letters all the way. */
const FULL_LEAN_SPEED = 700;
const SPEED_SMOOTHING = 0.2;
const SPEED_DECAY = 5;
const VISIBLE_SHARE = 0.4;

export function startSignature(): void {
  if (prefersLessMotion()) return;
  new Signature(find(".giant")).start();
}

/** The name that closes the page: heavier near the pointer, and a tap sends a wave through it. */
class Signature {
  readonly #letters: Letter[];
  #pointer: Position | null = null;
  #speed = 0;
  #wave: Wave | null = null;
  #isRunning = false;

  constructor(private readonly host: HTMLElement) {
    this.#letters = findAll("span", host).map((element, i) => new Letter(element, i));
  }

  start(): void {
    const { host } = this;
    const release = () => (this.#pointer = null);
    host.addEventListener("pointermove", (event) => this.#follow(event));
    host.addEventListener("pointerdown", (event) => this.#splash(this.#locate(event).x));
    host.addEventListener("pointerleave", release);
    host.addEventListener("pointercancel", release);
    new IntersectionObserver(([entry]) => entry?.isIntersecting && this.#splash(0), {
      threshold: VISIBLE_SHARE,
    }).observe(host);
  }

  #locate(event: PointerEvent): Position {
    const box = this.host.getBoundingClientRect();
    return { x: event.clientX - box.left, y: event.clientY - box.top };
  }

  #follow(event: PointerEvent): void {
    const next = this.#locate(event);
    if (this.#pointer) {
      const speed = Math.max(0, next.x - this.#pointer.x) * FRAMES_PER_SECOND;
      this.#speed += (speed - this.#speed) * SPEED_SMOOTHING;
    }
    this.#pointer = next;
    this.#wake();
  }

  #splash(x: number): void {
    this.#wave = { x, age: 0 };
    this.#wake();
  }

  /** Draws only while something moves. */
  #wake(): void {
    if (this.#isRunning) return;
    this.#isRunning = true;
    requestAnimationFrame((now) => this.#draw(now, now));
  }

  #draw(now: number, last: number): void {
    const time = clamp((now - last) / MILLISECONDS, FRAME_TIME.min, FRAME_TIME.max);
    this.#speed *= 1 - Math.min(1, time * SPEED_DECAY);
    this.#ageWave(time);
    const isMoving = this.#moveLetters(time);
    this.#isRunning = isMoving || this.#wave !== null;
    if (this.#isRunning) requestAnimationFrame((next) => this.#draw(next, now));
  }

  #ageWave(time: number): void {
    if (!this.#wave) return;
    const age = this.#wave.age + time;
    this.#wave = age > WAVE_TIME ? null : { ...this.#wave, age };
  }

  #moveLetters(time: number): boolean {
    const box = this.host.getBoundingClientRect();
    const lean = Math.min(1, this.#speed / FULL_LEAN_SPEED);
    // Measured before anything moves: reading after each write would lay out the page every time.
    const places = this.#letters.map(({ element }) => {
      const { left, width } = element.getBoundingClientRect();
      return { x: left + width / 2 - box.left, halfWidth: width / 2 };
    });
    const moving = this.#letters.map((letter, i) => {
      const place = places[i]!;
      const pull = Math.max(
        pullFromPointer(place, this.#pointer, box),
        pullFromWave(place, this.#wave, box),
      );
      return letter.move(pull, lean, time);
    });
    return moving.includes(true);
  }
}
