from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Frame:
    """Box of a group of letters.

    `edge_*` is where the ink ends; the others are centre lines of the pen.
    """

    edge_left: float
    edge_right: float
    left: float
    right: float
    bottom: float
    top: float
