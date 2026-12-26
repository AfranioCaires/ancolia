"""Lowercase letters."""

from ancolia.design import (
    ASCENDER,
    CENTER,
    DESCENDER,
    LOWER_RADIUS,
    X_HEIGHT,
    Design,
    glyph,
    mirror,
)
from ancolia.geometry import JOIN, Outline
from ancolia.glyphs.latin.lowercase.bowls import bowl


@glyph("α")
def _alpha(d: Design) -> Outline:
    x = d.lower.right - 20
    return mirror(bowl(d)).shift(-20) + d.stroke(
        (x, X_HEIGHT), (x, d.lower.bottom, 70), (568, d.lower.bottom)
    )


@glyph("β")
def _beta(d: Design) -> Outline:
    f, top, waist = d.lower, ASCENDER - d.thin / 2, 425
    upper_right = f.right - 25
    return d.stroke(
        (f.left, DESCENDER),
        (f.left, top, LOWER_RADIUS),
        (upper_right, top, 125),
        (upper_right, waist, 125),
        (CENTER - 50, waist),
    ) + d.stroke(
        (CENTER - 50, waist),
        (f.right, waist, 130),
        (f.right, f.bottom, 130),
        (f.left, f.bottom),
        end=JOIN,
    )


@glyph("δ")
def _delta(d: Design) -> Outline:
    f, top, waist = d.lower, ASCENDER - d.thin / 2, 480 - d.thin / 2
    left = 150 + d.weight / 2
    return d.ring(f.left, f.bottom, f.right, waist, LOWER_RADIUS) + d.stroke(
        (470, top), (left, top, 80), (left, 590, 70), (f.right, 395, 110), (f.right, 220), end=JOIN
    )


def epsilon(d: Design) -> Outline:
    f, waist, r = d.lower, 290, 100
    right, joint = f.right - 5, CENTER + 60
    return d.stroke(
        (right, f.top - 115),
        (right, f.top, r),
        (f.left + 14, f.top, r),
        (f.left + 14, waist, r),
        (joint, waist),
    ) + d.stroke(
        (joint, waist),
        (f.left, waist, r),
        (f.left, f.bottom, r),
        (right, f.bottom, r),
        (right, f.bottom + 115),
    )


@glyph("ε")
def _epsilon(d: Design) -> Outline:
    return epsilon(d)


@glyph("η")
def _eta(d: Design) -> Outline:
    return d["n"] + d.stem(d.lower.right, DESCENDER, 100, end=JOIN)


@glyph("θ")
def _theta(d: Design) -> Outline:
    f, top = d.lower, ASCENDER - d.thin / 2
    return d.ring(f.left + 10, f.bottom, f.right - 10, top, 160) + d.bar(
        ASCENDER / 2, f.left + 10, f.right - 10, start=JOIN, end=JOIN
    )


@glyph("ι")
def _iota(d: Design) -> Outline:
    x, foot = 270, d.lower.bottom
    return d.bar(d.lower.top, 115, x + d.weight / 2) + d.stroke(
        (x, X_HEIGHT), (x, foot, LOWER_RADIUS), (490, foot)
    )


@glyph("ρ")
def _rho(d: Design) -> Outline:
    f, r = d.lower, LOWER_RADIUS
    return d.stroke(
        (f.left, DESCENDER),
        (f.left, f.top, r),
        (f.right, f.top, r),
        (f.right, f.bottom, r),
        (f.left, f.bottom, r * d.params.branch_radius),
        (f.left, 220),
        end=JOIN,
        taper=(1, 1, 1, 1, d.params.branch),
    )


@glyph("σ")
def _sigma(d: Design) -> Outline:
    f = d.lower
    right = f.right - 25
    return d.ring(f.left - 10, f.bottom, right, f.top, LOWER_RADIUS) + d.bar(
        f.top, CENTER - 20, 562, start=JOIN
    )


@glyph("τ")
def _tau(d: Design) -> Outline:
    x, foot = 280, d.lower.bottom
    return d.bar(d.lower.top, 75, 525) + d.stroke(
        (x, d.lower.top), (x, foot, 120), (485, foot), start=JOIN
    )


@glyph("υ")
def _upsilon(d: Design) -> Outline:
    f, r = d.lower, LOWER_RADIUS
    return d.stroke(
        (f.left, X_HEIGHT), (f.left, f.bottom, r), (f.right, f.bottom, r), (f.right, X_HEIGHT)
    )


@glyph("χ")
def _chi(d: Design) -> Outline:
    stroke = d.diagonal((68, X_HEIGHT), (532, DESCENDER), width=d.weight * 0.92, align=(-1, 1))
    return stroke + mirror(stroke)


@glyph("ψ")
def _psi(d: Design) -> Outline:
    width = d.dense(0.85)
    left, foot = 48 + width / 2, width * d.params.contrast / 2
    return d.stem(CENTER, DESCENDER, ASCENDER, width) + d.stroke(
        (left, X_HEIGHT),
        (left, foot, 130),
        (600 - left, foot, 130),
        (600 - left, X_HEIGHT),
        width=width,
    )


@glyph("ω")
def _omega(d: Design) -> Outline:
    width = d.dense(0.82)
    left, foot = 45 + width / 2, width * d.params.contrast / 2
    half = d.stroke(
        (left, X_HEIGHT), (left, foot, 100), (CENTER, foot, 100), (CENTER, 380), width=width
    )
    return half + mirror(half)


glyph("ɛ")(epsilon)
