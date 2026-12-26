"""Letters of the Balkans, the Caucasus and Central Asia."""

from functools import partial

from ancolia.design import (
    ASCENDER,
    CAP_HEIGHT,
    CENTER,
    DESCENDER,
    LOWER_RADIUS,
    X_HEIGHT,
    Design,
    glyph,
    mirror,
)
from ancolia.geometry import JOIN, PLUMB_JOIN, Outline
from ancolia.glyphs.cyrillic.case import Case, pair
from ancolia.glyphs.cyrillic.shapes import descending_foot


def _hooked_arch(d: Design, x: float, waist: float, foot: float, *, hook: bool) -> Outline:
    right, top = d.lower.right, waist - d.thin / 2
    end = [(right, 0)]
    if hook:
        end = [(right, foot + d.thin / 2, 110), (CENTER + 30, foot + d.thin / 2)]
    return d.stroke(
        (x, top - 200),
        (x, top, LOWER_RADIUS * d.params.branch_radius),
        (right, top, LOWER_RADIUS),
        *end,
        start=JOIN,
        taper=(d.params.branch, *([1] * (1 + len(end)))),
    )


def _crossed_h(d: Design, *, hook: bool) -> Outline:
    x = d.lower.left + 10
    return (
        d.stem(x, 0, ASCENDER)
        + d.bar(650, 30, 360, d.dense(0.9))
        + _hooked_arch(d, x, 510, DESCENDER, hook=hook)
    )


def _upper_crossed_h(d: Design, *, hook: bool) -> Outline:
    x = 150 + d.weight / 2
    return (
        d.bar(d.upper.top, 35, 470)
        + d.stem(x, 0, CAP_HEIGHT)
        + _hooked_arch(d, x, 470, 0, hook=hook)
    )


for _letter, _draw in {
    "ћ": partial(_crossed_h, hook=False),
    "ђ": partial(_crossed_h, hook=True),
    "Ћ": partial(_upper_crossed_h, hook=False),
    "Ђ": partial(_upper_crossed_h, hook=True),
}.items():
    glyph(_letter)(_draw)


def _with_tail(d: Design, *, base: str) -> Outline:
    """Letter with a foot on its right stem, common in Turkic languages and in Tajik."""
    return d[base] + descending_foot(d, 548 - d.weight / 2, d.weight)


for _letter, _base in {
    "Қ": "K",
    "қ": "к",
    "Ң": "H",
    "ң": "н",
    "Җ": "Ж",
    "җ": "ж",
    "Ҳ": "X",
    "ҳ": "x",
    "Ҷ": "Ч",
    "ҷ": "ч",
}.items():
    glyph(_letter)(partial(_with_tail, base=_base))


@pair("ү")
def _straight_u(d: Design, c: Case) -> Outline:
    arm = d.diagonal(
        (62, X_HEIGHT), (CENTER, 30), width=d.weight * 0.92, align=(-1, 0), end=PLUMB_JOIN
    )
    return arm + mirror(arm) + d.stem(CENTER, DESCENDER, 60, end=JOIN)


@pair("Ұ")
def _upper_barred_u(d: Design, c: Case) -> Outline:
    return d["Y"] + d.bar(215, 130, 470, d.dense(0.9))


@pair("ұ")
def _barred_u(d: Design, c: Case) -> Outline:
    return _straight_u(d, c) + d.bar(-40, 140, 460, d.dense(0.9))


@pair("Һ")
def _upper_shha(d: Design, c: Case) -> Outline:
    f, waist = c.frame, 440 - d.thin / 2
    return d.stem(f.left, 0, CAP_HEIGHT) + d.stroke(
        (f.left, waist), (f.right, waist, LOWER_RADIUS), (f.right, 0), start=JOIN
    )
