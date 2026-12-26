export interface Signal<T> {
  get(): T;
  set(value: T): void;
  subscribe(run: () => void): void;
}

/** A value that tells its subscribers when it changes. */
export function signal<T>(initial: T): Signal<T> {
  const subscribers: (() => void)[] = [];
  let value = initial;
  return {
    get: () => value,
    set(next) {
      if (Object.is(next, value)) return;
      value = next;
      subscribers.forEach((run) => run());
    },
    subscribe(run) {
      subscribers.push(run);
    },
  };
}

/** Runs now and again whenever one of the sources changes. */
export function react(sources: Pick<Signal<unknown>, "subscribe">[], run: () => void): void {
  sources.forEach((source) => source.subscribe(run));
  run();
}
