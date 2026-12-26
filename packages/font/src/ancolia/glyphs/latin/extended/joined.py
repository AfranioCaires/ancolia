"""Two letters in one cell."""

from ancolia.design import CAP_HEIGHT, CENTER, DESCENDER, X_HEIGHT, Design, glyph
from ancolia.geometry import JOIN, Outline


def _ligature_e(d: Design, spine: float, right: float, width: float) -> Outline:
    """Right half of æ and œ: a narrow `e` resting on the column `spine`."""
    half = width * d.params.contrast / 2
    top, foot = X_HEIGHT - half, half
    return d.stroke(
        (right, 300 - half),
        (right, top, 95),
        (spine, top, 95),
        (spine, foot, 95),
        (right + 5, foot),
        width=width,
    ) + d.bar(300, spine, right, width, start=JOIN, end=JOIN)


@glyph("ae")
def _ae(d: Design) -> Outline:
    width = d.dense(0.78)
    half = width * d.params.contrast / 2
    left, right = 45 + width / 2, 555 - width / 2
    return (
        _ligature_e(d, CENTER, right, width)
        + d.stroke(
            (left + 10, X_HEIGHT - half),
            (CENTER, X_HEIGHT - half, 95),
            (CENTER, 200),
            width=width,
            end=JOIN,
        )
        + d.stroke(
            (CENTER, 300),
            (left, 300, 85),
            (left, half, 85),
            (CENTER, half, 85),
            (CENTER, 150),
            width=width,
            start=JOIN,
            end=JOIN,
        )
    )


@glyph("oe")
def _oe(d: Design) -> Outline:
    width = d.dense(0.78)
    half = width * d.params.contrast / 2
    return d.ring(45 + width / 2, half, CENTER, X_HEIGHT - half, 95, width=width) + _ligature_e(
        d, CENTER, 555 - width / 2, width
    )


def _upper_ligature_e(d: Design, x: float, width: float) -> Outline:
    half = width * d.params.contrast / 2
    return (
        d.stem(x, 0, CAP_HEIGHT, width)
        + d.bar(CAP_HEIGHT - half, x, 560, width, start=JOIN)
        + d.bar(385, x, 530, width, start=JOIN)
        + d.bar(half, x, 560, width, start=JOIN)
    )


@glyph("AE")
def _upper_ae(d: Design) -> Outline:
    width, x = d.dense(0.8), 320
    return (
        _upper_ligature_e(d, x, width)
        + d.diagonal((30, 0), (x + width / 2, CAP_HEIGHT), width=width, align=(-1, 1))
        + d.bar(210, 130, x, width, start=JOIN, end=JOIN)
    )


@glyph("OE")
def _upper_oe(d: Design) -> Outline:
    width, x = d.dense(0.8), 320
    half = width * d.params.contrast / 2
    left = 40 + width / 2
    return _upper_ligature_e(d, x, width) + d.stroke(
        (x, CAP_HEIGHT - half),
        (left, CAP_HEIGHT - half, 150),
        (left, half, 150),
        (x, half),
        width=width,
        start=JOIN,
        end=JOIN,
    )


@glyph("ij")
def _ij(d: Design) -> Outline:
    width, left, right = d.dense(0.92), 150, 440
    tail = DESCENDER + width * d.params.contrast / 2
    return (
        d.stem(left, 0, X_HEIGHT, width)
        + d.stroke((right, X_HEIGHT), (right, tail, 120), (190, tail), width=width)
        + d.dot(left, 700)
        + d.dot(right, 700)
    )


@glyph("IJ")
def _upper_ij(d: Design) -> Outline:
    width, left, right = d.dense(0.92), 115, 480
    foot = width * d.params.contrast / 2
    return d.stem(left, 0, CAP_HEIGHT, width) + d.stroke(
        (right, CAP_HEIGHT), (right, foot, 130), (240, foot, 130), (240, 170), width=width
    )
