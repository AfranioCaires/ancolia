"""Arrows of any length."""

import math
import re
from dataclasses import dataclass

from ancolia.design import MATH_AXIS, Design, mirror
from ancolia.geometry import JOIN, TERMINAL, Cap, Outline
from ancolia.glyphs.ligatures.registry import MARGIN
from ancolia.glyphs.math.operators import EQUAL_GAP

_HEAD_LENGTH, _HEAD_HEIGHT = 215, 215
_HEAD_PEN = 0.95
_HEAD_GAP = 60
"""White space between the two heads of `->>`."""
_HEAD_MARGIN = MARGIN + 20

_STOP_HEIGHT = 260
_STOP_STEP = 170

_SHAFT_INSET = 10
_DOUBLE_SHAFT_INSET = EQUAL_GAP * _HEAD_LENGTH / _HEAD_HEIGHT
"""A double shaft meets the arms of the head before its tip."""

_WAVE_HEIGHT, _WAVE_RADIUS, _WAVE_PEN = 78, 85, 0.92

_ARROW = re.compile(r"(?P<left>[<>|]*)(?P<shaft>[-=~]+)(?P<right>[<>|]*)")
_MIRRORED = str.maketrans("<>", "><")


@dataclass(frozen=True, slots=True)
class _End:
    """Right end of an arrow; the left one is the same thing mirrored."""

    shape: Outline
    joint: float
    """Where the shaft meets it."""
    cap: Cap = JOIN


def arrow(d: Design, span: float, *, text: str) -> Outline:
    parts = _ARROW.fullmatch(text)
    double = parts["shaft"][0] == "="
    right = _end(d, span, parts["right"], double)
    left = _end(d, span, parts["left"][::-1].translate(_MIRRORED), double)
    start = span - left.joint
    heads = right.shape + mirror(left.shape, span)
    if parts["shaft"][0] == "~":
        return heads + _wave(d, start, right.joint, len(parts["shaft"]))
    return sum(
        (
            d.bar(MATH_AXIS + offset, start, right.joint, start=left.cap, end=right.cap)
            for offset in _shaft_offsets(double)
        ),
        heads,
    )


def _shaft_offsets(double: bool) -> tuple[float, ...]:
    if double:
        return EQUAL_GAP, -EQUAL_GAP
    return (0,)


def _end(d: Design, span: float, kind: str, double: bool) -> _End:
    """`kind` is what was typed, read from the inside out: `>`, `>>`, `|`, `||` or `<`."""
    if not kind:
        return _End(Outline(), span - MARGIN, TERMINAL)
    draw = {"|": _stops, ">": _heads, "<": _feathers}[kind[0]]
    return draw(d, span, len(kind), double)


def _stops(d: Design, span: float, count: int, double: bool) -> _End:
    positions = [span - _HEAD_MARGIN - i * _STOP_STEP for i in range(count)]
    stems = (d.stem(x, MATH_AXIS - _STOP_HEIGHT, MATH_AXIS + _STOP_HEIGHT) for x in positions)
    return _End(sum(stems, Outline()), positions[-1])


def _heads(d: Design, span: float, count: int, double: bool) -> _End:
    tips = _tips(d, span, count)
    shape = sum((_head(d, tip) for tip in tips), Outline())
    if double:
        return _End(shape, tips[-1] - _DOUBLE_SHAFT_INSET)
    return _End(shape, tips[0] - _SHAFT_INSET)


def _feathers(d: Design, span: float, count: int, double: bool) -> _End:
    notches = [span - tip + _HEAD_LENGTH for tip in _tips(d, span, count)]
    shape = sum((mirror(_head(d, x), span) for x in notches), Outline())
    inset = {True: _DOUBLE_SHAFT_INSET, False: _SHAFT_INSET}[double]
    return _End(shape, span - max(notches) + inset)


def _tips(d: Design, span: float, count: int) -> list[float]:
    recess = d.weight * _HEAD_PEN * math.sqrt(2) + _HEAD_GAP
    return [span - _HEAD_MARGIN - i * recess for i in range(count)]


def _head(d: Design, tip: float) -> Outline:
    back = tip - _HEAD_LENGTH
    return d.stroke(
        (back, MATH_AXIS + _HEAD_HEIGHT),
        (tip, MATH_AXIS),
        (back, MATH_AXIS - _HEAD_HEIGHT),
        width=d.weight * _HEAD_PEN,
    )


def _wave(d: Design, start: float, end: float, periods: int) -> Outline:
    step = (end - start) / (4 * periods)
    crests = [
        (start + step * (2 * i + 1), MATH_AXIS + _WAVE_HEIGHT * (-1) ** i, _WAVE_RADIUS)
        for i in range(2 * periods)
    ]
    return d.stroke((start, MATH_AXIS), *crests, (end, MATH_AXIS), width=d.weight * _WAVE_PEN)
