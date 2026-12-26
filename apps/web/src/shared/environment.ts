import { signal } from "./signal";

const NARROW = "(max-width: 700px)";
const LESS_MOTION = "(prefers-reduced-motion: reduce)";
const PRELOAD_MARGIN = "1200px";

/** Is the page as narrow as a phone? Matches the breakpoint of the styles. */
export const isNarrow = signal(false);

// Astro also loads this module at build time, where there is no window.
if (typeof window !== "undefined") {
  const query = matchMedia(NARROW);
  isNarrow.set(query.matches);
  query.addEventListener("change", () => isNarrow.set(query.matches));
}

export const prefersLessMotion = (): boolean => matchMedia(LESS_MOTION).matches;

/** A finger never hovers: on touch screens everything answers to the tap. */
export const canHover = (event: PointerEvent): boolean => event.pointerType !== "touch";

/** Runs once, a little before the element scrolls into view. */
export function whenNear(target: Element, run: () => void): void {
  const observer = new IntersectionObserver(
    ([entry]) => {
      if (!entry?.isIntersecting) return;
      observer.disconnect();
      run();
    },
    { rootMargin: PRELOAD_MARGIN },
  );
  observer.observe(target);
}
