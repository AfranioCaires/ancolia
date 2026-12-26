"""Keyboard keys. They never slant."""

from ancolia.design import CENTER, Design, glyph, mirror
from ancolia.geometry import JOIN, Outline
from ancolia.glyphs.symbols.shapes import MIDDLE, closed


@glyph("⌘", slants=False)
def _command(d: Design) -> Outline:
    width = d.dense(0.68)
    near, far, reach, radius = 205, 80, 135, 60
    low, high = MIDDLE - (CENTER - near), MIDDLE + (CENTER - near)

    def loop(x0: float, y0: float, x1: float, y1: float) -> Outline:
        return d.ring(x0, y0, x1, y1, radius, width=width, tension=0.6)

    far_x, near_x = 600 - far, 600 - near
    return (
        loop(far, high, near, high + reach - 10)
        + loop(near_x, high, far_x, high + reach - 10)
        + loop(far, low - reach + 10, near, low)
        + loop(near_x, low - reach + 10, far_x, low)
        + closed(d, (near, low), (near, high), (near_x, high), (near_x, low), width=0.68)
    )


@glyph("⌥", slants=False)
def _option(d: Design) -> Outline:
    return d.stroke((60, 560), (215, 560), (390, 120), (540, 120)) + d.bar(560, 360, 540)


@glyph("⌃", slants=False)
def _control(d: Design) -> Outline:
    return d.stroke((110, 360), (CENTER, 560), (490, 360))


@glyph("⇧", slants=False)
def _shift(d: Design) -> Outline:
    return closed(
        d, (195, 90), (195, 330), (85, 330), (CENTER, 590), (515, 330), (405, 330), (405, 90)
    )


@glyph("⇪", slants=False)
def _capslock(d: Design) -> Outline:
    return closed(
        d, (195, 200), (195, 360), (85, 360), (CENTER, 610), (515, 360), (405, 360), (405, 200)
    ) + d.bar(70, 165, 435, d.dense(0.8))


@glyph("⌫", slants=False)
def _backspace(d: Design) -> Outline:
    width = d.dense(0.6)
    cross = d.stroke((280, 250), (430, 430), width=width) + d.stroke(
        (280, 430), (430, 250), width=width
    )
    frame = closed(d, (50, MIDDLE), (185, 550), (550, 550), (550, 130), (185, 130), width=0.7)
    return frame + cross


@glyph("⌦", slants=False)
def _delete(d: Design) -> Outline:
    return mirror(d["⌫"])


@glyph("⏎", slants=False)
def _enter(d: Design) -> Outline:
    return closed(
        d,
        (55, 230),
        (235, 410),
        (235, 305),
        (410, 305),
        (410, 580),
        (540, 580),
        (540, 155),
        (235, 155),
        (235, 50),
        width=0.62,
    )


@glyph("⎋", slants=False)
def _escape(d: Design) -> Outline:
    width = d.dense(0.75)
    return (
        d.stroke(
            (330, 560), (500, 560, 160), (500, 90, 160), (120, 90, 160), (120, 330), width=width
        )
        + d.stroke((330, 330), (90, 570), width=width, end=JOIN)
        + d.stroke((90, 400), (90, 580), (270, 580), width=width)
    )


@glyph("␣", slants=False)
def _visible_space(d: Design) -> Outline:
    return d.stroke((95, 60), (95, -80), (505, -80), (505, 60))
