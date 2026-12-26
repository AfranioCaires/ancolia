"""Letters with a drawing of their own."""

from ancolia.design import (
    ASCENDER,
    CAP_HEIGHT,
    CENTER,
    DESCENDER,
    LOWER_RADIUS,
    UPPER_RADIUS,
    X_HEIGHT,
    Design,
    glyph,
)
from ancolia.geometry import JOIN, PLUMB_JOIN, Outline


@glyph("germandbls")
def _germandbls(d: Design) -> Outline:
    f, top = d.lower, ASCENDER - d.thin / 2
    upper_right = f.right - 30
    return d.stroke(
        (f.left, 0),
        (f.left, top, LOWER_RADIUS),
        (upper_right, top, 130),
        (upper_right, 420, 110),
        (CENTER - 40, 420),
    ) + d.stroke((CENTER - 40, 420), (f.right, 420, 130), (f.right, f.bottom, 130), (250, f.bottom))


@glyph("eth")
def _eth(d: Design) -> Outline:
    f = d.lower
    foot, waist = f.bottom, 440
    return (
        d.ring(f.left, foot, f.right, waist, 140)
        + d.stroke((f.right, 250), (f.right, 560, 150), (190, ASCENDER - 20), start=JOIN)
        + d.stroke((210, 590), (440, 720), width=d.dense(0.75))
    )


@glyph("thorn")
def _thorn(d: Design) -> Outline:
    return d["p"] + d.stem(d.lower.left, DESCENDER, ASCENDER)


@glyph("Thorn")
def _upper_thorn(d: Design) -> Outline:
    f = d.upper
    return d.stem(f.left, 0, CAP_HEIGHT) + d.stroke(
        (f.left, 570), (f.right, 570, 140), (f.right, 180, 140), (f.left, 180), start=JOIN, end=JOIN
    )


@glyph("eng")
def _eng(d: Design) -> Outline:
    tail = DESCENDER + d.thin / 2
    return d["n"] + d.stroke(
        (d.lower.right, 60), (d.lower.right, tail, 130), (300, tail), start=JOIN
    )


@glyph("Eng")
def _upper_eng(d: Design) -> Outline:
    f, tail = d.upper, -160 + d.thin / 2
    return d["N"] + d.stroke(
        (f.right, 60), (f.right, tail, 120), (310, tail), width=d.dense(0.88), start=JOIN
    )


@glyph("kgreenlandic")
def _kgreenlandic(d: Design) -> Outline:
    f, width = d.lower, d.weight * 0.92
    return (
        d.stem(f.left, 0, X_HEIGHT)
        + d.diagonal(
            (f.left, 224), (f.edge_right, X_HEIGHT), width=width, align=(0, 1), start=PLUMB_JOIN
        )
        + d.diagonal((285, 360), (f.edge_right + 8, 0), width=width, align=(0, 1), start=JOIN)
    )


@glyph("napostrophe")
def _napostrophe(d: Design) -> Outline:
    mark = d.diagonal((165, CAP_HEIGHT + 40), (120, CAP_HEIGHT - 110), width=d.dense(0.85))
    return d["n"].shift(20) + mark


@glyph("ldot")
def _ldot(d: Design) -> Outline:
    return d["l"].shift(-30) + d.dot(455, 400)


@glyph("Ldot")
def _upper_ldot(d: Design) -> Outline:
    return d["L"] + d.dot(400, 400)


@glyph("longs")
def _longs(d: Design) -> Outline:
    x, top = 230, ASCENDER - d.thin / 2
    return d.stroke((x, 0), (x, top, LOWER_RADIUS), (480, top)) + d.bar(d.lower.top, 90, x)


@glyph("florin")
def _florin(d: Design) -> Outline:
    x, top, tail = 290, ASCENDER - d.thin / 2, DESCENDER + d.thin / 2
    return d.stroke(
        (60, tail), (x, tail, LOWER_RADIUS), (x, top, LOWER_RADIUS), (530, top)
    ) + d.bar(400, 120, 470)


@glyph("ẞ")
def _capital_sharp_s(d: Design) -> Outline:
    f = d.upper
    return d.stroke(
        (f.left, 0),
        (f.left, f.top, UPPER_RADIUS),
        (f.right - 10, f.top, 110),
        (f.right - 10, 600),
        (300, 420),
    ) + d.stroke((290, 420), (f.right, 420, 140), (f.right, f.bottom, 140), (260, f.bottom))
