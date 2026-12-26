import { type Contour, type Position, round, toCoordinates } from "../../shared/font/outline";

/** A control point this close to a point on the curve would only hide it. */
const TOO_CLOSE = 3;

export interface Construction {
  points: string;
  handles: string;
  arms: string;
}

/** Points, handles and the lines between them, with squares of half side `radius`. */
export function drawConstruction(contours: Contour[], radius: number): Construction {
  const anchors = contours.flat().filter((point) => point.onCurve);
  const isCovered = ({ x, y }: Position) =>
    anchors.some((anchor) => Math.hypot(anchor.x - x, anchor.y - y) < TOO_CLOSE);
  const handles = contours.flat().filter((point) => !point.onCurve && !isCovered(point));
  return {
    points: anchors.map((point) => drawSquare(point, radius)).join(""),
    handles: handles.map((point) => drawSquare(point, radius)).join(""),
    arms: contours.map((contour) => drawArms(contour, isCovered)).join(""),
  };
}

function drawArms(contour: Contour, isCovered: (point: Position) => boolean): string {
  return contour
    .map((point, i) => {
      const next = contour[(i + 1) % contour.length]!;
      const isEdge = point.onCurve && next.onCurve;
      if (isEdge || (!point.onCurve && isCovered(point))) return "";
      return `M${toCoordinates(point)}L${toCoordinates(next)}`;
    })
    .join("");
}

function drawSquare({ x, y }: Position, radius: number): string {
  const side = 2 * radius;
  return `M${round(x - radius)} ${round(y - radius)}h${side}v${side}h${-side}Z`;
}
