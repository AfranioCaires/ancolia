"""Marks above the letter, drawn from height 0."""

from collections.abc import Callable

from ancolia.design import CENTER, Design, mirror
from ancolia.geometry import Outline

type Mark = Callable[[Design], Outline]
MARK_HEIGHT = 130


def _acute(d: Design) -> Outline:
    return d.stroke((255, 0), (355, 135), width=d.dense(0.9))


def _circumflex(d: Design) -> Outline:
    return d.stroke((175, 0), (CENTER, 120), (425, 0), width=d.dense(0.85))


def _caron(d: Design) -> Outline:
    return _circumflex(d).transform(1, 0, 0, -1, 0, MARK_HEIGHT)


def _tilde(d: Design) -> Outline:
    return d.stroke((140, 20), (240, 110, 55), (360, 25, 55), (460, 115), width=d.dense(0.8))


def _dieresis(d: Design) -> Outline:
    y = MARK_HEIGHT / 2
    return d.dot(195, y, 1.1) + d.dot(405, y, 1.1)


def _dotaccent(d: Design) -> Outline:
    return d.dot(CENTER, MARK_HEIGHT / 2)


def _ring(d: Design) -> Outline:
    return d.ring(225, -5, 375, 125, 70, width=d.dense(0.65), tension=0.6)


def macron(d: Design) -> Outline:
    return d.bar(MARK_HEIGHT / 2, 150, 450, d.dense(0.85))


def _breve(d: Design) -> Outline:
    return d.stroke(
        (175, 130), (175, 15, 90), (425, 15, 90), (425, 130), width=d.dense(0.8), tension=0.6
    )


def _hungarumlaut(d: Design) -> Outline:
    return _acute(d).shift(-100) + _acute(d).shift(70)


def _hook(d: Design) -> Outline:
    return d.stroke(
        (230, 140),
        (370, 140, 55),
        (370, 60, 55),
        (CENTER, 60),
        (CENTER, -10),
        width=d.dense(0.68),
    )


def _double_grave(d: Design) -> Outline:
    return mirror(_hungarumlaut(d))


def _inverted_breve(d: Design) -> Outline:
    return _breve(d).transform(1, 0, 0, -1, 0, MARK_HEIGHT)


ABOVE: dict[str, Mark] = {
    "\u0300": lambda d: mirror(_acute(d)),
    "\u0301": _acute,
    "\u0302": _circumflex,
    "\u0303": _tilde,
    "\u0304": macron,
    "\u0306": _breve,
    "\u0307": _dotaccent,
    "\u0308": _dieresis,
    "\u0309": _hook,
    "\u030a": _ring,
    "\u030b": _hungarumlaut,
    "\u030c": _caron,
    "\u030f": _double_grave,
    "\u0311": _inverted_breve,
}
