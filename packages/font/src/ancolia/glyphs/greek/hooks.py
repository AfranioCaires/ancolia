"""Letters that end in a hook below the baseline."""

from ancolia.design import ASCENDER, LOWER_RADIUS, X_HEIGHT, Design, glyph
from ancolia.geometry import JOIN, Outline


def _descending_hook(d: Design, x: float) -> tuple[tuple[float, ...], ...]:
    """End of ζ, ξ and ς: the base turns down and comes back."""
    foot, tail = d.lower.bottom, -165 + d.thin / 2
    return (x, foot, 72), (x, tail, 72), (x - 125, tail)


@glyph("ζ")
def _zeta(d: Design) -> Outline:
    f, top = d.lower, ASCENDER - d.thin / 2
    return d.stroke(
        (125, top),
        (465, top, 20),
        (f.left, 330, 130),
        (f.left, f.bottom, 130),
        *_descending_hook(d, f.right - 15),
    )


@glyph("ξ")
def _xi(d: Design) -> Outline:
    f, top, waist = d.lower, ASCENDER - d.thin / 2, 420
    return d.stroke(
        (470, top), (f.left + 15, top, 125), (f.left + 15, waist, 125), (440, waist)
    ) + d.stroke(
        (300, waist),
        (f.left, waist, 140),
        (f.left, f.bottom, 140),
        *_descending_hook(d, f.right - 15),
        start=JOIN,
    )


@glyph("ς")
def _final_sigma(d: Design) -> Outline:
    f, r = d.lower, LOWER_RADIUS
    return d.stroke(
        (f.right, X_HEIGHT - 170),
        (f.right, f.top, r),
        (f.left, f.top, r),
        (f.left, f.bottom, r),
        *_descending_hook(d, f.right - 15),
    )
