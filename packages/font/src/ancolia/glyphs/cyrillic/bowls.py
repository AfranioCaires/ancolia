"""Letters with a bowl."""

from ancolia.design import ASCENDER, X_HEIGHT, Design, mirror
from ancolia.geometry import JOIN, Outline
from ancolia.glyphs.cyrillic.case import Case, pair
from ancolia.glyphs.cyrillic.shapes import belly, el_body


@pair("Бб")
def _be(d: Design, c: Case) -> Outline:
    f = c.frame
    if c.is_upper:
        return soft_sign(d, c) + d.bar(f.top, f.left, f.edge_right - 20, start=JOIN)
    top, waist = ASCENDER - d.thin / 2, 470 - d.thin / 2
    return d.ring(f.left, f.bottom, f.right, waist, c.radius) + d.stroke(
        (f.left, 230), (f.left, top, 170), (f.right - 10, top), start=JOIN
    )


@pair("в")
def _ve(d: Design, c: Case) -> Outline:
    f, upper_right = c.frame, c.frame.right - 22
    return (
        d.stem(f.left, 0, c.height)
        + d.stroke(
            (f.left, f.top),
            (upper_right, f.top, 95),
            (upper_right, c.middle, 95),
            (f.left, c.middle),
            start=JOIN,
            end=JOIN,
        )
        + d.stroke(
            (f.left, c.middle),
            (f.right, c.middle, 105),
            (f.right, f.bottom, 105),
            (f.left, f.bottom),
            start=JOIN,
            end=JOIN,
        )
    )


@pair("Ьь")
def soft_sign(d: Design, c: Case) -> Outline:
    x = c.frame.left
    return d.stem(x, 0, c.height) + belly(d, c, x, c.frame.right, d.weight)


@pair("Ъъ")
def _hard_sign(d: Design, c: Case) -> Outline:
    width = d.dense(0.95)
    x = 160 + width / 2
    return (
        d.stem(x, 0, c.height, width)
        + d.bar(c.frame.top, 35, x, end=JOIN)
        + belly(d, c, x, 548 - width / 2, width)
    )


@pair("Ыы")
def _yery(d: Design, c: Case) -> Outline:
    width = d.dense(0.94)
    left, right = 45 + width / 2, 555 - width / 2
    return (
        d.stem(left, 0, c.height, width)
        + belly(d, c, left, 395 - width / 2, width)
        + d.stem(right, 0, c.height, width)
    )


@pair("Я")
def _upper_ya(d: Design, c: Case) -> Outline:
    return mirror(d["R"])


@pair("я")
def _ya(d: Design, c: Case) -> Outline:
    f, waist = c.frame, 235
    return (
        d.stem(f.right, 0, X_HEIGHT)
        + d.stroke(
            (f.right, f.top),
            (f.left, f.top, 112),
            (f.left, waist, 112),
            (f.right, waist),
            start=JOIN,
            end=JOIN,
        )
        + d.diagonal(
            (310, waist), (f.edge_left - 12, 0), width=d.weight * 0.92, align=(0, -1), start=JOIN
        )
    )


@pair("Љљ")
def _lje(d: Design, c: Case) -> Outline:
    width = d.dense(0.88)
    x = 330
    return el_body(d, c, left=135, right=x, start=22, width=width) + belly(
        d, c, x, 580 - width / 2, width
    )


@pair("Њњ")
def _nje(d: Design, c: Case) -> Outline:
    width = d.dense(0.88)
    left, x = 32 + width / 2, 315
    return (
        d.stem(left, 0, c.height, width)
        + d.stem(x, 0, c.height, width)
        + d.bar(c.bowl, left, x, width, start=JOIN, end=JOIN)
        + belly(d, c, x, 578 - width / 2, width)
    )
