"""Currencies."""

from ancolia.design import CAP_HEIGHT, CENTER, MATH_AXIS, Design, glyph, mirror, rotate_180
from ancolia.geometry import JOIN, Outline


@glyph("dollar")
def _dollar(d: Design) -> Outline:
    f = d.upper
    top, foot = 690 - d.thin / 2, 40 + d.thin / 2
    upper_left, upper_right = f.left + 8, f.right - 12
    return (
        d.stroke(
            (upper_right, top - 150),
            (upper_right, top, 130),
            (upper_left, top, 130),
            (upper_left, 365, 115),
            (f.right, 365, 115),
            (f.right, foot, 130),
            (f.left, foot, 130),
            (f.left, foot + 150),
        )
        + d.stem(CENTER, top, 820, start=JOIN)
        + d.stem(CENTER, -90, foot, end=JOIN)
    )


@glyph("cent")
def _cent(d: Design) -> Outline:
    return (
        d["c"]
        + d.stem(CENTER, d.lower.top, 660, start=JOIN)
        + d.stem(CENTER, -110, d.lower.bottom, end=JOIN)
    )


@glyph("sterling")
def _sterling(d: Design) -> Outline:
    f, x, r = d.upper, 215, 130
    return (
        d.stroke((f.right, 540), (f.right, f.top, r), (x, f.top, r), (x, f.bottom), end=JOIN)
        + d.bar(f.bottom, 90, 520)
        + d.bar(CENTER + 60, 90, 420)
    )


@glyph("yen")
def _yen(d: Design) -> Outline:
    return d["Y"] + d.bar(290, 120, 480) + d.bar(150, 120, 480)


@glyph("Euro")
def _euro(d: Design) -> Outline:
    f, r, left = d.upper, 170, 150 + d.weight / 2
    return (
        d.stroke(
            (f.right, CAP_HEIGHT - 190),
            (f.right, f.top, r),
            (left, f.top, r),
            (left, f.bottom, r),
            (f.right, f.bottom, r),
            (f.right, 190),
        )
        + d.bar(440, 50, 390)
        + d.bar(290, 50, 390)
    )


@glyph("currency")
def _currency(d: Design) -> Outline:
    width = d.dense(0.85)
    arm = d.stroke((185, 215), (95, 125), width=width, start=JOIN)
    left = arm + arm.transform(1, 0, 0, -1, 0, 2 * MATH_AXIS)
    return d.ring(150, 180, 450, 480, 130, width=width, tension=0.6) + left + mirror(left)


@glyph("₿")
def _bitcoin(d: Design) -> Outline:
    ticks = Outline()
    for x in (235, 345):
        ticks += d.stem(x, CAP_HEIGHT - 20, 820, d.dense(0.75), start=JOIN)
        ticks += d.stem(x, -90, 20, d.dense(0.75), end=JOIN)
    return d["B"] + ticks


@glyph("₹")
def _rupee(d: Design) -> Outline:
    top, middle, right = d.upper.top, 520, 400
    return (
        d.bar(top, 85, 515)
        + d.bar(middle, 85, 515)
        + d.stroke((85, top), (right, top, 105), (right, 335, 105), (85, 335), end=JOIN)
        + d.diagonal((150, 335), (440, 0), width=d.weight * 0.95, start=JOIN)
    )


@glyph("₽")
def _ruble(d: Design) -> Outline:
    width, stem = d.dense(0.95), 175
    return (
        d.stem(stem, 0, CAP_HEIGHT, width)
        + d.stroke(
            (stem, d.upper.top),
            (525 - width / 2, d.upper.top, 135),
            (525 - width / 2, 315, 135),
            (45, 315),
            width=width,
            start=JOIN,
        )
        + d.bar(165, 45, 400, width)
    )


@glyph("₺")
def _lira(d: Design) -> Outline:
    x, foot = 220, d.upper.bottom
    return (
        d.stroke((x, CAP_HEIGHT), (x, foot, 60), (515, foot, 200), (515, 300))
        + d.stroke((80, 385), (420, 560), width=d.dense(0.8))
        + d.stroke((80, 235), (420, 410), width=d.dense(0.8))
    )


@glyph("₩")
def _won(d: Design) -> Outline:
    return d["W"] + d.bar(400, 15, 585, d.dense(0.7)) + d.bar(255, 15, 585, d.dense(0.7))


@glyph("₦")
def _naira(d: Design) -> Outline:
    return d["N"] + d.bar(440, 15, 585, d.dense(0.7)) + d.bar(290, 15, 585, d.dense(0.7))


@glyph("₱")
def _peso(d: Design) -> Outline:
    return d["P"] + d.bar(590, 15, 585, d.dense(0.7)) + d.bar(470, 15, 585, d.dense(0.7))


@glyph("₫")
def _dong(d: Design) -> Outline:
    return d["dcroat"] + d.bar(-110, 90, 530, d.dense(0.85))


@glyph("₪")
def _shekel(d: Design) -> Outline:
    width = d.dense(0.8)
    left, top = 70 + width / 2, 640 - width * d.params.contrast / 2
    half = d.stroke((left, 0), (left, top, 120), (375, top, 120), (375, 200), width=width)
    return half + rotate_180(half, 320)


@glyph("₴")
def _hryvnia(d: Design) -> Outline:
    return mirror(d["S"]) + d.bar(445, 30, 570, d.dense(0.7)) + d.bar(300, 30, 570, d.dense(0.7))


@glyph("₸")
def _tenge(d: Design) -> Outline:
    second = 545
    return (
        d.bar(d.upper.top, 75, 525) + d.bar(second, 75, 525) + d.stem(CENTER, 0, second, end=JOIN)
    )
