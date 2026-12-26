"""The name beside the building of the page, with the last lit window."""

from ancolia.artwork.svg import box, text, text_width

_WIDTH, _HEIGHT = 960, 240
_MARGIN = 48

_SKY, _WALL, _TEXT, _WINDOW = "#25285a", "#31356e", "#f0e9f5", "#f0c79a"

_NAME, _NAME_SIZE, _NAME_WEIGHT, _NAME_BASELINE = "Ancolia Mono", 64, 300, 124
_PHRASE, _PHRASE_SIZE, _PHRASE_WEIGHT = "A variable font for code", 24, 400
_PHRASE_BASELINE = 176

_WORD = "ancolia"
"""One column of windows for each letter."""
_FLOORS = 6
_RESIDENT_FLOOR, _RESIDENT_COLUMN = 2, 6
_PANE, _PANE_GAP, _WALL_PADDING = 24, 12, 18
_PANE_STEP = _PANE + _PANE_GAP
_LETTER_SIZE, _LETTER_WEIGHT, _LETTER_RISE = 22, 600, 6

_BUILDING_WIDTH = 2 * _WALL_PADDING + len(_WORD) * _PANE_STEP - _PANE_GAP
_BUILDING_LEFT = _WIDTH - _MARGIN - _BUILDING_WIDTH
_BUILDING_TOP = 24


def draw_banner() -> str:
    shapes = [
        box(0, 0, _WIDTH, _HEIGHT, _SKY),
        text(_NAME, _MARGIN, _NAME_BASELINE, _NAME_SIZE, _NAME_WEIGHT, _TEXT),
        text(_PHRASE, _MARGIN, _PHRASE_BASELINE, _PHRASE_SIZE, _PHRASE_WEIGHT, _TEXT),
        box(_BUILDING_LEFT, _BUILDING_TOP, _BUILDING_WIDTH, _HEIGHT - _BUILDING_TOP, _WALL),
        *_windows(),
    ]
    return "\n".join(
        [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {_WIDTH} {_HEIGHT}"'
            f' role="img" aria-label="{_NAME}: {_PHRASE.lower()}">',
            *shapes,
            "</svg>\n",
        ]
    )


def _windows() -> list[str]:
    return [_window(floor, column) for floor in range(_FLOORS) for column in range(len(_WORD))]


def _window(floor: int, column: int) -> str:
    x = _BUILDING_LEFT + _WALL_PADDING + column * _PANE_STEP
    y = _BUILDING_TOP + _WALL_PADDING + floor * _PANE_STEP
    height = min(_PANE, _HEIGHT - y)
    if (floor, column) != (_RESIDENT_FLOOR, _RESIDENT_COLUMN):
        return box(x, y, _PANE, height, _SKY)
    letter = _WORD[column]
    left = x + (_PANE - text_width(letter, _LETTER_SIZE)) / 2 + 1
    baseline = y + _PANE - _LETTER_RISE
    return box(x, y, _PANE, height, _WINDOW) + text(
        letter, left, baseline, _LETTER_SIZE, _LETTER_WEIGHT, _SKY
    )
