const NAMESPACE = "http://www.w3.org/2000/svg";

export function createShape(tag: string, attributes: Record<string, string> = {}): SVGElement {
  const shape = document.createElementNS(NAMESPACE, tag) as SVGElement;
  for (const [name, value] of Object.entries(attributes)) shape.setAttribute(name, value);
  return shape;
}
