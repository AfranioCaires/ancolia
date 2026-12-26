"""Capitals."""

from ancolia.design import CAP_HEIGHT, CENTER, Design, glyph
from ancolia.geometry import LEVEL, Outline


@glyph("Θ")
def _upper_theta(d: Design) -> Outline:
    return d["O"] + d.bar(CAP_HEIGHT / 2, 205, 395)


@glyph("Ξ")
def _upper_xi(d: Design) -> Outline:
    return d.bar(d.upper.top, 75, 525) + d.bar(385, 125, 475) + d.bar(d.upper.bottom, 75, 525)


@glyph("Σ")
def _upper_sigma(d: Design) -> Outline:
    f, width = d.upper, d.weight * 0.92
    left, right = f.edge_left + 5, f.edge_right
    tip, middle = 330, 375
    return (
        d.bar(f.top, left, right)
        + d.bar(f.bottom, left, right)
        + d.diagonal((left, CAP_HEIGHT), (tip, middle - 15), width=width, align=(-1, 1), end=LEVEL)
        + d.diagonal((left, 0), (tip, middle + 15), width=width, align=(-1, 1), end=LEVEL)
    )


@glyph("Ψ")
def _upper_psi(d: Design) -> Outline:
    width, waist = d.dense(0.88), 250
    left = 50 + width / 2
    return d.stem(CENTER, 0, CAP_HEIGHT, width) + d.stroke(
        (left, CAP_HEIGHT),
        (left, waist, 150),
        (600 - left, waist, 150),
        (600 - left, CAP_HEIGHT),
        width=width,
    )
