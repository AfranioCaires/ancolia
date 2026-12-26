"""Letters built from stems and bars."""

from ancolia.design import CENTER, Design, mirror
from ancolia.geometry import JOIN, Outline
from ancolia.glyphs.cyrillic.case import Case, pair
from ancolia.glyphs.cyrillic.shapes import TAIL, descending_foot, el_body, gamma, pi, trough


@pair("Гг")
def _ge(d: Design, c: Case) -> Outline:
    return gamma(d, c)


@pair("Ґґ")
def _ge_upturn(d: Design, c: Case) -> Outline:
    x = c.frame.edge_right - d.weight / 2
    return gamma(d, c) + d.stem(x, c.frame.top, c.height + 110, start=JOIN)


@pair("Ғғ")
def _ge_stroke(d: Design, c: Case) -> Outline:
    return gamma(d, c) + d.bar(c.middle - 20, 40, 400, d.dense(0.9))


@pair("Дд")
def _de(d: Design, c: Case) -> Outline:
    f, width = c.frame, d.dense(0.92)
    right = 490 - width / 2
    foot = 45 + width / 2
    return (
        d.stroke(
            (130, f.bottom),
            (195, f.top, d.soft_corner),
            (right, f.top, d.soft_corner),
            (right, f.bottom),
            width=width,
            start=JOIN,
            end=JOIN,
        )
        + d.bar(f.bottom, 45, 555)
        + descending_foot(d, foot, width)
        + descending_foot(d, 600 - foot, width)
    )


@pair("Лл")
def _el(d: Design, c: Case) -> Outline:
    return el_body(d, c, left=195, right=c.frame.right, start=50, width=d.weight)


@pair("н")
def _en(d: Design, c: Case) -> Outline:
    stem = d.stem(c.frame.left, 0, c.height)
    return stem + mirror(stem) + d.bar(c.middle, c.frame.left, c.frame.right, start=JOIN, end=JOIN)


@pair("Пп")
def _pe(d: Design, c: Case) -> Outline:
    return pi(d, c)


@pair("т")
def _te(d: Design, c: Case) -> Outline:
    return d.bar(c.frame.top, 75, 525) + d.stem(CENTER, 0, c.frame.top, end=JOIN)


@pair("Цц")
def _tse(d: Design, c: Case) -> Outline:
    left, right = 60 + d.weight / 2, 485 - d.weight / 2
    tail = 560 - d.weight / 2
    return (
        trough(d, c, left, right, d.weight)
        + d.bar(c.frame.bottom, right, tail, start=JOIN, end=JOIN)
        + d.stem(tail, TAIL, d.thin)
    )


@pair("Џџ")
def _dzhe(d: Design, c: Case) -> Outline:
    return trough(d, c, c.frame.left, c.frame.right, d.weight) + descending_foot(
        d, CENTER, d.weight
    )


@pair("Чч")
def _che(d: Design, c: Case) -> Outline:
    f, waist = c.frame, c.middle - c.pick(75, 60)
    return d.stem(f.right, 0, c.height) + d.stroke(
        (f.left, c.height), (f.left, waist, c.radius * 0.8), (f.right, waist), end=JOIN
    )


@pair("Шш")
def _sha(d: Design, c: Case) -> Outline:
    width = d.dense(0.84)
    left = 55 + width / 2
    return trough(d, c, left, 600 - left, width) + d.stem(CENTER, 0, c.height, width, start=JOIN)


@pair("Щщ")
def _shcha(d: Design, c: Case) -> Outline:
    width = d.dense(0.8)
    left, right, tail = 38 + width / 2, 502 - width / 2, 572 - width / 2
    return (
        trough(d, c, left, right, width)
        + d.stem((left + right) / 2, 0, c.height, width, start=JOIN)
        + d.bar(width * d.params.contrast / 2, right, tail, width, start=JOIN, end=JOIN)
        + d.stem(tail, TAIL, width * d.params.contrast, width)
    )
