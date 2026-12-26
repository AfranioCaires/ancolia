"""Signs derived from letters."""

from ancolia.design import ASCENDER, CAP_HEIGHT, CENTER, Design, glyph, mirror
from ancolia.geometry import JOIN, LEVEL, Outline


@glyph("radical")
def _radical(d: Design) -> Outline:
    return d.stroke(
        (55, 330),
        (150, 330),
        (265, 20),
        (400, CAP_HEIGHT - 10),
        (575, CAP_HEIGHT - 10),
        width=d.dense(0.8),
    )


@glyph("integral")
def _integral(d: Design) -> Outline:
    return d.stroke((470, 800), (CENTER, 800, 130), (CENTER, -120, 130), (130, -120))


@glyph("summation")
def _summation(d: Design) -> Outline:
    top, foot = d.upper.top, d.upper.bottom
    return d.stroke((520, top), (110, top), (350, CAP_HEIGHT / 2), (110, foot), (520, foot))


@glyph("product")
def _product(d: Design) -> Outline:
    stem = d.stem(120 + d.weight / 2, 0, CAP_HEIGHT)
    return stem + mirror(stem) + d.bar(d.upper.top, 60, 540)


@glyph("pi")
def _pi(d: Design) -> Outline:
    stem = d.stem(135 + d.weight / 2, 0, d.lower.top, end=JOIN)
    return stem + mirror(stem) + d.bar(d.lower.top, 60, 540)


@glyph("increment")
def _increment(d: Design) -> Outline:
    leg = d.diagonal((45, 0), (CENTER - 18, CAP_HEIGHT), width=d.weight * 0.92, align=(-1, 0))
    return leg + mirror(leg) + d.bar(d.upper.bottom, 80, 520, start=JOIN, end=JOIN)


@glyph("Omega")
def _omega(d: Design) -> Outline:
    f, foot, neck = d.upper, d.upper.bottom, 215
    half = d.stroke((60, foot), (neck, foot), (neck, 130)) + d.stroke(
        (neck, foot),
        (neck, 170, 60),
        (f.left, 170, 60),
        (f.left, f.top, 175),
        (CENTER, f.top),
        start=JOIN,
        end=JOIN,
    )
    return half + mirror(half)


@glyph("Lambda")
def _upper_lambda(d: Design) -> Outline:
    leg = d.diagonal(
        (d.upper.edge_left - 14, 0), (CENTER - 18, CAP_HEIGHT), width=d.weight * 0.92, align=(-1, 0)
    )
    return leg + mirror(leg)


@glyph("lambda")
def _lambda(d: Design) -> Outline:
    width = d.weight * 0.92
    return d.stroke(
        (95, ASCENDER - d.thin / 2),
        (205, ASCENDER - d.thin / 2, 60),
        (500, 0),
        width=width,
        end=LEVEL,
    ) + d.diagonal((85, 0), (300, 455), width=width, align=(-1, 0), end=JOIN)


@glyph("partialdiff")
def _partialdiff(d: Design) -> Outline:
    f = d.lower
    return d.ring(f.left, f.bottom, f.right, 430, 140) + d.stroke(
        (140, CAP_HEIGHT - d.thin / 2),
        (f.right, CAP_HEIGHT - d.thin / 2, 180),
        (f.right, 220),
        end=JOIN,
    )
