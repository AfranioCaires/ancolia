"""Letters that are another letter turned or mirrored."""

from ancolia.design import CAP_HEIGHT, UPPER_RADIUS, X_HEIGHT, Design, glyph, mirror, rotate_180
from ancolia.geometry import JOIN, Outline


@glyph("ə")
def _schwa(d: Design) -> Outline:
    return rotate_180(d["e"], X_HEIGHT / 2)


@glyph("Ə")
def _upper_schwa(d: Design) -> Outline:
    f, r = d.upper, UPPER_RADIUS
    return d.stroke(
        (f.left, CAP_HEIGHT - 170),
        (f.left, f.top, r),
        (f.right, f.top, r),
        (f.right, f.bottom, r),
        (f.left, f.bottom, r),
        (f.left, 365),
    ) + d.bar(365 + d.thin / 2, f.left, f.right, start=JOIN, end=JOIN)


@glyph("Ɔ")
def _upper_open_o(d: Design) -> Outline:
    return mirror(d["C"])


@glyph("ɔ")
def _open_o(d: Design) -> Outline:
    return mirror(d["c"])


@glyph("Ǝ")
def _upper_reversed_e(d: Design) -> Outline:
    return mirror(d["E"])


@glyph("ǝ")
def _turned_e(d: Design) -> Outline:
    return rotate_180(d["e"], X_HEIGHT / 2)
