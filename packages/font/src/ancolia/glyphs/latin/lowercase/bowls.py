"""Letters built from a stem and a bowl."""

from ancolia.design import ASCENDER, DESCENDER, LOWER_RADIUS, X_HEIGHT, Design, glyph, mirror
from ancolia.geometry import JOIN, Outline


def bowl(d: Design) -> Outline:
    f, r = d.lower, LOWER_RADIUS
    top, foot, near = f.top, f.bottom, r * d.params.branch_radius
    return d.stroke(
        (f.left, f.top - 200),
        (f.left, top, near),
        (f.right, top, r),
        (f.right, foot, r),
        (f.left, foot, near),
        (f.left, f.bottom + 200),
        start=JOIN,
        end=JOIN,
        taper=(d.params.branch, 1, 1, 1, d.params.branch),
    )


@glyph("a")
def _a(d: Design) -> Outline:
    f = d.lower
    foot = f.bottom
    return d.stroke((f.left + 10, f.top), (f.right, f.top, LOWER_RADIUS), (f.right, 0)) + d.stroke(
        (f.right, 305),
        (f.left, 305, 120),
        (f.left, foot, 120),
        (f.right, foot, 135 * d.params.branch_radius),
        (f.right, 200),
        start=JOIN,
        end=JOIN,
        taper=(1, 1, 1, d.params.branch),
    )


@glyph("b")
def _b(d: Design) -> Outline:
    return d.stem(d.lower.left, 0, ASCENDER) + bowl(d)


@glyph("d")
def _d(d: Design) -> Outline:
    return mirror(d["b"])


@glyph("g")
def _g(d: Design) -> Outline:
    f, tail = d.lower, DESCENDER + d.thin / 2
    return (
        mirror(bowl(d))
        + d.stem(f.right, 60, X_HEIGHT, start=JOIN)
        + d.stroke((f.right, 60), (f.right, tail, LOWER_RADIUS), (f.left + 10, tail), start=JOIN)
    )


@glyph("p")
def _p(d: Design) -> Outline:
    return d.stem(d.lower.left, DESCENDER, X_HEIGHT) + bowl(d)


@glyph("q")
def _q(d: Design) -> Outline:
    return mirror(d["p"])
