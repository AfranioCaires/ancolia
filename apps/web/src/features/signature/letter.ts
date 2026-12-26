const REST_WEIGHT = 300;
const HEAVY_WEIGHT = 800;
const MAX_LEAN = 10;

/** How fast each value follows its target, per second. */
const SPEED = { swell: 12, relax: 3, lean: 8 };
const FEELS_PULL = 0.05;
const SHOWS_COLOR = 0.55;
const SETTLED = { weight: 1, slant: 0.1 };

const COLORS = ["var(--glow)", "var(--function)", "var(--leaf)", "var(--number)"];

const follow = (value: number, target: number, amount: number): number =>
  value + (target - value) * Math.min(1, amount);

/** One letter of the name at the end of the page. */
export class Letter {
  #weight = REST_WEIGHT;
  #slant = 0;
  readonly #color: string;

  constructor(
    readonly element: HTMLElement,
    index: number,
  ) {
    this.#color = COLORS[index % COLORS.length]!;
  }

  /** Moves towards the pull and tells whether there is still a way to go. */
  move(pull: number, lean: number, time: number): boolean {
    const weight = REST_WEIGHT + (HEAVY_WEIGHT - REST_WEIGHT) * pull;
    const slant = -MAX_LEAN * pull * lean;
    this.#weight = follow(
      this.#weight,
      weight,
      time * (pull > FEELS_PULL ? SPEED.swell : SPEED.relax),
    );
    this.#slant = follow(this.#slant, slant, time * SPEED.lean);
    const isMoving =
      Math.abs(weight - this.#weight) > SETTLED.weight ||
      Math.abs(slant - this.#slant) > SETTLED.slant;
    if (!isMoving) {
      this.#weight = weight;
      this.#slant = slant;
    }
    this.#show(pull);
    return isMoving;
  }

  #show(pull: number): void {
    const { style } = this.element;
    style.fontVariationSettings = `"wght" ${this.#weight.toFixed()}, "slnt" ${this.#slant.toFixed(1)}`;
    style.color = pull > SHOWS_COLOR ? this.#color : "";
  }
}
