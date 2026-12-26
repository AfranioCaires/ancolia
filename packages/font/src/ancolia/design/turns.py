from ancolia.design.metrics import ADVANCE
from ancolia.geometry import Outline


def mirror(shape: Outline, width: float = ADVANCE) -> Outline:
    return shape.transform(-1, 0, 0, 1, width, 0)


def flip(shape: Outline, center_y: float) -> Outline:
    return shape.transform(1, 0, 0, -1, 0, 2 * center_y)


def rotate_180(shape: Outline, center_y: float) -> Outline:
    return shape.transform(-1, 0, 0, -1, ADVANCE, 2 * center_y)
