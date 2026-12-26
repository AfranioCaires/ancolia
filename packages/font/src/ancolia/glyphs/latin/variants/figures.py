"""Alternate figures."""

from ancolia.design import CAP_HEIGHT, Design, glyph, mirror, rotate_180
from ancolia.geometry import JOIN, LEVEL, PLUMB_JOIN, Cap, Outline


@glyph("zero.slash")
def _zero_slash(d: Design) -> Outline:
    f = d.upper
    return d["zero.open"] + d.stroke(
        (f.left + 25, 185),
        (f.right - 25, CAP_HEIGHT - 185),
        width=d.dense(0.8),
        start=JOIN,
        end=JOIN,
    )


@glyph("zero.backslash")
def _zero_backslash(d: Design) -> Outline:
    return mirror(d["zero.slash"])


@glyph("one.plain")
def _one_plain(d: Design) -> Outline:
    x = 370
    return d.stem(x, 0, CAP_HEIGHT) + d.diagonal(
        (165, 530),
        (x, CAP_HEIGHT),
        width=d.weight * 0.9,
        align=(0, 1),
        start=Cap((0, 1)),
        end=PLUMB_JOIN,
    )


@glyph("three.flat")
def _three_flat(d: Design) -> Outline:
    f, joint = d.upper, 255
    return (
        d.bar(f.top, f.edge_left + 10, f.edge_right - 10)
        + d.diagonal(
            (f.edge_right - 10, CAP_HEIGHT),
            (joint, 435),
            width=d.weight * 0.9,
            align=(1, 0),
            end=JOIN,
        )
        + d.stroke(
            (joint, 435),
            (f.right, 435, 150),
            (f.right, f.bottom, 150),
            (f.edge_left + 5, f.bottom),
            tension=d.params.figure_tension,
        )
    )


@glyph("four.gap")
def _four_open(d: Design) -> Outline:
    f, crossbar = d.upper, 200
    return (
        d.diagonal(
            (210, CAP_HEIGHT),
            (f.edge_left, crossbar - d.thin / 2),
            width=d.weight * 0.92,
            align=(0, -1),
        )
        + d.bar(crossbar, f.edge_left, f.edge_right)
        + d.stem(400, 0, 460)
    )


@glyph("six.diagonal")
def _six_diagonal(d: Design) -> Outline:
    f = d.upper
    return d.ring(f.left, f.bottom, f.right, 440, 150) + d.stroke(
        (f.left, 230), (f.left, 330, 90), (395, CAP_HEIGHT), start=JOIN, end=LEVEL
    )


@glyph("nine.diagonal")
def _nine_diagonal(d: Design) -> Outline:
    return rotate_180(d["six.diagonal"], CAP_HEIGHT / 2)


@glyph("seven.bar")
def _seven_bar(d: Design) -> Outline:
    return d["seven"] + d.bar(360, 170, 470, d.dense(0.9))
