"""The whole cell, from the top of the line to its bottom.

Everything in this package touches the edges of the cell to join its neighbours, so nothing slants.
"""

from ancolia.design import LINE_BOTTOM, LINE_TOP

MIDDLE = (LINE_TOP + LINE_BOTTOM) / 2
HEIGHT = LINE_TOP - LINE_BOTTOM
LIGHT, HEAVY = 60, 130
"""Thickness of the lines."""
