"""Round letters."""

from ancolia.design import (
    ASCENDER,
    CAP_HEIGHT,
    CENTER,
    DESCENDER,
    X_HEIGHT,
    Design,
    mirror,
    rotate_180,
)
from ancolia.geometry import JOIN, Outline
from ancolia.glyphs.cyrillic.case import Case, pair
from ancolia.glyphs.cyrillic.shapes import phi


@pair("Зз")
def _ze(d: Design, c: Case) -> Outline:
    f = c.frame
    r, reach = c.pick((130, 150), (105, 120))
    left, joint = f.left + 5, CENTER - 60
    return d.stroke(
        (left, f.top - reach),
        (left, f.top, r),
        (f.right - 14, f.top, r),
        (f.right - 14, c.middle, r),
        (joint, c.middle),
    ) + d.stroke(
        (joint, c.middle),
        (f.right, c.middle, r),
        (f.right, f.bottom, r),
        (left, f.bottom, r),
        (left, f.bottom + reach),
    )


@pair("Ф")
def _upper_ef(d: Design, c: Case) -> Outline:
    return phi(d, c, bottom=0, top=CAP_HEIGHT)


@pair("ф")
def _ef(d: Design, c: Case) -> Outline:
    return phi(d, c, bottom=DESCENDER, top=ASCENDER)


@pair("Єє")
def _ie(d: Design, c: Case) -> Outline:
    letter = d[c.pick("C", "c")]
    return letter + d.bar(c.height / 2, c.frame.left, 405, start=JOIN)


@pair("Ээ")
def _e(d: Design, c: Case) -> Outline:
    return mirror(_ie(d, c))


@pair("Юю")
def _yu(d: Design, c: Case) -> Outline:
    width = d.dense(0.94)
    foot = width * d.params.contrast / 2
    left, near, right = 45 + width / 2, 215 + width / 2, 558 - width / 2
    return (
        d.stem(left, 0, c.height, width)
        + d.bar(c.height / 2, left, near, width, start=JOIN, end=JOIN)
        + d.ring(near, foot, right, c.height - foot, c.radius * 0.72, width=width)
    )


@pair("Әә")
def _schwa(d: Design, c: Case) -> Outline:
    if not c.is_upper:
        return rotate_180(d["e"], X_HEIGHT / 2)
    f, r = c.frame, c.radius
    return d.stroke(
        (f.left, CAP_HEIGHT - 190),
        (f.left, f.top, r),
        (f.right, f.top, r),
        (f.right, f.bottom, r),
        (f.left, f.bottom, r),
        (f.left, 345 + d.thin / 2),
    ) + d.bar(345, f.left, f.right, start=JOIN, end=JOIN)


@pair("Өө")
def _barred_o(d: Design, c: Case) -> Outline:
    ring = d[c.pick("O", "o")]
    return ring + d.bar(c.height / 2, c.frame.left, c.frame.right, start=JOIN, end=JOIN)
