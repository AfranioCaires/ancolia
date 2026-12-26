"""The STAT table, which tells applications how to name any location on the axes."""

from collections.abc import Iterator

from fontTools.otlLib.builder import buildStatTable
from fontTools.ttLib import TTFont

from ancolia.design.axes import AXES, WEIGHT, Axis
from ancolia.opentype.naming import NameId
from ancolia.opentype.styles import NAMED_WEIGHTS

_ELIDABLE = 0x2
"""The name may be left out: 'Regular Bold' is just 'Bold'."""


def add_style_attributes(font: TTFont) -> None:
    axes = [
        {
            "tag": axis.tag,
            "name": axis.name,
            "ordering": order,
            "values": [
                {"value": value, "name": name, "flags": (value == axis.default) * _ELIDABLE}
                for name, value in _named_stops(axis)
            ],
        }
        for order, axis in enumerate(AXES)
    ]
    buildStatTable(font, axes, elidedFallbackName=NameId.STYLE, macNames=False)


def _named_stops(axis: Axis) -> Iterator[tuple[str, float]]:
    if axis is WEIGHT:
        yield from NAMED_WEIGHTS.items()
        return
    names = {axis.default: "Normal"}
    for stop in axis.stops:
        yield names.get(stop, axis.name), stop
