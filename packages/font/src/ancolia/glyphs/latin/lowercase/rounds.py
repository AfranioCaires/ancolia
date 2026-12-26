"""Round letters."""

from ancolia.design import LOWER_RADIUS, X_HEIGHT, Design, glyph
from ancolia.geometry import JOIN, Outline


@glyph("c")
def _c(d: Design) -> Outline:
    f, r, gap = d.lower, LOWER_RADIUS, d.params.aperture
    top, foot = f.top, f.bottom
    return d.stroke(
        (f.right, X_HEIGHT - 180 + gap),
        (f.right, top, r),
        (f.left, top, r),
        (f.left, foot, r),
        (f.right, foot, r),
        (f.right, 180 - gap),
    )


@glyph("e")
def _e(d: Design) -> Outline:
    f, r = d.lower, LOWER_RADIUS
    crossbar = 300
    top, foot = f.top, f.bottom
    return d.stroke(
        (f.right, crossbar - d.thin / 2),
        (f.right, top, r),
        (f.left, top, r),
        (f.left, foot, r),
        (f.right, foot, r),
        (f.right, 160 - d.params.aperture * 0.6),
    ) + d.bar(crossbar, f.left, f.right, start=JOIN, end=JOIN)


@glyph("o")
def _o(d: Design) -> Outline:
    f = d.lower
    return d.ring(f.left, f.bottom, f.right, f.top, LOWER_RADIUS)


@glyph("s")
def _s(d: Design) -> Outline:
    f = d.lower
    top, foot = f.top, f.bottom
    return d.stroke(
        (f.right, f.top - 135),
        (f.right, top, 115),
        (f.left, top, 115),
        (f.left, 285, 105),
        (f.right, 285, 105),
        (f.right, foot, 115),
        (f.left, foot, 115),
        (f.left, f.bottom + 135),
    )
