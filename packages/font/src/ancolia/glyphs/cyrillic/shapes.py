"""Parts shared by several letters."""

from ancolia.design import CENTER, Design, mirror
from ancolia.geometry import JOIN, Outline
from ancolia.glyphs.cyrillic.case import Case

TAIL = -140
"""How far down the feet of Д, Ц, Щ and their relatives reach."""


def descending_foot(d: Design, x: float, width: float) -> Outline:
    return d.stem(x, TAIL, d.thin, width, end=JOIN)


def gamma(d: Design, c: Case) -> Outline:
    x = c.frame.left + 35
    return d.stem(x, 0, c.height) + d.bar(c.frame.top, x, c.frame.edge_right, start=JOIN)


def pi(d: Design, c: Case) -> Outline:
    f = c.frame
    stem = d.stem(f.left, 0, c.height)
    return stem + mirror(stem) + d.bar(f.top, f.left, f.right, start=JOIN, end=JOIN)


def phi(d: Design, c: Case, *, bottom: float, top: float) -> Outline:
    width = d.dense(0.94)
    half, inset = width * d.params.contrast / 2, c.pick(90, 0)
    left, right = 45 + width / 2, 555 - width / 2
    return d.ring(
        left, inset + half, right, c.height - inset - half, c.radius * 0.8, width=width
    ) + d.stem(CENTER, bottom, top, width)


def el_body(
    d: Design, c: Case, *, left: float, right: float, start: float, width: float
) -> Outline:
    foot, top = width * d.params.contrast / 2, c.height - width * d.params.contrast / 2
    return d.stroke(
        (start, foot),
        (left, foot, 80),
        (left, top, d.soft_corner),
        (right, top, d.soft_corner),
        (right, 0),
        width=width,
    )


def trough(d: Design, c: Case, left: float, right: float, width: float) -> Outline:
    foot = width * d.params.contrast / 2
    return (
        d.stem(left, 0, c.height, width)
        + d.stem(right, 0, c.height, width)
        + d.bar(foot, left, right, width, start=JOIN, end=JOIN)
    )


def belly(d: Design, c: Case, x: float, right: float, width: float) -> Outline:
    """Bowl of Ь resting on the stem at `x`."""
    foot, r = width * d.params.contrast / 2, min(c.bowl * 0.36, (right - x) * 0.62)
    return d.stroke(
        (x, c.bowl),
        (right, c.bowl, r),
        (right, foot, r),
        (x, foot),
        width=width,
        start=JOIN,
        end=JOIN,
    )
