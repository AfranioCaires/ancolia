import type { Bounds } from "../../shared/font/outline";

export interface StageSize {
  view: { x: number; y: number; width: number; height: number };
  /** Space for the letters, which leaves a margin inside the view. */
  room: { width: number; height: number };
  /** Between two parts side by side. */
  gap: number;
  minStep: number;
  /** Side of the squares that mark the points. */
  point: number;
}

export const STAGE: Record<"wide" | "narrow", StageSize> = {
  wide: {
    view: { x: -1600, y: -620, width: 3200, height: 1240 },
    room: { width: 3000, height: 1130 },
    gap: 160,
    minStep: 640,
    point: 12,
  },
  narrow: {
    view: { x: -900, y: -770, width: 1800, height: 1540 },
    room: { width: 1680, height: 1400 },
    gap: 60,
    minStep: 480,
    point: 15,
  },
};

const CAP_HEIGHT = 730;
const MAX_SCALE = { row: 1.4, stack: 1.3 };
const STACK_GAP = 70;
/** From here on there are too many parts to stack or to show the ghost of the whole letter. */
export const MANY_PARTS = 7;

export interface Layout {
  isStacked: boolean;
  scale: number;
  /** Distance between two parts once they are apart. */
  step: number;
  /** Moves the drawing to the middle of the view. */
  lift: number;
}

/** Side by side, or stacked when that makes the parts bigger. */
export function layOut(bounds: Bounds, parts: number, size: StageSize): Layout {
  const row = layOutRow(bounds, parts, size);
  const canStack = parts > 1 && parts < MANY_PARTS;
  if (!canStack) return row;
  const stack = layOutStack(bounds, parts, size);
  return stack.scale > row.scale ? stack : row;
}

function layOutRow({ left, right, top, bottom }: Bounds, parts: number, size: StageSize): Layout {
  const width = right - left;
  const ceiling = Math.min(top, -CAP_HEIGHT);
  const floor = Math.max(bottom, 0);
  const gaps = parts - 1;
  const step =
    parts > MANY_PARTS
      ? (size.room.width - width) / gaps
      : Math.max(width + size.gap, size.minStep);
  const scale = Math.min(
    MAX_SCALE.row,
    size.room.width / (gaps * step + width),
    size.room.height / (floor - ceiling),
  );
  return { isStacked: false, scale, step, lift: -(ceiling + floor) / 2 };
}

function layOutStack({ left, right, top, bottom }: Bounds, parts: number, size: StageSize): Layout {
  const height = bottom - top;
  const step = height + STACK_GAP;
  const scale = Math.min(
    MAX_SCALE.stack,
    size.room.width / (right - left),
    size.room.height / ((parts - 1) * step + height),
  );
  return { isStacked: true, scale, step, lift: -(top + bottom) / 2 };
}
