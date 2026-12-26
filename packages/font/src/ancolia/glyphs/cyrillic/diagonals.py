"""Letters built from diagonals."""

from ancolia.design import CAP_HEIGHT, CENTER, X_HEIGHT, Design, mirror
from ancolia.geometry import JOIN, PLUMB_JOIN, Outline
from ancolia.glyphs.cyrillic.case import Case, pair


@pair("Жж")
def _zhe(d: Design, c: Case) -> Outline:
    width, middle = d.dense(0.8), c.height / 2
    arms = d.diagonal(
        (CENTER, middle - 40), (552, c.height), width=width, align=(0, 1), start=PLUMB_JOIN
    ) + d.diagonal((CENTER, middle + 40), (558, 0), width=width, align=(0, 1), start=PLUMB_JOIN)
    return arms + mirror(arms) + d.stem(CENTER, 0, c.height, width)


@pair("Ии")
def _i(d: Design, c: Case) -> Outline:
    f, width = c.frame, d.dense(0.9)
    stem = d.stem(f.edge_left + width / 2, 0, c.height, width)
    rise = d.diagonal((f.edge_left, 0), (f.edge_right, c.height), width=width, align=(-1, 1))
    return stem + mirror(stem) + rise


@pair("к")
def _ka(d: Design, c: Case) -> Outline:
    f, width = c.frame, d.weight * 0.92
    return (
        d.stem(f.left, 0, X_HEIGHT)
        + d.diagonal(
            (f.left, 224), (f.edge_right, X_HEIGHT), width=width, align=(0, 1), start=PLUMB_JOIN
        )
        + d.diagonal((285, 360), (f.edge_right + 8, 0), width=width, align=(0, 1), start=JOIN)
    )


@pair("м")
def _em(d: Design, c: Case) -> Outline:
    f, width = c.frame, d.dense(0.86)
    stem = d.stem(f.edge_left - 10 + width / 2, 0, c.height, width)
    half = d.diagonal(
        (f.edge_left - 10, c.height), (CENTER - 2, 150), width=d.dense(0.78), align=(-1, 0)
    )
    return stem + mirror(stem) + half + mirror(half)


@pair("У")
def _u(d: Design, c: Case) -> Outline:
    width = d.weight * 0.95
    return d.diagonal(
        (58, CAP_HEIGHT), (268, 235), width=width, align=(-1, 0), end=JOIN
    ) + d.diagonal((542, CAP_HEIGHT), (165, 0), width=width, align=(1, 0))
