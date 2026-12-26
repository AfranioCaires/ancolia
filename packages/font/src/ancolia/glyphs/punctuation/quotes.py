"""Quotation marks and primes."""

from ancolia.design import CAP_HEIGHT, CENTER, Design, glyph, mirror
from ancolia.geometry import Outline

QUOTE_DEPTH = 250


@glyph("quotesingle")
def _quotesingle(d: Design) -> Outline:
    return d.stem(CENTER, CAP_HEIGHT - QUOTE_DEPTH, CAP_HEIGHT)


@glyph("quotedbl")
def _quotedbl(d: Design) -> Outline:
    mark = d["quotesingle"]
    return mark.shift(-95) + mark.shift(95)


@glyph("quoteright")
def _quoteright(d: Design) -> Outline:
    top = CAP_HEIGHT
    return d.diagonal((CENTER + 38, top), (CENTER - 38, top - 220), width=d.weight * 0.95)


@glyph("quoteleft")
def _quoteleft(d: Design) -> Outline:
    return mirror(d["quoteright"])


@glyph("quotesinglbase")
def _quotesinglbase(d: Design) -> Outline:
    return d["quoteright"].shift(0, d.weight - CAP_HEIGHT)


def doubled(d: Design, name: str, distance: float) -> Outline:
    return d[name].shift(-distance) + d[name].shift(distance)


@glyph("quotedblright")
def _quotedblright(d: Design) -> Outline:
    return doubled(d, "quoteright", 95)


@glyph("quotedblleft")
def _quotedblleft(d: Design) -> Outline:
    return doubled(d, "quoteleft", 95)


@glyph("quotedblbase")
def _quotedblbase(d: Design) -> Outline:
    return doubled(d, "quotesinglbase", 95)


@glyph("guilsinglleft")
def _guilsinglleft(d: Design) -> Outline:
    return d.stroke((370, 470), (225, 290), (370, 110), width=d.dense(0.92))


@glyph("guilsinglright")
def _guilsinglright(d: Design) -> Outline:
    return mirror(d["guilsinglleft"])


@glyph("guillemotleft")
def _guillemotleft(d: Design) -> Outline:
    return doubled(d, "guilsinglleft", 95)


@glyph("guillemotright")
def _guillemotright(d: Design) -> Outline:
    return mirror(d["guillemotleft"])


@glyph("grave")
def _grave(d: Design) -> Outline:
    return d.stroke((230, 790), (340, 640), width=d.weight * 0.9)


@glyph("minute")
def _minute(d: Design) -> Outline:
    return d.diagonal((350, CAP_HEIGHT), (265, CAP_HEIGHT - QUOTE_DEPTH))


@glyph("second")
def _second(d: Design) -> Outline:
    return doubled(d, "minute", 95)


# Apostrophes that are letters in Hawaiian, Quechua, Navajo and other languages.
glyph("uni02BB")(lambda d: d["quoteleft"])
glyph("uni02BC")(lambda d: d["quoteright"])
glyph("uniA78B")(lambda d: d["quotesingle"])
glyph("uniA78C")(lambda d: d["quotesingle"].shift(0, -60))
