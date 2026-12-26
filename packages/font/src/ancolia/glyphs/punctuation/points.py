"""Points and the signs built on them."""

from ancolia.design import (
    CAP_HEIGHT,
    CENTER,
    FIGURE_RADIUS,
    MATH_AXIS,
    X_HEIGHT,
    Design,
    glyph,
    rotate_180,
)
from ancolia.geometry import LEVEL, Outline, rect


@glyph(".notdef", slants=False)
def _notdef(_: Design) -> Outline:
    frame, hole = rect(80, 0, 520, CAP_HEIGHT), rect(140, 60, 460, CAP_HEIGHT - 60)
    return frame + Outline((hole.contours[0][::-1],))


@glyph("space")
def _space(_: Design) -> Outline:
    return Outline()


@glyph("period")
def _period(d: Design) -> Outline:
    return d.dot(CENTER, d.dot_center)


@glyph("ellipsis")
def _ellipsis(d: Design) -> Outline:
    return sum((d.dot(x, d.dot_center, 1.05) for x in (110, CENTER, 490)), Outline())


@glyph("periodcentered")
def _periodcentered(d: Design) -> Outline:
    return d.dot(CENTER, MATH_AXIS)


@glyph("bullet")
def _bullet(d: Design) -> Outline:
    return d.dot(CENTER, MATH_AXIS, 2.2)


@glyph("colon")
def _colon(d: Design) -> Outline:
    return d["period"] + d.dot(CENTER, X_HEIGHT - d.dot_center)


@glyph("comma")
def _comma(d: Design) -> Outline:
    x = CENTER + 10
    return d.stroke((x, d.weight * 1.2), (x, 10), (CENTER - 62, -150), end=LEVEL)


@glyph("semicolon")
def _semicolon(d: Design) -> Outline:
    return d.dot(CENTER, X_HEIGHT - d.dot_center) + d["comma"]


@glyph("exclam")
def _exclam(d: Design) -> Outline:
    return d.stem(CENTER, 250, CAP_HEIGHT) + d["period"]


@glyph("exclamdown")
def _exclamdown(d: Design) -> Outline:
    return rotate_180(d["exclam"], X_HEIGHT / 2)


@glyph("question")
def _question(d: Design) -> Outline:
    f, r = d.upper, FIGURE_RADIUS
    hook = d.stroke(
        (f.left, 520),
        (f.left, f.top, r),
        (f.right, f.top, r),
        (f.right, 430, 90),
        (CENTER, 430, 90),
        (CENTER, 250),
        tension=d.params.figure_tension,
    )
    return hook + d["period"]


@glyph("questiondown")
def _questiondown(d: Design) -> Outline:
    return rotate_180(d["question"], X_HEIGHT / 2)
