export function find<E extends Element = HTMLElement>(
  selector: string,
  root: ParentNode = document,
): E {
  const element = root.querySelector<E>(selector);
  if (!element) throw new Error(`Nothing matches "${selector}"`);
  return element;
}

export const findAll = <E extends Element = HTMLElement>(
  selector: string,
  root: ParentNode = document,
): E[] => [...root.querySelectorAll<E>(selector)];

export function createElement<K extends keyof HTMLElementTagNameMap>(
  tag: K,
  ...content: (Node | string)[]
): HTMLElementTagNameMap[K] {
  const element = document.createElement(tag);
  element.append(...content);
  return element;
}

export function createButton(className: string, ...content: (Node | string)[]): HTMLButtonElement {
  const button = createElement("button", ...content);
  button.type = "button";
  button.className = className;
  return button;
}

export const setPressed = (button: Element, pressed: boolean): void =>
  button.setAttribute("aria-pressed", String(pressed));

/** Presses one button of a group and releases the others. */
export function pressOnly(buttons: Iterable<Element>, chosen?: Element): void {
  for (const button of buttons) setPressed(button, button === chosen);
}
