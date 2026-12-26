"""Letters crossed by a bar or a slash."""

from ancolia.design import CAP_HEIGHT, X_HEIGHT, Design, glyph
from ancolia.geometry import Outline


@glyph("oslash")
def _oslash(d: Design) -> Outline:
    return d["o"] + d.stroke((95, -45), (505, X_HEIGHT + 45), width=d.dense(0.75))


@glyph("Oslash")
def _upper_oslash(d: Design) -> Outline:
    return d["O"] + d.stroke((85, -45), (515, CAP_HEIGHT + 45), width=d.dense(0.75))


@glyph("Eth")
def _upper_eth(d: Design) -> Outline:
    return d["D"] + d.bar(385, 20, 300)


@glyph("Dcroat")
def _dcroat(d: Design) -> Outline:
    return d["Eth"]


@glyph("dcroat")
def _lower_dcroat(d: Design) -> Outline:
    return d["d"] + d.bar(650, 270, 580, d.dense(0.85))


@glyph("lslash")
def _lslash(d: Design) -> Outline:
    return d["l"] + d.stroke((150, 320), (420, 470), width=d.dense(0.85))


@glyph("Lslash")
def _upper_lslash(d: Design) -> Outline:
    return d["L"] + d.stroke((20, 290), (330, 460), width=d.dense(0.85))


@glyph("hbar")
def _hbar(d: Design) -> Outline:
    return d["h"] + d.bar(650, 20, 340, d.dense(0.85))


@glyph("Hbar")
def _upper_hbar(d: Design) -> Outline:
    return d["H"] + d.bar(555, 10, 590, d.dense(0.8))


@glyph("tbar")
def _tbar(d: Design) -> Outline:
    return d["t"] + d.bar(280, 95, 440, d.dense(0.85))


@glyph("Tbar")
def _upper_tbar(d: Design) -> Outline:
    return d["T"] + d.bar(365, 130, 470, d.dense(0.85))


@glyph("Ɨ")
def _upper_barred_i(d: Design) -> Outline:
    return d["I"] + d.bar(CAP_HEIGHT / 2, 140, 460, d.dense(0.9))


@glyph("ɨ")
def _barred_i(d: Design) -> Outline:
    return d["i"] + d.bar(290, 150, 480, d.dense(0.9))


@glyph("Ʉ")
def _upper_barred_u(d: Design) -> Outline:
    return d["U"] + d.bar(CAP_HEIGHT / 2, 20, 580, d.dense(0.85))


@glyph("ʉ")
def _barred_u(d: Design) -> Outline:
    return d["u"] + d.bar(290, 20, 580, d.dense(0.85))
