"""Letters built from a stem and an arch."""

from ancolia.design import ASCENDER, CENTER, LOWER_RADIUS, X_HEIGHT, Design, glyph
from ancolia.geometry import JOIN, Outline

R_STEM = 165


def _arch(
    d: Design,
    x: float,
    *,
    right: float | None = None,
    radius: float = LOWER_RADIUS,
    width: float | None = None,
    branch: float | None = None,
) -> Outline:
    top = d.lower.top
    if right is None:
        right = d.lower.right
    return d.stroke(
        (x, top - 220),
        (x, top, radius * d.params.branch_radius),
        (right, top, radius),
        (right, 0),
        width=width,
        start=JOIN,
        taper=(branch or d.params.branch, 1, 1),
    )


@glyph("h")
def _h(d: Design) -> Outline:
    return d.stem(d.lower.left, 0, ASCENDER) + _arch(d, d.lower.left)


@glyph("m")
def _m(d: Design) -> Outline:
    width = d.dense(0.85)
    left, right = 62 + width / 2, 538 - width / 2
    return (
        d.stem(left, 0, X_HEIGHT, width)
        + _arch(d, left, right=CENTER, radius=95, width=width)
        + _arch(d, CENTER, right=right, radius=95, width=width, branch=1)
    )


@glyph("n")
def _n(d: Design) -> Outline:
    return d.stem(d.lower.left, 0, X_HEIGHT) + _arch(d, d.lower.left)


def r_arm(d: Design, x: float) -> Outline:
    top, right = d.lower.top, 528 - d.weight / 2
    return d.stroke(
        (x, top - 230),
        (x, top, LOWER_RADIUS * d.params.branch_radius),
        (right, top, 115),
        (right, X_HEIGHT - 165),
        start=JOIN,
        taper=(d.params.branch, 1, 1),
    )


@glyph("r")
def _r(d: Design) -> Outline:
    return d.stem(R_STEM, 0, X_HEIGHT) + r_arm(d, R_STEM)


@glyph("u")
def _u(d: Design) -> Outline:
    f, r = d.lower, LOWER_RADIUS
    foot = f.bottom
    return d.stem(f.right, 0, X_HEIGHT) + d.stroke(
        (f.left, X_HEIGHT),
        (f.left, foot, r),
        (f.right, foot, r * d.params.branch_radius),
        (f.right, 220),
        end=JOIN,
        taper=(1, 1, d.params.branch),
    )
