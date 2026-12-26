"""Capitals with curves."""

from ancolia.design import CAP_HEIGHT, CENTER, UPPER_RADIUS, Design, glyph
from ancolia.geometry import JOIN, Outline


@glyph("C")
def _c(d: Design) -> Outline:
    f, r, gap = d.upper, UPPER_RADIUS, d.params.aperture
    top, foot = f.top, f.bottom
    return d.stroke(
        (f.right, CAP_HEIGHT - 200 + gap),
        (f.right, top, r),
        (f.left, top, r),
        (f.left, foot, r),
        (f.right, foot, r),
        (f.right, 200 - gap),
    )


@glyph("G")
def _g(d: Design) -> Outline:
    f, r, crossbar = d.upper, UPPER_RADIUS, 330
    top, foot = f.top, f.bottom
    return d.stroke(
        (f.right, CAP_HEIGHT - 200 + d.params.aperture),
        (f.right, top, r),
        (f.left, top, r),
        (f.left, foot, r),
        (f.right, foot, r),
        (f.right, crossbar + d.thin / 2),
    ) + d.bar(crossbar, CENTER + 10, f.edge_right)


@glyph("J")
def _j(d: Design) -> Outline:
    f, foot = d.upper, d.upper.bottom
    return d.bar(f.top, 150, f.edge_right) + d.stroke(
        (f.right, CAP_HEIGHT), (f.right, foot, 150), (f.left, foot, 150), (f.left, 190)
    )


@glyph("O")
def _o(d: Design) -> Outline:
    f = d.upper
    return d.ring(f.left, f.bottom, f.right, f.top, UPPER_RADIUS)


@glyph("Q")
def _q(d: Design) -> Outline:
    return d["O"] + d.diagonal((392, 38), (470, -125), width=d.weight * 0.95, start=JOIN)


@glyph("S")
def _s(d: Design) -> Outline:
    f = d.upper
    top, foot = f.top, f.bottom
    upper_left, upper_right = f.left + 8, f.right - 12
    return d.stroke(
        (upper_right, f.top - 160),
        (upper_right, top, 140),
        (upper_left, top, 140),
        (upper_left, 385, 120),
        (f.right, 385, 125),
        (f.right, foot, 140),
        (f.left, foot, 140),
        (f.left, f.bottom + 160),
    )


@glyph("U")
def _u(d: Design) -> Outline:
    f, r = d.upper, UPPER_RADIUS
    foot = f.bottom
    return d.stroke(
        (f.left, CAP_HEIGHT), (f.left, foot, r), (f.right, foot, r), (f.right, CAP_HEIGHT)
    )
