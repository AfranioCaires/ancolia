"""Signs that began as letters."""

from ancolia.design import CAP_HEIGHT, Design, glyph
from ancolia.geometry import JOIN, LEVEL, LEVEL_JOIN, PLUMB_JOIN, TERMINAL, Cap, Node, Outline


@glyph("ampersand")
def _ampersand(d: Design) -> Outline:
    f, width = d.upper, d.dense(0.95)
    half = width / 2
    foot = half * d.params.contrast
    return (
        d.ring(165, 470, 380, CAP_HEIGHT - foot, 90, tension=0.7, width=width)
        + d.diagonal(
            (238, 470), (f.edge_right + 18, 0), width=width, align=(0, 1), start=LEVEL_JOIN
        )
        + d.stroke(
            (258, 446),
            (f.edge_left + half, 330, 90),
            (f.edge_left + half, foot, 120),
            (330, foot, 120),
            (f.edge_right - 25, 310),
            width=width,
            start=PLUMB_JOIN,
            end=LEVEL,
        )
    )


@glyph("at")
def _at(d: Design) -> Outline:
    """Square frame open at the bottom, with a core built like the `d`."""
    width = d.dense(0.82)
    half_thin = width * d.params.contrast / 2
    left, right = 70 + width / 2, 530 - width / 2
    top, bottom = 640 - half_thin, -80 + half_thin
    # The core retreats as the frame gets bolder, to keep the gap between them open.
    bowl_left = 162 + width
    bowl_bottom, bowl_top, bowl_radius = 125, 455, 75
    r = 105

    def draw(*nodes: Node, start: Cap = JOIN) -> Outline:
        return d.stroke(
            *nodes,
            width=width,
            tension=0.74 + 0.1 * d.params.squareness,
            start=start,
            end=JOIN,
        )

    return (
        draw(
            (480, bottom),
            (left, bottom, r),
            (left, top, r),
            (right, top, r),
            (right, bowl_bottom),
            start=TERMINAL,
        )
        + draw(
            (right, bowl_bottom),
            (bowl_left, bowl_bottom, bowl_radius),
            (bowl_left, bowl_top, bowl_radius),
            (right, bowl_top),
        )
        + d.stem(right, bowl_bottom - half_thin, bowl_top, width, end=JOIN)
    )
